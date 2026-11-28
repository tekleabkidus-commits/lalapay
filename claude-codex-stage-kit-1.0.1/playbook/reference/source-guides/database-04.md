# Source guide — database/04

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/04-DEPOSIT-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/04-DEPOSIT-SCHEMA.md). SHA-256: `0a91b75da83559117ef6c7a6d5d60b8d7f4ca2f2cc20e44bc58a1846d9ea0764`.

Primary planning allocation: [E6](../../engineering/E06/README.md). Consuming work packages: [E6.01](../../engineering/E06/E6.01/README.md), [E6.05](../../engineering/E06/E6.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC031-S001: Document preamble and metadata](#src031-s001)
- [SRC031-S002: DATABASE 04 — DEPOSIT SCHEMA](#src031-s002)
- [SRC031-S003: Deposit table group: full column semantics, satellites, query paths, and worker scans](#src031-s003)
- [SRC031-S004: 1. Purpose](#src031-s004)
- [SRC031-S005: 2. Scope / Non-goals](#src031-s005)
- [SRC031-S006: 3. `deposit_requests` — column semantics and write timeline](#src031-s006)
- [SRC031-S007: 3.1 Status × satellite existence map](#src031-s007)
- [SRC031-S008: 4. Satellites](#src031-s008)
- [SRC031-S009: 4.1 `deposit_assignments`](#src031-s009)
- [SRC031-S010: 4.2 `deposit_payment_account_snapshots`](#src031-s010)
- [SRC031-S011: 4.3 `deposit_payment_submissions`](#src031-s011)
- [SRC031-S012: 4.4 `deposit_customization_metadata`](#src031-s012)
- [SRC031-S013: 5. `manual_deposits` — column semantics](#src031-s013)
- [SRC031-S014: 6. Query paths and their indexes](#src031-s014)
- [SRC031-S015: 7. Authorization](#src031-s015)
- [SRC031-S016: 8. Concurrency](#src031-s016)
- [SRC031-S017: 9. Audit & events](#src031-s017)
- [SRC031-S018: 10. Retention & partitioning](#src031-s018)
- [SRC031-S019: 11. Edge cases / failure modes](#src031-s019)
- [SRC031-S020: 12. Tests / acceptance criteria](#src031-s020)
- [SRC031-S021: 13. Open decisions](#src031-s021)
- [SRC031-S022: 14. Dependencies / implementation notes](#src031-s022)
- [SRC031-S023: Addendum (CHG-0005) — columns added by release 1.5.0](#src031-s023)
- [SRC031-S024: Release 2.0 consumption and canonical reporting](#src031-s024)

<a id="src031-s001"></a>

## SRC031-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.1
---


---

<a id="src031-s002"></a>

## SRC031-S002 — DATABASE 04 — DEPOSIT SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 04 — DEPOSIT SCHEMA

---

<a id="src031-s003"></a>

## SRC031-S003 — Deposit table group: full column semantics, satellites, query paths, and worker scans

Original source lines 11–17. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Deposit table group: full column semantics, satellites, query paths, and worker scans

**Classification:** NORMATIVE sub-owner (under `database/02`) for the deposit table group's column semantics, satellite specifications, and query paths. Table names/types/constraints are fixed by `database/02 §5.5–5.6, §6` and may not be altered here. State-machine semantics: `domains/07–09`; flow logic: `backend/04` Flows 1–6.
**Source requirements:** Spec §12 (all), §13, §14, §15, §33.1–33.2, §38, §39.5, §39.10.

---


---

<a id="src031-s004"></a>

## SRC031-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give engineers implementing Deposits/ManualDeposits everything schema-adjacent that `database/02` states compactly: what every column means and when it is written, the satellite-row lifecycle, the exact worker/report query paths and their indexes, and the immutability boundaries.


---

<a id="src031-s005"></a>

## SRC031-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Tables: `deposit_requests`, `deposit_assignments`, `deposit_payment_account_snapshots`, `deposit_payment_submissions`, `deposit_customization_metadata`, `manual_deposits`. Financial-core rows they touch (exposures, holds, ledger, registry) are owned by `database/03`. No new DDL shapes here.


---

<a id="src031-s006"></a>

## SRC031-S006 — 3. `deposit_requests` — column semantics and write timeline

Original source lines 26–43. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. `deposit_requests` — column semantics and write timeline

DDL: `database/02 §5.5`. Column-by-column write discipline (writer · phase):

| Column | Written by | When | Mutability |
|---|---|---|---|
| `reference` | creation | CREATED insert | immutable |
| `player_ref_id`, `integration_id`, `checkout_session_id`, `payment_method_id`, `currency` | creation | CREATED insert | immutable |
| `requested_amount` | creation | CREATED insert | immutable — customization never edits it (Spec §13) |
| `status` | flows only | CAS transitions per `domains/07` | controlled |
| `expiry_at` | routing | set at AGENT_ASSIGNED→AWAITING_PAYMENT from the tenant's *snapshotted* expiry duration (Spec §12.6) | immutable once set |
| `confirmed_amount` | Flow 2/3/4 | Phase A of confirm (exact or customized) | write-once |
| `customization_type` | Flow 3/4 | same Phase A; `NONE` default stands for exact | write-once |
| `provider_finality_ref` | Flow C-phase | provider finality recording | write-once |
| `resolved_on_behalf` | staff resolution | dual-approved execution (Spec §12.13) | write-once (FALSE→TRUE) |

Write-once columns are enforced by review + the snapshot-immutability detection class (`database/02 §10.2`); `status` mutates only via CAS predicates — direct `save()` on the model for status is a Financial-PR-checklist failure.


---

<a id="src031-s007"></a>

## SRC031-S007 — 3.1 Status × satellite existence map

Original source lines 44–58. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 3.1 Status × satellite existence map

The satellites are written in the same commit as the transition that creates them; this map is the reconciliation contract (a status implying a satellite that is absent ⇒ mismatch class in `operations/03`):

```text
AGENT_ASSIGNED+        ⇒ deposit_assignments row, deposit_payment_account_snapshots row,
                          routing_exposures row (database/03)
PAYMENT_SUBMITTED+     ⇒ deposit_payment_submissions row (+ external_transaction_refs row)
PROVIDER_CREDIT_PENDING+ ⇒ float_holds row (converted or released by terminal states)
CONFIRMED              ⇒ ledger DEPOSIT_DEBIT, hold CONVERTED,
                          customization metadata row (type NONE/DOWNWARD/UPWARD)
EXPIRED / PAYMENT_NOT_FOUND / FAILED_PROVIDER
                       ⇒ exposure RELEASED (and hold RELEASED where one existed)
```


---

<a id="src031-s008"></a>

## SRC031-S008 — 4. Satellites

Original source lines 59–60. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Satellites


---

<a id="src031-s009"></a>

## SRC031-S009 — 4.1 `deposit_assignments`

Original source lines 61–64. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.1 `deposit_assignments`

Spec: `database/02 §6`. Columns: `deposit_id` (UNIQUE — DB-enforces "deposits assign exactly once, never redirect", Spec §12.5/§40.6), `agent_id` (composite tenant FK), `effective_parent_agent_id` (hierarchy snapshot at assignment, Spec §38.1 — reports never join current hierarchy), `assigned_at`. Append-only; no `revoked_at` column *by design* — its absence is the schema-level statement that deposit reassignment does not exist. NO_AGENT_AVAILABLE deposits have no row.


---

<a id="src031-s010"></a>

## SRC031-S010 — 4.2 `deposit_payment_account_snapshots`

Original source lines 65–68. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.2 `deposit_payment_account_snapshots`

Immutable copy of what the player was shown (Spec §12.5): `deposit_id` UNIQUE, `payment_method_id`, `account_id`, `account_version_id` (FK to `agent_payment_account_versions` — pins the identifier version), `account_holder`, `account_number_masked`, `pii_vault_id`, `amount_displayed`, `snapshotted_at`. Append-only + trigger-protected. Rendering always reads this row, never the live account (later edits/deactivation are irrelevant to this deposit, Spec §39.6).


---

<a id="src031-s011"></a>

## SRC031-S011 — 4.3 `deposit_payment_submissions`

Original source lines 69–72. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.3 `deposit_payment_submissions`

`deposit_id` UNIQUE (one submission — resubmission of a corrected TX ID is a business non-feature in V1; a wrong ID resolves via PAYMENT_NOT_FOUND + support), `external_ref_id` FK to the registry (`database/03 §7` — the uniqueness arbitration happened at insert), `proof_object_key` nullable (private object storage, `backend/09`), `submitted_at` (DB time; the expiry-boundary comparison in Spec §39.5 is decided in the submitting statement's CAS against `expiry_at`).


---

<a id="src031-s012"></a>

## SRC031-S012 — 4.4 `deposit_customization_metadata`

Original source lines 73–76. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.4 `deposit_customization_metadata`

`deposit_id` UNIQUE; `customization_type` (`NONE`/`DOWNWARD`/`UPWARD` — written for every CONFIRMED deposit so the Customized Deposit Report is a plain filter, not an outer-join interpretation), `requested_amount`, `confirmed_amount`, `difference`, `difference_pct` — denormalized on purpose: the report row must be self-contained and immutable (Spec §13.2). Append-only.


---

<a id="src031-s013"></a>

## SRC031-S013 — 5. `manual_deposits` — column semantics

Original source lines 77–93. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. `manual_deposits` — column semantics

DDL: `database/02 §5.6`. Separate table = structural KPI exclusion (Spec §15.5): no main-deposit query can accidentally include manual rows; "All sources" views UNION explicitly and label the basis (`domains/20`).

| Column | Notes |
|---|---|
| `reference` | `MD-…`; distinct prefix keeps support lookup unambiguous |
| `agent_id` | the *initiating* agent (allowance chain validated at DRAFT, Spec §15.2) |
| `player_ref_id` | resolved via provider `lookupPlayer` before DRAFT confirm |
| `external_ref_id` | registry row inserted in the hold-creation commit (Flow 5, lock position 4) |
| `reason_code` | free-typed vs configured list is tenant config; stored verbatim (snapshot semantics) |
| `related_deposit_id` | nullable FK; when the correction relates to a specific deposit (Spec §15.3); absence feeds the "manual deposits without related reference" fraud signal (Spec §22.1) |
| `status` | `DRAFT→HARD_HOLD_CREATED→PROVIDER_CREDIT_PENDING→(RECOVERY_PENDING|FAILED_PROVIDER)→CONFIRMED` — no expiry state: manual deposits are staff-initiated and either complete or fail |
| `provider_finality_ref` | write-once at finality |

Hold linkage: `float_holds (source_type='MANUAL_DEPOSIT', source_id)` — the §3.1-style map for manual deposits is `HARD_HOLD_CREATED+ ⇒ hold ACTIVE; CONFIRMED ⇒ hold CONVERTED + ledger MANUAL_DEPOSIT_DEBIT; FAILED_PROVIDER ⇒ hold RELEASED`.


---

<a id="src031-s014"></a>

## SRC031-S014 — 6. Query paths and their indexes

Original source lines 94–108. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Query paths and their indexes

All indexes below exist in `database/02` (§5.5, §7); this section binds them to their consumers.

| Consumer | Query shape | Index |
|---|---|---|
| Expiry worker (`backend/06`) | `status='AWAITING_PAYMENT' AND expiry_at <= now()` batch, `FOR UPDATE SKIP LOCKED` | `ix_deposit_expiry` (partial) |
| Agent queue (portal) | tenant+agent actionable deposits by status set, recency order | `ix_deposit_tenant_status_created` + assignment join on `deposit_assignments(agent_id)` (secondary index on `(tenant_id, agent_id)` — listed in `database/10 §4`) |
| SLA monitor (Spec §12.11) | `status='PAYMENT_SUBMITTED'` aged beyond tenant SLA | partial index `ix_deposit_submitted_aging (updated_at) WHERE status='PAYMENT_SUBMITTED'` (registered in `database/10 §4`) |
| Recovery worker | RECOVERY_PENDING scan | `ix_deposit_tenant_status_created` (low cardinality of the status makes the composite sufficient; dedicated partial added only if `database/10` thresholds trigger) |
| Customized report | CONFIRMED + metadata filter by type/date | metadata table scan via `(tenant_id via join, customization_type)` — report reads the metadata table directly |
| Support lookup (Spec §25) | by reference / external ref / player / agent | `ux (tenant_id, reference)`; registry `ix_extref_lookup`; `player_ref_id` and assignment agent indexes |

Worker scans use `SKIP LOCKED` so the expiry worker and a concurrent player submission serialize per-row through the CAS, not through queue-wide blocking (`backend/04` Flow 6 / expiry interplay).


---

<a id="src031-s015"></a>

## SRC031-S015 — 7. Authorization

Original source lines 109–112. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Authorization

Row access is tenant-scoped via TenantContext (`backend/07`); agent-portal reads additionally scope to the assignment's `agent_id`. Column-level: proof objects and unmasked player/account values resolve through permissioned endpoints (`security/03` PII permissions), never raw in list queries.


---

<a id="src031-s016"></a>

## SRC031-S016 — 8. Concurrency

Original source lines 113–116. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Concurrency

Owned by `backend/04` Flows 1–6; schema contributions: CAS on `status` (+ nothing else), `ux_exposure_per_deposit`/`ux_hold_per_source` idempotency of reservation, registry uniqueness for submissions, and the `deposit_assignments.deposit_id` UNIQUE closing any routing double-assign race that survives the app guard.


---

<a id="src031-s017"></a>

## SRC031-S017 — 9. Audit & events

Original source lines 117–120. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Audit & events

Every transition writes `transaction_state_events` in-commit; financially meaningful ones also write `audit_events` (Spec §35) and outbox messages. The state-event stream is the Support Lookup timeline; deposits never rely on log files for history.


---

<a id="src031-s018"></a>

## SRC031-S018 — 10. Retention & partitioning

Original source lines 121–124. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Retention & partitioning

`deposit_requests`/`manual_deposits` + satellites: permanent (financial class), RANGE (created_at) prepared, enabled per `database/10` thresholds. Proof objects follow the file-retention class (`backend/09`, ODR §50.8); the DB row keeps the object key even after object expiry (renders as "proof expired").


---

<a id="src031-s019"></a>

## SRC031-S019 — 11. Edge cases / failure modes

Original source lines 125–128. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Edge cases / failure modes

Boundary payment vs expiry (Spec §39.5): both sides CAS on `status` — exactly one wins; the loser's outcome is well-defined (late submit on EXPIRED rejects with `INVALID_STATE_TRANSITION`; late-payment recovery is the manual-deposit path, Spec §15). Manual-deposit vs pending exposure (Spec §39.10): both consume AVAILABLE under the same account lock — arithmetic, not ordering luck. Crash after hold-create before provider call: hold ACTIVE + status HARD_HOLD_CREATED/PROVIDER_CREDIT_PENDING is exactly what the recovery scan expects (Flow crash-point table in `backend/04`).


---

<a id="src031-s020"></a>

## SRC031-S020 — 12. Tests / acceptance criteria

Original source lines 129–132. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests / acceptance criteria

`qa/03` satellite-coexistence tests for every §3.1 map row (assert satellite presence per status); write-once violation tests (second write to `confirmed_amount`, `expiry_at`, snapshot rows rejected/absent-by-construction); expiry-boundary race test (`qa/06`); KPI-exclusion structural test (main-deposit report SQL provably cannot see `manual_deposits`); index-usage tests (EXPLAIN assertions for the §6 paths on seeded volume). Acceptance: every §3.1 map row has a reconciliation detection query in `operations/03`.


---

<a id="src031-s021"></a>

## SRC031-S021 — 13. Open decisions

Original source lines 133–136. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Open decisions

Manual-deposit caps (single/daily) — mechanism shipped, values ODR (Spec §50.1.3 analog for staff-resolution; tenant limits per §20). Proof retention class — ODR §50.8.


---

<a id="src031-s022"></a>

## SRC031-S022 — 14. Dependencies / implementation notes

Original source lines 137–141. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Dependencies / implementation notes

Deploys with E6/E8 epics; satellites land in the same migration as their parent columns' consumers. The §3.1 map is mirrored as a constant in the Deposits module used by both reconciliation and tests — single source, exported from code, checked against this doc in CI docs-lint.



---

<a id="src031-s023"></a>

## SRC031-S023 — Addendum (CHG-0005) — columns added by release 1.5.0

Original source lines 142–145. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — columns added by release 1.5.0

`manual_deposits` gains `cap_day` — its tenant-local consumption day, written by Flow 5 Phase A, never updated; for deposits the cap-consumption day lives on `deposit_assignments.cap_day` (written by the assignment statement) and the upward-customization delta's day on `deposit_customization_metadata.delta_cap_day` (RV-004 — request rows carry no cap_day; `domains/24 §4.3`; indexes R17/R19). Both `deposit_requests` and `manual_deposits` gain (DDL in `database/02 §5.5/§5.6`): `finalized_at` — set once by the Phase-C terminal CAS (the finality instant, `domains/20 §2.9`; index R21; feed/statement basis `api/02 §7`); `provider_reversal_status` (+ `_event_ref`, `_case_id`, `_reported_at`) — write-once attributes on a CONFIRMED row, CAS on status, owned by `domains/25 §4.1`; the deposit `status` itself never changes on reversal. Write timeline: `cap_day` at assignment, `finalized_at` at CONFIRMED/terminal, `provider_reversal_*` post-finality only.


---

<a id="src031-s024"></a>

## SRC031-S024 — Release 2.0 consumption and canonical reporting

Original source lines 146–149. Mapping: document-level fallback. Review queue: E6.01, E6.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release 2.0 consumption and canonical reporting

Assignment/manual/delta consumption also persists the event timestamp, settings-history id and UTC decision window specified in `database/02` and `domains/24`; delta rows bind the consuming agent. Player/staff counters use durable `cap_consumptions`, never request cap_day. A refused upward confirmation inserts no delta or staff consumption, hold, provider intent or ledger entry. Terminal timestamps use admitted event time under `domains/20`; published projections are captured content and are never regenerated from these mutable source rows.
