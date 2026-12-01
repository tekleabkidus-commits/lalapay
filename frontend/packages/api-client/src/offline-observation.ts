import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';

// Local read models for the PHP/SQLite demonstration. The enclosing session owns authority.
export interface OfflineObservationScope {
  tenant: string;
  staff: string;
  session: string;
  agent: string;
  revision: number;
  asOf: string;
}

const actions = ['depositRouting', 'withdrawalAssignment', 'submittedDeposit', 'processingWithdrawal',
  'manualDeposit', 'topupRequest', 'cashoutRequest', 'childTransfer'] as const;
type Action = typeof actions[number];
const statuses = ['PENDING', 'ACTIVE', 'SUSPENDED', 'BLOCKED', 'RISK_FROZEN'] as const;
type Status = typeof statuses[number];

type FloatAmounts = {ledger_balance:string; routing_exposure:string; hard_hold:string; available_float:string};
const journalStatuses = ['PENDING','IN_FLIGHT','SUCCESS','FAILED','AMBIGUOUS'] as const;
const pairStatuses = ['Empty','Verified','Inconsistent','Incomplete'] as const;

export interface PendingDeposit {reference:string; status:'AWAITING_PAYMENT'|'PAYMENT_SUBMITTED'; requested:string; assignedAt:string}
export interface CancellationFeature {enableable:boolean; configured:boolean|null; effective:boolean}

export function decodeCancellationFeature(value:unknown):CancellationFeature | null {
  if (!record(value) || typeof value.enableable !== 'boolean' || typeof value.effective !== 'boolean'
    || (value.configured !== null && typeof value.configured !== 'boolean')
    || value.effective !== (value.enableable && value.configured === true)) return null;
  return {enableable:value.enableable, configured:value.configured, effective:value.effective};
}

function decodePendingDeposits(value:unknown, asOf:string):PendingDeposit[] | null {
  if (!Array.isArray(value) || value.length > 20 || !tryFormatTimestamp(asOf,'UTC')) return null;
  const rows:PendingDeposit[] = [];
  const seen = new Set<string>();
  for (const row of value) {
    if (!record(row) || !text(row.reference) || !/^DP-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(row.reference)
      || seen.has(row.reference) || (row.status !== 'AWAITING_PAYMENT' && row.status !== 'PAYMENT_SUBMITTED')
      || !text(row.requested) || !/^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(row.requested) || row.requested === '0.00'
      || !text(row.assignedAt) || !tryFormatTimestamp(row.assignedAt,'UTC') || compareUtcTimestamps(row.assignedAt,asOf) > 0) return null;
    seen.add(row.reference);
    rows.push({reference:row.reference,status:row.status,requested:row.requested,assignedAt:row.assignedAt});
  }
  return rows;
}

export interface OfflineAgentObservation {
  scope: OfflineObservationScope;
  status: Status;
  capabilities: Record<Action, 'conditional' | 'restricted'>;
  lineage: readonly string[] | null;
  float: FloatAmounts | null;
  pendingDeposits: PendingDeposit[] | null;
  withdrawalCancelFeature: CancellationFeature | null;
  historicalDepositCap: {day:string;retained:string;assignmentCount:number} | null;
  tenantTransferPairs: typeof pairStatuses[number] | null;
  providerJournal: typeof journalStatuses[number] | null;
  paymentVersion: {method: string; number: number} | null;
  settings: {currency: 'ETB'; version: number; effectiveFrom: string; timezone: string; depositExpirySeconds: number} | null;
}

function record(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}
const positive = (value: unknown): value is number => Number.isSafeInteger(value) && Number(value) > 0;
const text = (value: unknown): value is string => typeof value === 'string' && value.trim().length > 0;

