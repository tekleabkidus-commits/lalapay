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

export interface OfflineAgentObservation {
  scope: OfflineObservationScope;
  status: Status;
  capabilities: Record<Action, 'conditional' | 'restricted'>;
  lineage: readonly string[] | null;
  float: FloatAmounts | null;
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

function floatAmounts(value: unknown): FloatAmounts | null {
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
  const {tenant, staff, session, agent, revision, asOf} = expected;
  return {scope: {tenant, staff, session, agent, revision, asOf}, status: value.status as Status,
    capabilities, lineage, paymentVersion, settings, float:floatAmounts(value.float),
    tenantTransferPairs:pairStatuses.find(status => status === value.tenantTransferPairs) ?? null,
    providerJournal:journalStatuses.find(status => status === value.providerJournal) ?? null};
}
