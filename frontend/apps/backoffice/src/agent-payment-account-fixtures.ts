import {sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';
import type {AccountApproval, AccountVersion, PaymentAccountsObservation} from './agent-payment-accounts';

// Recorded local examples, bound independently of the current screen selection.
const scope: AgentAdminScope = {
  tenant: 'tenant-demo', staff: 'staff-float-demo', session: 'staff-view-demo', agent: 'agent-demo',
  revision: 7, asOf: '2026-09-18T09:00:00Z'
};

function version(account: string, number: number, mask: string, createdAt: string,
  modeApplied: AccountApproval['modeApplied'], status: AccountApproval['status'], decidedAt: string | null): AccountVersion {
  const id = `${account}-v${number}`;
  return {scope, account, id, number, mask, createdAt, approvalStatus: status,
    approval: {scope, account, requestedVersion: id, modeApplied, status, decidedAt}};
}

const bank = 'account-demo-bank';
const mobile = 'account-demo-mobile';
const approved = version(bank, 2, '•••• 1742', '2026-09-17T09:00:00Z', 'ADMIN_APPROVAL_REQUIRED', 'APPROVED', '2026-09-17T09:30:00Z');
const earlier = version(bank, 1, '•••• 6081', '2026-09-12T12:00:00Z', 'AUTO_APPROVE', 'APPROVED', '2026-09-12T12:00:00Z');
const pending = version(mobile, 2, '•••• 3594', '2026-09-18T08:30:00Z', 'ADMIN_APPROVAL_REQUIRED', 'PENDING', null);
const declined = version(mobile, 1, '•••• 8475', '2026-09-14T11:00:00Z', 'ADMIN_APPROVAL_REQUIRED', 'REJECTED', '2026-09-14T13:00:00Z');

export const agentPaymentAccountObservations: readonly PaymentAccountsObservation[] = [
  {scope, complete: true, accounts: [
    {scope, account: bank, method: 'BANK_TRANSFER', status: 'ACTIVE', currentVersionId: approved.id, currentVersion: approved,
      history: {scope, account: bank, complete: true, previous: [earlier]}},
    {scope, account: mobile, method: 'MOBILE_MONEY', status: 'PENDING_APPROVAL', currentVersionId: pending.id, currentVersion: pending,
      history: {scope, account: mobile, complete: true, previous: [declined]}}
  ]},
  {scope: {...scope, agent: 'agent-float-zero', revision: 0, asOf: '2026-09-18T09:05:00Z'}, complete: true, accounts: []}
];

export function paymentAccountObservation(context: AgentAdminContext) {
  return agentPaymentAccountObservations.find(observation => sameAgentAdminScope(context, observation.scope));
}