export function offlineFloatAmounts(value: unknown): FloatAmounts | null {
  if (!record(value) || value.currency !== 'ETB') return null;
  const decimals = (v: unknown): v is string => typeof v === 'string' && /^(?:0|[1-9][0-9]{0,15})\.[0-9]{2}$/.test(v);
  const {ledger_balance, routing_exposure, hard_hold, available_float} = value;
  if (!decimals(ledger_balance) || !decimals(routing_exposure) || !decimals(hard_hold) || !decimals(available_float)) return null;
  const minor = (s: string) => BigInt(s.replace('.', ''));
  if (minor(ledger_balance) !== minor(routing_exposure) + minor(hard_hold) + minor(available_float)) return null;
  return {ledger_balance, routing_exposure, hard_hold, available_float};
}

export function decodeOfflineObservation(value: unknown, expected: OfflineObservationScope): OfflineAgentObservation | null {
  if (!record(value) || value.source !== 'offline-sqlite-v1' || !record(value.scope)) return null;
  const scope = value.scope;
  for (const key of ['tenant', 'staff', 'session', 'agent', 'asOf'] as const) {
    if (!text(expected[key]) || scope[key] !== expected[key]) return null;
  }
  if (!Number.isSafeInteger(expected.revision) || expected.revision < 0 || scope.revision !== expected.revision) return null;
  if (!statuses.some(status => status === value.status) || !record(value.capabilities)) return null;
  const capabilities = {} as OfflineAgentObservation['capabilities'];
  for (const action of actions) {
    const assessment = value.capabilities[action];
    if (assessment !== 'conditional' && assessment !== 'restricted') return null;
    capabilities[action] = assessment;
  }
  const chain = value.lineage;
  const lineage = Array.isArray(chain) && chain.length > 0 && chain.every(text)
    && chain[0] === expected.agent && new Set(chain).size === chain.length ? [...chain] : null;
  const p = value.paymentVersion;
  const paymentVersion = record(p) && text(p.method) && positive(p.number) ? {method: p.method, number: p.number} : null;
  const s = value.settings;
  const settings = record(s) && s.currency === 'ETB' && positive(s.version) && text(s.effectiveFrom)
    && text(s.timezone) && positive(s.depositExpirySeconds)
    ? {currency: 'ETB' as const, version: s.version, effectiveFrom: s.effectiveFrom, timezone: s.timezone,
      depositExpirySeconds: s.depositExpirySeconds} : null;
  const cap = value.historicalDepositCap;
  const historicalDepositCap = record(cap) && cap.currency === 'ETB' && text(cap.day) && /^\d{4}-\d{2}-\d{2}$/.test(cap.day)
    && tryFormatTimestamp(cap.day + 'T00:00:00Z', 'UTC') && text(cap.retained) && /^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(cap.retained)
    && typeof cap.assignmentCount === 'number' && Number.isSafeInteger(cap.assignmentCount) && cap.assignmentCount >= 0
    ? {day:cap.day,retained:cap.retained,assignmentCount:cap.assignmentCount} : null;
  const {tenant, staff, session, agent, revision, asOf} = expected;
  return {scope: {tenant, staff, session, agent, revision, asOf}, status: value.status as Status,
    capabilities, lineage, paymentVersion, settings, historicalDepositCap,
    pendingDeposits:decodePendingDeposits(value.pendingDeposits,asOf), withdrawalCancelFeature:decodeCancellationFeature(value.withdrawalCancelFeature), float:offlineFloatAmounts(value.float),
    tenantTransferPairs:pairStatuses.find(status => status === value.tenantTransferPairs) ?? null,
    providerJournal:journalStatuses.find(status => status === value.providerJournal) ?? null};
}

export interface AgentSelfViewer {
  realm: 'agent' | 'tenant' | 'saas';
  current: boolean;
  tenant: string;
  agent: string;
  account: string;
  session: string;
  revision: number;
  asOf: string;
}

