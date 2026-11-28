# Source guide — database/07

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/07-AUTHORIZATION-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md). SHA-256: `337d42798b02e21647a930fb083407a8a774614e2ef2d9233e6b0b5ca52cf709`.

Primary planning allocation: [E2](../../engineering/E02/README.md). Consuming work packages: [E2.01](../../engineering/E02/E2.01/README.md), [E2.02](../../engineering/E02/E2.02/README.md), [E2.03](../../engineering/E02/E2.03/README.md), [E2.05](../../engineering/E02/E2.05/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E8.04](../../engineering/E08/E8.04/README.md), [E8.08](../../engineering/E08/E8.08/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC034-S001: Document preamble and metadata](#src034-s001)
- [SRC034-S002: DATABASE 07 — AUTHORIZATION SCHEMA](#src034-s002)
- [SRC034-S003: Identity + IAM table group: users, permissions, roles, overrides, grant boundaries, dual approval, MFA re-auth, API credentials, sessions](#src034-s003)
- [SRC034-S004: 1. Purpose](#src034-s004)
- [SRC034-S005: 2. Scope / Non-goals](#src034-s005)
- [SRC034-S006: 3. Identity tables](#src034-s006)
- [SRC034-S007: 4. Permission structure tables](#src034-s007)
- [SRC034-S008: 4.1 Resolver support contract](#src034-s008)
- [SRC034-S009: 5. `dual_approval_requests` usage](#src034-s009)
- [SRC034-S010: 6. `mfa_reauth_events`](#src034-s010)
- [SRC034-S011: 7. `api_credentials`](#src034-s011)
- [SRC034-S012: 8. Query paths and indexes](#src034-s012)
- [SRC034-S013: 9. Authorization (about these tables themselves)](#src034-s013)
- [SRC034-S014: 10. Concurrency](#src034-s014)
- [SRC034-S015: 11. Audit & observability](#src034-s015)
- [SRC034-S016: 12. Edge cases / failure modes](#src034-s016)
- [SRC034-S017: 13. Tests / acceptance criteria](#src034-s017)
- [SRC034-S018: 14. Open decisions](#src034-s018)
- [SRC034-S019: 15. Dependencies / implementation notes](#src034-s019)
- [SRC034-S020: 16. New approval bindings (CHG-0007)](#src034-s020)
- [SRC034-S021: 17. Stable credential lineage for revisioned reconciliation](#src034-s021)
- [SRC034-S022: 17.1 Additional approval action types](#src034-s022)

<a id="src034-s001"></a>

## SRC034-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.1
---


---

<a id="src034-s002"></a>

## SRC034-S002 — DATABASE 07 — AUTHORIZATION SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 07 — AUTHORIZATION SCHEMA

---

<a id="src034-s003"></a>

## SRC034-S003 — Identity + IAM table group: users, permissions, roles, overrides, grant boundaries, dual approval, MFA re-auth, API credentials, sessions

Original source lines 11–17. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Identity + IAM table group: users, permissions, roles, overrides, grant boundaries, dual approval, MFA re-auth, API credentials, sessions

**Classification:** NORMATIVE sub-owner (under `database/02`) for the authorization/identity table group's column semantics and query paths. Shapes fixed by `database/02 §5.13, §6`. Resolution semantics (precedence, deny-wins, anti-escalation): `security/03` is the owner and is only referenced here.
**Source requirements:** Spec §3.1–3.2, §5 (all), §37.1–37.3, §37A.8–37A.9.

---


---

<a id="src034-s004"></a>

## SRC034-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give the IAM tables their full physical specification and bind them to the resolver, cache, and audit behaviors they must support — without restating the resolution algorithm owned by `security/03`.


---

<a id="src034-s005"></a>

## SRC034-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Tables: `saas_users`, `tenant_users`, `user_sessions`, `permissions`, `roles`, `role_permissions`, `user_roles`, `user_permission_overrides`, `platform_grant_boundaries`, `dual_approval_requests` (usage; DDL in `database/02 §5.13`), `mfa_reauth_events`, `api_credentials`. Not here: password/MFA mechanics (`backend/08`), permission strings' meanings (`security/03` catalog), session-store internals.


---

<a id="src034-s006"></a>

## SRC034-S006 — 3. Identity tables

Original source lines 26–33. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Identity tables

**`saas_users` / `tenant_users`** — deliberately separate tables (separate auth realms, no shared login surface; a SaaS identity can never be "accidentally" resolved in a tenant realm). Full spec (both, tenant_users adds `tenant_id`):

`id`, `email` (`UNIQUE` global for saas; `UNIQUE (tenant_id, email)` for tenant), `display_name`, `password_hash` (current Laravel-supported algorithm; algorithm tag embedded), `status` (`ACTIVE/DISABLED/LOCKED`), `mfa_enrolled BOOLEAN`, `mfa_secret_ref TEXT` (secret-store reference, never the secret — Spec §37.3), `failed_login_count`, `locked_until`, timestamps. Agents are **not** in these tables — agent identity lives on `agents` with its own portal guard (`backend/08`); staff and agent realms never overlap.

**`user_sessions`** — visibility/revocation projection of the session store (Spec §37.1): `user_realm` (`SAAS/TENANT/AGENT`), `user_id`, `session_ref` (hashed), `ip`, `device_label`, `created_at`, `last_seen_at`, `revoked_at`, `revoked_by`. Revocation writes here and invalidates the store; listing "your devices" reads here. Retention-bounded.


---

<a id="src034-s007"></a>

## SRC034-S007 — 4. Permission structure tables

Original source lines 34–47. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Permission structure tables

**`permissions`** — `key TEXT UNIQUE` exactly matching the Spec §5.4 strings (seeded by migration; additions only via PR that also updates `security/03`), `category`, `description`, `dangerous BOOLEAN` (mirror of the dangerous list for query convenience — `security/03` list remains the owner; a docs-lint check keeps them equal), `saas_only BOOLEAN` (e.g., iframe.* — Spec §6.1).

**`roles`** — `tenant_id` nullable (NULL = SaaS-provided template), `name`, `is_template BOOLEAN`, `cloned_from_role_id` nullable self-FK (template cloning lineage, Spec §5.2), `active`, timestamps; `UNIQUE (tenant_id, name)`.

**`role_permissions`** — `role_id`, `permission_id`, `UNIQUE (role_id, permission_id)`. Grants only — role-level deny does not exist (denial is user-override-level or absence); keeps resolution monotone below the override layer.

**`user_roles`** — `user_realm`, `user_id`, `role_id`, `granted_by`, `granted_at`; `UNIQUE (user_realm, user_id, role_id)`.

**`user_permission_overrides`** — `user_realm`, `user_id`, `permission_id`, `effect CHECK (effect IN ('ALLOW','DENY'))`, `granted_by`, `reason`, timestamps; `UNIQUE (user_realm, user_id, permission_id)` — one override per user+permission; changing it is an UPDATE with full audit (before/after), not a second row. Deny wins at resolution (`security/03`).

**`platform_grant_boundaries`** — `UNIQUE (permission_id)` rows marking what tenants may grant at all; absence = not tenant-grantable (deny-by-default ceiling, Spec §5.5). Optional `max_scope` column reserved; V1 is binary presence. Only SaaS migrations/SaaS-permissioned endpoints write here.


---

<a id="src034-s008"></a>

## SRC034-S008 — 4.1 Resolver support contract

Original source lines 48–51. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.1 Resolver support contract

The resolver (`security/03`) computes: boundary ∩ (∪ role grants) then applies user overrides with deny-wins. Schema obligations: all five tables carry `updated_at`; every write bumps a per-user **permission epoch** (Redis key, `infrastructure/05`) invalidating the cached effective-permission set; boundary changes bump a per-tenant epoch. Cache is a helper only — the resolver can always recompute from these tables (Redis loss degrades latency, never correctness).


---

<a id="src034-s009"></a>

## SRC034-S009 — 5. `dual_approval_requests` usage

Original source lines 52–57. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. `dual_approval_requests` usage

The public approval `id` in API responses/routes is the opaque UUID `public_ref` from `database/02 §5.13`, never the internal BIGINT primary key. Resolve it with the authenticated tenant before checking subject/action authority. Debt/transfer policy APIs likewise serialize their immutable `public_ref` UUID as `policy_id` or route `{id}`; internal case/approval composite FKs still use BIGINT. Opaque identifiers do not replace tenant checks (`api/01`).

DDL + distinct-approver CHECK + one-PENDING partial unique: `database/02 §5.13`. Usage discipline: initiator creates PENDING with `payload_hash`; approver (different user, verified by CHECK + resolver permission) approves; the **executing financial transaction** re-reads the APPROVED row `FOR UPDATE`, verifies `payload_hash` equality with the actual execution payload, and marks EXECUTED in the same commit (`backend/04` Flows 14–16 pattern) — one approval can never execute twice, and an approval never authorizes a *different* payload. Expiry job moves stale PENDING→EXPIRED. `action_type` values are a code-owned catalog (freeze exits, resolve-on-behalf variants, threshold-gated adjustments per ODR §50.9, `FUNDING_REQUEST_APPROVE` for `domains/29 §5` cash-outs/threshold-gated top-ups (RV-003: every exit of the funding request from `APPROVED` — reject, withdraw, expiry — CAS-settles this row `PENDING → REJECTED|EXPIRED` (withdrawal/rejection uses REJECTED with settlement reason) in the same commit, and execution requires the row `FOR UPDATE` in `APPROVED`, so a late second approval can never execute a settled request), `DEPOSIT_REVERSAL_RECREDIT` for `domains/25 §4.3` — both reuse this exact execution pattern: the executing Flow 17/18/21 closure re-reads the APPROVED row `FOR UPDATE`, checks `payload_hash`, marks EXECUTED in the same commit).


---

<a id="src034-s010"></a>

## SRC034-S010 — 6. `mfa_reauth_events`

Original source lines 58–61. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. `mfa_reauth_events`

Step-up evidence (Spec §37.1 + dangerous-permission wiring): `user_realm`, `user_id`, `action_type`, `succeeded BOOLEAN`, `ip`, `session_ref`, `created_at`. Append-only. Consumption model: a dangerous action's handler requires a *recent successful* row (freshness window per action class, config) for this user+action; the check runs server-side in the handler — the row is evidence, the requirement is code. Retention: audit class.


---

<a id="src034-s011"></a>

## SRC034-S011 — 7. `api_credentials`

Original source lines 62–65. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. `api_credentials`

Provider/tenant machine credentials — **metadata only** (Spec §37.3; secret material in the secret store): `tenant_id`, `integration_id` nullable, `credential_type` (`OAUTH_CLIENT/HMAC_KEY/MTLS_REF`), `key_ref` (secret-store pointer), `scopes JSONB`, `status` (`ACTIVE/REVOKED`), `rotated_from_id` self-FK (rotation lineage, Spec §39.27), `expires_at`, created/revoked actor+timestamps. `UNIQUE (tenant_id, integration_id, credential_type, status)` partial on ACTIVE where single-active applies (per credential_type policy). Rotation = insert new + revoke old in one commit; idempotency cache-miss after rotation is by design — `provider_intents` permanence carries the dedup (Spec §30.9, `database/02 §5.11`).


---

<a id="src034-s012"></a>

## SRC034-S012 — 8. Query paths and indexes

Original source lines 66–76. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Query paths and indexes

| Consumer | Query shape | Index |
|---|---|---|
| Resolver (cache miss) | all grants/overrides for one user + tenant boundary | the four `UNIQUE` composites double as lookup indexes; boundary full-read (small) |
| Login | email within realm | email uniques |
| Session list/revoke | by user, active first | `ix (user_realm, user_id, revoked_at)` (`database/10 §4`) |
| Dual-approval queues | PENDING per tenant/action | `ux_one_pending_dual` + `ix (tenant_id, status, created_at)` |
| Credential admin | per integration, ACTIVE | the partial unique |
| Permission admin UI | effective-view per user | resolver output (computed), never an SQL emulation drifting from `security/03` |


---

<a id="src034-s013"></a>

## SRC034-S013 — 9. Authorization (about these tables themselves)

Original source lines 77–80. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Authorization (about these tables themselves)

Permission administration is itself high-risk (Spec §40.12): role/override/boundary writes require the permission-admin permissions, are dangerous-listed (MFA re-auth), and are audited with before/after. Anti-self-escalation invariants (a user cannot grant beyond boundary; cannot self-grant permission-admin; cannot approve own dual request) are resolver/code-enforced (`security/03`) with the distinct-approver CHECK as the DB backstop for the last one.


---

<a id="src034-s014"></a>

## SRC034-S014 — 10. Concurrency

Original source lines 81–84. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Concurrency

Override/role edits are low-contention UPDATEs with audit; epoch bump ordering: DB commit first, then epoch bump (a lost bump self-heals at cache TTL — resolver correctness never depends on Redis, §4.1). Dual-approval execution races resolve at the `FOR UPDATE` + status CAS on the approval row.


---

<a id="src034-s015"></a>

## SRC034-S015 — 11. Audit & observability

Original source lines 85–88. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Audit & observability

Every write in this group is audited (Spec §35: permission/role changes, credential rotation/revocation metadata). Metrics: resolver cache hit rate, epoch-bump lag, PENDING dual-approval age, failed-MFA-reauth spikes (security signal → `security/11`), credential expiry horizon.


---

<a id="src034-s016"></a>

## SRC034-S016 — 12. Edge cases / failure modes

Original source lines 89–92. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Edge cases / failure modes

Role deleted/deactivated with users attached: soft-deactivate only; resolver treats inactive roles as non-granting; audit preserves history. Template updated by SaaS: cloned roles unaffected (lineage is provenance, not inheritance — tenants opted out of tracking by cloning; documented in `security/03`). Boundary tightened after tenant granted: resolver's boundary intersection makes the grant inert immediately; a sweep reports now-inert grants for cleanup rather than deleting silently.


---

<a id="src034-s017"></a>

## SRC034-S017 — 13. Tests / acceptance criteria

Original source lines 93–96. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Tests / acceptance criteria

Constraint tests: all uniques, distinct-approver CHECK, one-PENDING partial. Resolver-support tests: epoch invalidation on each table's write; Redis-down recompute correctness. Dual-approval: payload-hash mismatch rejection; double-execution race (two executors, one EXECUTED). Credential rotation: old revoked + new active atomically; intent-dedup survives rotation (`qa/06` per Spec §39.27). Anti-escalation suite green (`qa/09`). Acceptance: every Spec §5.5 rule maps to a resolver test or a constraint here, recorded in `97-CONSISTENCY-MATRIX.md`.


---

<a id="src034-s018"></a>

## SRC034-S018 — 14. Open decisions

Original source lines 97–100. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Open decisions

ODR §50.9 dual-control threshold amounts (mechanism ready); MFA re-auth freshness windows per action class (technical config, security-owner sign-off).


---

<a id="src034-s019"></a>

## SRC034-S019 — 15. Dependencies / implementation notes

Original source lines 101–104. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Dependencies / implementation notes

Deploys in E2 before any permissioned surface. Permission seed migration and `security/03` catalog are generated from one source file; docs-lint verifies the three artifacts (seed, catalog doc, `dangerous` flags) agree.


---

<a id="src034-s020"></a>

## SRC034-S020 — 16. New approval bindings (CHG-0007)

Original source lines 105–110. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. New approval bindings (CHG-0007)

Add action types `DEBT_POLICY_APPROVE`, `DEBT_WRITE_OFF`, `DEBT_EXTERNAL_RECOVERY`, `TRANSFER_CORRECTION`. Their payload hashes bind the exact tenant, resource, amount/currency, immutable policy version, evidence and correction link where applicable. Policy/financial authorization is rechecked on execution from PostgreSQL. Policy mutations require two distinct holders of `debt_writeoffs.policy.manage`; debt and external-recovery approvals use the distinct permissions in `security/03`; transfer correction uses `float_transfers.correct`.

All cases link approvals by composite tenant FKs. Initiation, rejection, withdrawal, expiry and execution follow the subject owner's full lifecycle. A case in retryable APPROVED may retain an APPROVED approval, but neither can be executed after a terminal settlement. Settling a subject cancels authority by setting unexecuted approval PENDING/APPROVED to REJECTED; stale PENDING expires to EXPIRED. There is no new CANCELLED state. Subject/account locking follows `backend/04 §5`; approval endpoints may not lock approval first then acquire accounts. One APPROVED/EXECUTED approval cannot authorize another payload or resource.


---

<a id="src034-s021"></a>

## SRC034-S021 — 17. Stable credential lineage for revisioned reconciliation

Original source lines 111–114. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Stable credential lineage for revisioned reconciliation

`api_credentials` exposes UNIQUE(tenant_id,id), gains immutable lineage_id UUID, and references `credential_lineages(tenant_id,id)` (`database/02 §5.19`). A root credential's lineage row references its creating credential and integration; rotation inherits that lineage. Migration derives each chain from rotated_from_id, checks no cycles/cross-tenant/integration links, and refuses ambiguous roots rather than merging unrelated credentials. Existing session credential bindings are preserved; a lineage query is the union of sessions in that authorized chain only. Revoked credentials cannot access endpoints even though their historical sessions remain in the authorized successor's lineage. Cursor signatures bind the current authenticated credential and immutable lineage; rotation may restart retrieval against the same revision but cannot reuse another credential's cursor.


---

<a id="src034-s022"></a>

## SRC034-S022 — 17.1 Additional approval action types

Original source lines 115–117. Mapping: document-level fallback. Review queue: E2.01, E2.02, E2.03, E2.05, E6.06, E7.08, E8.04, E8.08. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 17.1 Additional approval action types

Register `STATEMENT_CORRECTION` for manual replacement requests and `TRANSFER_POLICY_APPROVE` for risk-frozen-recipient policy opt-in. Their exact subject versions and evidence enter the payload hash. Normal automatic source correction notices require service provenance, not a fabricated staff approval. Risk exception checker additionally holds the risk permission specified in `security/03 §14.1`.
