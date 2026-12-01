import {compareUtcTimestamps, formatMoney} from '@lalapay/shared-utils';
import {canReadTenantAdmin, sameTenantAdminScope, type TenantAdminContext, type TenantAdminScope} from './tenant-admin-scope';

// domains/28 §3. Only these keys are toggleable. None of the catalog defaults are observations.
export const featureDependencies = {
  manual_deposits: 'playerLookup', deposit_proof_upload: 'files', outbound_webhooks: 'credential',
  telegram_notifications: 'bot', psp_callback_deposits: 'finality', withdrawal_payout_proof_required: 'files',
  player_withdrawal_cancel: null, agent_topup_requests: 'files', agent_cashout_requests: 'fundingTables',
  parent_subagent_transfers: 'transferPolicy', tenant_reconciliation_feed: 'credential'
} as const;
export type FeatureKey = keyof typeof featureDependencies;
export const featureKeys = Object.keys(featureDependencies) as FeatureKey[];

type Bound = {scope: TenantAdminScope};
type Versioned = Bound & {version: number};
type Collection<T> = Bound & {complete: boolean; rows: readonly T[]};
type Money = {amount: string; currency: string};

export interface FeatureObservation extends Versioned {
  key: FeatureKey; boundary: boolean; enabled: boolean; dependencyMet: boolean | null; effective: boolean;
  proofThreshold?: Money;
}
export type ControlDimension =
  | {kind: 'DIRECTION'; direction: 'DEPOSITS' | 'WITHDRAWALS' | 'BOTH'}
  | {kind: 'METHOD' | 'INTEGRATION' | 'AGENT'; reference: string}
  | {kind: 'THRESHOLD'; above: Money | null; below: Money | null}
  | {kind: 'TENANT'};
export interface EmergencyObservation extends Bound {
  reference: string; status: 'ACTIVE'; dimensions: readonly ControlDimension[];
  affectedEntryCount: number | null;
  cancelsWithdrawals: boolean; reason: string; activator: string; activatedAt: string; expiresAt: string | null;
}
export interface FeatureChange extends Bound {
  key: FeatureKey; actor: string; at: string; oldVersion: number; version: number; before: boolean; after: boolean;
}
export interface TransferPolicyApproval extends Versioned {
  action: 'TRANSFER_POLICY_APPROVE'; status: 'PENDING'; reference: string; proposer: string;
  allowRiskFrozenRecipient: true; proposedAt: string; expiresAt: string;
}
export interface TenantControlsRead extends Bound {
  features: Collection<FeatureObservation> | null;
  routing: (Versioned & {idleEligible: boolean}) | null;
  presence: (Versioned & {disconnectGraceSeconds: number; mobileGraceSeconds: number}) | null;
  emergencies: Collection<EmergencyObservation> | null;
  history: Collection<FeatureChange> | null;
  approvals: Collection<TransferPolicyApproval> | null;
}

type Viewer = TenantAdminContext | null;
export function tenantControlAccess(context: Viewer) {
  const allowed = (grant: string) => canReadTenantAdmin(context, grant);
  const features = allowed('settings.features.edit');
  return {
    features, routing: allowed('settings.routing.view'), presence: allowed('settings.presence.view'),
    emergencies: allowed('emergency.activate') || allowed('emergency.deactivate'),
    history: allowed('audit.view_configuration'), approvals: features && allowed('agents.risk_freeze')
  };
}

const version = (value: number) => Number.isSafeInteger(value) && value > 0;
const label = (value: string) => typeof value === 'string' && value.trim().length > 0 && value.length <= 200;
const catalogKey = (key: FeatureKey) => Object.hasOwn(featureDependencies, key);
function relativeTime(time: string, at: string, future = false) {
  try {
    const comparison = compareUtcTimestamps(time, at);
    return future ? comparison > 0 : comparison <= 0;
  } catch { return false; }
}

function displayMoney(money: Money | null | undefined) {
  // backend/11 §§3,6: V1 enables ETB at scale two. Keep all 16 whole digits as a string.
  if (money?.currency !== 'ETB' || typeof money.amount !== 'string' || !/^\d{1,16}\.\d{2}$/.test(money.amount)) return null;
  return formatMoney(money.amount.replace(/^0+(?=\d)/, ''), money.currency);
}

function collection<T extends Bound>(context: Viewer, input: Collection<T> | null | undefined) {
  if (input?.complete !== true || !sameTenantAdminScope(input.scope, context) || !Array.isArray(input.rows)
    || !input.rows.every(row => row && sameTenantAdminScope(row.scope, context))) return null;
  return input.rows;
}

function readFeatures(context: Viewer, input: TenantControlsRead['features'] | undefined) {
  const rows = collection(context, input);
  if (!rows) return null;
  return featureKeys.map(key => {
    const matches = rows.filter(row => row.key === key);
    const row = matches[0];
    if (matches.length !== 1 || !row || !version(row.version)
      || [row.boundary, row.enabled, row.effective].some(value => typeof value !== 'boolean')
      || (featureDependencies[key] === null ? row.dependencyMet !== null : typeof row.dependencyMet !== 'boolean')
      || row.effective !== (row.boundary && row.enabled && row.dependencyMet !== false)) return {key, value: null};
    const threshold = displayMoney(row.proofThreshold);
    if (row.proofThreshold !== undefined && (key !== 'withdrawal_payout_proof_required' || !threshold)) return {key, value: null};
    return {key, value: {version: row.version, boundary: row.boundary, enabled: row.enabled,
      dependencyMet: row.dependencyMet, effective: row.effective, threshold}};
  });
}

