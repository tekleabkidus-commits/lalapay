import {decodeAssignedWithdrawal,decodeOfflineObservation,type AssignedWithdrawalViewer} from '@lalapay/api-client';
import {createTranslator} from '@lalapay/shared-utils';
import {AgentCapabilities} from './AgentCapabilities';
import {AgentLifecycle} from './AgentLifecycle';
import {TenantSettings} from './TenantSettings';
import {StaffAgentFloat} from './StaffAgentFloat';
import {agentCapabilityActions} from './agent-capabilities';
import {canReadAgentAdmin, type AgentAdminContext} from './agent-admin-scope';

const copy = {
  heading: 'Offline database observation', source: 'Synthetic records read from an isolated SQLite database.',
  parent: 'Reporting parent at the observation time', root: 'Top-level agent', unavailable: 'Unavailable',
  transferPairs: 'Tenant transfer-pair integrity', providerJournal: 'Recorded provider operation state',
  Empty: 'No recorded transfers', Verified: 'Pair arithmetic and linkage verified', Inconsistent: 'Inconsistent',
  Incomplete: 'Incomplete observation', PENDING: 'Pending', IN_FLIGHT: 'In flight', AMBIGUOUS: 'Ambiguous',
  SUCCESS: 'Success recorded in journal', FAILED: 'Failure recorded in journal',
  version: 'Current payment account version', methodVersion: '{method} · version {version}'
};
type Props = {context: AgentAdminContext; observation: unknown; capDay?:string; copyPack?: Partial<typeof copy>};

/** Offline rendering entry. The independently supplied viewer owns the surface, principal and display grants. */
export function OfflineAgentPanels({context, observation, capDay, copyPack}: Props) {
  const t = createTranslator(copy, copyPack);
  const read = decodeOfflineObservation(observation, context);
  const lifecycle = read && {scope: read.scope, status: read.status, history: null, emergencyStop: null};
  const capabilities = read && {scope: read.scope, facts: agentCapabilityActions.map(action => ({
    scope: read.scope, action, assessment: read.capabilities[action], reason: null
  }))};
  const settings = read?.settings ? {branding: null, history: null, financial: {
    complete: true, scope: read.scope, value: {...read.settings, fundingReviewSeconds: null}
  }} : null;
  // The fixture selects the one ETB account belonging to this agent. Use an opaque local display label.
  const selected = read && {...read.scope, account: 'selected-etb-account', currency: 'ETB', minorUnits: 2};
  const floatView = selected && read?.float ? {realm: context.realm, grants: context.grants, current: context.current,
    selected, response: {scope:selected, agentReference:read.scope.agent, snapshot:{...selected,...read.float},
      routing_exposure:null, hard_hold:null}} : null;
  return <main>
    <h1>{t('heading')}</h1><p>{t('source')}</p>
    <TenantSettings context={context} snapshot={settings}/>
    <AgentLifecycle context={context} read={lifecycle}/>
    <AgentCapabilities context={context} read={capabilities}/>
    <StaffAgentFloat view={floatView}/>
    {capDay && canReadAgentAdmin(context, 'agents.view') && canReadAgentAdmin(context, 'deposits.view') &&
      <section><h2>Historical deposit cap consumption</h2>{read?.historicalDepositCap?.day === capDay
        ? <dl><dt>Consumption day</dt><dd>{capDay}</dd><dt>Retained amount</dt><dd>{read.historicalDepositCap.retained} ETB</dd>
          <dt>Assignments</dt><dd>{read.historicalDepositCap.assignmentCount}</dd></dl>
        : <p>Historical consumption unavailable</p>}</section>}
    {canReadAgentAdmin(context,'agents.view') && canReadAgentAdmin(context,'deposits.view_pending') &&
      <section><h2>Pending deposits for this agent</h2>{read?.pendingDeposits
        ? read.pendingDeposits.length === 0 ? <p>No pending deposits</p> : <ul>{read.pendingDeposits.map(row =>
          <li key={row.reference}>{row.reference} · {row.status === 'PAYMENT_SUBMITTED' ? 'Payment submitted' : 'Awaiting payment'} · {row.requested} ETB</li>)}</ul>
        : <p>Assignment data unavailable</p>}</section>}
    <dl>
      {canReadAgentAdmin(context,'settings.features.edit') && <><dt>Player withdrawal cancellation feature</dt>
        <dd>{read?.withdrawalCancelFeature ? read.withdrawalCancelFeature.effective ? 'Effective' : 'Off' : 'Unavailable'}</dd></>}
      {canReadAgentAdmin(context, 'float_transfers.view') && <><dt>{t('transferPairs')}</dt>
        <dd>{read?.tenantTransferPairs ? t(read.tenantTransferPairs) : t('unavailable')}</dd></>}
      {canReadAgentAdmin(context, 'integrations.logs.view') && <><dt>{t('providerJournal')}</dt>
        <dd>{read?.providerJournal ? t(read.providerJournal) : t('unavailable')}</dd></>}
      {canReadAgentAdmin(context, 'agents.view') && <><dt>{t('parent')}</dt>
        <dd>{read?.lineage ? read.lineage[1] ?? t('root') : t('unavailable')}</dd></>}
      {canReadAgentAdmin(context, 'agent_payment_accounts.view') && <><dt>{t('version')}</dt>
        <dd>{read?.paymentVersion ? t('methodVersion', {method: read.paymentVersion.method,
          version: String(read.paymentVersion.number)}) : t('unavailable')}</dd></>}
    </dl>
  </main>;
}

export function OfflineStaffWithdrawal({viewer,observation}:{viewer:AssignedWithdrawalViewer;observation:unknown}) {
  const row = viewer.realm === 'tenant' ? decodeAssignedWithdrawal(observation,viewer) : null;
  if (!row) return <main><h1>Withdrawal unavailable</h1></main>;
  return <main><h1>Assigned withdrawal</h1><p>{row.reference} · {row.amount} ETB</p>
    <h2>{row.status === 'paid' ? 'Payout confirmed' : row.status === 'claimRecorded' ? 'Payout claim recorded' : 'Withdrawal cancelled'}</h2>
    {row.status === 'cancelledWithAttestation' && <p>The assigned agent recorded an unpaid attestation.</p>}
  </main>;
}
