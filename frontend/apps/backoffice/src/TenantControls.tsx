import {useId} from 'react';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import type {TenantAdminContext} from './tenant-admin-scope';
import {featureDependencies, readTenantControls, tenantControlAccess, type TenantControlsRead} from './tenant-controls';
import {tenantControlsFixture} from './tenant-control-fixtures';
import './tenant-controls.css';

export const tenantControlsCopy = {
  heading: 'Operational controls', observed: 'Observed {time} UTC', unavailable: 'Unavailable',
  features: 'Feature availability', entry: 'Turning a feature off blocks new uses. In-flight work continues.',
  boundary: 'Platform boundary', permitted: 'Within boundary', locked: 'Unavailable to this tenant',
  setting: 'Tenant setting', effective: 'Effective availability', enabled: 'On', disabled: 'Off',
  dependency: 'Dependency', met: 'Met · {name}', missing: 'Missing · {name}', version: 'Configuration version',
  manual_deposits: 'Manual deposits', deposit_proof_upload: 'Deposit proof upload', outbound_webhooks: 'Outbound webhooks',
  telegram_notifications: 'Telegram notifications', psp_callback_deposits: 'PSP callback deposits',
  withdrawal_payout_proof_required: 'Withdrawal payout proof', player_withdrawal_cancel: 'Player withdrawal cancellation',
  agent_topup_requests: 'Agent top-up requests', agent_cashout_requests: 'Agent cash-out requests',
  parent_subagent_transfers: 'Parent-to-subagent transfers', tenant_reconciliation_feed: 'Tenant reconciliation feed',
  playerLookup: 'Provider player lookup', files: 'Files pipeline', credential: 'Active provider credential',
  bot: 'Configured tenant bot', finality: 'Callback finality or status lookup', fundingTables: 'Funding request framework',
  transferPolicy: 'Approved transfer policy, eligible hierarchy and MFA', threshold: 'Payout proof threshold',
  routing: 'Routing policy', idle: 'Idle agents eligible for new assignments', yes: 'Yes', no: 'No',
  presence: 'Presence policy', disconnect: 'Disconnect grace', mobile: 'Bank-app grace for assigned work',
  seconds: '{value} seconds', emergencies: 'Active emergency controls', emptyControls: 'No active controls in this observation.',
  thresholdImpact: 'Bounds apply when a new payment request is created.',
  directionImpact: 'New entries in the listed scope are paused.',
  AGENT: 'Agent {ref}', METHOD: 'Method {ref}', INTEGRATION: 'Integration {ref}', TENANT: 'Entire tenant', THRESHOLD: 'Amount bounds',
  affected: 'Affected entries at observation', agentImpact: 'New assignments and normal float transfers involving this agent are stopped. Assigned work can continue.',
  thresholdTransfers: 'Payment amount bounds do not apply to internal float transfers.',
  exemptions: 'Only held or assigned withdrawals can be cancelled by the incident policy. Processing withdrawals freeze for review. Frozen, payout-claimed and exception cases are exempt from emergency cancellation.',
  DEPOSITS: 'Deposits', WITHDRAWALS: 'Withdrawals', BOTH: 'Deposits and withdrawals', above: 'Block above',
  below: 'Block below', reason: 'Reason', activated: 'Activated', actor: 'Staff reference', expires: 'Auto-expiry',
  noExpiry: 'No automatic expiry', time: '{time} UTC', history: 'Feature setting history',
  emptyHistory: 'No feature setting changes in this observation.', before: 'Before', after: 'After',
  change: '{state} · version {version}', approvals: 'Pending transfer policy approvals',
  emptyApprovals: 'No pending transfer policy approvals in this observation.', proposal: 'Proposed policy version',
  pending: 'Pending independent approval', exception: 'Proposed exception permits transfers to a risk-frozen recipient.',
  proposer: 'Proposed by', proposedAt: 'Proposed', approvalExpiry: 'Approval expiry'
};

export function canViewTenantControls(context: TenantAdminContext | null) {
  return Object.values(tenantControlAccess(context)).some(Boolean);
}

