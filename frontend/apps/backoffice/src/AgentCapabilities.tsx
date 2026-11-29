import {useId} from 'react';
import {Notice, ResponsiveTable} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {sameAgentAdminScope, type AgentAdminContext} from './agent-admin-scope';
import {agentCapabilityExamples} from './agent-capability-fixtures';
import {inspectAgentCapabilities, type AgentCapabilityRead} from './agent-capabilities';

export const agentCapabilityCopy = {
  title: 'Agent capabilities', caption: 'Action assessments', action: 'Action', assessment: 'Assessment', reason: 'Reason',
  noRead: 'Capability observation unavailable', unavailable: 'No observation', noReason: 'Reason unavailable',
  conditional: 'Requires checks', restricted: 'Restricted',
  depositRouting: 'Receive a new deposit assignment', withdrawalAssignment: 'Receive a new withdrawal assignment',
  submittedDeposit: 'Resolve a submitted deposit', processingWithdrawal: 'Finish a processing withdrawal',
  manualDeposit: 'Create a manual deposit', topupRequest: 'Request a float top-up',
  cashoutRequest: 'Request a float cash-out', childTransfer: 'Send float to a direct sub-agent',
  agentEmergencyStop: 'An emergency stop on this agent prevents new work.',
  routingChecks: 'Routing must verify eligibility for each new assignment.',
  assignedWork: 'The work must already be assigned to this agent and still be in the required state.',
  fundingChecks: 'The feature, agent allowance and request conditions must be checked at submission.',
  pendingActivation: 'The agent is awaiting activation.', allowanceAbsent: 'The required agent allowance is absent.',
  newWorkSuspended: 'Suspension prevents new assignments.'
} as const;

export function AgentCapabilities({context, read, copyPack}: {
  context: AgentAdminContext | null;
  read?: AgentCapabilityRead | null;
  copyPack?: Partial<Record<keyof typeof agentCapabilityCopy, string>>;
}) {
  const title = useId();
  const t = createTranslator(agentCapabilityCopy, copyPack);
  const observation = read === undefined && context
    ? agentCapabilityExamples.find(example => sameAgentAdminScope(context, example.scope)) : read;
  const rows = inspectAgentCapabilities(context, observation ?? null);
  return <section aria-labelledby={title}>
    <h3 id={title}>{t('title')}</h3>
    {rows ? <ResponsiveTable caption={t('caption')} columns={[t('action'), t('assessment'), t('reason')]}
      rows={rows.map(row => ({key: row.action, cells: [t(row.action), t(row.assessment), t(row.reason ?? 'noReason')]}))}/>
      : <Notice title={t('noRead')}/>}
  </section>;
}
