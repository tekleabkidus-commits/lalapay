import {agentAdminContexts, type AgentAdminScope} from './agent-admin-scope';
import {
  agentCapabilityActions, type AgentCapabilityAction, type AgentCapabilityFact,
  type AgentCapabilityRead, type AgentCapabilityReason
} from './agent-capabilities';

function fact(scope: AgentAdminScope, action: AgentCapabilityAction,
  assessment: AgentCapabilityFact['assessment'], code: AgentCapabilityReason | null): AgentCapabilityFact {
  return {scope, action, assessment, reason: code ? {scope, action, code} : null};
}

// Independent synthetic observations. No execution permissions or live decisions are produced here.
const active = agentAdminContexts.current;
const pending = agentAdminContexts.zero;
export const agentCapabilityExamples = [
  {scope: active, facts: [
    fact(active, 'depositRouting', 'restricted', 'agentEmergencyStop'),
    fact(active, 'withdrawalAssignment', 'restricted', 'agentEmergencyStop'),
    fact(active, 'submittedDeposit', 'conditional', 'assignedWork'),
    fact(active, 'processingWithdrawal', 'conditional', 'assignedWork'),
    fact(active, 'manualDeposit', 'restricted', 'allowanceAbsent'),
    fact(active, 'topupRequest', 'restricted', 'agentEmergencyStop'),
    fact(active, 'cashoutRequest', 'restricted', 'agentEmergencyStop'),
    fact(active, 'childTransfer', 'restricted', null)
  ]},
  {scope: pending, facts: agentCapabilityActions.map(action => fact(pending, action, 'restricted', 'pendingActivation'))}
] satisfies AgentCapabilityRead[];