interface OwnPostedTransfer {reference:string; sequence:number; movement:string; balanceAfter:string; postedAt:string}
function ownPostedTransfers(value:unknown, asOf:string):OwnPostedTransfer[] | null {
  if (!Array.isArray(value) || value.length > 20) return null;
  const rows:OwnPostedTransfer[] = [];
  const seen = new Set<string>();
  for (const row of value) {
    if (!record(row) || !text(row.reference) || !/^FT-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(row.reference)
      || seen.has(row.reference) || !positive(row.sequence) || row.sequence <= (rows.at(-1)?.sequence ?? 0)
      || !text(row.movement) || !/^-?(?:0|[1-9]\d{0,15})\.\d{2}$/.test(row.movement) || /^-?0\.00$/.test(row.movement)
      || !text(row.balanceAfter) || !/^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(row.balanceAfter)
      || !text(row.postedAt) || !tryFormatTimestamp(row.postedAt,'UTC') || compareUtcTimestamps(row.postedAt,asOf) > 0) return null;
    if (!text(row.balanceBefore) || !/^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(row.balanceBefore)) return null;
    const minor = (s:string) => BigInt(s.replace('.', ''));
    if (minor(row.balanceBefore) + minor(row.movement) !== minor(row.balanceAfter)) return null;
    seen.add(row.reference);
    rows.push({reference:row.reference,sequence:row.sequence,movement:row.movement,balanceAfter:row.balanceAfter,postedAt:row.postedAt});
  }
  return rows;
}

export function decodeAgentSelf(value: unknown, viewer: AgentSelfViewer) {
  if (viewer.current !== true || !tryFormatTimestamp(viewer.asOf, 'UTC') || viewer.realm !== 'agent' || !record(value) || value.source !== 'offline-agent-self-v1'
    || value.realm !== 'agent' || !record(value.scope)) return null;
  for (const field of ['tenant', 'agent', 'account', 'session', 'asOf'] as const) {
    if (!text(viewer[field]) || value.scope[field] !== viewer[field]) return null;
  }
  if (!positive(viewer.revision) || value.scope.revision !== viewer.revision
    || (value.lifecycle !== 'SUSPENDED' && value.lifecycle !== 'ACTIVE')) return null;
  const version = value.paymentVersion;
  const paymentVersion = record(version) && text(version.method) && positive(version.number)
    ? {method:version.method, number:version.number} : null;
  const amounts = offlineFloatAmounts(value.float);
  return {lifecycle:value.lifecycle as 'ACTIVE' | 'SUSPENDED', amounts, paymentVersion,
    pendingDeposits:decodePendingDeposits(value.pendingDeposits,viewer.asOf),
    postedTransfers:amounts ? ownPostedTransfers(value.postedTransfers,viewer.asOf) : null};
}

export interface CheckoutViewer {
  realm:'player'|'agent'|'tenant'|'saas';
  current:boolean;
  tenant:string;
  session:string;
  direction:'DEPOSIT'|'WITHDRAWAL';
  revision:number;
  asOf:string;
}

