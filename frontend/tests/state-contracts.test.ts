import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { AuthorityStore, ERROR_CATALOG, ImmutableStatementCache, IntentController, mapProblem, UNAVAILABLE_METRIC_FIXTURE, type ContractMutation, type JsonValue, type MoneyWire, type StatementIdentity } from '../packages/api-client/src';
import { RealtimeInvalidationBuffer, type RealtimeEnvelope } from '../packages/realtime-client/src';

const identity = { tenant: 'fixture-tenant', subject: 'fixture-agent', sessionInstance: 'fixture-session' };
const payload = { amount: '1000.00', currency: 'ETB', permanentReference: 'fixture-permanent-intent' };
// Type-level gates checked by tsc alongside the runtime scenarios.
// @ts-expect-error A mutation cannot omit its idempotency key.
const missingKey: ContractMutation = { payload, versions: { resource_version: 1 } };
// @ts-expect-error Numeric authoritative money is not a valid wire value.
const numericMoney: MoneyWire = { amount: 1000, currency: 'ETB' };
void missingKey; void numericMoney;
const sourcePath = fileURLToPath(new URL('../../implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md', import.meta.url));
function setup() {
  const store = new AuthorityStore('agent-portal');
  store.switchAuthority(identity);
  const refresh = (version = 1, data: JsonValue = { value: '1000.00' }) => store.acceptResource(store.beginRead(), 'record', { data, versions: { resource_version: version, assignment_version: version }, fetchedAt: '2026-09-09T00:00:00Z' });
  refresh();
  let key = 0;
  const intent = new IntentController(store, () => `00000000-0000-4000-8000-${String(++key).padStart(12, '0')}`);
  return { store, intent, refresh };
}

describe('U0.04-AC01 intent retries and retirement', () => {
  it('reads current versions at submit after an intervening authoritative refresh', () => {
    const { intent, refresh } = setup();
    intent.begin(payload);
    refresh(2);
    expect(intent.submit('record').request.versions).toEqual({ resource_version: 2, assignment_version: 2 });
  });

  it('locks duplicate in-flight submit and carries the original key, amount, and versions through network uncertainty and MFA', () => {
    const { intent, refresh } = setup();
    intent.begin(payload);
    const initial = intent.submit('record');
    expect(() => intent.submit('record')).toThrow();
    expect(() => intent.begin(payload)).toThrow();
    expect(() => intent.cancel()).toThrow();
    intent.uncertain(initial);
    refresh(2);
    const retry = intent.retryUnchanged();
    expect(retry.request).toBe(initial.request);
    expect(retry.request.payload).toEqual(payload);
    intent.requireMfa(retry);
    const continuation = intent.continueMfa();
    expect(continuation.request).toBe(initial.request);
    expect(intent.snapshot()).toEqual({ phase: 'in-flight', hasPendingKey: true });
  });

  it('PROCESSING_IN_PROGRESS keeps the same key; an unrelated old attempt cannot settle its retry', () => {
    const { intent } = setup();
    intent.begin(payload);
    const initial = intent.submit('record');
    expect(mapProblem({ code: 'PROCESSING_IN_PROGRESS', retryable: false }).recovery).toBe('same-intent-after-delay');
    intent.processing(initial);
    expect(intent.snapshot()).toEqual({ phase: 'checking-result', recovery: 'processing', hasPendingKey: true });
    const retry = intent.retryUnchanged();
    expect(retry.request.idempotencyKey).toBe(initial.request.idempotencyKey);
    expect(intent.reject(initial)).toBe(false);
    expect(intent.snapshot().phase).toBe('in-flight');
  });

  it('input changes replace the key, and definitive rejection retires only the request key, not the permanent reference', () => {
    const { intent } = setup();
    intent.begin(payload);
    intent.begin({ ...payload, amount: '1001.00' });
    const changed = intent.submit('record');
    expect(changed.request.idempotencyKey.endsWith('000000000002')).toBe(true);
    expect(changed.request.payload).toEqual({ ...payload, amount: '1001.00' });
    intent.reject(changed);
    expect(intent.snapshot()).toEqual({ phase: 'terminal', outcome: 'rejected', hasPendingKey: false });
    intent.begin({ ...payload, amount: '1001.00' });
    const next = intent.submit('record');
    expect(next.request.idempotencyKey).not.toBe(changed.request.idempotencyKey);
    expect(next.request.payload).toEqual(changed.request.payload);
  });

  it('does not mint another key for an unchanged open confirmation or mutate the request via caller aliases', () => {
    const { intent } = setup();
    const input = { ...payload };
    intent.begin(input);
    intent.begin({ currency: input.currency, amount: input.amount, permanentReference: input.permanentReference });
    input.amount = '9000.00';
    const request = intent.submit('record').request;
    expect(request.payload).toEqual(payload);
    expect(request.idempotencyKey.endsWith('000000000001')).toBe(true);
    expect(Object.isFrozen(request.payload)).toBe(true);
  });

  it('never reports success for uncertainty, MFA or a refresh; explicit server-final evidence retires and invalidates', () => {
    const { intent, store, refresh } = setup();
    intent.begin(payload);
    const submission = intent.submit('record');
    intent.uncertain(submission);
    refresh(2);
    expect(intent.snapshot().outcome).toBeUndefined();
    expect(intent.confirmServerSuccess(submission, { source: 'server-final', affectedResources: ['record'] })).toBe(true);
    expect(intent.snapshot()).toEqual({ phase: 'terminal', outcome: 'confirmed-success', hasPendingKey: false });
    expect(store.getResource('record')?.stale).toBe(true);
    expect(intent.confirmServerSuccess(submission, { source: 'server-final', affectedResources: [] })).toBe(false);
  });
});

