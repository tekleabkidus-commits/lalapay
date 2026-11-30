import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {agentAdminContexts} from '../apps/backoffice/src/agent-admin-scope';
import {agentOpsWorkHref, agentWorkFixtures, readAgentOpsWork, type AgentWorkSnapshot} from '../apps/backoffice/src/agent-ops-work';
import {AgentOpsWork, resolveAgentWorkDestination} from '../apps/backoffice/src/agent-ops-work-panel';
import {StaffWithdrawals} from '../apps/backoffice/src/StaffWithdrawals';
import {StaffDeposits} from '../apps/backoffice/src/StaffDeposits';

const current = {...agentAdminContexts.current, grants: [
  'agents.view', 'deposits.view', 'deposits.view_pending', 'withdrawals.view', 'withdrawals.view_pending'
]};
const zero = {...agentAdminContexts.zero, grants: current.grants};
const {deposits, withdrawals} = agentWorkFixtures.current;
const deposit = deposits!, withdrawal = withdrawals!;
const ref = deposit.publicRef;
const parameters = (href: string) => new URL(href, 'https://example.test').searchParams;
const without = (permission: string) => ({...current, grants: current.grants.filter(grant => grant !== permission)});

describe('scoped Agent open-assignment observations', () => {
  it('shows independently verified counts, breakdowns and complete empty sets', () => {
    const read = readAgentOpsWork(current, ref);
    expect(read.deposits).toMatchObject({state: 'ready', count: 2, breakdown: [['AWAITING_PAYMENT', 1], ['PAYMENT_SUBMITTED', 1]]});
    expect(read.withdrawals).toMatchObject({state: 'ready', count: 1, breakdown: [['PROCESSING', 1]]});
    const empty = readAgentOpsWork(zero, agentWorkFixtures.zero.deposits!.publicRef);
    for (const field of Object.values(empty)) expect(field).toMatchObject({state: 'ready', count: 0, breakdown: []});
  });

  it.each(['deposits', 'withdrawals'] as const)('requires both %s grants and the roster grant', kind => {
    const peer = kind === 'deposits' ? 'withdrawals' : 'deposits';
    for (const permission of [kind + '.view', kind + '.view_pending']) {
      const reduced = without(permission);
      expect(readAgentOpsWork(reduced, ref)[kind]).toMatchObject({state: 'denied', count: null, view: null});
      expect(readAgentOpsWork(reduced, ref)[peer].state).toBe('ready');
      expect(resolveAgentWorkDestination(reduced, parameters(agentOpsWorkHref(kind, ref)))).toBeNull();
    }
    expect(readAgentOpsWork(without('agents.view'), ref)[kind].state).toBe('denied');
  });

  it.each(['staff', 'session', 'tenant', 'agent', 'revision', 'asOf'] as const)('binds both observations to %s', field => {
    const changed = {...current, [field]: field === 'revision' ? 0 : field === 'asOf' ? zero.asOf : 'other'};
    for (const result of Object.values(readAgentOpsWork(changed, ref, agentWorkFixtures.current))) {
      expect(result).toMatchObject({state: 'unavailable', count: null, view: null});
    }
  });

  it('clears counts, links and timestamps independently for incomplete, stale or invalid snapshots', () => {
    const samples = [
      ['partial', {...deposit, complete: false, rows: []}],
      ['stale', {...deposit, fresh: false, rows: []}],
      ['unavailable', {...deposit, publicRef: agentWorkFixtures.zero.deposits!.publicRef}],
      ['unavailable', {...deposit, observedAt: current.asOf.replace('00Z', '00.000001Z')}],
      ['unavailable', {...deposit, observedAt: 'broken'}],
      ['unavailable', null]
    ] as const;
    for (const [state, observation] of samples) {
      const snapshot = {deposits: observation, withdrawals: withdrawal};
      const work = readAgentOpsWork(current, ref, snapshot);
      expect(work.deposits).toMatchObject({state, count: null, view: null, breakdown: null,
        observedAt: state === 'unavailable' ? null : deposit.observedAt});
      expect(work.withdrawals.state).toBe('ready');
      const html = renderToStaticMarkup(createElement(AgentOpsWork, {context: current, publicRef: ref, snapshot}));
      expect(html).not.toContain('View assigned deposits');
      expect(html).toContain('View assigned withdrawals');
    }
  });

  it('declines to count truncated, duplicate, wrong-agent or malformed row sets', () => {
    const [first] = deposit.rows, [payout] = withdrawal.rows;
    for (const rows of [[{...first, tenant: 'other'}], [{...first, agentRef: 'AG-LOCAL-OTHER'}],
      [first, first], [{...first, requested: 'invalid'}]]) {
      expect(readAgentOpsWork(current, ref, {deposits: {...deposit, rows}, withdrawals: null}).deposits.state).toBe('unavailable');
    }
    for (const rows of [[{...payout, tenant: 'other'}], [{...payout, agentRef: 'AG-LOCAL-OTHER'}],
      [{...payout, agent: 'other'}], [payout, payout], [{...payout, events: []}]]) {
      expect(readAgentOpsWork(current, ref, {deposits: null, withdrawals: {...withdrawal, rows}}).withdrawals.state).toBe('unavailable');
    }
  });

  it('withholds a processing row with a recorded payout claim independently of deposit counts', () => {
    const [row] = withdrawal.rows;
    const claim = {tenant: row.tenant, reference: row.reference, version: row.version, payoutReference: 'TX-LOCAL-RECORDED'};
    const read = readAgentOpsWork(current, ref, {deposits, withdrawals: {...withdrawal, rows: [{...row, claim}]}});
    expect(read.withdrawals).toMatchObject({state: 'unavailable', count: null, view: null});
    expect(read.deposits).toMatchObject({state: 'ready', count: 2});
  });

  it.each(['FROZEN_FOR_REVIEW', 'PAYOUT_CLAIMED'] as const)('does not infer Agent workload for %s', state => {
    const row = withdrawal.rows[0];
    const prior = row.events[row.events.length - 1];
    const event = {...prior, state};
    const rows = [{...row, state, events: [...row.events, event]}];
    expect(readAgentOpsWork(current, ref, {deposits: null, withdrawals: {...withdrawal, rows}}).withdrawals)
      .toMatchObject({state: 'unavailable', count: null, view: null});
  });

  it('withholds both families when read authority, context or public identity is unavailable', () => {
    for (const context of [without('agents.view'), {...current, current: false}, {...current, realm: 'saas' as const}]) {
      expect(renderToStaticMarkup(createElement(AgentOpsWork, {context, publicRef: ref}))).toBe('');
    }
    const mismatched = readAgentOpsWork(current, agentWorkFixtures.zero.deposits!.publicRef);
    expect(mismatched.deposits.state).toBe('unavailable');
    expect(mismatched.withdrawals.state).toBe('unavailable');
    const missing: AgentWorkSnapshot | null = null;
    expect(readAgentOpsWork(current, ref, missing).deposits.count).toBeNull();
  });
});

