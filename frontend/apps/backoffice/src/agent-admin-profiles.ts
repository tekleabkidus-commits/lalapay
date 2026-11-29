import {compareUtcTimestamps} from '@lalapay/shared-utils';
import {agentAdminContexts, canReadAgentAdmin, sameAgentAdminScope, validAgentAdminScope,
  type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';
import {staffFloat} from './staff-float';
import {staffFloatExamples} from './staff-float-fixtures';

export const agentStatuses = ['PENDING', 'ACTIVE', 'SUSPENDED', 'BLOCKED', 'RISK_FROZEN'] as const;
export type AgentStatus = typeof agentStatuses[number];
export interface AgentProfile {
  scope: AgentAdminScope;
  publicRef: string;
  maskedIdentity: string;
  status: AgentStatus;
  subAgent: boolean;
}

export interface AgentRoster {
  tenant: string;
  staff: string;
  session: string;
  asOf: string;
  complete: boolean;
  rows: readonly AgentProfile[];
}

const {current, zero} = agentAdminContexts;
export const agentRosterFixture: AgentRoster = {
  tenant: current.tenant, staff: current.staff, session: current.session, asOf: zero.asOf, complete: true,
  rows: [
    {scope: current, publicRef: 'AG-LOCAL-FLOAT', maskedIdentity: '•••• 0015', status: 'ACTIVE', subAgent: true},
    {scope: zero, publicRef: 'AG-LOCAL-FLOAT-ZERO', maskedIdentity: '•••• 0028', status: 'PENDING', subAgent: false}
  ]
};

function sameStaff(context: AgentAdminContext, scope: Pick<AgentAdminScope, 'tenant' | 'staff' | 'session'>) {
  return scope.tenant === context.tenant && scope.staff === context.staff && scope.session === context.session;
}

export function readAgentRoster(context: AgentAdminContext | null, roster: AgentRoster | null) {
  if (!context || !canReadAgentAdmin(context, 'agents.view')) return {state: 'denied'} as const;
  if (!roster || !sameStaff(context, roster) || roster.complete !== true || !Array.isArray(roster.rows)) {
    return {state: 'unavailable'} as const;
  }
  const agents = new Set<string>();
  const refs = new Set<string>();
  try {
    if (compareUtcTimestamps(context.asOf, roster.asOf) > 0) return {state: 'unavailable'} as const;
    for (const row of roster.rows) {
      if (!row || !validAgentAdminScope(row.scope) || !sameStaff(context, row.scope)
        || compareUtcTimestamps(row.scope.asOf, roster.asOf) > 0 || !agentStatuses.includes(row.status)
        || typeof row.subAgent !== 'boolean' || typeof row.publicRef !== 'string'
        || !/^AG-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(row.publicRef) || typeof row.maskedIdentity !== 'string'
        || !/^•••• [0-9]{4}$/.test(row.maskedIdentity) || agents.has(row.scope.agent) || refs.has(row.publicRef)) {
        return {state: 'unavailable'} as const;
      }
      agents.add(row.scope.agent);
      refs.add(row.publicRef);
    }
  } catch {
    return {state: 'unavailable'} as const;
  }
  if (!roster.rows.length) return {state: 'empty'} as const;
  const selected = roster.rows.find(row => sameAgentAdminScope(context, row.scope));
  if (!selected) return {state: 'unavailable'} as const;
  return {state: 'ready', rows: roster.rows, selected} as const;
}

export function profileAvailableFloat(context: AgentAdminContext, profile: AgentProfile) {
  if (!canReadAgentAdmin(context, 'agents.view_balance') || !sameStaff(context, profile.scope)) return null;
  const read = [staffFloatExamples.current, staffFloatExamples.zero]
    .find(example => sameAgentAdminScope(profile.scope, example.selected));
  if (!read || read.response?.agentReference !== profile.publicRef) return null;
  return staffFloat({...read, realm: context.realm, current: context.current, grants: context.grants})?.balances.available_float ?? null;
}