function readDimensions(dimensions: readonly ControlDimension[]) {
  if (!Array.isArray(dimensions) || dimensions.length === 0) return null;
  const observed = new Set<string>();
  let above: string | null = null, below: string | null = null;
  const labels: {kind: 'TENANT' | 'DEPOSITS' | 'WITHDRAWALS' | 'BOTH' | 'AGENT' | 'METHOD' | 'INTEGRATION' | 'THRESHOLD'; reference?: string}[] = [];
  for (const dimension of dimensions as readonly ControlDimension[]) {
    if (!dimension) return null;
    let identity: string = dimension.kind;
    switch (dimension.kind) {
      case 'TENANT':
        if (dimensions.length !== 1) return null;
        labels.push({kind: 'TENANT'});
        break;
      case 'DIRECTION':
        if (!['DEPOSITS', 'WITHDRAWALS', 'BOTH'].includes(dimension.direction)) return null;
        labels.push({kind: dimension.direction});
        break;
      case 'AGENT': case 'METHOD': case 'INTEGRATION':
        if (!label(dimension.reference)) return null;
        if (dimension.kind !== 'AGENT') identity += '/' + dimension.reference;
        labels.push({kind: dimension.kind, reference: dimension.reference});
        break;
      case 'THRESHOLD':
        above = displayMoney(dimension.above);
        below = displayMoney(dimension.below);
        if ((dimension.above !== null && !above) || (dimension.below !== null && !below) || (!above && !below)) return null;
        labels.push({kind: 'THRESHOLD'});
        break;
      default:
        // Platform and unrecognized dimensions cannot be dropped to widen a control's apparent scope.
        return null;
    }
    if (observed.has(identity)) return null;
    observed.add(identity);
  }
  return {labels, above, below};
}

function readEmergencies(context: Viewer, input: TenantControlsRead['emergencies'] | undefined) {
  const rows = collection(context, input);
  if (!rows || !context || new Set(rows.map(row => row.reference)).size !== rows.length) return null;
  const visible = [];
  for (const row of rows) {
    if (!label(row.reference) || row.status !== 'ACTIVE' || !label(row.reason) || !label(row.activator)
      || !relativeTime(row.activatedAt, context.asOf) || (row.expiresAt !== null && !relativeTime(row.expiresAt, context.asOf, true))
      || typeof row.cancelsWithdrawals !== 'boolean' || (row.affectedEntryCount !== null
        && (!Number.isSafeInteger(row.affectedEntryCount) || row.affectedEntryCount < 0))) return null;
    const dimensions = readDimensions(row.dimensions);
    if (!dimensions || (row.cancelsWithdrawals && dimensions.labels.some(label =>
      label.kind === 'THRESHOLD' || label.kind === 'DEPOSITS' || label.kind === 'AGENT'))) return null;
    visible.push({reference: row.reference, ...dimensions, reason: row.reason, activator: row.activator,
      affectedEntryCount: row.affectedEntryCount, activatedAt: row.activatedAt, expiresAt: row.expiresAt, cancelsWithdrawals: row.cancelsWithdrawals});
  }
  return visible;
}

function readHistory(context: Viewer, input: TenantControlsRead['history'] | undefined) {
  const rows = collection(context, input);
  if (!context || !rows || !rows.every(row => catalogKey(row.key) && label(row.actor) && relativeTime(row.at, context.asOf)
    && version(row.oldVersion) && version(row.version) && row.version === row.oldVersion + 1
    && typeof row.before === 'boolean' && typeof row.after === 'boolean' && row.before !== row.after)
    || new Set(rows.map(row => row.key + '/' + row.version)).size !== rows.length) return null;
  return rows.map(({key, actor, at, oldVersion, version, before, after}) => ({key, actor, at, oldVersion, version, before, after}));
}

function readApprovals(context: Viewer, input: TenantControlsRead['approvals'] | undefined) {
  const rows = collection(context, input);
  if (!context || !rows || !rows.every(row => row.action === 'TRANSFER_POLICY_APPROVE' && row.status === 'PENDING'
    && label(row.reference) && label(row.proposer) && version(row.version) && row.allowRiskFrozenRecipient === true
    && relativeTime(row.proposedAt, context.asOf) && relativeTime(row.expiresAt, context.asOf, true))
    || new Set(rows.map(row => row.reference)).size !== rows.length) return null;
  return rows.map(({reference, proposer, version, proposedAt, expiresAt}) => ({reference, proposer, version, proposedAt, expiresAt}));
}

export function readTenantControls(context: Viewer, input: TenantControlsRead | null) {
  const access = tenantControlAccess(context);
  const scoped = sameTenantAdminScope(input?.scope, context) ? input : null;
  const routing = scoped?.routing, presence = scoped?.presence;
  return {
    access, asOf: scoped?.scope.asOf ?? null, features: access.features ? readFeatures(context, scoped?.features) : null,
    routing: access.routing && routing && sameTenantAdminScope(routing.scope, context) && version(routing.version)
      && typeof routing.idleEligible === 'boolean' ? {version: routing.version, idleEligible: routing.idleEligible} : null,
    presence: access.presence && presence && sameTenantAdminScope(presence.scope, context) && version(presence.version)
      && [presence.disconnectGraceSeconds, presence.mobileGraceSeconds].every(n => Number.isSafeInteger(n) && n >= 0)
      ? {version: presence.version, disconnectGraceSeconds: presence.disconnectGraceSeconds, mobileGraceSeconds: presence.mobileGraceSeconds} : null,
    emergencies: access.emergencies ? readEmergencies(context, scoped?.emergencies) : null,
    history: access.history ? readHistory(context, scoped?.history) : null,
    approvals: access.approvals ? readApprovals(context, scoped?.approvals) : null
  };
}
