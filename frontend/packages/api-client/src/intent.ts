import { AuthorityStore, canonicalJson, immutableCopy, type AuthorityTicket, type JsonValue, type VersionSet } from './authority';

declare const intentKeyBrand: unique symbol;
export type IntentKey = string & { readonly [intentKeyBrand]: true };
export type IntentPhase = 'idle' | 'confirming' | 'in-flight' | 'checking-result' | 'mfa-required' | 'conflict' | 'terminal';
export type IntentSnapshot = Readonly<{
  phase: IntentPhase;
  outcome?: 'confirmed-success' | 'rejected' | 'cancelled';
  recovery?: 'uncertain' | 'processing';
  /** Internal diagnostic only; never place a key or version in product copy. */
  hasPendingKey: boolean;
}>;
export type ContractMutation = Readonly<{ idempotencyKey: IntentKey; payload: JsonValue; versions: VersionSet }>;
export type Submission = Readonly<{ request: ContractMutation; ticket: AuthorityTicket; attempt: symbol }>;

/** No network side effects. The owner supplies UUID creation and eventual verified response adapters. */
export class IntentController {
  #store: AuthorityStore;
  #mintKey: () => string;
  #unsubscribe: () => void;
  #phase: IntentPhase = 'idle';
  #outcome: IntentSnapshot['outcome'];
  #recovery: IntentSnapshot['recovery'];
  #payload: JsonValue | undefined;
  #key: IntentKey | undefined;
  #request: ContractMutation | undefined;
  #submission: Submission | undefined;
  #resourceKey: string | undefined;
  #disposed = false;

  constructor(store: AuthorityStore, mintKey: () => string = () => crypto.randomUUID()) {
    this.#store = store;
    this.#mintKey = mintKey;
    this.#unsubscribe = store.onPurge(() => this.#reset());
  }

  snapshot(): IntentSnapshot {
    return Object.freeze({ phase: this.#phase, hasPendingKey: !!this.#key, ...(this.#outcome ? { outcome: this.#outcome } : {}), ...(this.#recovery ? { recovery: this.#recovery } : {}) });
  }

  begin(payload: JsonValue): void {
    this.#assertActive();
    // An ambiguous command must be resolved or explicitly abandoned before a distinct intent begins.
    if (['in-flight', 'checking-result', 'mfa-required', 'conflict'].includes(this.#phase)) throw new Error('Resolve or cancel the existing intent first.');
    if (this.#phase === 'confirming' && this.#payload !== undefined && canonicalJson(payload) === canonicalJson(this.#payload)) return;
    this.#reset();
    this.#payload = immutableCopy(payload);
    this.#key = this.#newKey();
    this.#phase = 'confirming';
  }

  /** Initial submit reads current authority now, never mount-time versions. */
  submit(resourceKey: string): Submission {
    this.#assertActive();
    if (this.#phase !== 'confirming' || !this.#key || this.#payload === undefined) throw new Error('Confirm an intent before submitting.');
    const resource = this.#store.getResource(resourceKey);
    if (!this.#store.reachable || !resource || resource.stale) throw new Error('Refresh current authority before submitting.');
    this.#resourceKey = resourceKey;
    this.#request = immutableCopy({ idempotencyKey: this.#key, payload: this.#payload, versions: resource.versions });
    this.#store.removeDraft(resourceKey);
    return this.#dispatch();
  }

  uncertain(submission: Submission): boolean { return this.#settlePending(submission, 'checking-result', 'uncertain'); }
  processing(submission: Submission): boolean { return this.#settlePending(submission, 'checking-result', 'processing'); }
  requireMfa(submission: Submission): boolean { return this.#settlePending(submission, 'mfa-required'); }

  /** Explicit user retry only. A read/refresh path never invokes this method. */
  retryUnchanged(): Submission {
    this.#assertActive();
    if (this.#phase !== 'checking-result') throw new Error('No uncertain intent is available to retry.');
    return this.#dispatch();
  }

  /** Called only after a real adapter verifies step-up; this fixture does not authenticate. */
  continueMfa(): Submission {
    this.#assertActive();
    if (this.#phase !== 'mfa-required') throw new Error('No MFA continuation is pending.');
    return this.#dispatch();
  }

  conflict(submission: Submission): boolean {
    if (!this.#isPending(submission)) return false;
    if (this.#resourceKey) this.#store.invalidate(this.#resourceKey);
    this.#retire();
    this.#phase = 'conflict';
    return true;
  }

  /** A refreshed render is not confirmation. The UI calls this only on a new explicit confirmation. */
  confirmRefreshed(payload: JsonValue): void {
    this.#assertActive();
    if (this.#phase !== 'conflict' || !this.#resourceKey) throw new Error('No conflict is awaiting confirmation.');
    const current = this.#store.getResource(this.#resourceKey);
    if (!this.#store.reachable || !current || current.stale) throw new Error('Refetch before reconfirming.');
    this.#phase = 'idle';
    this.begin(payload);
  }

  reject(submission: Submission): boolean {
    if (!this.#isPending(submission)) return false;
    this.#finish('rejected');
    return true;
  }

  /** Never call for 2xx alone: an owning DTO adapter must verify the authoritative FINAL outcome. */
  confirmServerSuccess(submission: Submission, evidence: Readonly<{ source: 'server-final'; affectedResources: readonly string[] }>): boolean {
    if (evidence.source !== 'server-final' || !this.#isPending(submission)) return false;
    evidence.affectedResources.forEach((key) => this.#store.invalidate(key));
    this.#finish('confirmed-success');
    return true;
  }

  cancel(): void {
    if (this.#phase === 'in-flight') throw new Error('An in-flight command cannot be cancelled locally.');
    this.#finish('cancelled');
  }

  dispose(): void { this.#reset(); this.#unsubscribe(); this.#disposed = true; }

  #assertActive(): void {
    if (this.#disposed || !this.#store.identity) throw new Error('An active authority is required.');
  }

  #dispatch(): Submission {
    if (!this.#request || !this.#key || !this.#store.reachable) throw new Error('An unchanged request and reachable API are required.');
    // Preserve payload AND versions on a retry; changing either would change the server request hash.
    this.#submission = Object.freeze({ request: this.#request, ticket: this.#store.beginRead(), attempt: Symbol('attempt') });
    this.#phase = 'in-flight';
    this.#recovery = undefined;
    return this.#submission;
  }

  #isPending(submission: Submission): boolean {
    return this.#submission === submission && this.#store.isCurrent(submission.ticket) && ['in-flight', 'checking-result', 'mfa-required'].includes(this.#phase);
  }

  #settlePending(submission: Submission, phase: IntentPhase, recovery?: IntentSnapshot['recovery']): boolean {
    if (!this.#isPending(submission)) return false;
    this.#phase = phase;
    this.#recovery = recovery;
    return true;
  }

  #newKey(): IntentKey {
    const key = this.#mintKey();
    if (!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(key)) throw new Error('Intent keys must be UUID v4 values.');
    return key as IntentKey;
  }

  #retire(): void { this.#key = undefined; this.#request = undefined; this.#submission = undefined; this.#recovery = undefined; }
  #finish(outcome: NonNullable<IntentSnapshot['outcome']>): void { this.#retire(); this.#payload = undefined; this.#resourceKey = undefined; this.#phase = 'terminal'; this.#outcome = outcome; }
  #reset(): void { this.#retire(); this.#payload = undefined; this.#resourceKey = undefined; this.#outcome = undefined; this.#phase = 'idle'; }
}
