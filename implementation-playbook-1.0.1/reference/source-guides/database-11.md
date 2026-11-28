# Source guide — database/11

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/11-MIGRATION-STANDARDS.md](../baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md). SHA-256: `d0dda38179738a89c7aa52991080e738b308acfda5610572db277778d5d1aa9f`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.04](../../engineering/E00/E0.04/README.md), [E3.02](../../engineering/E03/E3.02/README.md), [E16.06](../../engineering/E16/E16.06/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC038-S001: Document preamble and metadata](#src038-s001)
- [SRC038-S002: DATABASE 11 — MIGRATION STANDARDS](#src038-s002)
- [SRC038-S003: How the schema evolves without breaking money, rolling deployments, or history](#src038-s003)
- [SRC038-S004: 1. Purpose](#src038-s004)
- [SRC038-S005: 2. Scope / Non-goals](#src038-s005)
- [SRC038-S006: 3. The four-phase rule](#src038-s006)
- [SRC038-S007: 4. Hard rules (migration lint enforces)](#src038-s007)
- [SRC038-S008: 5. Status-value evolution protocol](#src038-s008)
- [SRC038-S009: 6. Rollback compatibility](#src038-s009)
- [SRC038-S010: 7. Queue payload compatibility](#src038-s010)
- [SRC038-S011: 8. Migration hygiene](#src038-s011)
- [SRC038-S012: 9. Edge cases / failure modes](#src038-s012)
- [SRC038-S013: 10. Tests / acceptance criteria](#src038-s013)
- [SRC038-S014: 11. Open decisions](#src038-s014)
- [SRC038-S015: 12. Dependencies / implementation notes](#src038-s015)
- [SRC038-S016: Addendum (CHG-0005) — notes for release 1.5.0 migrations](#src038-s016)
- [SRC038-S017: 13. Release 2.0 conformance migration sequence](#src038-s017)

<a id="src038-s001"></a>

## SRC038-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/11
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src038-s002"></a>

## SRC038-S002 — DATABASE 11 — MIGRATION STANDARDS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 11 — MIGRATION STANDARDS

---

<a id="src038-s003"></a>

## SRC038-S003 — How the schema evolves without breaking money, rolling deployments, or history

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## How the schema evolves without breaking money, rolling deployments, or history

**Classification:** NORMATIVE. Normative owner of migration/deployment-compatibility rules for the database. Deployment pipeline mechanics live in `infrastructure/11`; this document defines what any migration is allowed to be.
**Source requirements:** Spec §29.15, §46.1; master prompt §11.

---


---

<a id="src038-s004"></a>

## SRC038-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Guarantee that every schema change is safe under: rolling deployments (old and new application code running simultaneously), application rollback after migration, retried/duplicated deploy steps, and the append-only/immutability guarantees of the financial core.


---

<a id="src038-s005"></a>

## SRC038-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

All PostgreSQL DDL and data migrations. Not in scope: application deploy orchestration (`infrastructure/11`), queue payload versioning policy details (owned by `backend/05`, constrained here in §7).


---

<a id="src038-s006"></a>

## SRC038-S006 — 3. The four-phase rule

Original source lines 26–49. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. The four-phase rule

*Source requirement: Spec §29.15. Every migration is classified into one of these phases and may contain work of only that phase.*

```text
EXPAND    Add nullable/defaulted columns, new tables, widened CHECK lists,
          new indexes (CONCURRENTLY on large tables). Purely additive.
          Old code must run unchanged against the expanded schema.

TOLERATE  Deploy application code that READS the new shapes safely:
          renders unknown status values without offering actions, accepts
          absent-or-present new columns, handles both queue payload versions.
          No new values are WRITTEN yet.

ENABLE    Turn on writers of the new values/columns only after the TOLERATE
          release is fully rolled out fleet-wide (all web + all workers).

CONTRACT  Destructive cleanup (drop old column/constraint/index, narrow CHECK)
          lags by AT LEAST ONE fully deployed release after ENABLE, and only
          when telemetry shows zero old-shape reads/writes.
```

Rationale recap: during a rolling deploy, an old worker can dequeue a job produced by new code and an old web replica can read a row written by new code. TOLERATE-before-ENABLE is what makes that window safe; CONTRACT lag is what makes application rollback safe (rule §6).


---

<a id="src038-s007"></a>

## SRC038-S007 — 4. Hard rules (migration lint enforces)

Original source lines 50–63. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Hard rules (migration lint enforces)

A CI lint (`implementation/03` toolchain) rejects any migration that:

1. Uses `float4/float8/real/double precision` for any money-adjacent column (Spec §4.2 → `NUMERIC` only).
2. Creates a PostgreSQL **native ENUM** for an application state machine (Spec §29.15.1 → `TEXT + CHECK` or lookup FK). Native enums are permitted only for genuinely closed non-financial sets, with architect sign-off.
3. Contains `UPDATE`/`DELETE`/`DROP`/`ALTER … DROP COLUMN`/`TRUNCATE` against the additive-only financial tables: `agent_float_ledger_entries`, `pending_reversals`, `external_transaction_refs`, `audit_events`, `transaction_state_events`, any `*_snapshot*` table, `deposit_customization_metadata`, `inbound_provider_callbacks`, `tenant_features_history`, `emergency_controls_history` (CHG-0005). These tables accept **only** additive changes (new nullable columns, new indexes). (Spec §29.15.6.)
4. Creates a plain (non-CONCURRENT) index on a table above the size threshold defined in `database/10` (Spec §29.15.7). Note: `CONCURRENTLY` cannot run inside a transaction — such migrations are marked non-transactional and must be idempotent (`IF NOT EXISTS`, retry-safe).
5. Narrows a CHECK list, drops a column, or drops a constraint in the same release that introduces the replacement (CONTRACT bundled with ENABLE).
6. Adds a `NOT NULL` column without a default/backfill plan split into EXPAND (nullable + backfill batches) → CONTRACT (`SET NOT NULL` after verification).
7. Renames a column or table in place. Renames are modeled as add-new → dual-write/read → contract-drop; in-place renames break the rolling window.
8. Adds a foreign key or `NOT NULL` validation without `NOT VALID` + separate `VALIDATE CONSTRAINT` step on large tables (lock-duration control).
9. Performs long-running data backfills inside the deploy migration. Backfills run as batched, resumable, idempotent commands (bounded batch size, progress table, safe to re-run), scheduled outside the deploy critical path.


---

<a id="src038-s008"></a>

## SRC038-S008 — 5. Status-value evolution protocol

Original source lines 64–88. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Status-value evolution protocol

Adding a state-machine value (the V4 pattern that introduced `FROZEN_FOR_REVIEW`, `PENDING`, `RISK_FROZEN`, reason `version`, `PendingReversal`, `callback_ack_semantics`, `agent_confirmed_unpaid` — Spec §29.15 final note):

```text
1. EXPAND    ALTER TABLE … DROP CONSTRAINT ck_x_status;
             ALTER TABLE … ADD CONSTRAINT ck_x_status CHECK (status IN (…, 'NEW'));
             (single statement pair, brief lock; on huge tables: ADD … NOT VALID
              then VALIDATE)
2. TOLERATE  Ship readers: unknown-status rows render as safe read-only
             ("Processing"/generic label), expose NO actions, and are excluded
             from action-eligible query predicates by allowlist, not blocklist.
             Mandatory unknown-status tolerance tests (Spec §29.15.9) run in CI:
             seed a synthetic 'ZZ_TEST_STATUS' row in staging fixtures and assert
             every list/detail/report path degrades safely.
3. ENABLE    Ship writers emitting 'NEW' after fleet-wide TOLERATE rollout.
4. CONTRACT  (only if an old value is being retired) After telemetry shows zero
             rows/writes with the old value for a full release: data-migrate
             residual rows via typed compensating process (never silent UPDATE
             on financial tables — retirement of a financial status requires a
             design review), then narrow the CHECK.
```

CAS predicates (`backend/04 §30.1`) enumerate statuses explicitly, so old code cannot accidentally transition a row it doesn't understand — allowlist predicates are part of TOLERATE.


---

<a id="src038-s009"></a>

## SRC038-S009 — 6. Rollback compatibility

Original source lines 89–97. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Rollback compatibility

*Source requirement: Spec §29.15.10.*

Application rollback must always be schema-compatible: because CONTRACT lags a full release, the release N−1 binary always runs correctly against release N's schema. Consequences:

- **Down-migrations are not the rollback mechanism.** Financial-core migrations ship irreversible-by-policy (`down()` raises); recovery from a bad EXPAND is a new forward migration. Down-migrations that would touch data are prohibited outright.
- A release that requires its migration to function (rare; e.g., a new table read unconditionally) must feature-flag the dependency so the binary still boots pre-migration — deploy order (migrate-then-release vs release-then-migrate) is verified against current Laravel Cloud rollout semantics: `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` before production runbook signoff (Spec §29.15.11).


---

<a id="src038-s010"></a>

## SRC038-S010 — 7. Queue payload compatibility

Original source lines 98–101. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Queue payload compatibility

Constrained here because payloads cross the same rolling window: payloads are versioned scalar data (`schema_version` field; scalar IDs + `tenant_id`, never serialized Eloquent financial models — Spec §29.13.3, §29.15.8). A worker must handle version N and N−1 during overlap; version bumps follow the same TOLERATE-before-ENABLE sequencing as schema values. Details: `backend/05`.


---

<a id="src038-s011"></a>

## SRC038-S011 — 8. Migration hygiene

Original source lines 102–110. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Migration hygiene

- One logical change per migration file; phase named in the filename (`2026_09_01_expand_add_frozen_status.php`).
- Every migration is idempotent where PostgreSQL allows (`IF NOT EXISTS` / guarded), because deploy retries happen.
- Migrations run under `app_migrate` role only (`database/02 §9`); `app_rw` has no DDL.
- Each release commits a `schema.sql` snapshot; CI diffs it against migrations (drift detection). The current documentation inventory is always the package-root docs-manifest.json (implementation/08 §5); archival inventories never substitute for it.
- Migrations are tested against production-shaped data volumes in staging (Spec §37A.17 pipeline step "migrations on production-shaped test data"), including lock-duration measurement for any `ALTER` on the large-table list.
- Trigger/function changes (e.g., `forbid_mutation`) follow the same phases: new function version added (EXPAND), swapped (ENABLE), old dropped (CONTRACT).


---

<a id="src038-s012"></a>

## SRC038-S012 — 9. Edge cases / failure modes

Original source lines 111–117. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Edge cases / failure modes

- **CONCURRENT index build failure** leaves an INVALID index: the migration runner detects and drops+retries; alerting on INVALID indexes is part of DB observability (`infrastructure/04`).
- **CHECK widening race**: DROP+ADD of a CHECK is two statements in one transaction — under load this brief exclusive lock is acceptable; on the largest tables use `NOT VALID`+`VALIDATE`.
- **Backfill vs live writes**: batched backfills use keyset pagination and skip rows already written by ENABLEd code (idempotent upsert semantics), never long transactions.
- **Partition attach** (when `database/02 §8` candidates activate): partitions are created ahead-of-need by a scheduled job with alerting; attaching is EXPAND-class.


---

<a id="src038-s013"></a>

## SRC038-S013 — 10. Tests / acceptance criteria

Original source lines 118–121. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Tests / acceptance criteria

CI gates: migration lint (every §4 rule has a failing-fixture test); unknown-status tolerance suite (§5.2) mandatory and blocking; rolling-window integration test in staging (deploy N binaries against N+1 schema and vice versa, run the financial smoke suite); rollback drill per release candidate (`infrastructure/11`). Acceptance: no migration merges without phase classification and lint pass; the additive-only financial-table list in §4.3 matches `database/02–03` exactly (consistency-matrix checked).


---

<a id="src038-s014"></a>

## SRC038-S014 — 11. Open decisions

Original source lines 122–125. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Open decisions

None — this document is fully technical. (Partition activation thresholds are engineering values owned by `database/10`.)


---

<a id="src038-s015"></a>

## SRC038-S015 — 12. Dependencies / implementation notes

Original source lines 126–130. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies / implementation notes

Consumed by every schema-touching PR via the Migration PR checklist (`implementation/04`). The lint implementation ships in the Foundation epic together with the first financial-core migrations, so protections exist before the first table does.



---

<a id="src038-s016"></a>

## SRC038-S016 — Addendum (CHG-0005) — notes for release 1.5.0 migrations

Original source lines 131–134. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — notes for release 1.5.0 migrations

`cap_day DATE NOT NULL` on the consumption rows (`deposit_assignments`, `withdrawal_assignments`, `manual_deposits`; `delta_cap_day` on `deposit_customization_metadata` — RV-004) and the `provider_reversal_*` columns are EXPAND additions under §4 rule 6 (nullable + app-computed backfill from proven `tenant_settings_history` effective at each row's own consumption instant — `assigned_at` for assignments, Phase-A time for manual deposits — then enforce accepted-event completeness in CONTRACT; manual DRAFT rows retain null cap metadata until Flow5 PhaseA); the `currencies` catalog and `NUMERIC` widening path are governed by `backend/11 §3.2` (widening only, never narrowing); the feature-toggle migration runs the parity check described in `domains/28 §7` before the old manual-deposit toggle columns CONTRACT; `database/01 §10` is amended by this release (tenant timezone is decision-relevant for cap windows — `domains/24 §4`). `docs-manifest.json` (`implementation/08 §5`) is committed beside the `schema.sql` snapshot (§8).


---

<a id="src038-s017"></a>

## SRC038-S017 — 13. Release 2.0 conformance migration sequence

Original source lines 135–142. Mapping: document-level fallback. Review queue: E0.04, E3.02, E16.06. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Release 2.0 conformance migration sequence

EXPAND adds optional columns and new policy/workflow/capture tables plus catalog widening to12 ledger types/11 feature keys. WRITTEN_OFF and transfer types remain disabled until readers tolerate them and invariant enforcement exists. Add missing composite uniques on historical parent tables before new FKs; backfill credential lineage, settings history and cap consumption attribution from authoritative event timestamps. Missing or ambiguous history blocks the affected cap/statement migration; do not guess yesterday's tenant timezone or mark a fabricated history exact.

Deploy every writer's admission wrapper and ordered locking, then verify coverage under live-like pooler/role configuration before enabling FINAL publication. Capture protocol checkpoints cannot be introduced while bypass writers continue. Pre-existing published statements remain preserved legacy artifacts; they are not silently regenerated or assigned a fabricated v2 digest. Migrate v1 provider reconciliation clients through `api/10` compatibility plan before activation.

TOLERATE adds lifecycle, roles, schemas, event revisions and metric null states to all consumers. ENABLE optional transfer/debt policies only after their dedicated coverage, business-policy evidence and conformance scenarios pass. CONTRACT is a later deployment with telemetry; do not drop 1.5.1 fields/constraints or shrink history in this documentation batch. Cyclic FKs (transfer entries, writeoff link, publication latest revision) are added after both tables exist, with deferred relationship checks where specified. The SQL-in-Markdown describes obligations; no migration has been executed by this release.
