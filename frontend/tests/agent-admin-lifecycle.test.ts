import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {AgentLifecycle} from '../apps/backoffice/src/AgentLifecycle';
import {agentAdminContexts as contexts, type AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';
import {agentLifecycleCopy, lifecycleDisposition} from '../apps/backoffice/src/agent-lifecycle-copy';
import {readAgentLifecycle, type LifecycleRead} from '../apps/backoffice/src/agent-lifecycle';
import {lifecycleReads, selectedLifecycleRead} from '../apps/backoffice/src/agent-lifecycle-fixtures';

const {current, zero} = contexts;
const copy = (): LifecycleRead => structuredClone(lifecycleReads.current);
const markup = (context: AgentAdminContext, read?: LifecycleRead | null) =>
  renderToStaticMarkup(createElement(AgentLifecycle, {context, read}));

describe('tenant staff agent lifecycle observation', () => {
  it('binds each current and historical observation and retains the emergency stop after a separate risk release', () => {
    const display = readAgentLifecycle(current, selectedLifecycleRead(current));
    expect(display).toMatchObject({status: 'ACTIVE', emergencyStop: true, history: {state: 'ready'}});
    if (display?.history.state !== 'ready') throw Error('Expected authorized lifecycle history');
    expect(display.history.rows.map(row => row.to)).toEqual(['ACTIVE', 'RISK_FROZEN', 'ACTIVE', 'SUSPENDED', 'ACTIVE']);
    expect(display.history.rows[0].reason).toContain('authorized release');
    expect(display.history.rows[0]).not.toHaveProperty('scope');
    const page = markup(current);
    expect(page).toContain('In effect. New assignments');
    expect(page).toContain('Current debt evidence unavailable.');
    expect(page).not.toMatch(/<button|<form|tenant-demo|staff-view-demo|agent-demo/);
  });

  it('renders a confirmed empty history separately from missing history, evidence, stop or response', () => {
    expect(markup(zero)).toContain('No lifecycle transitions recorded.');
    expect(markup(zero)).toContain('Stop evidence unavailable.');
    expect(markup(current, null)).toContain('Lifecycle observation unavailable.');
    const read = copy();
    read.history = null;
    expect(markup(current, read)).toContain('Lifecycle history unavailable.');
    expect(markup(current, read)).toContain('In effect. New assignments');
    expect(markup(current)).toContain('Evidence summary unavailable.');
  });

  it.each(['realm', 'current', 'grants', 'tenant', 'agent', 'staff', 'session', 'asOf', 'revision'] as const)(
    'hides all private projected facts on invalid or changed %s', field => {
      const changed = {...current, [field]: field === 'realm' ? 'saas' : field === 'grants' ? [] :
        field === 'current' ? false : field === 'revision' ? 0 : 'different'} as AgentAdminContext;
      expect(readAgentLifecycle(changed, lifecycleReads.current)).toBeNull();
      expect(markup(changed, lifecycleReads.current)).not.toMatch(/staffing coverage|independent restrictions|risk staff authorized/i);
    }
  );

  it('removes protected reasons and transitions when operational audit access is removed', () => {
    const page = markup({...current, grants: ['agents.view']});
    expect(page).toContain('Access to lifecycle history is restricted.');
    expect(page).toContain('In effect. New assignments');
    expect(page).not.toMatch(/Risk staff authorized|Onboarding checklist completed|Supporting evidence/i);
  });

  it.each(['envelope', 'row', 'future', 'unordered', 'invalid-date', 'disconnected', 'partial', 'contradiction'] as const)(
    'preserves the current observation but withholds unverified %s history', fault => {
      const read = copy(), history = read.history!, rows = [...history.rows];
      if (fault === 'envelope') history.scope = zero;
      if (fault === 'row') rows[0] = {...rows[0], scope: zero};
      if (fault === 'future') rows[4] = {...rows[4], at: '2026-09-18T09:00:00.00001Z'};
      if (fault === 'unordered') rows[2] = {...rows[2], at: rows[1].at};
      if (fault === 'invalid-date') rows[0] = {...rows[0], at: '2026-02-31T00:00:00Z'};
      if (fault === 'disconnected') rows[1] = {...rows[1], from: 'PENDING'};
      if (fault === 'partial') history.complete = false;
      if (fault === 'contradiction') read.status = 'SUSPENDED';
      history.rows = rows;
      const display = readAgentLifecycle(current, read);
      expect(display?.history).toEqual({state: 'missing'});
      expect(display?.emergencyStop).toBe(true);
    }
  );

  it('requires an authorized release back to the retained pre-freeze state', () => {
    const read = copy(), history = read.history!, rows = [...history.rows];
    rows[4] = {...rows[4], to: 'SUSPENDED'};
    read.status = 'SUSPENDED';
    history.rows = rows;
    expect(readAgentLifecycle(current, read)?.history).toEqual({state: 'missing'});
  });

  it('translates headings, state rules, restricted states and reordered event placeholders while preserving recorded evidence', () => {
    const copyPack = {
      heading: 'Extended heading for the lifecycle of this selected agent',
      frozen: 'Restricted by risk review', active: 'Available', transition: 'Into {to} from {from}',
      severeWithdrawals: 'Extended disposition text for the queue',
      withdrawalMoved: 'Observed outcome on {reference}', deniedHistory: 'History access withdrawn',
      utcTime: 'UTC observation {timestamp}'
    };
    const page = renderToStaticMarkup(createElement(AgentLifecycle, {context: {...current, grants: [...current.grants, 'withdrawals.view']}, copyPack}));
    for (const text of [copyPack.heading, 'Into Restricted by risk review from Available',
      copyPack.severeWithdrawals, 'Observed outcome on WD-01KX6FHJ00W8YN3VCMXP9SE041', 'UTC observation',
      'Risk review opened after a reconciliation discrepancy.']) expect(page).toContain(text);
    expect(page).not.toContain(agentLifecycleCopy.severeWithdrawals);
    const denied = renderToStaticMarkup(createElement(AgentLifecycle, {context: {...current, grants: ['agents.view']}, copyPack}));
    expect(denied).toContain(copyPack.deniedHistory);
  });

  it('requires release-time evidence of a separate staff decision and zero outstanding obligations', () => {
    const read = copy(), history = read.history!, rows = [...history.rows];
    rows[4] = {...rows[4], release: undefined};
    history.rows = rows;
    expect(readAgentLifecycle(current, read)?.history).toEqual({state: 'missing'});
  });

  it('reads the actual linked withdrawal under its own grant and keeps policy distinct from an observed result', () => {
    const authorized = {...current, grants: [...current.grants, 'withdrawals.view']};
    expect(markup(authorized)).toContain('WD-01KX6FHJ00W8YN3VCMXP9SE041 moved from processing to frozen for review.');
    const page = markup({...current, grants: ['agents.view', 'audit.view_operational']});
    expect(page).toContain('Withdrawal detail is restricted.');
    expect(page).not.toContain('WD-');
    expect(page).toContain('Processing withdrawals freeze for staff review.');
  });

  it.each(['agent', 'transition', 'before', 'future', 'reference', 'cause', 'missing'] as const)(
    'withholds %s withdrawal evidence without losing the authorized event', fault => {
      const authorized = {...current, grants: [...current.grants, 'withdrawals.view']};
      const read = copy(), history = read.history!, rows = [...history.rows];
      const work = {...rows[3].withdrawal!};
      if (fault === 'agent') work.scope = zero;
      if (fault === 'transition') work.transitionAt = rows[1].at;
      if (fault === 'before') work.observedAt = rows[1].at;
      if (fault === 'future') work.observedAt = '2026-09-18T09:00:00.1Z';
      if (fault === 'reference') work.reference = 'WD-123';
      if (fault === 'cause') work.cause = 'AGENT_BLOCKED';
      rows[3] = {...rows[3], withdrawal: fault === 'missing' ? undefined : work};
      history.rows = rows;
      const page = markup(authorized, read);
      expect(page).toContain('Withdrawal evidence unavailable.');
      expect(page).toContain('Risk review opened');
      expect(page).not.toContain('WD-');
    }
  );

  it('treats foreign or absent stop observations as unknown independently of lifecycle and history', () => {
    const read = copy();
    read.emergencyStop = {scope: zero, active: false};
    expect(readAgentLifecycle(current, read)).toMatchObject({emergencyStop: null, history: {state: 'ready'}});
    read.emergencyStop = {scope: current, active: false};
    expect(markup(current, read)).toContain('No agent-scoped stop recorded');
  });

  it('preserves the different work and session consequences for suspended and severely restricted agents', () => {
    expect(lifecycleDisposition.SUSPENDED.map(key => agentLifecycleCopy[key]).join(' ')).toMatch(/sign in again.*already-submitted.*assigned and processing withdrawals/i);
    for (const status of ['BLOCKED', 'RISK_FROZEN'] as const) {
      expect(lifecycleDisposition[status].map(key => agentLifecycleCopy[key]).join(' ')).toMatch(/cannot sign in.*expire normally.*on behalf.*redirect.*freeze.*provider operations continue/i);
    }
  });
});