describe('U0.04-AC02 conflict and stale authority', () => {
  it('409 invalidates, retires the key, blocks replay and requires a refetch plus explicit fresh confirmation', () => {
    const { intent, store, refresh } = setup();
    intent.begin(payload);
    const first = intent.submit('record');
    expect(intent.conflict(first)).toBe(true);
    expect(store.getResource('record')?.stale).toBe(true);
    expect(intent.snapshot()).toEqual({ phase: 'conflict', hasPendingKey: false });
    expect(() => intent.retryUnchanged()).toThrow();
    expect(() => intent.confirmRefreshed(payload)).toThrow();
    refresh(2);
    expect(intent.snapshot().phase).toBe('conflict');
    expect(() => intent.submit('record')).toThrow();
    intent.confirmRefreshed(payload);
    const next = intent.submit('record');
    expect(next.request.idempotencyKey).not.toBe(first.request.idempotencyKey);
    expect(next.request.versions.resource_version).toBe(2);
  });

  it('keeps last good timestamp and null data on API loss while blocking financial submits and uncertain retries', () => {
    const { intent, store, refresh } = setup();
    refresh(2, UNAVAILABLE_METRIC_FIXTURE);
    intent.begin(payload);
    const pending = intent.submit('record');
    intent.uncertain(pending);
    const fetchedAt = store.getResource('record')?.fetchedAt;
    store.markApiUnreachable(store.beginRead());
    expect(store.getResource('record')).toMatchObject({ fetchedAt, stale: true, data: { value: null } });
    expect(() => intent.retryUnchanged()).toThrow();
    refresh(3);
    expect(intent.snapshot().phase).toBe('checking-result');
  });
});

describe('U0.04-AC03 immutable statements and unavailable values', () => {
  const pinned: StatementIdentity = { tenant: identity.tenant, lineage: 'fixture-lineage', day: '2026-09-08', reportKind: 'fixture-kind', revision: 1, cursor: null };
  it('separates exact revision and cursor, preserves immutable pinned rows and independent notices', () => {
    const { store } = setup();
    const cache = new ImmutableStatementCache(store);
    const ticket = store.beginRead();
    const contents = { rows: [{ amount: '1000.00' }], metric: { ...UNAVAILABLE_METRIC_FIXTURE } };
    expect(cache.acceptArtifact(ticket, pinned, contents)).toBe(true);
    contents.rows[0]!.amount = '9999.00';
    expect(cache.acceptArtifact(ticket, pinned, { rows: [] })).toBe(false);
    cache.acceptArtifact(ticket, { ...pinned, cursor: 'opaque-page-2' }, { rows: [] });
    cache.acceptArtifact(ticket, { ...pinned, revision: 2 }, { rows: [{ amount: '1001.00' }] });
    cache.acceptNotice(ticket, pinned, { noticeReference: 'fixture-notice', revision: 3, correctionNotice: 'A corrected revision is available.' });
    expect(cache.acceptNotice(ticket, pinned, { noticeReference: 'late-old-notice', revision: 2, correctionNotice: 'Earlier correction' })).toBe(false);
    expect(cache.getNotice(pinned)?.revision).toBe(3);
    expect(cache.getArtifact(pinned)).toEqual({ rows: [{ amount: '1000.00' }], metric: { value: null, availability: 'unavailable' } });
    expect(cache.getArtifact({ ...pinned, cursor: 'opaque-page-2' })).toEqual({ rows: [] });
    cache.invalidateNotice(pinned);
    expect(cache.getNotice(pinned)).toBeUndefined();
    expect(cache.getArtifact(pinned)).toBeDefined();
    expect(cache.getArtifact({ ...pinned, lineage: 'foreign' })).toBeUndefined();
  });

  it('keeps the recently read correction notice when a new statement scope reaches capacity', () => {
    const store = new AuthorityStore('backoffice', 2);
    store.switchAuthority(identity);
    const cache = new ImmutableStatementCache(store);
    const ticket = store.beginRead();
    const second = { ...pinned, lineage: 'fixture-second' };
    const third = { ...pinned, lineage: 'fixture-third' };
    const notice = { noticeReference: 'fixture-correction', revision: 2, correctionNotice: 'Updated' };

    expect(cache.acceptNotice(ticket, pinned, notice)).toBe(true);
    expect(cache.acceptNotice(ticket, second, notice)).toBe(true);
    const viewed = cache.getNotice(pinned);
    expect(viewed).toEqual(notice);
    expect(cache.acceptNotice(ticket, third, notice)).toBe(true);

    expect(cache.getNotice(pinned)).toBe(viewed);
    expect(cache.getNotice(second)).toBeUndefined();
    expect(cache.getNotice(third)).toEqual(notice);
  });

  it('clears artifacts/notices on authority change and rejects old arrivals even when the same tenant logs in again', () => {
    const { store } = setup();
    const cache = new ImmutableStatementCache(store);
    const old = store.beginRead();
    cache.acceptArtifact(old, pinned, { rows: [] });
    cache.acceptNotice(old, pinned, { noticeReference: 'fixture-notice', revision: 2, correctionNotice: 'Updated' });
    store.switchAuthority(identity);
    expect(cache.getArtifact(pinned)).toBeUndefined();
    expect(cache.getNotice(pinned)).toBeUndefined();
    expect(cache.acceptArtifact(old, pinned, { rows: [] })).toBe(false);
    expect(cache.acceptNotice(old, pinned, { noticeReference: 'late', revision: 2, correctionNotice: 'Updated' })).toBe(false);
    expect(cache.acceptArtifact(store.beginRead(), { ...pinned, tenant: 'foreign' }, {})).toBe(false);
  });
});

