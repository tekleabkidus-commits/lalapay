---
doc_id: database/06
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# DATABASE 06 — AGENT SCHEMA
## Agent table group: lifecycle, hierarchy, payment accounts/versions, Telegram, presence aggregates, ranking rows

**Classification:** NORMATIVE sub-owner (under `database/02`) for the agent table group's column semantics and query paths. Shapes fixed by `database/02 §5.2, §5.4, §6`. Lifecycle semantics: `domains/02`; hierarchy: `domains/03`; accounts: `domains/04`; presence: `domains/13`; ranking: `domains/14`.
**Source requirements:** Spec §3.4–3.6, §9, §10, §11.6, §18, §19, §20, §38.1, §38.6.

---

## 1. Purpose

Specify the agent-side tables to implementation depth: full column lists for the ● tables that `database/02 §6` compresses, write discipline, hierarchy-history mechanics, account-version rules, and the query paths behind routing, backoffice, and reports.

## 2. Scope / Non-goals

Tables: `agents`, `agent_hierarchy_current`, `agent_hierarchy_history`, `agent_limit_overrides`, `agent_presence_aggregates`, `agent_telegram_connections`, `agent_payment_accounts`, `agent_payment_account_versions`, `agent_payment_account_approvals`, `agent_ranking_snapshots`, `agent_ranking_overrides`. Float accounts: `database/03`. Live presence truth: Redis (`domains/13`, `infrastructure/05`) — only durable aggregates live here.

## 3. `agents`

DDL: `database/02 §5.2`. Discipline: `status` mutates only through the Agents module's transition API, which enforces the permission matrix (Spec §3.5) and the fraud-surface restriction (fraud-originated calls can request only BLOCKED/RISK_FROZEN — enforced structurally: the fraud-facing API has no other verbs). Every transition writes an audit event with before/after + reason, and emits the outbox event whose consumers execute the disposition matrix (Spec §3.6): Withdrawals reacts (freeze/redirect per state), Routing removes the agent from candidacy, Presence marks lifecycle-restricted. `is_sub_agent` is descriptive; authority derives from hierarchy rows, not this flag.

## 4. Hierarchy tables

**`agent_hierarchy_current`** — `agent_id` UNIQUE, `parent_agent_id` nullable (NULL = tenant/main level), `updated_at`, composite tenant FKs both sides. Reparent = single-row update under the module's per-tenant hierarchy advisory lock, after the recursive cycle check (an agent may never become its own descendant, Spec §19.3) inside the same transaction.

**`agent_hierarchy_history`** — append-only: `agent_id`, `parent_agent_id`, `effective_from`, `effective_to` (NULL = current), `actor_id`. Reparenting closes the open row (`effective_to = now()`) and inserts the new one in one commit; exactly one open row per agent (partial unique `ix (agent_id) WHERE effective_to IS NULL`, registered in `database/10 §4`). Historical *reports* never query this table for transaction attribution — they read the per-assignment `effective_parent_agent_id` snapshots (Spec §38.1, §39.18); history exists for hierarchy audit and org-view time travel.

## 5. `agent_limit_overrides`

Full spec: `agent_id` (composite tenant FK), `limit_key TEXT` (closed application catalog = the key list in `domains/24 §3`, which is the normative owner of limit semantics, resolution order, and window boundaries — deposit/withdrawal min/max, daily amounts/counts, concurrency, manual-deposit caps, per-method variants via `payment_method_id` nullable column; player-side keys are tenant-level only and never appear here), `value NUMERIC(18,2)`/`value_int` (typed pair; exactly one non-null via CHECK), `active`, actor/timestamps. `UNIQUE (agent_id, limit_key, payment_method_id)`. Resolution order Agent → Tenant → SaaS default (Spec §20) is computed in the module inside the deciding transaction (`domains/24 §3`); **financially consumed limits are snapshotted into the transaction at creation** (e.g., `max_reassignments`) — mid-flight config changes affect new requests only (Spec §2.6).

## 6. `agent_presence_aggregates`

Durable rollups only (live truth in Redis, `domains/13`): `agent_id`, `period_start`, `period_kind` (`DAY` baseline), and the Spec §11.6 report columns — `logged_in_seconds`, `connected_seconds`, `active_screen_seconds`, `idle_seconds`, `away_seconds`, `processing_seconds`, `availability_pct`, plus `heartbeat_gaps`, `synthetic_suspect_score`. `UNIQUE (agent_id, period_kind, period_start)`. Written by the aggregation job (`backend/06`) idempotently (UPSERT on the unique); Redis loss costs at most the current uncommitted window (Spec §39.20) — accepted and documented. Never consulted by routing (routing reads live presence only).

## 7. Payment accounts

DDL: `database/02 §5.4`. Elaborations:

- **Version rows are the identifier truth.** `agent_payment_accounts.current_version_id` points at the newest; edits insert a new version (Spec §9.5) under the module's per-agent lock; deposit snapshots pin `account_version_id` so history is join-free.
- **`agent_payment_account_approvals`** — full spec: `account_id` FK, `requested_version_id`, `mode_applied` (`AUTO_APPROVE`/`ADMIN_APPROVAL_REQUIRED` — snapshot of the resolved tenant/agent-override mode, Spec §9.3), `status` (`PENDING/APPROVED/REJECTED`), `decided_by`, `decided_at`, `note`. Append-per-request; account `status` transitions PENDING_APPROVAL→ACTIVE only via an APPROVED row in the same commit.
- **Ceilings** (≤6 stored/method, ≤3 active total, ≤1 active/method defaults; tenant-configurable — Spec §9.1): counted under the per-agent lock; the one-active-per-method default is additionally DB-backed by `ux_one_active_per_method` with the documented drop path.
- **Activation/switch vs routing race** (Spec §40.13): routing snapshots the account inside the assignment commit; activation takes the same per-agent lock — the snapshot therefore always reflects a consistent account state; a deactivation after snapshot is irrelevant to that deposit by design.

