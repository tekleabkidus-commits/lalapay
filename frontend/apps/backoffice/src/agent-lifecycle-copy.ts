// domains/02 §§2–3, erratum 21 and backend/08 §4. Policy descriptions
// are distinct from observed outcomes and server-approved event excerpts.
export const agentLifecycleCopy = {
  heading: 'Agent lifecycle',
  status: 'Current lifecycle',
  observed: 'Observed at',
  utcTime: '{timestamp} UTC',
  restrictions: 'Independent restrictions',
  stop: 'Agent emergency stop',
  missingStop: 'Stop evidence unavailable.',
  activeStop: 'In effect. New assignments and new agent-initiated work are stopped. Existing work follows its lifecycle rules.',
  clearStop: 'No agent-scoped stop recorded at this observation.',
  debt: 'Outstanding obligations',
  missingDebt: 'Current debt evidence unavailable.',
  history: 'Transition history',
  deniedHistory: 'Access to lifecycle history is restricted.',
  missingHistory: 'Lifecycle history unavailable.',
  emptyHistory: 'No lifecycle transitions recorded.',
  transition: '{from} to {to}',
  reason: 'Recorded reason',
  missingReason: 'Reason unavailable.',
  evidence: 'Supporting evidence',
  missingEvidence: 'Evidence summary unavailable.',
  disposition: 'Recorded withdrawal disposition',
  withdrawalMoved: '{reference} moved from processing to frozen for review.',
  deniedWithdrawal: 'Withdrawal detail is restricted.',
  missingWithdrawal: 'Withdrawal evidence unavailable.',
  workRules: 'Work rules after this transition',
  unavailable: 'Lifecycle observation unavailable.',
  pending: 'Pending activation',
  active: 'Active',
  suspended: 'Suspended',
  blocked: 'Blocked',
  frozen: 'Risk frozen',
  pendingWork: 'Portal access is limited to onboarding and profile. New work cannot be assigned. Staff can fund the account.',
  activeWork: 'The agent can work within their grants. New assignments also require routing eligibility and presence.',
  suspendedSessions: 'New assignments stop. Existing sessions are revoked. The agent may sign in again for permitted completions.',
  suspendedDeposits: 'Existing deposit windows expire normally. The agent may confirm or mark an already-submitted deposit as payment not found.',
  suspendedWithdrawals: 'The agent may act on assigned and processing withdrawals, including payout claims. Destructive actions retain their unpaid-attestation guard. Already-started provider operations continue.',
  severeSessions: 'New assignments stop. Existing sign-ins are revoked and the agent cannot sign in.',
  severeDeposits: 'Unpaid deposit windows expire normally. Staff must resolve submitted deposits on behalf of the agent.',
  severeWithdrawals: 'Assigned withdrawals redirect. Processing withdrawals freeze for staff review. Already-started provider operations continue.',
  riskRelease: 'Incoming credits are evaluated against outstanding obligations. Release requires a separate authorized decision after outstanding obligations reach zero.'
} as const;

export type LifecycleCopyKey = keyof typeof agentLifecycleCopy;
export type LifecycleCopyPack = Partial<Record<LifecycleCopyKey, string>>;

export const lifecycleLabels = {
  PENDING: 'pending', ACTIVE: 'active', SUSPENDED: 'suspended', BLOCKED: 'blocked', RISK_FROZEN: 'frozen'
} as const satisfies Record<string, LifecycleCopyKey>;
export type AgentLifecycleStatus = keyof typeof lifecycleLabels;

const severeDisposition = ['severeSessions', 'severeDeposits', 'severeWithdrawals'] as const;
export const lifecycleDisposition: Record<AgentLifecycleStatus, readonly LifecycleCopyKey[]> = {
  PENDING: ['pendingWork'],
  ACTIVE: ['activeWork'],
  SUSPENDED: ['suspendedSessions', 'suspendedDeposits', 'suspendedWithdrawals'],
  BLOCKED: severeDisposition,
  RISK_FROZEN: [...severeDisposition, 'riskRelease']
};
