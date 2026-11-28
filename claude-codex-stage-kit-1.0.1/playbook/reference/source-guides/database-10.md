# Source guide — database/10

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md](../baseline-2.1.0/docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md). SHA-256: `6573ef9249d00d335423b2f50fcd4e33df00cdc35b5fbe9f35c2bee9af8c0708`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E0.04](../../engineering/E00/E0.04/README.md), [E3.08](../../engineering/E03/E3.08/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC037-S001: Document preamble and metadata](#src037-s001)
- [SRC037-S002: DATABASE 10 — INDEXING, PARTITIONING & PERFORMANCE](#src037-s002)
- [SRC037-S003: The consolidated index register, partition thresholds and procedure, hot-row strategy, vacuum posture, and replica offloading](#src037-s003)
- [SRC037-S004: 1. Purpose](#src037-s004)
- [SRC037-S005: 2. Prime directive](#src037-s005)
- [SRC037-S006: 3. Indexing conventions](#src037-s006)
- [SRC037-S007: 4. Consolidated secondary-index register](#src037-s007)
- [SRC037-S008: 5. Hot-row strategy — `agent_float_accounts` and friends](#src037-s008)
- [SRC037-S009: 6. Partitioning](#src037-s009)
- [SRC037-S010: 7. Vacuum, bloat, and churn](#src037-s010)
- [SRC037-S011: 8. Read offloading & optional defenses](#src037-s011)
- [SRC037-S012: 9. Query budgets](#src037-s012)
- [SRC037-S013: 10. Observability](#src037-s013)
- [SRC037-S014: 11. Edge cases / failure modes](#src037-s014)
- [SRC037-S015: 12. Tests / acceptance criteria](#src037-s015)
- [SRC037-S016: 13. Open decisions](#src037-s016)
- [SRC037-S017: 14. Dependencies / implementation notes](#src037-s017)
- [SRC037-S018: 15. Release 2.0 secondary index register](#src037-s018)

<a id="src037-s001"></a>

## SRC037-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/10
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.1
---


---

<a id="src037-s002"></a>

## SRC037-S002 — DATABASE 10 — INDEXING, PARTITIONING & PERFORMANCE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 10 — INDEXING, PARTITIONING & PERFORMANCE

---

<a id="src037-s003"></a>

## SRC037-S003 — The consolidated index register, partition thresholds and procedure, hot-row strategy, vacuum posture, and replica offloading

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The consolidated index register, partition thresholds and procedure, hot-row strategy, vacuum posture, and replica offloading

**Classification:** NORMATIVE for the index register (§4), partition thresholds/procedure (§6), and the hot-row rules (§5). Per-table shapes remain owned by `database/02–03`; scaling capacity planning by `infrastructure/10`.
**Source requirements:** Spec §29.8, §29.15.7, §38 (tenant-leading indexes), §48.5; master prompt §11 (indexes/partitioning per table), §43.
**Depends on:** `database/01–03`, per-domain docs 04–09, `infrastructure/04`, `infrastructure/10`.

---


---

<a id="src037-s004"></a>

## SRC037-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

One authoritative register of every secondary index beyond those inlined in `database/02–03` DDL, the rules for adding more, the partitioning playbook, and the performance techniques that are permitted — and the ones that are prohibited because they would trade financial safety for throughput.


---

<a id="src037-s005"></a>

## SRC037-S005 — 2. Prime directive

Original source lines 23–26. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Prime directive

*Source requirement: Spec §29.8/§29.4.* Scaling never replaces financial serialization: the `agent_float_accounts` row lock, CAS guards, and uniqueness arbitration are load-bearing correctness, not tuning targets. Every technique below is evaluated as "does this preserve the locking semantics exactly?" — if not, it is rejected regardless of benchmark gain.


---

<a id="src037-s006"></a>

## SRC037-S006 — 3. Indexing conventions

Original source lines 27–34. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Indexing conventions

1. Tenant-leading composites on operational read paths (`(tenant_id, status, created_at)` family) — already in DDL.
2. Partial indexes for worker scans (small hot subsets of huge tables) — the platform's signature pattern; every worker scan must have one.
3. Uniqueness that encodes invariants is preferred over app checks wherever configuration-independent (`database/02 §7`).
4. Index additions on large tables: `CREATE INDEX CONCURRENTLY` via the pipeline (Spec §29.15.7); every new index states its consumer query in the migration description — indexes without named consumers are rejected in Migration-PR review (`implementation/04 §6`).
5. Removal follows the same evidence bar: unused-index reports (from `pg_stat_user_indexes`) reviewed quarterly; drops are CONTRACT-phase migrations.


---

<a id="src037-s007"></a>

## SRC037-S007 — 4. Consolidated secondary-index register

Original source lines 35–66. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Consolidated secondary-index register

Indexes referenced by docs 04–09 but not inlined in `database/02–03` DDL. This register is the normative list; migrations implement from here.

| # | Table | Index | Consumer |
|---|---|---|---|
| R1 | `deposit_assignments` | `ix (tenant_id, agent_id, assigned_at)` | agent deposit queue (`database/04 §6`) |
| R2 | `deposit_requests` | partial `ix (updated_at) WHERE status='PAYMENT_SUBMITTED'` | SLA monitor (Spec §12.11) |
| R3 | `withdrawal_assignments` | `ix (tenant_id, agent_id, revoked_at)` | agent withdrawal queue (`database/05 §7`) |
| R4 | `withdrawal_reason_snapshots` | `ix (tenant_id, created_at)`; `ix (code, created_at)` | cancellation/fraud analysis (`database/05 §7`) |
| R5 | `agent_hierarchy_history` | partial `ux (agent_id) WHERE effective_to IS NULL` | one-open-row invariant (`database/06 §4`) |
| R6 | `agent_payment_account_approvals` | partial `ix (tenant_id, created_at) WHERE status='PENDING'` | approval queue (`database/06 §10`) |
| R7 | `user_sessions` | `ix (user_realm, user_id, revoked_at)` | device list/revocation (`database/07 §8`) |
| R8 | `dual_approval_requests` | `ix (tenant_id, status, created_at)` | approval queues (`database/07 §8`) |
| R9 | `provider_operations` | `ix (integration_id, created_at)` | circuit evaluation (`database/08 §9`) |
| R10 | `webhook_deliveries` | partial `ix (next_retry_at) WHERE final_state='PENDING'` | retry worker (`database/08 §7`) |
| R11 | `checkout_sessions` | partial `ix (expires_at) WHERE status='ACTIVE'` | expiry sweep (`database/08 §9`) |
| R12 | `fraud_signals` | `ix (subject_type, subject_id, occurred_at)`; `ix (tenant_id, severity, occurred_at)` | dashboards (`database/09 §10`) |
| R13 | `player_pii_vault` | `ix (search_token)` | exact-match support lookup (`database/09 §10`) |
| R14 | `notification_deliveries` | `ix (agent_id, created_at)` | delivery troubleshooting (`database/09 §10`) |
| R15 | `external_transaction_refs` | *(exists in DDL: `ix_extref_lookup`)* | listed for completeness — support lookup |
| R16 | `agent_ranking_snapshots` | `ix (tenant_id, domain, agent_id, period_key DESC)` | latest-rank probe for routing weight (`database/06 §10`) |
| R17 | `deposit_assignments` | `ix (tenant_id, agent_id, cap_day)` (direct column on the assignment row — RV-004) | daily cap sums/counts under the account lock (`domains/24 §4.3/§6`) — CHG-0005/0006 |
| R18 | `withdrawal_assignments` | `ix (tenant_id, agent_id, cap_day)` (direct column; each assignment row carries its own day) | daily cap sums/counts incl. redirects (`domains/24 §5`) — CHG-0005/0006 |
| R19 | `manual_deposits` | `ix (tenant_id, agent_id, cap_day)` | manual-deposit daily caps (`domains/24 §5`, `domains/09 §5.3`) — CHG-0005 |
| R20 | `tenant_features` | partial `ix (tenant_id) WHERE enabled` | feature-gate resolution + coverage suite (`domains/28 §4`) — CHG-0005 |
| R21 | `deposit_requests`, `withdrawal_requests`; `checkout_sessions` entitlement join | Per-source `ix (tenant_id, integration_id, finalized_at, id) WHERE finalized_at IS NOT NULL`; session credential-lineage mapping indexed `(tenant_id,api_credential_id,id)` plus request `(tenant_id,checkout_session_id)` | Scoped capture source scan, then union ordered `(finalized_at,source_type,id)` (DEPOSIT before WITHDRAWAL); v2 pages use captured ordinal, not a live cross-table ID cursor. Lineage predicate joins immutable session credential lineage before capture; index alone does not prove completeness. |
| R22 | `float_funding_requests` | `ix (tenant_id, status, created_at)` | finance queue + SLA scan (`domains/29 §7`, `backend/05 §7`) — CHG-0005 |
| R23 | `emergency_controls` | partial `ix (tenant_id, status) WHERE status='ACTIVE'` | gate read at session/creation/routing entry (`domains/23 §3`) — CHG-0005 |

Rule: a new worker/report path added by any future PR registers its index here in the same PR (docs-lint checks migration↔register agreement).


---

<a id="src037-s008"></a>

## SRC037-S008 — 5. Hot-row strategy — `agent_float_accounts` and friends

Original source lines 67–79. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Hot-row strategy — `agent_float_accounts` and friends

The float-account row is the intended serialization point (`database/03 §3`). Permitted mitigations, in escalation order:

1. **Shorten the critical section** (always first): everything not requiring the lock moves outside the closure per `backend/04` phases; AVAILABLE sums use the partial-index index-only scans (`database/03 §5`).
2. **Denormalized active totals** (`active_exposure_total`/`active_hold_total` on the account, maintained in the same locked statements, reconciliation-cross-checked) — the optional optimization pre-declared in `database/03 §5`; enable only on measured contention.
3. **Queue-level admission shaping:** per-agent routing concurrency caps (already product behavior, Spec §17.5–17.6) naturally bound lock pressure; tune caps before touching the database.
4. **Timeout tuning within the `financial` class ordering** (`database/01 §6`).

Prohibited: lock splitting/sharding a single agent's balance, optimistic-only balance updates, moving AVAILABLE math to Redis, dirty-read shortcuts, UNLOGGED anything financial, and relaxing to any scheme where two concurrent debits can both pass validation. Contention beyond mitigation is a capacity signal (`infrastructure/10`), not a correctness redesign trigger.

Other hot spots and their reliefs: `outbox_messages` (SKIP LOCKED polling + prompt purge keeps the pending set tiny); `external_transaction_refs` (insert-only arbitration — no lock waits by design); presence writes (kept out of PostgreSQL entirely, `domains/13`); sequence-heavy inserts (identity columns, no serial bottlenecks beyond normal WAL).


---

<a id="src037-s009"></a>

## SRC037-S009 — 6. Partitioning

Original source lines 80–102. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Partitioning

**Prepared vs enabled** (`database/02 §3.11, §8`): keys are chosen now; conversion happens when thresholds hit.

**Thresholds (defaults; capacity review may tighten):** convert a prepared table when *any* of — table > 100 GB; monthly growth such that 12-month projection > 250 GB; worker/report scans demonstrably degraded by dead-tuple or index height despite tuning. `api_logs` converts at launch regardless (known very-high-volume + short retention: partition-drop is the purge mechanism).

**Procedure** (per `database/11` discipline):

```text
1. EXPAND: create partitioned parent + first partitions alongside legacy table
2. Dual-write window (app writes both) OR cutover-by-rename during a
   maintenance-safe window — chosen per table's write pattern
3. Backfill historical rows into partitions (batched, resumable)
4. Verify counts/checksums per range; switch reads
5. CONTRACT: retire legacy table after the tolerance window
```

Financial permanent tables (`ledger`, transaction tables) prefer the rename-cutover with verification because dual-write on append-only financial tables adds risk for no benefit; log-class tables (api_logs, deliveries, signals) can convert live with dual-write.

**Partition management:** monthly/yearly RANGE per the `database/02 §8` register; a scheduler job (`backend/06`) pre-creates future partitions (missing-partition inserts are a P1 alert, not a runtime surprise) and drops expired log-class partitions per retention (ODR §50.8 values).

**Partition keys vs uniqueness:** PostgreSQL requires partition keys inside unique constraints — the invariant uniques (`ux_ledger_finality`, registry, inbox, intents) are therefore evaluated per conversion: where the key cannot join the constraint without weakening it, that table **stays unpartitioned** and scales via archival replicas instead (correctness over partitioning; noted per table at conversion review).


---

<a id="src037-s010"></a>

## SRC037-S010 — 7. Vacuum, bloat, and churn

Original source lines 103–106. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Vacuum, bloat, and churn

High-churn tables (`outbox_messages`, `idempotency_records`, `checkout_sessions`, `provider_operations` lookup-class rows) get per-table autovacuum tuning (lower scale factors, higher cost limits) recorded in `infrastructure/04`; purge jobs delete in bounded batches (keyset, sleep between) to keep bloat and replication lag flat. Append-only permanent tables are vacuum-light by nature (no dead tuples from updates) — monitor freeze age instead (wraparound alerting per `infrastructure/08`).


---

<a id="src037-s011"></a>

## SRC037-S011 — 8. Read offloading & optional defenses

Original source lines 107–110. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Read offloading & optional defenses

Replica routing per `database/01 §8`/`database/09 §9.4`: reports/exports/analytics on `app_ro`; financial flows primary-only. Materialized `rpt_*` projections refresh on schedule with staleness labels. Warehouse/analytics export (if ever justified) is an `infrastructure/10` decision — nothing in V1 reporting requires it. RLS defense-in-depth remains a tracked technical option (from `database/01 §9`): adopt only with a full re-run of the tenant-isolation matrix proving zero behavior change. Authoritative statement capture/checkpoint advancement is the primary-only exception (`domains/20 §2.9`); replica readers may serve verified persisted artifacts.


---

<a id="src037-s012"></a>

## SRC037-S012 — 9. Query budgets

Original source lines 111–114. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Query budgets

Working budgets asserted in `qa/11` (tuned at E16): agent-queue reads and AVAILABLE computation p99 ≤ 50 ms at target scale; worker scan batches ≤ 1 s per batch; report queries partition-pruned with EXPLAIN-verified plans in tests for the §4 consumers. A budget miss triggers index/plan work — never lock-discipline changes (§2).


---

<a id="src037-s013"></a>

## SRC037-S013 — 10. Observability

Original source lines 115–118. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Observability

`pg_stat_statements` top-N review in weekly ops; alerts: float-account lock waits, seq-scan appearance on registered paths (plan-regression canary via EXPLAIN tests), partition pre-creation failures, bloat ratios on churn tables, replica lag vs report staleness labels, unused-index report (quarterly). Authoritative statement capture/checkpoint advancement is the primary-only exception (`domains/20 §2.9`); replica readers may serve verified persisted artifacts.


---

<a id="src037-s014"></a>

## SRC037-S014 — 11. Edge cases / failure modes

Original source lines 119–122. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Edge cases / failure modes

Partition conversion abort mid-backfill: legacy remains authoritative; batches resumable; verification gate blocks read-switch. Index build failure under CONCURRENTLY: invalid index dropped + rebuilt (pipeline handles automatically). Plan flip on a registered path after ANALYZE: EXPLAIN tests catch in staging; production canary alert on latency budget breach.


---

<a id="src037-s015"></a>

## SRC037-S015 — 12. Tests / acceptance criteria

Original source lines 123–126. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests / acceptance criteria

EXPLAIN-assertion tests for every §4 register row on seeded production-shape volume; partition-pruning tests for converted tables; hot-row benchmark harness (measures lock-wait under the E16 load profile with invariant assertions running — any invariant failure fails the run harder than any latency number); purge-job bloat test (bounded batches keep dead-tuple ratio under threshold). Acceptance: register↔migration agreement lint green; §2's prohibited list has a standing grep/lint where mechanically checkable (UNLOGGED, Redis-math patterns).


---

<a id="src037-s016"></a>

## SRC037-S016 — 13. Open decisions

Original source lines 127–130. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Open decisions

Retention values (ODR §50.8) drive partition-drop schedules; launch-scale point (business volume expectation) tunes §9 budgets — both configurable without schema change.


---

<a id="src037-s017"></a>

## SRC037-S017 — 14. Dependencies / implementation notes

Original source lines 131–134. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Dependencies / implementation notes

The register (§4) ships as migrations in the owning epics (each row lands with its consumer). Conversion reviews are run by the database owner with the capacity data from `infrastructure/10`; every conversion produces a short written record appended to this document's changelog section in the library.


---

<a id="src037-s018"></a>

## SRC037-S018 — 15. Release 2.0 secondary index register

Original source lines 135–150. Mapping: document-level fallback. Review queue: E0.04, E3.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Release 2.0 secondary index register

| # | Table | Index/query | Consumer |
|---|---|---|---|
| R24 | debt_write_off_cases | (tenant_id,status,created_at,id); unique active/executed obligation predicates in §5.17 DDL | debt queue, duplicate resolution |
| R25 | debt_write_off_recoveries | (tenant_id,write_off_case_id,status); permanent external reference uniqueness | recovery review and receipt dedup |
| R26 | float_transfers | (tenant_id,source_agent_id,cap_day) WHERE status='POSTED' AND kind='PARENT_TO_CHILD'; (tenant_id,source_agent_id,completed_at,id); equivalent destination history index | daily outgoing cap and party history |
| R27 | float_transfers | correction unique predicates in §5.18; (tenant_id,status,created_at,id) for correction queue | safe corrections |
| R28 | statement_publications | (tenant_id,state,updated_at) WHERE state IN ('OPEN','CLOSING'); scope/day unique indexes in §5.19 | closing queue |
| R29 | report_capture_rows | primary(tenant_id,capture_id,ordinal); no live source rejoin for pages | immutable paging |
| R30 | statement_revision_notices | unique(tenant_id,credential_lineage_id,sequence); publication/revision unique | durable notice polling |
| R31 | statement_correction_requests | (tenant_id,state,created_at,id) WHERE state IN ('PENDING','CAPTURED') | correction capture/publication (manual PENDING additionally requires matched approved dual) |
| R32 | deposit_customization_metadata | (tenant_id,agent_id,delta_cap_day) | positive confirmation delta aggregation; direct snapshot agent_id (§database/02) |
| R33 | cap_consumptions | (tenant_id,subject_realm,subject_id,limit_key,cap_day); rolling variant ending event_at; unique (tenant_id,subject_realm,subject_id,limit_key,origin_kind,origin_id) | Player and staff/tenant on-behalf accepted event consumption (§database/02 §5.20); rejected attempts/duplicate retries add no row. |

R21 queries distinguish source type and ID across deposit/withdrawal unions; an ID alone is not globally unique between tables. Feed reads materialize a stable capture then page its ordinal; an index alone does not guarantee commit-order completeness. All new nonpartitioned permanent uniqueness remains intact when future partitioning is proposed. Captures retained by statements cannot be dropped as disposable report caches. Capture duration and exclusive-gate wait require measured capacity tests; do not weaken account/gate serialization to meet target throughput.