export function TenantControls({context, read = tenantControlsFixture, copyPack}: {
  context: TenantAdminContext | null; read?: TenantControlsRead | null;
  copyPack?: Partial<Record<keyof typeof tenantControlsCopy, string>>;
}) {
  const id = useId();
  if (!context || !canViewTenantControls(context)) return null;
  const t = createTranslator(tenantControlsCopy, copyPack);
  const view = readTenantControls(context, read);
  const missing = <p>{t('unavailable')}</p>;
  const state = (enabled: boolean) => t(enabled ? 'enabled' : 'disabled');
  const time = (at: string) => <time dateTime={at}>{t('time', {time: formatTimestamp(at, 'UTC')})}</time>;
  const field = (name: keyof typeof tenantControlsCopy, value: React.ReactNode) =>
    <div><dt>{t(name)}</dt><dd>{value}</dd></div>;
  return <section className="tenant-controls" aria-labelledby={id}>
    <h2 id={id}>{t('heading')}</h2>
    {view.asOf && <p><time dateTime={view.asOf}>{t('observed', {time: formatTimestamp(view.asOf, 'UTC')})}</time></p>}
    {view.access.features && <section><h3>{t('features')}</h3><p>{t('entry')}</p>
      {view.features ? view.features.map(({key, value}) => {
        const dependency = featureDependencies[key];
        return <details key={key}><summary>{t(key)} · {value ? state(value.effective) : t('unavailable')}</summary>
          {value ? <dl className="reason-facts">{field('boundary', t(value.boundary ? 'permitted' : 'locked'))}
            {field('setting', state(value.enabled))}{field('effective', state(value.effective))}
            {dependency && field('dependency', t(value.dependencyMet ? 'met' : 'missing', {name: t(dependency)}))}
            {key === 'withdrawal_payout_proof_required' && field('threshold', value.threshold ?? t('unavailable'))}
            {field('version', value.version)}</dl> : missing}</details>;
      }) : missing}
    </section>}
    {view.access.routing && <section><h3>{t('routing')}</h3>{view.routing ? <dl className="reason-facts">
      {field('idle', t(view.routing.idleEligible ? 'yes' : 'no'))}{field('version', view.routing.version)}</dl> : missing}</section>}
    {view.access.presence && <section><h3>{t('presence')}</h3>{view.presence ? <dl className="reason-facts">
      {field('disconnect', t('seconds', {value: String(view.presence.disconnectGraceSeconds)}))}
      {field('mobile', t('seconds', {value: String(view.presence.mobileGraceSeconds)}))}
      {field('version', view.presence.version)}</dl> : missing}</section>}
    {view.access.emergencies && <section><h3>{t('emergencies')}</h3>
      {view.emergencies === null ? missing : view.emergencies.length === 0 ? <p>{t('emptyControls')}</p> :
        view.emergencies.map(row => <details key={row.reference}><summary>{row.labels.map(label =>
            t(label.kind, {ref: label.reference ?? ''})).join(' · ')} · {row.reference}</summary>
          <p>{t(row.above || row.below ? 'thresholdImpact' : 'directionImpact')}</p>
          {(row.above || row.below) && <p>{t('thresholdTransfers')}</p>}
          {row.labels.length === 1 && row.labels[0].kind === 'AGENT' && <p>{t('agentImpact')}</p>}
          {row.cancelsWithdrawals && <p>{t('exemptions')}</p>}
          <dl className="reason-facts">{row.above && field('above', row.above)}{row.below && field('below', row.below)}
            {field('affected', row.affectedEntryCount ?? t('unavailable'))}{field('reason', row.reason)}{field('actor', row.activator)}{field('activated', time(row.activatedAt))}
            {field('expires', row.expiresAt ? time(row.expiresAt) : t('noExpiry'))}</dl></details>)}</section>}
    {view.access.history && <section><h3>{t('history')}</h3>{view.history === null ? missing :
      view.history.length === 0 ? <p>{t('emptyHistory')}</p> : view.history.map(row =>
        <details key={row.key + row.version}><summary>{t(row.key)} · {time(row.at)}</summary><dl className="reason-facts">
          {field('before', t('change', {state: state(row.before), version: String(row.oldVersion)}))}
          {field('after', t('change', {state: state(row.after), version: String(row.version)}))}
          {field('actor', row.actor)}</dl></details>)}</section>}
    {view.access.approvals && <section><h3>{t('approvals')}</h3>{view.approvals === null ? missing :
      view.approvals.length === 0 ? <p>{t('emptyApprovals')}</p> : view.approvals.map(row =>
        <details key={row.reference}><summary>{t('pending')} · {row.reference}</summary><p>{t('exception')}</p>
          <dl className="reason-facts">{field('proposal', row.version)}{field('proposer', row.proposer)}
            {field('proposedAt', time(row.proposedAt))}{field('approvalExpiry', time(row.expiresAt))}</dl></details>)}</section>}
  </section>;
}
