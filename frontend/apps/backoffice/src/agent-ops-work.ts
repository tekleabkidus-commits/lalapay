import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {agentAdminContexts, canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';
import {depositRows, type DepositWindow, type StaffDeposit} from './staff-deposit-projection';
import {assignmentHistory, withdrawals, type StaffWindow, type StaffWithdrawal} from './staff-withdrawal-projection';

export type WorkKind = 'deposits' | 'withdrawals';
interface OpenAssignments<K extends WorkKind, Row> {
  kind: K;
  scope: AgentAdminScope;
  publicRef: string;
  observedAt: string;
  fresh: boolean;
  complete: boolean;
  rows: readonly Row[];
}
export interface AgentWorkSnapshot {
  deposits: OpenAssignments<'deposits', StaffDeposit> | null;
  withdrawals: OpenAssignments<'withdrawals', StaffWithdrawal> | null;
}

const {current, zero} = agentAdminContexts;
const agentRef = 'AG-LOCAL-FLOAT';
const common = {tenant: current.tenant, agentRef, currency: 'ETB', method: 'bank'} as const;
const assignedAt = '2026-09-18T08:45:00Z';
const submittedAt = '2026-09-18T08:55:00Z';
const deadline = '2026-09-18T09:05:00Z';
const payment = {...common, requested: '150.00', maskedPlayer: '•••• 1812', assignedAt, deadline};
const assignment = {...common, reference: 'WD-LOCAL-OPS-3', agent: current.agent, version: 1, at: assignedAt, state: 'AGENT_ASSIGNED'} as const;
const processing = {...assignment, state: 'PROCESSING', at: submittedAt} as const;

function snapshot(scope: AgentAdminScope, publicRef: string, deposits: readonly StaffDeposit[], withdrawals: readonly StaffWithdrawal[]): AgentWorkSnapshot {
  const observation = {scope, publicRef, observedAt: scope.asOf, complete: true, fresh: true};
  return {
    deposits: {...observation, kind: 'deposits', rows: deposits},
    withdrawals: {...observation, kind: 'withdrawals', rows: withdrawals}
  };
}

// Each set models an explicitly observed open-assignment response, never a page of a tenant-wide list.
export const agentWorkFixtures = {
  current: snapshot(current, agentRef, [
    {...payment, reference: 'DP-LOCAL-OPS-1', state: 'AWAITING_PAYMENT'},
    {...payment, reference: 'DP-LOCAL-OPS-2', state: 'PAYMENT_SUBMITTED', submittedAt}
  ], [{...processing, amount: '240.00', maskedDestination: '•••• 3412', redirects: 0, events: [assignment, processing]}]),
  zero: snapshot(zero, 'AG-LOCAL-FLOAT-ZERO', [], [])
};

export function canReadAgentOpsWork(context: AgentAdminContext | null, kind: WorkKind) {
  return canReadAgentAdmin(context, 'agents.view') && canReadAgentAdmin(context, kind + '.view')
    && canReadAgentAdmin(context, kind + '.view_pending');
}

function missing(state: 'denied' | 'unavailable' | 'partial' | 'stale', observedAt: string | null = null) {
  return {state, count: null, breakdown: null, view: null, observedAt} as const;
}

function inspect<K extends WorkKind, Row>(context: AgentAdminContext, publicRef: string, kind: K,
  observation: OpenAssignments<K, Row> | null | undefined) {
  if (!canReadAgentOpsWork(context, kind)) return missing('denied');
  if (!observation || observation.kind !== kind || !sameAgentAdminScope(context, observation.scope)
    || typeof publicRef !== 'string' || !/^AG-LOCAL-[A-Z0-9-]+$/.test(publicRef) || observation.publicRef !== publicRef
    || !tryFormatTimestamp(observation.observedAt, 'UTC') || compareUtcTimestamps(observation.observedAt, context.asOf) > 0
    || typeof observation.fresh !== 'boolean' || typeof observation.complete !== 'boolean' || !Array.isArray(observation.rows)) {
    return missing('unavailable');
  }
  if (!observation.fresh) return missing('stale', observation.observedAt);
  if (!observation.complete) return missing('partial', observation.observedAt);
  return null;
}

function windowAt(context: AgentAdminContext, observedAt: string) {
  return {realm: 'tenant', staff: context.staff, tenant: context.tenant, grants: context.grants,
    revision: String(context.revision), observedAt, fresh: true} as const;
}

function summarize<State extends string, View extends DepositWindow | StaffWindow>(states: readonly State[], view: View) {
  const counts = new Map<State, number>();
  for (const state of states) counts.set(state, (counts.get(state) ?? 0) + 1);
  return {state: 'ready', count: states.length, breakdown: [...counts.entries()], view, observedAt: view.observedAt} as const;
}

function depositWork(context: AgentAdminContext, publicRef: string, observation: AgentWorkSnapshot['deposits']) {
  const failure = inspect(context, publicRef, 'deposits', observation);
  if (failure || !observation) return failure ?? missing('unavailable');
  const view: DepositWindow = {...windowAt(context, observation.observedAt), rows: observation.rows};
  const items = depositRows(view);
  if (items.length !== observation.rows.length || items.some(({row}) => row.agentRef !== publicRef
    || (row.state !== 'AWAITING_PAYMENT' && row.state !== 'PAYMENT_SUBMITTED'))) return missing('unavailable');
  return summarize(items.map(({row}) => row.state), view);
}

function withdrawalWork(context: AgentAdminContext, publicRef: string, observation: AgentWorkSnapshot['withdrawals']) {
  const failure = inspect(context, publicRef, 'withdrawals', observation);
  if (failure || !observation) return failure ?? missing('unavailable');
  const view: StaffWindow = {...windowAt(context, observation.observedAt), rows: observation.rows};
  const items = withdrawals(view);
  // This bounded Agent worklist covers current assignment and processing. A staff freeze or provider claim
  // needs a different owner observation. Never drop such a row and then report a complete count.
  if (items.length !== observation.rows.length || items.some(({row}) => row.agentRef !== publicRef || row.agent !== context.agent
    || (row.state !== 'AGENT_ASSIGNED' && row.state !== 'PROCESSING')
    || row.claim !== undefined || !assignmentHistory(row))) return missing('unavailable');
  return summarize(items.map(({row}) => row.state), view);
}

export function readAgentOpsWork(context: AgentAdminContext, publicRef: string, supplied?: AgentWorkSnapshot | null) {
  const source = supplied === undefined ? Object.values(agentWorkFixtures).find(item =>
    sameAgentAdminScope(context, item.deposits?.scope)) : supplied;
  return {
    deposits: depositWork(context, publicRef, source?.deposits ?? null),
    withdrawals: withdrawalWork(context, publicRef, source?.withdrawals ?? null)
  };
}

export function agentOpsWorkHref(kind: WorkKind, publicRef: string) {
  return '?' + new URLSearchParams({'agent-work': kind, 'agent-ref': publicRef}) + '#agent-administration';
}