describe('U0.04-AC04 authority isolation, hygiene and error contracts', () => {
  it.each(['logout', 'tenant-switch', 'session-switch', 'subject-switch'] as const)('purges keys/drafts/resources and rejects outstanding results after %s', (reason) => {
    const { store, intent } = setup();
    const ticket = store.beginRead();
    store.setDraft('record', { playerReference: 'fixture-sensitive' });
    intent.begin(payload);
    const submission = intent.submit('record');
    store.setDraft('other', { playerReference: 'fixture-sensitive' });
    if (reason === 'logout') store.clearAuthority();
    else store.switchAuthority({ ...identity, ...(reason === 'tenant-switch' ? { tenant: 'other' } : reason === 'session-switch' ? { sessionInstance: 'new' } : { subject: 'other' }) });
    expect(store.resourceCount).toBe(0);
    expect(store.draftCount).toBe(0);
    expect(intent.snapshot()).toEqual({ phase: 'idle', hasPendingKey: false });
    expect(store.acceptResource(ticket, 'late', { data: payload, versions: { resource_version: 9 }, fetchedAt: 'late' })).toBe(false);
    expect(intent.confirmServerSuccess(submission, { source: 'server-final', affectedResources: [] })).toBe(false);
  });

  it('does not accept cross-app read tickets or allow old same-generation versions to replace current authority', () => {
    const { store, refresh } = setup();
    const other = new AuthorityStore('backoffice');
    other.switchAuthority(identity);
    const entry = { data: payload, versions: { resource_version: 1 }, fetchedAt: 'fixture-time' };
    expect(other.acceptResource(store.beginRead(), 'record', entry)).toBe(false);
    refresh(3);
    expect(store.acceptResource(store.beginRead(), 'record', entry)).toBe(false);
    expect(store.getResource('record')?.versions.resource_version).toBe(3);
  });

  it('owns immutable cache values and bounds caches/drafts using recent access', () => {
    const store = new AuthorityStore('agent-portal', 2);
    store.switchAuthority(identity);
    const data = { amount: '1000.00', nested: { value: null } };
    for (const key of ['one', 'two']) store.acceptResource(store.beginRead(), key, { data, versions: { resource_version: 1 }, fetchedAt: 'fixture-time' });
    store.getResource('one');
    store.acceptResource(store.beginRead(), 'three', { data, versions: { resource_version: 1 }, fetchedAt: 'fixture-time' });
    data.amount = '99.00';
    expect(store.getResource('one')?.data).toEqual({ amount: '1000.00', nested: { value: null } });
    expect(store.getResource('two')).toBeUndefined();
    for (const key of ['one', 'two', 'three']) store.setDraft(key, data);
    expect(store.draftCount).toBe(2);
    expect(store.getDraft('one')).toBeUndefined();
  });

  it('matches every named catalog entry and classifies internal/state/informational entries without HTTP-ifying them', () => {
    const source = readFileSync(sourcePath, 'utf8').split('## 3. Catalog')[1]!.split('## 4. Mapping')[0]!;
    const codes = [...new Set([...source.matchAll(/`([A-Z][A-Z_]+)`/g)].map((match) => match[1]))].sort();
    expect(Object.keys(ERROR_CATALOG).sort()).toEqual(codes);
    for (const [code, rule] of Object.entries(ERROR_CATALOG)) {
      const problem = mapProblem({ code, message: 'secret', detail: 'foreign-details', retryable: true });
      expect(problem.code).toBe(rule.channel === 'http' ? code : 'UNKNOWN');
      expect(JSON.stringify(problem)).not.toContain('secret');
      expect(JSON.stringify(problem)).not.toContain('foreign-details');
    }
  });

  it('uses safe unknown fallback, filtered correlation and allowlisted field names without reflecting server details', () => {
    expect(mapProblem({ code: 'NEW_CODE', message: '<script>secret</script>', detail: 'private', correlation_id: 'contains sensitive spaces' })).toEqual({
      code: 'UNKNOWN', title: 'The request could not be completed', guidance: 'Check the current request state before trying again. Use the support reference if needed.', recovery: 'none', cacheEffect: 'none', fieldErrors: {},
    });
    const validation = mapProblem({ code: 'VALIDATION_FAILED', correlation_id: 'fixture-correlation', fields: { amount: 'private details', foreignReference: 'private' } }, ['amount']);
    expect(validation.fieldErrors).toEqual({ amount: 'Check this field.' });
    expect(validation.supportCorrelationId).toBe('fixture-correlation');
    expect(mapProblem({ code: 'RESOURCE_NOT_FOUND' }).title).toBe(mapProblem({ code: 'TENANT_NOT_FOUND' }).title);
    expect(mapProblem({ code: 'FORBIDDEN' }).cacheEffect).toBe('remove-resource');
    expect(mapProblem({ code: 'SESSION_INVALID' }).cacheEffect).toBe('purge-authority');
    expect(mapProblem({ code: 'FEATURE_DISABLED' }).cacheEffect).toBe('invalidate-features');
  });
});

