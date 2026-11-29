import {
  canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope
} from './agent-admin-scope';

export const agentCapabilityActions = [
  'depositRouting', 'withdrawalAssignment', 'submittedDeposit', 'processingWithdrawal',
  'manualDeposit', 'topupRequest', 'cashoutRequest', 'childTransfer'
] as const;
export type AgentCapabilityAction = typeof agentCapabilityActions[number];
type Assessment = 'conditional' | 'restricted';

// Presentation vocabulary for staff-safe reasons. Authoritative decisions belong to the server.
const reasons = {
  routingChecks: 'conditional', assignedWork: 'conditional', fundingChecks: 'conditional',
  agentEmergencyStop: 'restricted', pendingActivation: 'restricted', allowanceAbsent: 'restricted', newWorkSuspended: 'restricted'
} as const satisfies Record<string, Assessment>;
export type AgentCapabilityReason = keyof typeof reasons;

interface CapabilityReasonRead {
  scope: AgentAdminScope;
  action: AgentCapabilityAction;
  code: AgentCapabilityReason;
}
export interface AgentCapabilityFact {
  scope: AgentAdminScope;
  action: AgentCapabilityAction;
  assessment: Assessment;
  /** Optional staff-safe reason returned for this particular action and observation. */
  reason: CapabilityReasonRead | null;
}
export interface AgentCapabilityRead {
  scope: AgentAdminScope;
  facts: readonly AgentCapabilityFact[];
}

export function inspectAgentCapabilities(context: AgentAdminContext | null, read: AgentCapabilityRead | null) {
  if (!context || !canReadAgentAdmin(context, 'agents.view') || !read
    || !sameAgentAdminScope(context, read.scope) || !Array.isArray(read.facts)) return null;

  return agentCapabilityActions.map(action => {
    const candidates = read.facts.filter((fact: AgentCapabilityFact) => fact?.action === action);
    const fact: AgentCapabilityFact | undefined = candidates.length === 1 ? candidates[0] : undefined;
    if (!fact || !sameAgentAdminScope(context, fact.scope)
      || (fact.assessment !== 'conditional' && fact.assessment !== 'restricted')) {
      return {action, assessment: 'unavailable' as const, reason: null};
    }
    const reason = fact.reason;
    const visibleReason = reason && reason.action === action && sameAgentAdminScope(context, reason.scope)
      && Object.hasOwn(reasons, reason.code) && reasons[reason.code] === fact.assessment ? reason.code : null;
    return {action, assessment: fact.assessment, reason: visibleReason};
  });
}
