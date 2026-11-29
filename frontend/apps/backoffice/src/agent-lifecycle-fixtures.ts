import {agentAdminContexts, sameAgentAdminScope, type AgentAdminScope} from './agent-admin-scope';
import type {LifecycleRead, LifecycleTransition} from './agent-lifecycle';

const {current, zero} = agentAdminContexts;
const transition = (at: string, from: LifecycleTransition['from'], to: LifecycleTransition['to'],
  reason: string, evidenceSummary: string | null): LifecycleTransition =>
  ({scope: current, at, from, to, reason, evidenceSummary});

// Synthetic staff observations. The read identity is anchored to each saved
// fixture, never copied from the current caller to legitimize an old response.
export const lifecycleReads = {
  current: {
    scope: current, status: 'ACTIVE',
    history: {scope: current, complete: true, rows: [
      transition('2026-09-11T08:00:00Z', 'PENDING', 'ACTIVE', 'Onboarding checklist completed.', null),
      transition('2026-09-14T10:00:00Z', 'ACTIVE', 'SUSPENDED', 'Temporary pause requested for staffing coverage.', null),
      transition('2026-09-15T08:00:00Z', 'SUSPENDED', 'ACTIVE', 'Staffing coverage restored.', null),
      {
        ...transition('2026-09-16T10:00:00Z', 'ACTIVE', 'RISK_FROZEN', 'Risk review opened after a reconciliation discrepancy.',
          'Risk case review recorded.'),
        withdrawal: {
          scope: current, transitionAt: '2026-09-16T10:00:00Z', observedAt: '2026-09-16T10:01:00Z',
          reference: 'WD-01KX6FHJ00W8YN3VCMXP9SE041', from: 'PROCESSING', to: 'FROZEN_FOR_REVIEW', cause: 'AGENT_RISK_FROZEN'
        }
      },
      {
        ...transition('2026-09-17T13:30:00Z', 'RISK_FROZEN', 'ACTIVE',
          'Risk staff authorized release after verifying zero outstanding obligations.', 'Separate release decision recorded.'),
        release: {separateStaffDecision: true, outstandingAtDecision: 0}
      }
    ]},
    emergencyStop: {scope: current, active: true}
  },
  zero: {
    scope: zero, status: 'PENDING', history: {scope: zero, complete: true, rows: []}, emergencyStop: null
  }
} satisfies Record<string, LifecycleRead>;

export function selectedLifecycleRead(context: AgentAdminScope) {
  return Object.values(lifecycleReads).find(read => sameAgentAdminScope(context, read.scope));
}
