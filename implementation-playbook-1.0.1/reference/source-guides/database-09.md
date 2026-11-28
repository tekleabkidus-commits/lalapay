# Source guide — database/09

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md). SHA-256: `fc52b045f5a4f076461c78e1674d58d1393e4cbbd188bef6dc60b81c0932037f`.

Primary planning allocation: [E13](../../engineering/E13/README.md). Consuming work packages: [E0.05](../../engineering/E00/E0.05/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [E14.01](../../engineering/E14/E14.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC036-S001: Document preamble and metadata](#src036-s001)
- [SRC036-S002: DATABASE 09 — AUDIT, FRAUD & REPORTING SCHEMA](#src036-s002)
- [SRC036-S003: Audit events, transaction state events, outbox, fraud rules/signals/flags, player refs + PII vault, and reporting read-model discipline](#src036-s003)
- [SRC036-S004: 1. Purpose](#src036-s004)
- [SRC036-S005: 2. Scope / Non-goals](#src036-s005)
- [SRC036-S006: 3. `audit_events` — usage discipline](#src036-s006)
- [SRC036-S007: 4. `transaction_state_events` — the timeline](#src036-s007)
- [SRC036-S008: 5. `outbox_messages` — usage discipline](#src036-s008)
- [SRC036-S009: 6. Fraud tables](#src036-s009)
- [SRC036-S010: 7. Player refs & PII vault](#src036-s010)
- [SRC036-S011: 8. `notification_deliveries`](#src036-s011)
- [SRC036-S012: 9. Reporting read-model discipline (schema-level rules)](#src036-s012)
- [SRC036-S013: 10. Query paths and indexes](#src036-s013)
- [SRC036-S014: 11. Authorization](#src036-s014)
- [SRC036-S015: 12. Concurrency](#src036-s015)
- [SRC036-S016: 13. Observability](#src036-s016)
- [SRC036-S017: 14. Edge cases / failure modes](#src036-s017)
- [SRC036-S018: 15. Tests / acceptance criteria](#src036-s018)
- [SRC036-S019: 16. Open decisions](#src036-s019)
- [SRC036-S020: 17. Dependencies / implementation notes](#src036-s020)
- [SRC036-S021: 18. Reporting captures, revision notices and debt evidence (CHG-0007)](#src036-s021)

<a id="src036-s001"></a>

## SRC036-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/09
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src036-s002"></a>

## SRC036-S002 — DATABASE 09 — AUDIT, FRAUD & REPORTING SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 09 — AUDIT, FRAUD & REPORTING SCHEMA

---

<a id="src036-s003"></a>

## SRC036-S003 — Audit events, transaction state events, outbox, fraud rules/signals/flags, player refs + PII vault, and reporting read-model discipline

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Audit events, transaction state events, outbox, fraud rules/signals/flags, player refs + PII vault, and reporting read-model discipline

**Classification:** NORMATIVE sub-owner (under `database/02`) for the audit/event/fraud/player table groups' column semantics and query paths, and for the reporting read-model rules at the schema layer. Shapes fixed by `database/02 §5.14, §6`. Audit semantics: `domains/21`; fraud semantics: `domains/15`; report definitions: `domains/20`.
**Source requirements:** Spec §22 (all), §23, §25, §35, §36, §38.1, §38.6, §48.2.

---


---

<a id="src036-s004"></a>

## SRC036-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Specify the evidence layer — the tables that let the platform prove what happened, detect abuse, and report truthfully — and pin the schema-level rules that keep reports sourced from immutable data.


---

<a id="src036-s005"></a>

## SRC036-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Tables: `audit_events`, `transaction_state_events`, `outbox_messages` (usage; DDL `database/02 §5.14`), `fraud_rules`, `fraud_signals`, `fraud_flags`, `player_refs`, `player_pii_vault`, `notification_deliveries` (Telegram/in-app delivery log), plus reporting read-model/view conventions. Not here: signal formulas (`domains/15`), report column definitions (`domains/20`), retention *values* (ODR §50.8).


---

<a id="src036-s006"></a>

## SRC036-S006 — 3. `audit_events` — usage discipline

Original source lines 26–35. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. `audit_events` — usage discipline

DDL: `database/02 §5.14`. Elaborations:

- **In-commit rule:** audit rows for financial/config mutations are written inside the mutating transaction (lock position 6, `backend/04 §5`) — an audited action without its audit row is impossible, not merely unlikely.
- `before_value`/`after_value` JSONB carry the *changed fields only*, pre-redaction (secrets never enter; PII follows the vault/mask rules of §7 — audit stores masked forms + vault refs, mirroring the main rows).
- `tenant_id` NULL marks SaaS-scope events (platform config, cross-tenant escape-hatch usage — the escape hatch itself always audits, `backend/07`).
- `correlation_id` joins audit ↔ state events ↔ ProviderOperations ↔ logs (Spec §48.4 traceability).
- Append-only enforcement: grants + `forbid_mutation` trigger (`database/03 §4.1` shared function). No tenant-facing delete path exists at any layer (Spec §35).


---

<a id="src036-s007"></a>

## SRC036-S007 — 4. `transaction_state_events` — the timeline

Original source lines 36–39. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. `transaction_state_events` — the timeline

DDL: `database/02 §5.14`. The immutable per-transition stream behind Support Lookup (Spec §25) and reconciliation's illegal-transition detection (`database/02 §10.2`). Discipline: exactly one row per applied CAS transition, written in the same commit; `cause` distinguishes AGENT_ACTION/STAFF/SYSTEM/PROVIDER so timelines read honestly (e.g., staff resolve-on-behalf is visibly staff, Spec §12.13); `assignment_version` recorded for withdrawal rows so redirect history reads without joins. Consumers: Support Lookup renders this stream verbatim (permission-filtered); reconciliation folds it against the state-machine definitions exported from `domains/07/09/10`.


---

<a id="src036-s008"></a>

## SRC036-S008 — 5. `outbox_messages` — usage discipline

Original source lines 40–43. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. `outbox_messages` — usage discipline

DDL + pending index: `database/02 §5.14`. This group documents consumption: publishers poll `ix_outbox_pending` with `FOR UPDATE SKIP LOCKED`, publish, mark PUBLISHED; failures retry with backoff (`attempt_count`); DEAD alerts and retains (never silently dropped). Consumers dedupe on `event_id` (at-least-once). Purge job removes PUBLISHED past the policy window. The outbox is the *only* async trigger written inside financial commits (Spec §29.12) — realtime, webhooks, Telegram, notifications all fan out from here (`backend/05`).


---

<a id="src036-s009"></a>

## SRC036-S009 — 6. Fraud tables

Original source lines 44–53. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Fraud tables

**`fraud_rules`** — `tenant_id` nullable (NULL = SaaS template), `rule_key TEXT` (code-owned catalog matching `domains/15` signal registry), `config JSONB` (thresholds/windows — tenant-configurable where the signal spec says so), `severity_default`, `active`, `version INTEGER` (config versioning; signals record the version that computed them), timestamps; `UNIQUE (tenant_id, rule_key)`.

**`fraud_signals`** — append-only computed evidence: `rule_key`, `rule_version`, `subject_type CHECK ('AGENT','PLAYER','STAFF','INTEGRATION','TRANSACTION')`, `subject_id`, `severity`, `window_start/window_end`, `evidence JSONB` (the numbers that fired it — self-contained, so later data changes never orphan the signal), `occurred_at`. Partition candidate monthly (`database/02 §8`). Signals are *alerts to humans* by default (Spec §22 — review, not automatic punishment); any automatic consequence is the narrow lifecycle path via Agents' API (BLOCKED/RISK_FROZEN only).

**`fraud_flags`** — staff case workflow: `subject_type/subject_id`, `flagged_by`, `status` (`OPEN/UNDER_REVIEW/RESOLVED_ACTIONED/RESOLVED_CLEARED`), `linked_signal_ids JSONB`, `resolution_note`, timestamps. One OPEN flag per subject per concern is app-policy (not constrained — legitimate parallel concerns exist).

Cross-tenant fraud analytics (Spec §22.4): read-only over signals/registry via the audited SaaSContext escape hatch; no cross-tenant writes.


---

<a id="src036-s010"></a>

## SRC036-S010 — 7. Player refs & PII vault

Original source lines 54–59. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Player refs & PII vault

**`player_refs`** — `UNIQUE (tenant_id, integration_id, provider_player_id)`; masked display fields; `pii_vault_id`; `first_seen_at`. The platform's player knowledge is deliberately thin (data minimization, Spec §37.7) — providers own player identity.

**`player_pii_vault`** — per `database/02 §6`: `class` (data class driving retention), `value_encrypted BYTEA` (envelope-encrypted; key ref per class/tenant), `search_token` (keyed HMAC for exact-match lookup — Support Lookup by phone without decryption), `key_ref` (crypto-erasure unit: destroying the key erases every value under it, Spec §38.6), `created_at`. Vault rows are referenced by player refs, payout destination snapshots, and account versions — main financial rows stay immutable while PII retention is independently satisfiable (the §38.6 design intent). Crypto-erasure never touches financial rows: masked display strings remain, decryptable values die with the key.


---

<a id="src036-s011"></a>

## SRC036-S011 — 8. `notification_deliveries`

Original source lines 60–63. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. `notification_deliveries`

Delivery evidence for Telegram/in-app/push (Spec §10.4 logging, §11A): `channel`, `agent_id`/`user_id`, `notification_type`, `outbox_event_id` linkage, `attempt_no`, `status` (`SENT/FAILED/EXHAUSTED`), `provider_response_meta`, timestamps. Append-only; retention-bounded. Proves the Telegram-is-not-authority posture: failures log and retry here while financial state stands untouched.


---

<a id="src036-s012"></a>

## SRC036-S012 — 9. Reporting read-model discipline (schema-level rules)

Original source lines 64–73. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Reporting read-model discipline (schema-level rules)

Report *definitions* live in `domains/20`; the schema layer fixes these rules:

1. **Historical classification uses immutable snapshots** (Spec §38.1): live operational reports read transaction rows + satellites/snapshots + ledger + state events. Published statement rows read their immutable canonical captures; a request row itself may have later projected-field changes. Joining `agent_hierarchy_current`, live payment accounts, current reason config, or current tenant settings into historical report rows is a defect class (docs-lint greps report SQL for the forbidden tables).
2. **Structural manual-deposit exclusion** (Spec §15.5, §23.1): main-deposit report objects are defined over `deposit_requests` only; "All sources" is an explicit UNION view labeled with its basis.
3. **Views over duplication:** read models are SQL views/materialized projections owned by Reporting, named `rpt_*`; materialized ones refresh on schedule with staleness labels — never maintain heavy aggregates inside money commits. The lightweight admission/event-time guards and durable source-version correction scheduling required by `domains/20 §2.9` do participate in those commits.
4. **Replica routing:** live analytical queries use `app_ro`/replica where permitted; authoritative closure/source capture runs on primary under the admission protocol (`database/01`, `domains/20 §2.9`). Replicas may serve only already persisted and verified immutable artifacts. Exports are bounded + audited.
5. **Closing statement** (Spec §23.2) is derived from the period-end ledger identity and historical control inputs, captured on primary and retained as immutable evidence when FINAL. Correction creates a versioned replacement (`domains/26`); published snapshots are not disposable caches.


---

<a id="src036-s013"></a>

## SRC036-S013 — 10. Query paths and indexes

Original source lines 74–85. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Query paths and indexes

| Consumer | Query shape | Index |
|---|---|---|
| Support Lookup timeline | events by resource | `ix_tse_resource` |
| Audit browsing | tenant/time, entity/time | `ix_audit_tenant_time`, `ix_audit_entity` |
| Outbox publisher | due pending | `ix_outbox_pending` |
| Fraud dashboards | signals by subject/severity/recency | `ix (subject_type, subject_id, occurred_at)`; `ix (tenant_id, severity, occurred_at)` (`database/10 §4`) |
| PII exact-match lookup | search token | `ix (search_token)` on vault |
| Notification troubleshooting | by agent/channel/recency | `ix (agent_id, created_at)` (`database/10 §4`) |
| Reports | per `domains/20`, partition-pruned time ranges | tenant-leading composites + partitioning (`database/10`) |


---

<a id="src036-s014"></a>

## SRC036-S014 — 11. Authorization

Original source lines 86–89. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Authorization

Audit read permissions are category-separated (Spec §5.4 Audit); fraud pages per-report permissioned (Spec §5.4 Fraud); PII decryption endpoints permission-gated with masked defaults everywhere (Spec §37.7); report view/export per report (Spec §23). No role — including SaaS — has an audit-delete capability at the application layer; DB grants match.


---

<a id="src036-s015"></a>

## SRC036-S015 — 12. Concurrency

Original source lines 90–93. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Concurrency

Append-only tables have no update contention; outbox uses SKIP LOCKED; signal computation jobs are idempotent per (rule, subject, window) — re-runs upsert-skip on an app-level dedup key recorded in `evidence` provenance; materialized-view refresh is single-flighted by the scheduler guard (`backend/06`).


---

<a id="src036-s016"></a>

## SRC036-S016 — 13. Observability

Original source lines 94–97. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Observability

Meta-observability: audit write failures (P1 — a mutation that cannot audit must abort with it, in-commit rule §3), state-event/transition mismatches from reconciliation, outbox DEAD count, signal-job lag, vault key-ref inventory vs retention policy, report staleness gauges (Spec §36 Health Center inputs).


---

<a id="src036-s017"></a>

## SRC036-S017 — 14. Edge cases / failure modes

Original source lines 98–101. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Edge cases / failure modes

Signal fired on data later reversed (e.g., deposit ends FAILED_PROVIDER): the signal's self-contained evidence stands with its window — fraud history is not rewritten; the case workflow resolves it. Vault key erased while a report references masked columns: report unaffected (masked strings independent, §7). Outbox flood during incident: pending index + SKIP LOCKED keeps publishers linear; backlog alarms per `operations/08`.


---

<a id="src036-s018"></a>

## SRC036-S018 — 15. Tests / acceptance criteria

Original source lines 102–105. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Tests / acceptance criteria

In-commit audit test (mutation with failing audit insert rolls back entirely); append-only grant/trigger tests for audit/state rows and payload immutability with controlled delivery-status transitions for outbox rows; timeline-completeness test (every applied transition has exactly one state event); outbox at-least-once + dedupe test; crypto-erasure test (key destruction ⇒ values unrecoverable, masks + financial rows intact); forbidden-join lint test for report SQL; manual-deposit structural-exclusion re-test at view layer. Acceptance: Spec §35's audited-action list maps action-by-action to emitting code paths in `97-CONSISTENCY-MATRIX.md`.


---

<a id="src036-s019"></a>

## SRC036-S019 — 16. Open decisions

Original source lines 106–109. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Open decisions

Retention durations per class (ODR §50.8) — partitioning + vault classes make any choice implementable; PII data-class assignments per method (which references/destinations are vault-classed) — security-owner decision recorded in `security/08`.


---

<a id="src036-s020"></a>

## SRC036-S020 — 17. Dependencies / implementation notes

Original source lines 110–113. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Dependencies / implementation notes

Audit/state/outbox deploy in E0–E3 (they precede the flows that write them); fraud group in E13; vault in E1 (player refs) with classes extended per epic. The `rule_key` catalog and the report `rpt_*` inventory are code-owned constants mirrored into `domains/15`/`domains/20` by docs-lint, following the established export pattern.


---

<a id="src036-s021"></a>

## SRC036-S021 — 18. Reporting captures, revision notices and debt evidence (CHG-0007)

Original source lines 114–118. Mapping: document-level fallback. Review queue: E0.05, E13.01, E14.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Reporting captures, revision notices and debt evidence (CHG-0007)

Physical DDL is `database/02 §5.17–§5.19`; semantics are `domains/20/30/31`. Every capture/day-window/statement artifact/revision notice and case note is append-only evidence. Audit rows record capture checkpoint, actor, filter scope, source versions, publication revision, superseded digest and reason. Debt recovery-record disputes are immutable audit annotations linked to the same receipt, never a second receipt or an edit to amount. Materialized verification indicators are rebuildable projections of that annotation stream.

Report replay distinguishes ledger money, debt resolution, external collection evidence, and internal transfer pairs. A debt write-off cannot masquerade as POSTED recovery. Business metrics are read-only approved-source projections with an availability state; this release introduces no invoice/payment-source tables or billing ingestion. Evidence/capture retention, integrity checks and access follow the physical owner; the blanket statement that every report projection is disposable does not apply to published artifact evidence.
