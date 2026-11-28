/** Invalidation-only subset from domains/17. Not a transport, channel authorization, or complete registry. */
export type RealtimeEnvelope = Readonly<{
  event_id: string; event_type: string; schema_version: number; tenant_id: number;
  resource_type: string; resource_id_ref: string; resource_version: number; occurred_at: string;
  payload: Readonly<Record<string, unknown>>;
}>;
export type Invalidation = Readonly<{ resourceType: string; publicReference: string; version: number }>;
export type ConnectionState = 'live' | 'reconnecting' | 'offline' | 'refreshing';
export const CONNECTION_LABELS: Readonly<Record<ConnectionState, string>> = Object.freeze({ live: 'Live', reconnecting: 'Reconnecting', offline: 'Offline', refreshing: 'Refreshing…' });
/** This source-backed subset intentionally cannot imply complete event consumer coverage. */
export const EVENT_FIXTURE_REGISTRY = Object.freeze({
  'withdrawal.payout_claimed': { resource: 'WITHDRAWAL', schema: 1 },
  'withdrawal.exception_review_entered': { resource: 'WITHDRAWAL', schema: 1 },
  'withdrawal.exception_resolved': { resource: 'WITHDRAWAL', schema: 1 },
  'debt_write_off.case_changed': { resource: 'DEBT_WRITE_OFF_CASE', schema: 1 },
  'pending_reversal.written_off': { resource: 'PENDING_REVERSAL', schema: 1 },
  'debt_write_off.recovery_recorded': { resource: 'DEBT_WRITE_OFF_RECOVERY', schema: 1 },
  'debt_write_off.recovery_disputed': { resource: 'DEBT_WRITE_OFF_RECOVERY', schema: 1 },
  'debt_policy.changed': { resource: 'DEBT_POLICY', schema: 1 },
  'float_transfer.posted': { resource: 'FLOAT_TRANSFER', schema: 1 },
  'float_transfer.case_changed': { resource: 'FLOAT_TRANSFER', schema: 1 },
  'transfer_policy.changed': { resource: 'TRANSFER_POLICY', schema: 1 },
  'statement.revised': { resource: 'STATEMENT', schema: 2 },
} as const);

/** Session-scoped bounded dedupe and coalescing. Owner must reset on ALL authority changes. */
export class RealtimeInvalidationBuffer {
  #tenant: number | undefined;
  #generation = Symbol('realtime authority');
  #seen = new Map<string, true>();
  #pending = new Map<string, Invalidation>();
  readonly capacity: number;
  constructor(capacity = 200) {
    if (!Number.isSafeInteger(capacity) || capacity < 1) throw new Error('Capacity must be a positive integer.');
    this.capacity = capacity;
  }
  reset(tenant?: number): symbol {
    this.#tenant = tenant;
    this.#generation = Symbol('realtime authority');
    this.#seen.clear(); this.#pending.clear();
    this.#requiresReconciliation = false;
    return this.#generation;
  }
  receive(generation: symbol, event: RealtimeEnvelope, cachedVersion: number | undefined): boolean {
    if (generation !== this.#generation || this.#tenant === undefined || event.tenant_id !== this.#tenant) return false;
    if (!Object.hasOwn(EVENT_FIXTURE_REGISTRY, event.event_type)) return false;
    const rule = EVENT_FIXTURE_REGISTRY[event.event_type as keyof typeof EVENT_FIXTURE_REGISTRY];
    if (rule.resource !== event.resource_type || rule.schema !== event.schema_version || !event.event_id || !event.resource_id_ref || !Number.isSafeInteger(event.resource_version) || event.resource_version < 0) return false;
    if (this.#seen.has(event.event_id)) return false;
    this.#seen.set(event.event_id, true);
    if (this.#seen.size > this.capacity) this.#seen.delete(this.#seen.keys().next().value!);
    if (cachedVersion !== undefined && event.resource_version <= cachedVersion) return false;
    const key = JSON.stringify([event.resource_type, event.resource_id_ref]);
    const previous = this.#pending.get(key);
    if (previous && previous.version >= event.resource_version) return false;
    this.#pending.set(key, Object.freeze({ resourceType: event.resource_type, publicReference: event.resource_id_ref, version: event.resource_version }));
    // A bounded window does not certify complete sync: overflowing consumers must reconcile.
    if (this.#pending.size > this.capacity) { this.#pending.clear(); this.#requiresReconciliation = true; }
    return true;
  }
  #requiresReconciliation = false;
  get requiresReconciliation(): boolean { return this.#requiresReconciliation; }
  drain(): readonly Invalidation[] { const result = Object.freeze([...this.#pending.values()]); this.#pending.clear(); return result; }
  reconciled(): void { this.#requiresReconciliation = false; }
}
