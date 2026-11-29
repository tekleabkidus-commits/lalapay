import {compareUtcTimestamps} from '@lalapay/shared-utils';
import {staffFloatExamples} from './staff-float-fixtures';

export interface AgentAdminScope {
  tenant: string;
  staff: string;
  session: string;
  agent: string;
  revision: number;
  asOf: string;
}

export interface AgentAdminContext extends AgentAdminScope {
  realm: 'tenant' | 'agent' | 'saas';
  current: boolean;
  grants: readonly string[];
}

const scopeFields = ['tenant', 'staff', 'session', 'agent', 'revision', 'asOf'] as const;

export function validAgentAdminScope(scope: AgentAdminScope | null | undefined): boolean {
  if (!scope || !Number.isSafeInteger(scope.revision) || scope.revision < 0) return false;
  for (const id of [scope.tenant, scope.staff, scope.session, scope.agent]) {
    if (typeof id !== 'string' || !id.trim()) return false;
  }
  try {
    compareUtcTimestamps(scope.asOf, scope.asOf);
    return true;
  } catch {
    return false;
  }
}

export function sameAgentAdminScope(left: AgentAdminScope, right: AgentAdminScope | null | undefined): boolean {
  return validAgentAdminScope(left) && !!right && scopeFields.every(field => left[field] === right[field]);
}

export function canReadAgentAdmin(context: AgentAdminContext | null | undefined, grant: string): boolean {
  return context?.realm === 'tenant' && context.current === true && validAgentAdminScope(context)
    && Array.isArray(context.grants) && context.grants.includes(grant);
}

// These independently keyed staff observations reuse the two reviewed float-account identities.
function fixtureContext(scope: AgentAdminScope): AgentAdminContext {
  const {tenant, staff, session, agent, revision, asOf} = scope;
  return {
    tenant, staff, session, agent, revision, asOf, realm: 'tenant', current: true,
    grants: ['agents.view', 'agents.view_balance', 'audit.view_operational', 'presence.view', 'agents.view_activity', 'deposits.view', 'deposits.view_pending',
      'withdrawals.view', 'withdrawals.view_pending', 'ranking.view', 'agents.view_performance', 'ranking.view_scores',
      'ranking.view_history', 'agent_payment_accounts.view',
      'agent_payment_accounts.view_history', 'agent_payment_accounts.approve']
  };
}

export const agentAdminContexts = {
  current: fixtureContext(staffFloatExamples.current.selected),
  zero: fixtureContext(staffFloatExamples.zero.selected)
};