describe('open-assignment worklist links', () => {
  it('opens only the requested Agent and kind in the existing controlled worklist', () => {
    for (const kind of ['deposits', 'withdrawals'] as const) {
      const params = parameters(agentOpsWorkHref(kind, ref));
      const target = resolveAgentWorkDestination(current, params);
      expect(target?.kind).toBe(kind);
      if (!target) throw new Error('Missing worklist');
      const html = target.kind === 'deposits'
        ? renderToStaticMarkup(createElement(StaffDeposits, {view: target.view, listOnly: target.listOnly}))
        : renderToStaticMarkup(createElement(StaffWithdrawals, {view: target.view, listOnly: target.listOnly}));
      expect(html).toContain(ref);
      expect(html).toContain(kind === 'deposits' ? 'DP-LOCAL-OPS-1' : 'WD-LOCAL-OPS-3');
      expect(html).not.toContain(kind === 'deposits' ? 'WD-LOCAL' : 'DP-LOCAL');
      expect(html).not.toContain('worklist example');
      expect(html).not.toContain('Inspect');
      expect(html).not.toContain('>Details<');
      const detailed = resolveAgentWorkDestination({...current, grants: [...current.grants, kind + '.view_details']}, params);
      if (detailed?.kind === 'withdrawals') {
        expect(detailed.listOnly).toBe(false);
        expect(renderToStaticMarkup(createElement(StaffWithdrawals, {view: detailed.view, listOnly: detailed.listOnly}))).toContain('Inspect');
      }
      if (detailed?.kind === 'deposits') {
        const html = renderToStaticMarkup(createElement(StaffDeposits, {view: detailed.view, listOnly: detailed.listOnly}));
        expect(html).toContain('Inspect');
        expect(html).not.toMatch(/<button[^>]*disabled/);
      }
    }
  });

  it('rejects ambiguous addresses, foreign subjects, lost sessions and revoked grants', () => {
    for (const query of ['agent-work=deposits', 'agent-work=all&agent-ref=' + ref,
      'agent-work=deposits&agent-ref=AG-LOCAL-MISSING', 'agent-work=deposits&agent-work=withdrawals&agent-ref=' + ref,
      'agent-work=deposits&agent-ref=' + ref + '&agent-ref=' + ref]) {
      expect(resolveAgentWorkDestination(current, new URLSearchParams(query))).toBeNull();
    }
    const query = parameters(agentOpsWorkHref('withdrawals', ref));
    for (const context of [null, {...current, session: 'replacement'}, {...current, current: false},
      without('withdrawals.view'), without('agents.view')]) {
      expect(resolveAgentWorkDestination(context, query)).toBeNull();
    }
  });
});