export function decodeCheckout(value:unknown, viewer:CheckoutViewer) {
  if (viewer.realm !== 'player' || viewer.current !== true || !tryFormatTimestamp(viewer.asOf, 'UTC')
    || !record(value) || value.source !== 'offline-checkout-v1' || value.realm !== 'player' || !record(value.scope)) return null;
  for (const field of ['tenant','session','direction','asOf'] as const) {
    if (!text(viewer[field]) || value.scope[field] !== viewer[field]) return null;
  }
  if (!positive(viewer.revision) || value.scope.revision !== viewer.revision || value.currency !== 'ETB'
    || !text(value.requested) || !/^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(value.requested) || value.requested === '0.00') return null;
  const {status, requested} = value;
  if (viewer.direction === 'WITHDRAWAL' && (status === 'withdrawalPaid' || status === 'withdrawalCancelled')) {
    if (['credited','method','submittedAt','publicReference'].some(key => key in value)) return null;
    if (status === 'withdrawalPaid') {
      if ('category' in value || typeof value.destinationSuffix !== 'string' || !/^[A-Z0-9]{4}$/.test(value.destinationSuffix)) return null;
      return {status, requested, currency:'ETB', destinationSuffix:value.destinationSuffix, observedAt:viewer.asOf} as const;
    }
    const {category} = value;
    if ('destinationSuffix' in value || (category !== 'destinationIssue' && category !== 'operational' && category !== 'generic'
      && category !== 'playerCancelled' && category !== 'providerCancelled')) return null;
    return {status, requested, currency:'ETB', category, observedAt:viewer.asOf} as const;
  }
  if ('destinationSuffix' in value || 'category' in value) return null;
  if (viewer.direction === 'DEPOSIT' && status === 'confirmed') {
    if ('submittedAt' in value || 'publicReference' in value || !text(value.credited) || !/^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(value.credited) || value.credited === '0.00'
      || !text(value.method) || !/^[A-Z][A-Z0-9_-]{0,63}$/.test(value.method)) return null;
    return {status, requested, currency:'ETB' as const, credited:value.credited, method:value.method, observedAt:viewer.asOf} as const;
  }
  if ('credited' in value || 'method' in value) return null;
  if (viewer.direction === 'DEPOSIT' && status === 'submitted') {
    if ('publicReference' in value || !text(value.submittedAt) || !tryFormatTimestamp(value.submittedAt,'UTC')
      || compareUtcTimestamps(value.submittedAt,viewer.asOf) > 0) return null;
    return {status, requested, currency:'ETB', submittedAt:value.submittedAt, observedAt:viewer.asOf} as const;
  }
  if (viewer.direction === 'DEPOSIT' && (status === 'paymentWindowExpired' || status === 'paymentNotFound')) {
    if ('submittedAt' in value || !text(value.publicReference) || !/^DP-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(value.publicReference)) return null;
    return {status, requested, currency:'ETB', publicReference:value.publicReference, observedAt:viewer.asOf} as const;
  }
  if ('submittedAt' in value || 'publicReference' in value) return null;
  if (viewer.direction === 'DEPOSIT' && (status === 'confirming' || status === 'instructionsUnavailable')
    || viewer.direction === 'WITHDRAWAL' && (status === 'processing' || status === 'holdPending' || status === 'withdrawalCancellationPending')) {
    return {status, requested, currency:'ETB', observedAt:viewer.asOf} as const;
  }
  return null;
}

export interface AssignedWithdrawalViewer {
  realm:'tenant'|'agent';tenant:string;agent:string;session:string;asOf:string;revision:number;current:boolean;
  staff?:string;grants?:readonly string[];
}

export function decodeAssignedWithdrawal(value:unknown, viewer:AssignedWithdrawalViewer) {
  if (!viewer || viewer.current !== true || !positive(viewer.revision) || !tryFormatTimestamp(viewer.asOf,'UTC')
    || (viewer.realm !== 'tenant' && viewer.realm !== 'agent') || !record(value)
    || value.source !== 'offline-assigned-withdrawal-v1' || value.realm !== viewer.realm || !record(value.scope)) return null;
  for (const field of ['tenant','agent','session','asOf'] as const) {
    if (!text(viewer[field]) || value.scope[field] !== viewer[field]) return null;
  }
  if (value.scope.revision !== viewer.revision || (viewer.realm === 'tenant' && (!text(viewer.staff) || value.scope.staff !== viewer.staff
    || !Array.isArray(viewer.grants) || !viewer.grants.includes('withdrawals.view') || !viewer.grants.includes('agents.view')))
    || (viewer.realm === 'agent' && ('staff' in value.scope || viewer.staff !== undefined))) return null;
  if (!text(value.reference) || !/^WD-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(value.reference) || value.currency !== 'ETB'
    || !text(value.amount) || !/^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(value.amount) || value.amount === '0.00'
    || (value.status !== 'paid' && value.status !== 'cancelledWithAttestation' && value.status !== 'claimRecorded')) return null;
  return {reference:value.reference,amount:value.amount,currency:'ETB',status:value.status} as const;
}
