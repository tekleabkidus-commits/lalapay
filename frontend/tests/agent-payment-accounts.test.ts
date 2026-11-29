import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {AgentPaymentAccounts} from '../apps/backoffice/src/AgentPaymentAccounts';
import {agentAdminContexts, type AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';
import {agentPaymentAccountObservations, paymentAccountObservation} from '../apps/backoffice/src/agent-payment-account-fixtures';
import {readAgentPaymentAccounts} from '../apps/backoffice/src/agent-payment-accounts';

const context = agentAdminContexts.current;
const accountRead = 'agent_payment_accounts.view';
const historyRead = 'agent_payment_accounts.view_history';
const decisionRead = 'agent_payment_accounts.approve';

const sample = () => structuredClone(agentPaymentAccountObservations[0]);
function render(selected: AgentAdminContext) {
  return renderToStaticMarkup(createElement(AgentPaymentAccounts, {context: selected}));
}

describe('selected agent payment accounts', () => {
  it('keeps current versions, historical identifiers and their captured approval modes separate', () => {
    const rows = readAgentPaymentAccounts(context, sample())!;
    expect(rows[0]).toMatchObject({method: 'BANK_TRANSFER', status: 'ACTIVE',
      current: {number: 2, mask: '•••• 1742', approval: {status: 'APPROVED', modeApplied: 'ADMIN_APPROVAL_REQUIRED'}},
      previous: [{number: 1, mask: '•••• 6081', approval: {status: 'APPROVED', modeApplied: 'AUTO_APPROVE'}}]});
    expect(rows[1]).toMatchObject({status: 'PENDING_APPROVAL',
      current: {number: 2, approval: {status: 'PENDING', decidedAt: null}},
      previous: [{number: 1, approval: {status: 'REJECTED', decidedAt: '2026-09-14T13:00:00Z'}}]});
  });

  it('requires a current tenant session and an account read even when other permissions are present', () => {
    for (const changes of [{realm: 'agent' as const}, {realm: 'saas' as const}, {current: false},
      {grants: []}, {grants: [historyRead, decisionRead, 'agents.view', 'agent_payment_accounts.edit']}]) {
      expect(readAgentPaymentAccounts({...context, ...changes}, sample())).toBeNull();
    }
  });

  it('denies stale and foreign tenant, staff, session, agent, revision and time observations', () => {
    for (const changes of [{tenant: 'elsewhere'}, {staff: 'different-staff'}, {session: 'other-session'},
      {agent: 'different-agent'}, {revision: context.revision + 1}, {asOf: '2026-09-19T00:00:00Z'}]) {
      const switched = {...context, ...changes};
      expect(paymentAccountObservation(switched)).toBeUndefined();
      expect(readAgentPaymentAccounts(switched, sample())).toBeNull();
      expect(render(switched)).not.toContain('••••');
    }
  });

  it('distinguishes a separately observed empty account list from absent, partial or foreign data', () => {
    const zero = agentAdminContexts.zero;
    expect(readAgentPaymentAccounts(zero, paymentAccountObservation(zero))).toEqual([]);
    expect(render(zero)).toContain('This agent has no payment accounts.');
    expect(render(zero)).not.toContain('••••');
    expect(readAgentPaymentAccounts(context, undefined)).toBeNull();
    expect(readAgentPaymentAccounts(context, {...sample(), complete: false, accounts: []})).toBeNull();
    expect(readAgentPaymentAccounts(zero, sample())).toBeNull();
  });

  it('independently strips both history and decision evidence after grant changes', () => {
    const summary = render({...context, grants: [accountRead]});
    expect(summary).toContain('•••• 1742');
    expect(summary).not.toMatch(/6081|Previous versions|Approval mode at request|Automatic approval/);
    const decisionsOnly = render({...context, grants: [accountRead, decisionRead]});
    expect(decisionsOnly).toContain('Staff approval required');
    expect(decisionsOnly).not.toMatch(/6081|Automatic approval/);
    const versionsOnly = render({...context, grants: [accountRead, historyRead]});
    expect(versionsOnly).toContain('•••• 6081');
    expect(versionsOnly).not.toMatch(/Approval mode at request|Automatic approval|Decided/);
  });

  it('rejects current account ownership errors and a mismatched current version pointer', () => {
    for (const mutate of [
      (row: ReturnType<typeof sample>['accounts'][number]) => {row.scope = {...row.scope, agent: 'other'};},
      (row: ReturnType<typeof sample>['accounts'][number]) => {row.currentVersion.account = 'different-account';},
      (row: ReturnType<typeof sample>['accounts'][number]) => {row.currentVersion.scope = {...row.scope, session: 'expired'};},
      (row: ReturnType<typeof sample>['accounts'][number]) => {row.currentVersionId = 'previous-version';}
    ]) {
      const observation = sample();
      mutate(observation.accounts[0]);
      expect(readAgentPaymentAccounts(context, observation)).toBeNull();
    }
  });

  it('never passes an injected identifier through the masked display projection', () => {
    for (const mask of ['SYNTHETIC-UNMASKED', '•••• 12345', '•••• 1234\n']) {
      const observation = sample();
      observation.accounts[0].currentVersion.mask = mask;
      expect(readAgentPaymentAccounts(context, observation)).toBeNull();
    }
    const observation = sample();
    observation.accounts[0].history!.previous[0].mask = 'UNMASKED-EXAMPLE';
    const account = readAgentPaymentAccounts(context, observation)![0];
    expect(account.current.mask).toBe('•••• 1742');
    expect(account.previous).toBeNull();
  });

  it('withholds incomplete, misbound, duplicated or misordered historical evidence', () => {
    for (const change of ['incomplete', 'account', 'agent', 'newer number', 'future creation', 'reused identity']) {
      const observation = sample();
      const account = observation.accounts[0], history = account.history!, prior = history.previous[0];
      if (change === 'incomplete') history.complete = false;
      if (change === 'account') history.account = 'other-account';
      if (change === 'agent') prior.scope = {...prior.scope, agent: 'elsewhere'};
      if (change === 'newer number') prior.number = account.currentVersion.number;
      if (change === 'future creation') prior.createdAt = '2026-09-17T09:00:00.000001Z';
      if (change === 'reused identity') prior.id = account.currentVersion.id;
      expect(readAgentPaymentAccounts(context, observation)![0].previous).toBeNull();
    }
  });

  it('withholds decisions for other accounts, versions, sessions or contradictory approval facts', () => {
    for (const change of ['account', 'version', 'session', 'status', 'date', 'absent date', 'before creation']) {
      const observation = sample();
      const current = observation.accounts[0].currentVersion, approval = current.approval!;
      if (change === 'account') approval.account = 'unrelated';
      if (change === 'version') approval.requestedVersion = observation.accounts[0].history!.previous[0].id;
      if (change === 'session') approval.scope = {...approval.scope, session: 'old-session'};
      if (change === 'status') approval.status = 'REJECTED';
      if (change === 'date') approval.decidedAt = '2026-09-18T09:00:00.000001Z';
      if (change === 'absent date') approval.decidedAt = null;
      if (change === 'before creation') approval.decidedAt = '2026-09-16T09:00:00Z';
      expect(readAgentPaymentAccounts(context, observation)![0].current.approval).toBeNull();
    }
  });

  it('requires pending decisions to have no completion time and auto-approval decisions to be approved', () => {
    const observation = sample(), pending = observation.accounts[1].currentVersion.approval!;
    pending.decidedAt = context.asOf;
    expect(readAgentPaymentAccounts(context, observation)![1].current.approval).toBeNull();
    pending.decidedAt = null;
    pending.modeApplied = 'AUTO_APPROVE';
    expect(readAgentPaymentAccounts(context, observation)![1].current.approval).toBeNull();
  });

  it('rejects unapproved active accounts, future versions and duplicate account observations', () => {
    const observation = sample();
    observation.accounts[1].status = 'ACTIVE';
    expect(readAgentPaymentAccounts(context, observation)).toBeNull();
    observation.accounts[1].status = 'PENDING_APPROVAL';
    observation.accounts[1].currentVersion.createdAt = '2026-09-18T09:00:00.000001Z';
    expect(readAgentPaymentAccounts(context, observation)).toBeNull();
    const single = sample().accounts[0];
    expect(readAgentPaymentAccounts(context, {...sample(), accounts: [single, single]})).toBeNull();
  });

  it('displays the assigned deposit rule and only projected facts, without command or reveal controls', () => {
    const html = render(context);
    expect(html).toContain('Assigned deposits keep the account details shown at assignment.');
    expect(html).toContain('Previous versions');
    expect(html).not.toMatch(/<button|<input|<form|<a\s|account-demo-|staff-view-demo|agent-float-zero/);
  });
});