describe('frontend/06 invalidation-only realtime fixtures', () => {
  const event: RealtimeEnvelope = { event_id: 'fixture-event', event_type: 'withdrawal.payout_claimed', schema_version: 1, tenant_id: 42, resource_type: 'WITHDRAWAL', resource_id_ref: 'WD-fixture', resource_version: 2, occurred_at: '2026-09-09T00:00:00Z', payload: {} };
  it('dedupes, drops old/equal versions and coalesces bursts into only the newest invalidation', () => {
    const buffer = new RealtimeInvalidationBuffer();
    const generation = buffer.reset(42);
    expect(buffer.receive(generation, event, 1)).toBe(true);
    expect(buffer.receive(generation, event, 1)).toBe(false);
    expect(buffer.receive(generation, { ...event, event_id: 'older', resource_version: 1 }, 1)).toBe(false);
    expect(buffer.receive(generation, { ...event, event_id: 'newer', resource_version: 3 }, 1)).toBe(true);
    expect(buffer.drain()).toEqual([{ resourceType: 'WITHDRAWAL', publicReference: 'WD-fixture', version: 3 }]);
    expect(buffer.drain()).toEqual([]);
  });

  it('rejects unknown events, invalid envelope versions, foreign tenants and late prior-authority events', () => {
    const buffer = new RealtimeInvalidationBuffer();
    const generation = buffer.reset(42);
    expect(buffer.receive(generation, { ...event, event_type: 'new.event' }, 1)).toBe(false);
    expect(buffer.receive(generation, { ...event, resource_type: 'FLOAT_TRANSFER' }, 1)).toBe(false);
    expect(buffer.receive(generation, { ...event, schema_version: 99 }, 1)).toBe(false);
    expect(buffer.receive(generation, { ...event, tenant_id: 1 }, 1)).toBe(false);
    buffer.reset(42);
    expect(buffer.receive(generation, event, 1)).toBe(false);
    expect(buffer.drain()).toEqual([]);
  });

  it('treats statement v2 notices as invalidations only and requires reconciliation when the bounded buffer overflows', () => {
    const buffer = new RealtimeInvalidationBuffer(1);
    const generation = buffer.reset(42);
    buffer.receive(generation, event, 1);
    buffer.receive(generation, { ...event, event_id: 'statement', event_type: 'statement.revised', resource_type: 'STATEMENT', schema_version: 2, resource_id_ref: 'fixture-statement' }, 1);
    expect(buffer.requiresReconciliation).toBe(true);
    expect(buffer.drain()).toEqual([]);
    buffer.reconciled();
    expect(buffer.requiresReconciliation).toBe(false);
  });
});
