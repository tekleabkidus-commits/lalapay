/** Contract-only memory stores. No credential, storage, HTTP, or authorization client. */
export type AppSurface = 'agent-portal' | 'backoffice' | 'saas-admin' | 'iframe-checkout';
export type JsonValue = null | boolean | number | string | readonly JsonValue[] | { readonly [key: string]: JsonValue };
export type VersionSet = Readonly<Record<string, number>>;
/** Scale validation belongs to the ratified currency/DTO adapter; no amount conversion is performed here. */
export type MoneyWire = Readonly<{ amount: string; currency: string }>;
export type AuthorityIdentity = Readonly<{ tenant: string; subject: string; sessionInstance: string }>;
export type AuthorityTicket = Readonly<{ generation: symbol }>;
export type ResourceEntry<T extends JsonValue = JsonValue> = Readonly<{
  data: T;
  versions: VersionSet;
  fetchedAt: string;
  stale: boolean;
}>;

/** Own the value; freezing a caller's object would leave nested mutable aliases. */
export function immutableCopy<T>(value: T): Readonly<T> {
  const copy: T = structuredClone(value);
  const freeze = (item: unknown): void => {
    if (item !== null && typeof item === 'object') {
      Object.values(item).forEach(freeze);
      Object.freeze(item);
    }
  };
  freeze(copy);
  return copy;
}

/** Local equality only, never the server's canonical request hash. */
export function canonicalJson(value: JsonValue): string {
  if (value === null || typeof value !== 'object') return JSON.stringify(value);
  if (Array.isArray(value)) return `[${value.map(canonicalJson).join(',')}]`;
  const record = value as Readonly<Record<string, JsonValue>>;
  return `{${Object.keys(record).sort().map((key) => `${JSON.stringify(key)}:${canonicalJson(record[key]!)}`).join(',')}}`;
}

export function assertVersions(versions: VersionSet): void {
  if (!Object.keys(versions).length || Object.values(versions).some((version) => !Number.isSafeInteger(version) || version < 0)) {
    throw new Error('A ratified nonempty version projection is required.');
  }
}

/** One instance per app; identities are in-memory labels, never session credentials. */
export class AuthorityStore {
  readonly surface: AppSurface;
  readonly capacity: number;
  #generation = Symbol('unauthenticated');
  #identity: AuthorityIdentity | undefined;
  #resources = new Map<string, ResourceEntry>();
  #drafts = new Map<string, JsonValue>();
  #purges = new Set<() => void>();
  #reachable = false;

  constructor(surface: AppSurface, capacity = 100) {
    if (!Number.isSafeInteger(capacity) || capacity < 1) throw new Error('Memory capacity must be a positive integer.');
    this.surface = surface;
    this.capacity = capacity;
  }

  get identity(): AuthorityIdentity | undefined { return this.#identity; }
  get reachable(): boolean { return this.#reachable; }
  get resourceCount(): number { return this.#resources.size; }
  get draftCount(): number { return this.#drafts.size; }

  switchAuthority(identity: AuthorityIdentity): void {
    if (Object.values(identity).some((value) => !value.trim())) throw new Error('Authority identity is incomplete.');
    this.clearAuthority();
    this.#identity = immutableCopy(identity);
  }

  clearAuthority(): void {
    this.#generation = Symbol('authority generation');
    this.#identity = undefined;
    this.#reachable = false;
    this.#resources.clear();
    this.#drafts.clear();
    this.#purges.forEach((purge) => purge());
  }

  onPurge(purge: () => void): () => void {
    this.#purges.add(purge);
    return () => { this.#purges.delete(purge); };
  }

  beginRead(): AuthorityTicket {
    if (!this.#identity) throw new Error('Authority must be established before reading.');
    return Object.freeze({ generation: this.#generation });
  }

  isCurrent(ticket: AuthorityTicket): boolean { return !!this.#identity && ticket.generation === this.#generation; }

  /** The adapter passes a ticket captured before starting the read. Old replies cannot resurrect data. */
  acceptResource<T extends JsonValue>(ticket: AuthorityTicket, key: string, entry: Omit<ResourceEntry<T>, 'stale'>): boolean {
    if (!this.isCurrent(ticket)) return false;
    assertVersions(entry.versions);
    const previous = this.#resources.get(key);
    if (previous && Object.entries(previous.versions).some(([name, version]) => (entry.versions[name] ?? -1) < version)) return false;
    this.#resources.delete(key);
    this.#resources.set(key, immutableCopy({ ...entry, stale: false }));
    this.#bound(this.#resources);
    this.#reachable = true;
    return true;
  }

  getResource<T extends JsonValue = JsonValue>(key: string): ResourceEntry<T> | undefined {
    const entry = this.#resources.get(key);
    if (entry) { this.#resources.delete(key); this.#resources.set(key, entry); }
    return entry as ResourceEntry<T> | undefined;
  }

  invalidate(key: string): void {
    const entry = this.#resources.get(key);
    if (entry) this.#resources.set(key, Object.freeze({ ...entry, stale: true }));
  }

  removeResource(key: string): void { this.#resources.delete(key); }

  markApiUnreachable(ticket: AuthorityTicket): void {
    if (!this.isCurrent(ticket)) return;
    this.#reachable = false;
    this.#resources.forEach((_entry, key) => this.invalidate(key));
  }

  setDraft(key: string, value: JsonValue): void {
    if (!this.#identity) throw new Error('Authority must be established before drafting.');
    this.#drafts.delete(key);
    this.#drafts.set(key, immutableCopy(value));
    this.#bound(this.#drafts);
  }

  getDraft(key: string): JsonValue | undefined {
    const draft = this.#drafts.get(key);
    if (draft !== undefined) { this.#drafts.delete(key); this.#drafts.set(key, draft); }
    return draft;
  }

  removeDraft(key: string): void { this.#drafts.delete(key); }

  #bound<T>(map: Map<string, T>): void {
    while (map.size > this.capacity) map.delete(map.keys().next().value!);
  }
}
