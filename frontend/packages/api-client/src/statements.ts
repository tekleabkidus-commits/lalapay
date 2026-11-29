import { AuthorityStore, immutableCopy, type AuthorityTicket, type JsonValue } from './authority';

/** Local cache identity, not an invented wire DTO or a cursor decoder. */
export type StatementIdentity = Readonly<{ tenant: string; lineage: string; day: string; reportKind: string; revision: number; cursor: string | null }>;
export type StatementScope = Omit<StatementIdentity, 'revision' | 'cursor'>;
export type RevisionNotice = Readonly<{ noticeReference: string; revision: number; correctionNotice: string }>;
export type MetricEnvelope = Readonly<{ value: string | null; availability: 'available' | 'unavailable' | 'stale' }>;
const scopeKey = (scope: StatementScope): string => JSON.stringify([scope.tenant, scope.lineage, scope.day, scope.reportKind]);
const artifactKey = (identity: StatementIdentity): string => JSON.stringify([scopeKey(identity), identity.revision, identity.cursor]);

/** Pinned artifacts and latest notices use independent maps. No method patches a stored artifact. */
export class ImmutableStatementCache {
  #store: AuthorityStore;
  #artifacts = new Map<string, JsonValue>();
  #notices = new Map<string, Readonly<RevisionNotice>>();
  #unsubscribe: () => void;
  #disposed = false;
  constructor(store: AuthorityStore) {
    this.#store = store;
    this.#unsubscribe = store.onPurge(() => { this.#artifacts.clear(); this.#notices.clear(); });
  }

  acceptArtifact(ticket: AuthorityTicket, identity: StatementIdentity, payload: JsonValue): boolean {
    if (!this.#valid(ticket, identity) || !Number.isSafeInteger(identity.revision) || identity.revision < 1) return false;
    const key = artifactKey(identity);
    if (this.#artifacts.has(key)) return false; // Refetching cannot replace an immutable revision page.
    this.#artifacts.set(key, immutableCopy(payload));
    this.#bound(this.#artifacts);
    return true;
  }

  getArtifact(identity: StatementIdentity): JsonValue | undefined {
    if (this.#disposed || identity.tenant !== this.#store.identity?.tenant) return undefined;
    const key = artifactKey(identity);
    const value = this.#artifacts.get(key);
    if (value !== undefined) { this.#artifacts.delete(key); this.#artifacts.set(key, value); }
    return value;
  }

  acceptNotice(ticket: AuthorityTicket, scope: StatementScope, notice: RevisionNotice): boolean {
    if (!this.#valid(ticket, scope) || !Number.isSafeInteger(notice.revision) || notice.revision < 2) return false;
    const previous = this.#notices.get(scopeKey(scope));
    if (previous && previous.revision >= notice.revision) return false;
    this.#notices.delete(scopeKey(scope));
    this.#notices.set(scopeKey(scope), immutableCopy(notice));
    this.#bound(this.#notices);
    return true;
  }

  getNotice(scope: StatementScope): Readonly<RevisionNotice> | undefined {
    if (this.#disposed || scope.tenant !== this.#store.identity?.tenant) return undefined;
    const key = scopeKey(scope);
    const notice = this.#notices.get(key);
    if (notice !== undefined) {
      this.#notices.delete(key);
      this.#notices.set(key, notice);
    }
    return notice;
  }

  invalidateNotice(scope: StatementScope): void { this.#notices.delete(scopeKey(scope)); }
  dispose(): void { this.#artifacts.clear(); this.#notices.clear(); this.#unsubscribe(); this.#disposed = true; }

  #valid(ticket: AuthorityTicket, scope: StatementScope): boolean {
    return !this.#disposed && this.#store.isCurrent(ticket) && scope.tenant === this.#store.identity?.tenant;
  }
  #bound<T>(map: Map<string, T>): void {
    while (map.size > this.#store.capacity) map.delete(map.keys().next().value!);
  }
}