## 8. Telegram connections

Full spec: `agent_id`, `telegram_numeric_id BIGINT` (never username, Spec §10.1), `is_primary`, `label`, `linked_at`, `disconnected_at`, `linked_via_token_id` (audit linkage to the consumed one-time token record). `UNIQUE (tenant_id, agent_id, telegram_numeric_id)`; active set = `disconnected_at IS NULL`; per-tenant max connected identities enforced in-module (config value, Spec §10.2). Rows never delete — disconnect is timestamped (notification-delivery audit trail). Token issuance/consumption rows live with the Telegram module (`domains/16`) and are short-retention.

## 9. Ranking rows

**`agent_ranking_snapshots`** — per `database/02 §6`: `(tenant_id, domain, period_key, agent_id)` UNIQUE with `rank`, `score NUMERIC(12,6)`, `config_version`, `calculated_at`, plus `previous_rank`/`delta` denormalized for the movement view (Spec §18.5-style visibility). Append-only; the *published* rank consumed by routing weight is the latest period per domain.

**`agent_ranking_overrides`** — `agent_id`, `domain`, `automatic_score/rank`, `override_score/rank`, `effective_score/rank`, `reason`, `actor_id`, `created_at`, `expires_at_ranking_run` (the *next scheduled run's* period key — expiry is by run execution, not wall-clock), `version INTEGER` optimistic guard (two-admin conflict, Spec §40.10: second writer's stale version ⇒ 409), `superseded_by` self-FK for the append-style history. Scheduled runs (and `run_now` per its ODR-defaulted semantics, Spec §18.10) clear overrides by writing the new snapshot and marking overrides expired in the same job transaction.

## 10. Query paths and indexes

| Consumer | Query shape | Index |
|---|---|---|
| Routing candidate build | tenant + `status='ACTIVE'` + method-active account join | `ix_agents_tenant_status`; `ux_one_active_per_method` as the account probe |
| Backoffice agent list | tenant + status/name filters | `ix_agents_tenant_status` + `ux (tenant_id, public_ref)`; name search via trigram only if `database/10` justifies |
| Approval queue | PENDING approvals per tenant | partial `ix (tenant_id) WHERE status='PENDING'` on approvals (`database/10 §4`) |
| Ranking dashboards | latest snapshot per domain + movement | snapshot UNIQUE (period-key descending scan) |
| Activity report | aggregates by agent/date range | `UNIQUE (agent_id, period_kind, period_start)` range scan |
| Hierarchy org view | current tree per tenant | `agent_hierarchy_current` full-tenant read (small) ; history by agent for time travel |

## 11. Authorization

Lifecycle transitions per the Spec §3.5 permission matrix; account approval, limit overrides, ranking overrides, Telegram disconnect are separately permissioned (`security/03`); ranking override + lifecycle block are on the dangerous list (MFA re-auth). Agents see only their own rows via the agent guard scope.

## 12. Concurrency

Per-agent module lock (accounts/ceilings/hierarchy child ops); per-tenant hierarchy lock for reparent+cycle check; optimistic `version` on ranking overrides; everything financial defers to `backend/04` (this group holds no money rows).

## 13. Audit & observability

All mutations audited with before/after (Spec §35). Gauges: agents by status per tenant, PENDING approvals age, override count vs next run, aggregates-job lag, Telegram active-connection counts; anomalies (e.g., rapid account switching, Spec §22.1) computed by Fraud from these tables' event stream.

## 14. Edge cases / failure modes

Reparent during transaction flight (Spec §39.18): harmless — attribution reads assignment snapshots. Aggregation job duplicate run: UPSERT idempotent. Approval mode changed while a request is PENDING: `mode_applied` snapshot governs that request; new requests use the new mode. Blocked agent's Telegram: connections persist (notifications gated by lifecycle in the Notifications module, not by row deletion).

## 15. Tests / acceptance criteria

Cycle-prevention property test (random reparent sequences never yield a cycle; violating call rejected); one-open-history-row constraint test; account-version immutability test (edit ⇒ new version, old row byte-identical); ceiling tests at each configurable bound incl. concurrent activation attempts; override version-conflict test; snapshot-vs-live attribution test (reparent then run report ⇒ old parent attribution). Acceptance: every Spec §3.6 disposition consumer has an integration test triggered by a status-change event.

## 16. Open decisions

Active-account default totals (ODR / Spec §50.1-adjacent item 3 of §67 assumptions — schema supports any ceiling); presence aggregate retention window (ODR §50.8 class).

## 17. Dependencies / implementation notes

Deploys across E4 (core group), E10 (presence aggregates), E12 (ranking rows). The `limit_key` catalog is a code-owned enum-like constant exported for validation and docs-lint, mirroring the map-export pattern of `database/04 §14`.

## 18. Transfer relationship and policy snapshot contract

`agent_hierarchy_history` includes id BIGINT and tenant_id, UNIQUE(tenant_id,id), composite child/parent agent FKs. Its relationship/effective_from/actor are immutable; only effective_to closes the old version in an audited reparent transaction. `float_transfers.hierarchy_history_id` links the exact normal transfer relationship version, rechecked under the shared tenant hierarchy advisory protocol before account locks (`backend/04 §5`). Transfers do not grant hierarchy editing or child read access. Lifecycle writers that need financial locks take all required accounts before agent rows; eliminate agent→account lock inversions on these paths. Limits basis is per key in `domains/24`, not universally request-creation time.
