# Source guide — domains/20

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/20-REPORTING.md](../baseline-2.1.0/docs-engineering/domains/20-REPORTING.md). SHA-256: `33f1edf368e45d4eb8efe7458b2cd53f781674816026315f2cc7adedd9b25c2c`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E1.03](../../engineering/E01/E1.03/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E3.03](../../engineering/E03/E3.03/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E6.08](../../engineering/E06/E6.08/README.md), [E8.09](../../engineering/E08/E8.09/README.md), [E12.06](../../engineering/E12/E12.06/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E14.03](../../engineering/E14/E14.03/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [E14.06](../../engineering/E14/E14.06/README.md), [E14.07](../../engineering/E14/E14.07/README.md), [E15.01](../../engineering/E15/E15.01/README.md), [E16.03](../../engineering/E16/E16.03/README.md), [E16.04](../../engineering/E16/E16.04/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U11.05](../../ui/U11/U11.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC058-S001: Document preamble and metadata](#src058-s001)
- [SRC058-S002: DOMAINS 20 — REPORTING](#src058-s002)
- [SRC058-S003: Report catalog structure, basis labeling, source separation, projections, and exports](#src058-s003)
- [SRC058-S004: 1. Purpose](#src058-s004)
- [SRC058-S005: 2. Integrity rules (normative — every report obeys all)](#src058-s005)
- [SRC058-S006: 2.9 Time basis, admission barrier, and publication (CHG-0007)](#src058-s006)
- [SRC058-S007: 2.9.1 Writer contract and proven visibility](#src058-s007)
- [SRC058-S008: 2.9.2 Historical day windows and state](#src058-s008)
- [SRC058-S009: 2.9.3 Immutable contents and corrections](#src058-s009)
- [SRC058-S010: 2.9.4 Bounded complete capture and admission policy (CHG-0008; RW-001)](#src058-s010)
- [SRC058-S011: 3. Catalog structure](#src058-s011)
- [SRC058-S012: 4. Projections / read models](#src058-s012)
- [SRC058-S013: 5. Export pipeline](#src058-s013)
- [SRC058-S014: 6. Errors / Observability / Tests](#src058-s014)
- [SRC058-S015: 7. Dependencies](#src058-s015)
- [SRC058-S016: 8. SaaS business performance catalog (CHG-0007)](#src058-s016)
- [SRC058-S017: 9. New financial report dimensions](#src058-s017)
- [SRC058-S018: 8.1 Production population and source completeness](#src058-s018)

<a id="src058-s001"></a>

## SRC058-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/20
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src058-s002"></a>

## SRC058-S002 — DOMAINS 20 — REPORTING

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 20 — REPORTING

---

<a id="src058-s003"></a>

## SRC058-S003 — Report catalog structure, basis labeling, source separation, projections, and exports

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Report catalog structure, basis labeling, source separation, projections, and exports

**Classification:** NORMATIVE. Normative owner of reporting integrity rules and the export pipeline. Individual report definitions live in the catalog config; this document fixes what every report must obey.
**Source requirements:** Spec §23 (all), §15.5, §16.17.11, §38.1, §13 (basis), §35 (export audit); `domains/05 §7`, `domains/09 §8`, `domains/14 §3`.

---


---

<a id="src058-s004"></a>

## SRC058-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make every number defensible: which amount it counts, which sources it includes, which historical truth it read — and make exports as governed as the screens.


---

<a id="src058-s005"></a>

## SRC058-S005 — 2. Integrity rules (normative — every report obeys all)

Original source lines 22–32. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Integrity rules (normative — every report obeys all)

1. **Basis labeling:** every monetary report declares its amount basis (requested R vs confirmed C vs both) in metadata rendered on-screen and in export headers (`domains/08 §8`).
2. **Source separation:** routed-deposit reports cannot include manual deposits (structural, `domains/09 §8`); combined views UNION explicitly with a source column.
3. **Snapshot reads only:** historical classification reads snapshots — reason snapshots (`domains/11 §8`), account snapshots, hierarchy `effective_parent` (`domains/03 §4`), ranking `config_version` context. No report joins historical transactions to current config (Spec §38.1) — static query audit item.
4. **Obligation separation:** PendingReversals render separately from float. Show outstanding, recovered and written-off amounts as different measures (`domains/06`, `domains/30`); a write-off reduces the outstanding obligation only and never creates a ledger recovery or float.
5. **Staff-resolution marking:** `resolved_on_behalf`/`resolved_by_staff` are visible dimensions; staff-resolution reports are their own family (Spec §12.13).
6. **Masking:** reports render masked forms; unmasked exports don't exist (support/risk work through their gated screens, not exports).
7. **Tenant scoping:** everything through TenantContext; cross-tenant analytics are SaaS capability paths, not "reports."
8. **Money display:** decimal-string fidelity end-to-end including CSV/XLSX exports (no float round-tripping — export writers use string cells for money).


---

<a id="src058-s006"></a>

## SRC058-S006 — 2.9 Time basis, admission barrier, and publication (CHG-0007)

Original source lines 33–36. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2.9 Time basis, admission barrier, and publication (CHG-0007)

Every report declares its time basis: request `created_at` for demand/funnel views; recorded `finalized_at` for terminal financial views; ledger posting time for float movements. These are different measures. Provider event occurrence time is evidence, not permission to backdate a financial posting. Money and timestamp labels appear on screen, in exports, and in API metadata.


---

<a id="src058-s007"></a>

## SRC058-S007 — 2.9.1 Writer contract and proven visibility

Original source lines 37–50. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 2.9.1 Writer contract and proven visibility

`now()` is PostgreSQL transaction-start time, not commit time. Statement/idle timeouts do not bound the whole transaction. **No completeness decision may use `now() - G` or `midnight + G` as proof.** DEC-024 now uses the following admission barrier; a 60-second G may remain an operational target only.

1. Every transaction that changes ledger entries, terminal request data, canonical statement fields (including `provider_finality` and `resource_version`), control memo inputs or obligations acquires the shared transaction advisory gate `report-admission(tenant_id)` before all other advisory and row locks. The DB namespace/key function is shared by writers and closers. Web requests, callbacks, outbox/recovery jobs, admin corrections, Flow 23, transfers, write-offs, migration/backfill and break-glass writers are included. An import cannot bypass this by setting historical timestamps.
2. After admission and required row locks, a writer samples one `event_at = greatest(clock_timestamp(), report_closure_checkpoints.safe_through)` from the primary. The terminal transition and its finality-class ledger entry use this identical instant. New standalone ledger postings use the same rule. No writer may insert an event timestamp below the durable checkpoint. Existing immutable historical timestamps remain unchanged. A callback/retry chooses the current admission/event time, retaining provider occurrence time separately.
3. A closer starts a `READ COMMITTED` transaction and obtains the **exclusive** matching gate within the admission policy in §2.9.4. Acquisition proves preceding shared holders committed or aborted; new writers wait. The closer then chooses `H = greatest(clock_timestamp(), previous_safe_through)`. A **subsequent SQL statement**, with its fresh statement snapshot, copies the complete canonical content and control inputs for exactly one bounded scope in §2.9.4, selecting its declared time interval with an exclusive upper bound no later than H. It persists that capture and the monotone `safe_through` checkpoint atomically. The lock-acquisition statement's earlier snapshot is not reused. The capture includes scoped ordered rows, source versions and totals inputs; IDs alone are insufficient. The tenant checkpoint proves admission/visibility, not that every lineage, day or query has already been captured.
4. Capture commits before the gate releases. Serialization, hashing and artifact assembly continue from the committed capture, without holding financial accounts or the gate. Publication verifies capture completeness, row count, totals and digest; it atomically publishes one revision. An alternative repeatable-read implementation must acquire its snapshot *after* draining and prove this in tests; starting REPEATABLE READ and then waiting for the gate is prohibited.
5. A crash before capture commit rolls it back and leaves the previous horizon. A crash afterward resumes by capture ID; it never re-queries mutable source under that ID. Publication retries converge through uniqueness on scope/day/revision and one latest pointer. A failover uses only checkpoints and captures durably present on the promoted primary. Replica reads may serve already persisted artifacts, never establish closure or infer completeness from lag alone.

**Bootstrap and first capture:** tenant provisioning creates its checkpoint with `safe_through = -infinity`, generation 0 and latest_capture_id null before financial writes are enabled; this is an unproven sentinel and is never exposed as an API horizon. An absent checkpoint is an initialization error, not an implicit complete history. The first scheduled/on-demand request may establish the first finite horizon only through the same exclusive drain and complete bounded scoped capture. It does not copy or certify all tenant history. On migration, quiesce legacy writers, deploy and verify guarded paths, reconcile imported event/time histories, create historical day windows/publication records, and then capture historical scopes separately under §2.9.4; do not initialize the checkpoint to wall time or trust old closed flags. Other scopes remain uncaptured until individually proven, even after the tenant has a finite checkpoint. Missing historical evidence keeps affected days CLOSING.

The shared gate is a mandatory writer invariant: the shared financial entry point plus DB guard functions/triggers reject covered DML without the gate; runtime cannot disable those guards. The guard validates the actual current transaction's lock, not a client-set flag. Closure must be disabled during any unverified writer-path deployment. Prepared transactions are prohibited (`max_prepared_transactions=0` for this runtime); a discovered prepared writer or unguarded writer is an incident and prevents horizon advancement until reconciled. Multi-statement writers longer than G remain safe because the exclusive gate waits; they may delay publication, never yield a false FINAL. Timeouts bound operational disruption, not the proof (`database/01 §6/§10`).


---

<a id="src058-s008"></a>

## SRC058-S008 — 2.9.2 Historical day windows and state

Original source lines 51–62. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 2.9.2 Historical day windows and state

The reporting window is persisted from `tenant_settings_history` effective for that day, with timezone name, settings version, UTC `from` inclusive and `to` exclusive. Never resolve an old day through today's `tenants.timezone`. DST uses its actual 23/25-hour window. Timezone edits obey `domains/24 §4.2`; window continuity and unique day labels are validated before activation. Existing windows and previously admitted cap consumption are never rewritten.

| State | Meaning | Compatibility field |
|---|---|---|
| `OPEN` | Window has not ended; any served preview is provisional | `closed: false` |
| `CLOSING` | Window ended; awaiting a drained capture with `H >= window.to`, verification or publication | `closed: false` |
| `FINAL` | Complete canonical content published as an immutable revision | `closed: true` |

If a lock cannot drain, history is missing, a capture is incomplete, or count/digest checks fail, remain CLOSING with an operations alert and a safe status reason. Elapsed grace does not turn CLOSING into FINAL. Scheduled and on-demand generation use the identical protocol; duplicate work converges through DB uniqueness. Previews are captured snapshots with `snapshot_id` and bound pages, not mixtures of successive live reads. An unavailable preview returns empty rows with `preview_available:false`, never misleading zero totals; totals/digest are null until a capture exists.


---

<a id="src058-s009"></a>

## SRC058-S009 — 2.9.3 Immutable contents and corrections

Original source lines 63–72. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 2.9.3 Immutable contents and corrections

Persist **canonical serialized header and every projected row**, ordered deterministically, totals, schema/canonicalization version, digest, capture ID and scope (`tenant_id`, credential lineage where public, day, revision). Row IDs and `source_max_ledger_id` are audit aids only. Never reconstruct a published revision by joining its IDs to mutable source. The canonical allowlist excludes `provider_reversal_status` and all review/risk/staff/PII fields. Live status and webhook views may change after terminal state: a Flow-24 re-confirm can change `provider_finality: NONE → FINALIZED` and `resource_version`. That must not mutate an old revision or an existing feed snapshot.

Revision 1 is the first FINAL publication. A proven correction to a published projection creates revision N+1, with `supersedes_revision`, reason, timestamp and immutable notice; all prior content remains downloadable. An authorized reporting service publishes the replacement only after verifying source evidence and totals. For a confirmed post-terminal finality update the affected original finality day's scoped statement is automatically queued for a replacement; `finalized_at` does not move. Manual data-error corrections require independently approved evidence under `reports.statements.correct`, with no balance mutation from reporting. An OPEN publication record exists for each known lineage/day before its first capture (created on first terminal event or zero-day generation, and backfilled during migration). Any eligible post-terminal source update queues a correction request against that record even if no FINAL revision exists yet; its source version lets the capture mark only the changes it actually included. Capture and correction request carry the affected scope; a request arriving after a capture is retained for the next revision. No lost update between capture and publication is allowed.

`GET /v2/statement-notices` is the durable discovery path (`api/02 §8.3`); notifications are optional accelerators, never the only correction channel. Consumers deduplicate notices, fetch all pages of the specified revision, verify the digest, then **replace** the previous day's contribution atomically. They must not append both revisions or use a notice to credit/debit a player wallet. Later ledger adjustments retain their own posting day; corrections to a statement describe evidence, not a second financial posting.

Reconciliation verifies bytes/totals against stored captures and independently compares source versions. A valid later change produces a traced replacement, not a false assertion that live source must always equal the oldest artifact. Unexplained differences are M1 incidents. Retention preserves every issued revision and its notice together.


---

<a id="src058-s010"></a>

## SRC058-S010 — 2.9.4 Bounded complete capture and admission policy (CHG-0008; RW-001)

Original source lines 73–98. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 2.9.4 Bounded complete capture and admission policy (CHG-0008; RW-001)

**Capture unit.** A capture is a complete snapshot of one explicit scope, not an unbounded tenant-history copy and not a timestamp-only delta:

| Kind | Complete scope and inclusion rule |
|---|---|
| `PROVIDER_LINEAGE` | One tenant, credential lineage and stored historical day; all eligible rows in `[window.from, min(window.to,H))` on the declared finality basis. FINAL additionally requires `H >= window.to`. |
| `FLOAT_CONTROL` | One tenant and stored historical day; all inputs needed for its opening, movements, closing and memo lines at that day's cutoff, reconstructed from the evidence required by `domains/26 §5`. Current mutable balances or memo status at a later H do not substitute for historical evidence. |
| `FEED` | One tenant/credential lineage, normalized query, direction filter and `[query_from, min(requested_to,H))`; the complete result, including all pages, is pinned to one capture. API span/page limits do not limit total captured rows or prove that capture fits its budget. |

A narrower authenticated scope does not establish materialized coverage for a different lineage, filter or day. `safe_through` is a tenant admission floor; `report_captures` scope, range, source versions and complete contents establish that capture's coverage. A historical query must capture its entire requested scope or reuse a matching complete retained capture; its lower bound is never silently raised to the tenant's latest checkpoint. Verified empty coverage is a zero result; missing coverage is unavailable.

**Corrections and cutoffs.** Capture the current committed canonical values of every included source row under the gate, including eligible historical `provider_finality`, `updated_at` and `resource_version` changes. Their original `finalized_at` remains unchanged. Mark only correction requests whose source-change/version coverage and required approvals are demonstrably represented in the captured contents; changes after capture stay pending (§2.9.3). A later captured version does not authorize clearing unrelated or unapproved requests in bulk. A new-event scan alone cannot construct a replacement revision. The protocol proves time strictly **before H**. For an append-only source an auxiliary incremental scan between proven horizons would use `[previous_safe_through,H)`: equality at the old floor belongs to the new scan; equality at H belongs to a later capture. When H does not advance, that interval is empty. Such a scan is not the complete capture algorithm for mutable projections, control memo facts or a newly requested scope.

**Bound the work before admission.** Resolve scope, permission, normalized query and the versioned capture policy before attempting the exclusive gate. Use indexes and advisory estimates to reject or defer work unlikely to fit; an estimate is never completeness evidence. `infrastructure/12 §11` owns the proposed numeric budgets: `report_gate_writer_wait_p99_ms`, `report_capture_exclusive_hold_p99_ms`, `report_capture_cancel_deadline_target_ms`, `report_capture_acquire_timeout_ms`, `report_capture_attempt_interval_ms`, and required per-tier `report_capture_max_rows` / `report_capture_max_bytes`. Count all captured canonical rows and control-input payload in the documented byte-accounting basis; a small page is not a small capture. Enforce actual row/byte ceilings and the cancellation policy while copying, and verify complete row/count/ordinal coverage before commit. Exceeding a bound aborts the whole attempt; never publish a truncated capture, advance a checkpoint from partial work, or split a day into independently FINAL fragments. Initial, correction, preview, on-demand and migration captures use the same policy.

Prefer a nonblocking exclusive transaction-lock attempt; if a bounded queued acquisition is used, its entire wait is limited by `report_capture_acquire_timeout_ms`. On a miss, end the transaction and retry with jitter outside it. Coalesce matching requests and permit only one capture attempt per tenant at a time; apply the attempt interval after the previous attempt releases its gate, with fair scheduling across tenants and financial-writer headroom. Duplicate readers and retry storms cannot create back-to-back exclusive ownership that starves writers. Persistent contention/budget misses suspend further capture attempts for the affected tenant and alert operations; they never justify bypassing the gate.

The cancellation deadline is a **target requiring implementation and measured evidence**, not a proven maximum lock duration. Measure from exclusive acquisition through transaction completion, including copying, deferred checks and commit. Use an independently effective cancellation/watchdog mechanism for a multistatement or stalled closer, validated against the actual database/pooler; per-statement/idle timeouts alone do not bound the whole hold. Cancellation failure or observed release beyond the deadline is an incident: stop further captures for that tenant until investigated. An uncertain commit result is resolved by the stable capture ID on the primary before retry; never invent a rollback or reset a committed checkpoint. Any committed capture still requires correctness verification, and a deadline incident requires review before its publication resumes.

**Failure and enablement.** A size rejection uses the existing feed `VALIDATION_FAILED` response with safe range-narrowing guidance; transient admission/cancellation failure uses `SERVICE_UNAVAILABLE` plus `Retry-After` (`api/02`). Daily work remains CLOSING with an alert; an existing FINAL revision remains available while its correction is pending. Final canonicalization, hashing, export assembly and repeated downloads use committed contents outside the gate. Capture enablement and each scale-tier promotion require configured row/byte limits and measured largest-supported-day/feed tests satisfying both writer-wait and capture budgets under concurrent financial load. If an indivisible day cannot fit, that tier's final-publication support is not ready; reducing returned rows is not a remedy. These are proposed acceptance requirements, not runtime results.

**Bootstrap, reuse and retention.** Backfill separate complete historical scopes with release/cooldown between attempts, not all history under one gate. Outside-gate preparation may inspect or stage already immutable, verified evidence, but may not establish completeness or replace the authoritative scoped capture of mutable source. Opening/control values require their full retained historical basis; absent basis keeps the affected scope CLOSING. Reusing a capture requires exact scope/range compatibility and immutable contents, with source-version/correction checks before a new statement revision is published. Existing feed traversals remain pinned to their retained snapshot even when new source evidence arrives. Preserve every capture referenced by a published artifact for at least that artifact's lifetime; feed-only expiration never deletes shared publication evidence (`database/02 §5.19`).

A future base-plus-delta implementation requires a separately reviewed source-version/after-image and control-history protocol, explicit per-scope coverage, retained dependencies, correction approval/version handling, deterministic assembly, and bootstrap/crash/failover tests before use. This release does not imply those mechanisms exist or permit live batch reads outside the gate to stand in for them.


---

<a id="src058-s011"></a>

## SRC058-S011 — 3. Catalog structure

Original source lines 99–102. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Catalog structure

Config-defined reports: id, family (Operations / Financial / Funding / Performance / Risk / Staff-resolution / Corrections / **Provider reversals** / **Float control** / **Debt resolution** / **Float transfers** — the latter two follow `domains/30–31`; the preceding two added by CHG-0005: `domains/25 §4.5`, `domains/26 §4`; the Funding family gains request-level dimensions per `domains/29 §8`: request→entry linkage, review SLA, rejection reasons, proof coverage), source views, dimensions, measures (+basis), default ranges, permission (`reports.<id>.view` + family refinements where tenant configures), export-enabled flag. The catalog table drives both UI (`frontend/03`) and the export pipeline — adding a report is config+view work, engine untouched.


---

<a id="src058-s012"></a>

## SRC058-S012 — 4. Projections / read models

Original source lines 103–106. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Projections / read models

Heavy aggregates precompute via scheduled projectors (`backend/05 §7`) into read-model tables (tenant-keyed, rebuildable from source — projections are disposable caches, never truth); projector lag is surfaced on affected reports ("data as of …"); live-operational numbers (Health, dashboards) come from targeted indexed queries, not the projection pipeline. Read models rebuild idempotently; drift vs source is a reconciliation-class check for the financial families.


---

<a id="src058-s013"></a>

## SRC058-S013 — 5. Export pipeline

Original source lines 107–110. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Export pipeline

`POST export` (permission `reports.<id>.export`, audited with parameters) → async job → artifact in tenant-prefixed private storage (`security/04 §3.5/§3.9`) → notification + download with re-auth; formats CSV/XLSX (money as strings, §2.8); size/row caps with range-narrowing guidance; retention window on artifacts (config; purge job); export logs are part of the audit surface (who exported what range of what).


---

<a id="src058-s014"></a>

## SRC058-S014 — 6. Errors / Observability / Tests

Original source lines 111–114. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Errors / Observability / Tests

Catalog/permission errors standard; projector-lag and rebuild metrics; export funnel metrics. Tests: per-rule fixtures for §2 (basis label presence scan, manual-leak structural test reused from `domains/09 §16`, snapshot-only static audit, obligation-netting negative test, string-money export round-trip); projector rebuild equality; export authz+audit+scoping matrix. Acceptance: every catalog report passes the §2 battery generated per report; `frontend/03` renders basis labels from metadata (no hardcoding).


---

<a id="src058-s015"></a>

## SRC058-S015 — 7. Dependencies

Original source lines 115–119. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`database/02 §8` (retention), `backend/05/07`, `domains/03/05/06/08/09/11/14`, `security/04`, `frontend/03`, `operations/03` (financial read-model drift checks).



---

<a id="src058-s016"></a>

## SRC058-S016 — 8. SaaS business performance catalog (CHG-0007)

Original source lines 120–141. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. SaaS business performance catalog (CHG-0007)

Extend the existing SaaS dashboard (`frontend/04`) and health pages; tenant transaction reports remain scoped. All metrics return `metric_id`, labeled basis/window, `currency` where relevant, `value`, `availability: AVAILABLE | STALE | NOT_CONFIGURED | UNAVAILABLE`, `as_of`, source and safe reason. No cross-currency totals. NOT_CONFIGURED/UNAVAILABLE have `value:null`; a proven zero with complete source is AVAILABLE. STALE carries the last verified value and as-of instant. Cross-tenant paths require audited SaaSContext; operational reads require `saas.business_metrics.view` plus `cross_tenant.health`, commercial reads require `saas.commercial_metrics.view` plus `cross_tenant.business_metrics` (`api/03`, `security/13`). No tenant role inherits these capabilities.

| Metric ID | Exact basis and source | Refresh / dependency |
|---|---|---|
| `onboarded_tenant_count` | Qualifying production tenants (scope rule below) with recorded first lifecycle transition to ACTIVE at or before as-of; includes subsequently inactive qualifying tenants | Hourly; tenant lifecycle history |
| `active_tenant_count` | Distinct qualifying production tenants with >=1 player deposit/withdrawal request from a PRODUCTION integration created in `[from,to)`; **activity**, not lifecycle ACTIVE | Hourly; request creation source |
| `transaction_count` / `requested_amount` | PRODUCTION-integration requests created in window by direction, including cancelled/failed; amount R; manual deposits separate source | Hourly; request source, currency-specific |
| `finalized_count` / `confirmed_amount` | Finalized rows in window, public outcome; C for deposits; withdrawal amounts split by provider-finalized/unfinalized; latest verified statement revisions | After checkpoint/publication, labeled finality basis |
| `last_activity_at` | Most recent PRODUCTION-integration player-request creation by tenant; null with reason NO_ACTIVITY for a complete empty source | At most 15 minutes; activity feed |
| `tenant_health` | Existing integration/callback/queue/frozen-work health dimensions; no invented numeric health score | Existing health collection; link `operations/02` |
| `billed_fees` | Issued fee invoice amounts minus issued credit notes in invoice-issue window; exclude draft/void invoices, distinguish tax from fee revenue | Daily after billing source; DEC-027 dependency |
| `collected_payments` | Posted payment receipts less refunds by receipt/refund posting date; money actually received, not invoice issuance | Daily after payment source; allocation trace |
| `outstanding_invoices` | As-of issued invoice obligations minus allocated receipts/credits; nonnegative remainder by currency | Daily billing + receipt allocation source |
| `overdue_invoices` | Subset of outstanding amount whose due instant is before as-of; no guessed due dates | Daily; approved billing terms |
| `mrr` | As-of contracted recurring net fees normalized to month (annual/12); active service contracts only, exclude usage/one-time fees/tax; nonpayment alone does not silently cancel a contract | Daily; approved recurring pricing + contract lifecycle |

DEC-027 leaves pricing/billing ownership unresolved; commercial shapes are specified but display NOT_CONFIGURED until verified sources and commercial rules exist. This change does not implement invoicing, collections or automatic charging. Transaction volume and agent float are not SaaS revenue. Trend comparisons use equal, explicitly bounded periods and show the source's freshness. Rebuilds reconcile to underlying records; formula/config versions are retained for previously exported measures.

**Example:** five 2,000-birr withdrawals created Monday, four finalized Tuesday and one cancelled Tuesday: Monday demand is 10,000 birr; Tuesday confirmed amount is 8,000 birr. Neither is LalaPay revenue. With no billing source, commercial cards show “Not configured.” An invoice for 1,000 birr with 600 collected shows billed 1,000, collected 600 and outstanding 400 for the applicable date bases; overdue applies only after its due date. A 12,000 annual recurring fee gives 1,000 MRR; a 2,000 setup fee gives no MRR.


---

<a id="src058-s017"></a>

## SRC058-S017 — 9. New financial report dimensions

Original source lines 142–145. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. New financial report dimensions

Debt-resolution reports (`domains/30`) show recovered vs written-off and remaining obligations, decision evidence, approvers, age and post-write-off case links, never write-off as ledger recovery. Transfer reports (`domains/31`) show parent debit and child credit under one transfer reference, equal gross amount, resulting balances and any separate Flow-23 recovery. Tenant transfer-in minus transfer-out is zero; transfer gross volume is neither new funding nor revenue. Permissions and masking apply to both report families.


---

<a id="src058-s018"></a>

## SRC058-S018 — 8.1 Production population and source completeness

Original source lines 146–150. Mapping: document-level fallback. Review queue: E1.03, E2.07, E3.03, E3.09, E6.08, E8.09, E12.06, E13.05, E14.01, E14.02, E14.03, E14.05, E14.06, E14.07, E15.01, E16.03, E16.04, U8.02, U11.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U17.02, U18.01, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.1 Production population and source completeness

For §8 operational metrics, scope is the production deployment and integrations whose immutable `environment=PRODUCTION`. A qualifying tenant has at least one recorded certified production integration at or before as-of (integration/audit history), even if that integration or tenant is now disabled. SANDBOX integration transactions never enter production activity, count or amount measures, including for a tenant that also has production integrations. Synthetic fixtures belong in local/CI/staging or SANDBOX integrations; there is no invented `tenants.is_test` field. If test traffic has been mislabeled PRODUCTION, record and approve an explicit versioned exclusion mapping before publishing the affected metric; incomplete classification/history yields UNAVAILABLE with coverage/reason, not silent omission or fabricated zero. Changes to a mapping retain the prior version for exported results.

Onboarded count requires proven onboarding/lifecycle history; do not infer a missing first ACTIVE event from today's status. Every production measure includes the applied environment/exclusion mapping version in its source metadata. Mixed SANDBOX/PRODUCTION fixtures and missing historical classification are required acceptance cases.
