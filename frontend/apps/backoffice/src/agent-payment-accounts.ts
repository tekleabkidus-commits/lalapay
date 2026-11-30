import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';

type Method = 'BANK_TRANSFER' | 'MOBILE_MONEY';
type AccountStatus = 'PENDING_APPROVAL' | 'ACTIVE' | 'INACTIVE' | 'REMOVED';
type ApprovalStatus = 'PENDING' | 'APPROVED' | 'REJECTED';
type ApprovalMode = 'AUTO_APPROVE' | 'ADMIN_APPROVAL_REQUIRED';

interface AccountBinding {
  scope: AgentAdminScope;
  account: string;
}

export interface AccountApproval extends AccountBinding {
  requestedVersion: string;
  modeApplied: ApprovalMode;
  status: ApprovalStatus;
  decidedAt: string | null;
}

export interface AccountVersion extends AccountBinding {
  id: string;
  number: number;
  mask: string;
  createdAt: string;
  approvalStatus: ApprovalStatus;
  approval: AccountApproval | null;
}

export interface PaymentAccount extends AccountBinding {
  method: Method;
  status: AccountStatus;
  currentVersionId: string;
  currentVersion: AccountVersion;
  history: (AccountBinding & {complete: boolean; previous: readonly AccountVersion[]}) | null;
}

export interface PaymentAccountsObservation {
  scope: AgentAdminScope;
  complete: boolean;
  accounts: readonly PaymentAccount[];
}

const present = (value: unknown) => typeof value === 'string' && value.trim().length > 0;

function boundTo(context: AgentAdminContext, account: string, row: AccountBinding | null | undefined) {
  return !!row && row.account === account && sameAgentAdminScope(context, row.scope);
}

function approvalSnapshot(context: AgentAdminContext, version: AccountVersion) {
  const request = version.approval;
  if (!request || !boundTo(context, version.account, request) || request.requestedVersion !== version.id
    || request.status !== version.approvalStatus || !['AUTO_APPROVE', 'ADMIN_APPROVAL_REQUIRED'].includes(request.modeApplied)) return null;
  if (request.modeApplied === 'AUTO_APPROVE' && request.status !== 'APPROVED') return null;
  if (request.status === 'PENDING') {
    if (request.decidedAt !== null) return null;
  } else if (!request.decidedAt || !tryFormatTimestamp(request.decidedAt, 'UTC')
    || compareUtcTimestamps(request.decidedAt, version.createdAt) < 0
    || compareUtcTimestamps(request.decidedAt, context.asOf) > 0) return null;

  return {modeApplied: request.modeApplied, status: request.status, decidedAt: request.decidedAt};
}

function maskedVersion(context: AgentAdminContext, account: string, version: AccountVersion) {
  if (!version || !boundTo(context, account, version) || !present(version.id)
    || !Number.isSafeInteger(version.number) || version.number < 1
    || typeof version.mask !== 'string' || version.mask.length !== 9 || !/^•••• [0-9]{4}$/.test(version.mask)
    || !tryFormatTimestamp(version.createdAt, 'UTC') || compareUtcTimestamps(version.createdAt, context.asOf) > 0
    || !['PENDING', 'APPROVED', 'REJECTED'].includes(version.approvalStatus)) return null;

  return {number: version.number, mask: version.mask, createdAt: version.createdAt, approvalStatus: version.approvalStatus,
    approval: canReadAgentAdmin(context, 'agent_payment_accounts.approve') ? approvalSnapshot(context, version) : null};
}

function priorVersions(context: AgentAdminContext, account: PaymentAccount) {
  const history = account.history;
  if (!canReadAgentAdmin(context, 'agent_payment_accounts.view_history') || !history || history.complete !== true
    || !boundTo(context, account.account, history) || !Array.isArray(history.previous)) return null;

  const ids = new Set([account.currentVersionId]);
  const previous = [];
  let newer = account.currentVersion;
  // The historical read orders earlier immutable versions from newest to oldest.
  for (const version of history.previous) {
    const display = maskedVersion(context, account.account, version);
    if (!display || ids.has(version.id) || version.number >= newer.number
      || compareUtcTimestamps(version.createdAt, newer.createdAt) > 0) return null;
    previous.push(display);
    ids.add(version.id);
    newer = version;
  }
  return previous;
}

export function readAgentPaymentAccounts(context: AgentAdminContext, observation: PaymentAccountsObservation | null | undefined) {
  if (!canReadAgentAdmin(context, 'agent_payment_accounts.view') || observation?.complete !== true
    || !sameAgentAdminScope(context, observation.scope) || !Array.isArray(observation.accounts)) return null;

  const accounts = [];
  const ids = new Set<string>();
  const rows: readonly PaymentAccount[] = observation.accounts;
  for (const account of rows) {
    if (!account || !sameAgentAdminScope(context, account.scope) || !present(account.account) || ids.has(account.account)
      || !['BANK_TRANSFER', 'MOBILE_MONEY'].includes(account.method)
      || !['PENDING_APPROVAL', 'ACTIVE', 'INACTIVE', 'REMOVED'].includes(account.status)
      || account.currentVersion?.id !== account.currentVersionId) return null;
    const current = maskedVersion(context, account.account, account.currentVersion);
    if (!current || (account.status === 'ACTIVE' && current.approvalStatus !== 'APPROVED')) return null;
    ids.add(account.account);
    accounts.push({method: account.method, status: account.status, current, previous: priorVersions(context, account)});
  }
  return accounts;
}
