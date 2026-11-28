# Source guide — database/01

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md](../baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md). SHA-256: `f7eb608231b9956df77d083993faad2c77dbdccbe2dbd54683b16e5660cc684f`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.04](../../engineering/E00/E0.04/README.md), [E1.03](../../engineering/E01/E1.03/README.md), [E3.03](../../engineering/E03/E3.03/README.md), [E4.03](../../engineering/E04/E4.03/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E16.03](../../engineering/E16/E16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC028-S001: Document preamble and metadata](#src028-s001)
- [SRC028-S002: DATABASE 01 — POSTGRESQL ARCHITECTURE](#src028-s002)
- [SRC028-S003: The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority](#src028-s003)
- [SRC028-S004: 1. Purpose](#src028-s004)
- [SRC028-S005: 2. Scope / Non-goals](#src028-s005)
- [SRC028-S006: 3. PostgreSQL as sole financial authority](#src028-s006)
- [SRC028-S007: 4. Database roles](#src028-s007)
- [SRC028-S008: 5. Transaction isolation](#src028-s008)
- [SRC028-S009: 6. Timeout classes](#src028-s009)
- [SRC028-S010: 7. Extensions](#src028-s010)
- [SRC028-S011: 8. Connections and pooling](#src028-s011)
- [SRC028-S012: 9. Logical layout](#src028-s012)
- [SRC028-S013: 10. Time authority and closure admission](#src028-s013)
- [SRC028-S014: 11. Concurrency](#src028-s014)
- [SRC028-S015: 12. Security](#src028-s015)
- [SRC028-S016: 13. Observability](#src028-s016)
- [SRC028-S017: 14. Edge cases / failure modes](#src028-s017)
- [SRC028-S018: 15. Tests / acceptance criteria](#src028-s018)
- [SRC028-S019: 16. Open decisions](#src028-s019)
- [SRC028-S020: 17. Dependencies / implementation notes](#src028-s020)

<a id="src028-s001"></a>

## SRC028-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/01
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src028-s002"></a>

## SRC028-S002 — DATABASE 01 — POSTGRESQL ARCHITECTURE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 01 — POSTGRESQL ARCHITECTURE

---

<a id="src028-s003"></a>

## SRC028-S003 — The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority

**Classification:** NORMATIVE for database-platform configuration (roles, isolation level, timeout classes, extension set, connection discipline). Physical table design is owned by `database/02–03`; infrastructure provisioning by `infrastructure/04`.
**Source requirements:** Spec §29.4 (PostgreSQL authoritative), §29.12, §29.14 (connection protections), §37.10 (time authority), §37A.5, §48.1.
**Depends on:** `backend/04`, `database/02`, `database/03`, `database/11`, `infrastructure/04`.

---


---

<a id="src028-s004"></a>

## SRC028-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define the PostgreSQL-level decisions that every schema and every flow silently assumes: which isolation level financial code runs at, what timeout envelope protects the lock discipline, which roles exist and what they may do, which extensions are permitted, and how connections are managed under Laravel Cloud.


---

<a id="src028-s005"></a>

## SRC028-S005 — 2. Scope / Non-goals

Original source lines 23–26. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: database roles/grants philosophy, transaction isolation, timeout classes, extensions, connection/pooling discipline, logical database layout, time authority. Not in scope: instance sizing, HA/replicas, backup mechanics (`infrastructure/04`, `infrastructure/09`), table design (`database/02–03`), migration procedure (`database/11`).


---

<a id="src028-s006"></a>

## SRC028-S006 — 3. PostgreSQL as sole financial authority

Original source lines 27–33. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. PostgreSQL as sole financial authority

*Source requirement: Spec §29.4.* Restated once because every platform decision below serves it: financial truth is established only by committed PostgreSQL transactions using the pattern in `backend/04 §4`. Redis, queues, realtime, and application memory are helpers. Consequences at the platform level:

1. Financial correctness must survive on a **single-writer primary**; replicas are read-only conveniences (reporting, exports), never consulted inside financial flows.
2. Any managed-platform feature that could reorder, retry, or split a transaction (external poolers in statement mode, auto-failover mid-transaction) must be configured so that a financial transaction either commits atomically on the primary or fails visibly.


---

<a id="src028-s007"></a>

## SRC028-S007 — 4. Database roles

Original source lines 34–46. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Database roles

*Owner of the grant matrix: `database/02 §9`; this section fixes the role architecture.*

| Role | Used by | May | May not |
|---|---|---|---|
| `app_rw` | web + worker runtime | INSERT/SELECT/UPDATE per-table grants | UPDATE/DELETE append-only tables; DELETE financial/soft-delete tables; any DDL |
| `app_migrate` | migration pipeline only | DDL, grants | run application traffic |
| `app_ro` | reporting/read replicas, exports | SELECT on granted tables/views | any write |
| (superuser/admin) | platform provisioning, break-glass | — | routine use; every session audited |

Rules: runtime code never connects as a DDL-capable role; break-glass access follows `security/09`/`operations/11` (recorded, time-boxed, reviewed). The `forbid_mutation` trigger set (`database/03 §4.1`) backstops role drift.


---

<a id="src028-s008"></a>

## SRC028-S008 — 5. Transaction isolation

Original source lines 47–58. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Transaction isolation

**Financial flows run at `READ COMMITTED` with explicit row locking** — not `SERIALIZABLE`.

Rationale: the correctness model of `backend/04` is *pessimistic and explicit* — canonical lock order, `SELECT … FOR UPDATE` on the float account, CAS predicates, and unique constraints. Under that model, READ COMMITTED is sufficient and deterministic: every invariant is protected by a lock or a constraint, not by serialization-failure retries. SERIALIZABLE would add unpredictable serialization aborts on hot accounts without adding safety the locks don't already provide, and would tempt future code to rely on it instead of on the explicit discipline.

Consequences (normative):

1. No financial code may depend on repeatable reads across statements within a closure; re-read after lock acquisition is the rule (lock, then read the locked row's current values).
2. Aggregate reads that feed a financial decision (AVAILABLE sums) execute **after** the account lock is held (`backend/04 §6`), which is what makes READ COMMITTED safe here.
3. `SERIALIZABLE`/`REPEATABLE READ` may be used by reconciliation/reporting jobs for consistent snapshots (e.g., `REPEATABLE READ` for a full-replay pass); never mixed into mutation flows.


---

<a id="src028-s009"></a>

## SRC028-S009 — 6. Timeout classes

Original source lines 59–72. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Timeout classes

*Source requirement: Spec §29.14 connection protections.* Three named classes, applied per connection/session by the application:

| Class | `lock_timeout` | `statement_timeout` | `idle_in_transaction_session_timeout` | Used for |
|---|---|---|---|---|
| `financial` | short (≈2–5s) | short (≈10s) | short (≈10s) | all `backend/04` closures |
| `interactive` | short | moderate (≈30s) | moderate | normal API queries |
| `batch` | moderate | long (per job budget) | moderate | reconciliation, reports, backfills |

Rules: exact values are configuration (tuned in E16 load testing, recorded in `infrastructure/04`), but the *ordering* is fixed — financial closures are the tightest, because a stuck financial transaction holds the float-account serialization point. Lock-timeout expiry in a financial closure surfaces as a retryable pure-DB failure: retried only at the closure boundary with stable idempotency/ProviderOperation identities (Spec §29.14), never mid-closure. Batch jobs that scan financial tables must use keyset pagination so no single statement approaches its timeout.

**Capture admission controls (CHG-0008):** report closers additionally use `domains/20 §2.9.4`, with numeric budget ownership in `infrastructure/12 §11`. Prefer an exclusive transaction-level try-lock; a queued alternative has the separately bounded acquisition timeout. End a failed attempt's transaction before retry/backoff. Apply one-at-a-time tenant scheduling, the attempt interval after gate release and financial-writer headroom, so multiple callers cannot turn individually short captures into continuous writer exclusion. Enforce actual complete-scope row/byte limits. The exclusive-hold cancellation deadline includes all statements, deferred checks and commit; configure and test a watchdog/cancellation path effective even if the closer stalls. It is a proposed operational target, not a claim that PostgreSQL guarantees that release time. Per-statement/idle timeouts do not implement it. If cancellation or release misses the deadline, stop additional captures for the tenant, alert and investigate; do not treat the missed bound as proof of completeness or erase a possibly committed capture. Resolve uncertain commit by stable capture identity on the primary before retry. Oversized/incomplete attempts roll back without advancing the checkpoint; publication follows the scope's CLOSING/correction-pending behavior.


---

<a id="src028-s010"></a>

## SRC028-S010 — 7. Extensions

Original source lines 73–76. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Extensions

Permitted baseline: `pgcrypto` (gen_random_uuid), `pg_stat_statements` (query observability — `infrastructure/08`), `btree_gin`/`pg_trgm` only if a concrete lookup path in `database/10` justifies them. Prohibited without architecture review: anything executing external calls, untrusted procedural languages, and job schedulers inside the database (scheduling belongs to Laravel, `backend/06`). Every extension must be available on Laravel Cloud managed PostgreSQL — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for the availability list at implementation time.


---

<a id="src028-s011"></a>

## SRC028-S011 — 8. Connections and pooling

Original source lines 77–83. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Connections and pooling

1. **Budget per compute tier:** web and worker fleets have distinct connection budgets sized in `infrastructure/04`; financial worker queues get reserved headroom so a report storm cannot starve money flows.
2. **Pooling mode:** if an external pooler (pgbouncer-class, or a Laravel Cloud managed equivalent — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`) is used, financial connections require **session or transaction mode only**; statement mode is prohibited (breaks multi-statement transactions and `SET LOCAL` timeout application). Session-level settings (`timeout` classes) must be applied per-transaction (`SET LOCAL`) when transaction pooling is in effect.
3. **No long transactions:** statement and idle guards control their respective durations; neither proves a whole-transaction age bound. Apply a verified `transaction_timeout` where the deployed PostgreSQL version supports it, and monitor total age. Application code never holds a transaction across a provider call (`backend/04` phases).
4. Long-running read jobs (replay reconciliation) run against the replica where one exists, with `hot_standby_feedback`/staleness trade-offs documented in `infrastructure/04`.


---

<a id="src028-s012"></a>

## SRC028-S012 — 9. Logical layout

Original source lines 84–87. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Logical layout

One database, one primary schema (`public`) for V1. Tenant isolation is **row-level by design** (tenant keys + composite FKs + TenantContext, `security/04`) — not schema-per-tenant, not database-per-tenant: at target tenant counts, per-tenant DDL multiplies migration risk and defeats cross-tenant SaaS analytics through the audited escape hatch. Row-Level Security (RLS) policies are **not** relied on in V1 (application-layer TenantContext is the enforced control with its own test suite); RLS remains a candidate defense-in-depth addition, tracked as a technical option in `database/10 §8`, only if it can be added without doubling the authorization test matrix.


---

<a id="src028-s013"></a>

## SRC028-S013 — 10. Time authority and closure admission

Original source lines 88–103. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Time authority and closure admission

`TIMESTAMPTZ` and the PostgreSQL primary clock are authoritative. `now()` is transaction-start time; `statement_timestamp()` is statement-start; `clock_timestamp()` samples current DB time. Financial event time is sampled **after admission and required locks** by `domains/20 §2.9.1`, once per finality transition, and copied to its ledger entry. Application time and provider occurrence time never backdate that posting. Tenant timezone determines cap/report windows through effective historical settings (`domains/24 §4`), while timestamps remain UTC.

Every covered writer acquires `pg_advisory_xact_lock_shared(report_admission_key(tenant_id))` before all other locks. The closer uses `pg_advisory_xact_lock` with the identical key, then executes its capture in a **subsequent READ COMMITTED statement**; this fresh snapshot sees all drained commits. The key function uses one registered namespace and deterministic tenant mapping, never separate application hashes. All protected DML has DB guards verifying the current transaction holds the correct lock; a client boolean or session setting is not proof. The migration role cannot modify sources while publication is enabled without the same protocol. No session advisory locks are used, making transaction pooling compatible.

The closer persists full captured content for one bounded scope and a monotone `safe_through` checkpoint atomically (`domains/20 §2.9.4`); writers sample `greatest(clock_timestamp(),safe_through)` after admission. Completeness applies to events **strictly before** that horizon. A timestamp equal to the horizon belongs to a subsequent capture. An append-only auxiliary scan between horizons therefore uses `[previous_safe_through,H)`; if H does not advance it has no new interval. This also prevents a clock regression from creating rows behind an already published cutoff. Clock jumps/monitor failure alert operations; do not publish a future day merely because of an unverified clock jump.

The checkpoint is tenant-wide admission evidence, not a per-lineage/day/query materialization cursor. One scope's completed capture cannot establish another scope's row coverage. Each historical query/day requires complete scoped contents, including eligible current source-version changes on old finalized rows, and control reports require historical cutoff evidence. A naive event-time delta cannot capture those changes. Bootstrap/backfill processes bounded complete scopes independently; a finite tenant checkpoint does not close uncaptured days. Preparation outside the gate cannot certify mutable-source completeness. Full-history copying under one exclusive gate and incremental source-journal reconstruction are not the approved capture algorithm; future alternatives need the reviewed coverage/change-history protocol required by `domains/20 §2.9.4`.

The 1.5.1 claim that §7 timeouts enforce G was incorrect (§7 is extensions). `statement_timeout` limits individual statements; `idle_in_transaction_session_timeout` limits idle periods. Several short statements can span more than G. Where supported, PostgreSQL `transaction_timeout` is additional protection for total transaction duration; verify the actual deployed version, effective role/session settings, pool behavior and retries. Do not assume a setting exists or is enabled. Prepared transactions bypass that timeout and are prohibited for the financial runtime (`max_prepared_transactions=0`, provisioning/config audit); any discovered prepared financial writer blocks closure pending investigation. **Timeout configuration is never the completeness proof.**

Crash/restart/recovery must reacquire the transaction gate and sample a fresh event time. A committed capture is resumed by its ID; an uncommitted capture and checkpoint roll back together. A fresh primary checkpoint is required after failover before advancing horizon. Closure failures leave statements CLOSING with an alert (`domains/20`), not FINAL after a fixed delay.

Official PostgreSQL references checked 2026-09-05: [client timeout settings](https://www.postgresql.org/docs/current/runtime-config-client.html), [transaction advisory locks](https://www.postgresql.org/docs/current/explicit-locking.html#ADVISORY-LOCKS), [current-time functions](https://www.postgresql.org/docs/current/functions-datetime.html#FUNCTIONS-DATETIME-CURRENT). The admission/capture protocol is LalaPay's design, requiring the acceptance evidence below; these references do not prove its implementation.


---

<a id="src028-s014"></a>

## SRC028-S014 — 11. Concurrency

Original source lines 104–107. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Concurrency

The admission gate precedes the canonical locks of `backend/04 §5`; the order within financial locks remains governed there. Platform-level supports: deadlock detection left at default (retries at closure boundaries handle residuals); `log_lock_waits = on` with threshold aligned to the `financial` lock_timeout so every near-miss is observable; hot-row mitigation options live in `database/10 §5` and never include weakening the account lock.


---

<a id="src028-s015"></a>

## SRC028-S015 — 12. Security

Original source lines 108–111. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Security

Least-privilege roles (§4); TLS-only connections; no database superuser in application configuration; SQL injection posture per Spec §37A.5 is application-owned (parameterized queries, DS-B17) — the database contributes least privilege so a hypothetical injection in a read path cannot mutate financial tables. Secrets for DB credentials live in the platform secret store (`security/09`).


---

<a id="src028-s016"></a>

## SRC028-S016 — 13. Observability

Original source lines 112–115. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Observability

`pg_stat_statements` scraped into the metrics pipeline; alerts on: lock-wait spikes on `agent_float_accounts`, transaction age > financial budget, connection-pool saturation per fleet, replication lag (if replica), bloat/vacuum health on high-churn tables (`database/10 §7`). Every financial closure carries the correlation ID in `application_name` for lock-forensics joinability where practical. Capture telemetry additionally records writer admission wait, closer acquisition wait, exclusive hold through release, captured rows/bytes, retries/coalescing, deadline cancellation outcome and per-scope backlog; alerts and proposed p99/deadline thresholds follow `infrastructure/12 §11`. Metrics and largest-scope load tests must demonstrate the target before enabling that tier; documentation values are not benchmark results.


---

<a id="src028-s017"></a>

## SRC028-S017 — 14. Edge cases / failure modes

Original source lines 116–119. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Edge cases / failure modes

Failover mid-closure: transaction aborts; retry at closure boundary is safe by idempotency design. Pooler restart: connections re-established; `SET LOCAL` discipline means no setting leakage. Replica lag during reports: reports label data-as-of; reconciliation replay always runs against the primary or a snapshot-consistent replica mode.


---

<a id="src028-s018"></a>

## SRC028-S018 — 15. Tests / acceptance criteria

Original source lines 120–125. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Tests / acceptance criteria

Role-grant tests (attempt forbidden ops per role — extends `database/02 §12`); timeout-class tests (financial closure exceeding lock_timeout fails and retries cleanly at boundary); pooling-mode conformance test in staging (multi-statement financial transaction integrity under the chosen pooler); isolation assumption test: AVAILABLE computed before vs after account lock under a concurrent writer proves why the after-lock read is required. Closure tests must include: a sequence of individually short statements exceeding G; writer waiting for admission across midnight; closer waiting on an existing writer then capturing its commit in a fresh snapshot; direct protected DML without gate rejected; every worker/recovery/import path covered; crash before/after capture commit; immutable capture reuse; prepared-transaction configuration rejection; clock regression; real deployed pooling/version settings. These are required scenarios, not claims of executed tests.

RW-001 coverage adds: rows exactly at previous_safe_through and H; H unchanged; first capture for lineage A followed by old-day/lineage B requests; post-terminal canonical change on an old finalized day; complete zero scope versus missing evidence; many bounded historical scopes without whole-history gate ownership; immutable feed pages during correction; actual row/byte overflow; multistatement closer cancellation, cancellation failure and uncertain commit; coalescing/retry pressure without writer starvation. At each intended tier, the largest supported day and normalized feed query under concurrent financial load must meet the proposed writer-admission and capture budgets in `infrastructure/12 §11`; otherwise capture enablement for that tier remains blocked. No fixture-only or documentation check substitutes for this runtime evidence.


---

<a id="src028-s019"></a>

## SRC028-S019 — 16. Open decisions

Original source lines 126–129. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Open decisions

None business-level. Technical: exact timeout values (E16), pooler selection/mode (pending Laravel Cloud verification), RLS defense-in-depth adoption (`database/10 §8`).


---

<a id="src028-s020"></a>

## SRC028-S020 — 17. Dependencies / implementation notes

Original source lines 130–132. Mapping: document-level fallback. Review queue: E0.04, E1.03, E3.03, E4.03, E14.02, E16.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Dependencies / implementation notes

This document's settings are applied via `infrastructure/04` provisioning + application bootstrap (`SET LOCAL` helpers in the shared DB layer); drift between this document and live settings is checked by a nightly config-audit job.
