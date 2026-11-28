# Source guide — database/02

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md). SHA-256: `b97fedfad41385770098b8e80602b547bd4644b3872c133503ff1a1a07a6f35d`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.04](../../engineering/E00/E0.04/README.md), [E1.01](../../engineering/E01/E1.01/README.md), [E1.02](../../engineering/E01/E1.02/README.md), [E1.03](../../engineering/E01/E1.03/README.md), [E1.05](../../engineering/E01/E1.05/README.md), [E2.05](../../engineering/E02/E2.05/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E3.01](../../engineering/E03/E3.01/README.md), [E3.02](../../engineering/E03/E3.02/README.md), [E3.03](../../engineering/E03/E3.03/README.md), [E3.07](../../engineering/E03/E3.07/README.md), [E3.08](../../engineering/E03/E3.08/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E4.01](../../engineering/E04/E4.01/README.md), [E4.03](../../engineering/E04/E4.03/README.md), [E4.04](../../engineering/E04/E4.04/README.md), [E4.05](../../engineering/E04/E4.05/README.md), [E5.01](../../engineering/E05/E5.01/README.md), [E5.02](../../engineering/E05/E5.02/README.md), [E5.06](../../engineering/E05/E5.06/README.md), [E6.01](../../engineering/E06/E6.01/README.md), [E7.01](../../engineering/E07/E7.01/README.md), [E7.03](../../engineering/E07/E7.03/README.md), [E8.01](../../engineering/E08/E8.01/README.md), [E8.03](../../engineering/E08/E8.03/README.md), [E9.01](../../engineering/E09/E9.01/README.md), [E11.01](../../engineering/E11/E11.01/README.md), [E12.02](../../engineering/E12/E12.02/README.md), [E12.03](../../engineering/E12/E12.03/README.md), [E12.05](../../engineering/E12/E12.05/README.md), [E13.03](../../engineering/E13/E13.03/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E15.01](../../engineering/E15/E15.01/README.md), [E1.06](../../engineering/E01/E1.06/README.md), [E4.02](../../engineering/E04/E4.02/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [E7.04](../../engineering/E07/E7.04/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E5.05](../../engineering/E05/E5.05/README.md), [E5.04](../../engineering/E05/E5.04/README.md), [E0.05](../../engineering/E00/E0.05/README.md), [E8.04](../../engineering/E08/E8.04/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E13.04](../../engineering/E13/E13.04/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E8.08](../../engineering/E08/E8.08/README.md), [E14.03](../../engineering/E14/E14.03/README.md), [E14.04](../../engineering/E14/E14.04/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [E6.02](../../engineering/E06/E6.02/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E7.05](../../engineering/E07/E7.05/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E10.05](../../engineering/E10/E10.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC029-S001: Document preamble and metadata](#src029-s001)
- [SRC029-S002: DATABASE 02 — FULL DATABASE SCHEMA](#src029-s002)
- [SRC029-S003: Physical PostgreSQL design for all platform entities](#src029-s003)
- [SRC029-S004: 1. Purpose](#src029-s004)
- [SRC029-S005: 2. Scope / Non-goals](#src029-s005)
- [SRC029-S006: 3. Global conventions](#src029-s006)
- [SRC029-S007: 4. Entity inventory by domain](#src029-s007)
- [SRC029-S008: 4.1 Platform / Tenant](#src029-s008)
- [SRC029-S009: 4.2 Authorization / Identity](#src029-s009)
- [SRC029-S010: 4.3 Player](#src029-s010)
- [SRC029-S011: 4.4 Agent](#src029-s011)
- [SRC029-S012: 4.5 Finance (full detail in `database/03`)](#src029-s012)
- [SRC029-S013: 4.6 Deposit](#src029-s013)
- [SRC029-S014: 4.7 Withdrawal](#src029-s014)
- [SRC029-S015: 4.8 Provider integration](#src029-s015)
- [SRC029-S016: 4.9 Iframe / checkout](#src029-s016)
- [SRC029-S017: 4.10 Risk / audit / events](#src029-s017)
- [SRC029-S018: 5. Full DDL — key tables](#src029-s018)
- [SRC029-S019: 5.1 `tenants`](#src029-s019)
- [SRC029-S020: 5.2 `agents`](#src029-s020)
- [SRC029-S021: 5.3 `tenant_withdrawal_reasons`](#src029-s021)
- [SRC029-S022: 5.4 `agent_payment_accounts` + versions](#src029-s022)
- [SRC029-S023: 5.5 `deposit_requests`](#src029-s023)
- [SRC029-S024: 5.6 `manual_deposits`](#src029-s024)
- [SRC029-S025: 5.7 `withdrawal_requests`](#src029-s025)
- [SRC029-S026: 5.8 `withdrawal_assignments`](#src029-s026)
- [SRC029-S027: 5.9 `provider_operations`](#src029-s027)
- [SRC029-S028: 5.10 `inbound_provider_callbacks` (inbox / replay shield)](#src029-s028)
- [SRC029-S029: 5.11 `idempotency_records` + `provider_intents`](#src029-s029)
- [SRC029-S030: 5.12 `checkout_sessions`](#src029-s030)
- [SRC029-S031: 5.13 `dual_approval_requests`](#src029-s031)
- [SRC029-S032: 5.14 `audit_events`, `transaction_state_events`, `outbox_messages`](#src029-s032)
- [SRC029-S033: 5.15 Feature toggles (`feature_catalog`, `platform_feature_boundaries`, `tenant_features`, `tenant_features_history`, `agent_feature_allowances`) — CHG-0005](#src029-s033)
- [SRC029-S034: 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10)](#src029-s034)
- [SRC029-S035: 5.17 Debt resolution (owners: domains/30, database/03)](#src029-s035)
- [SRC029-S036: 5.18 Parent/sub-agent transfers (owner domains/31)](#src029-s036)
- [SRC029-S037: 5.19 Report admission, durable captures and statement revisions (owner domains/20)](#src029-s037)
- [SRC029-S038: 5.20 Durable player and on-behalf cap consumption (owner domains/24)](#src029-s038)
- [SRC029-S039: 6. Column-spec summaries for ● tables](#src029-s039)
- [SRC029-S040: 7. Index strategy summary](#src029-s040)
- [SRC029-S041: 8. Retention & partitioning register](#src029-s041)
- [SRC029-S042: 9. Authorization at the database layer](#src029-s042)
- [SRC029-S043: 10. Constraint catalog (master prompt §12) — where each rule is enforced](#src029-s043)
- [SRC029-S044: 10.1 DB-enforced (constraint/unique/check/trigger)](#src029-s044)
- [SRC029-S045: 10.2 Application-enforced (SQL alone impractical) — with compensating detection](#src029-s045)
- [SRC029-S046: 11. Edge cases / failure modes](#src029-s046)
- [SRC029-S047: 12. Tests / acceptance criteria](#src029-s047)
- [SRC029-S048: 13. Open decisions](#src029-s048)
- [SRC029-S049: 14. Dependencies / implementation notes](#src029-s049)
- [SRC029-S050: Addendum (R-005) — typed tenant settings added by the audit corrections](#src029-s050)

<a id="src029-s001"></a>

## SRC029-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/02
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src029-s002"></a>

## SRC029-S002 — DATABASE 02 — FULL DATABASE SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 02 — FULL DATABASE SCHEMA

---

<a id="src029-s003"></a>

## SRC029-S003 — Physical PostgreSQL design for all platform entities

Original source lines 11–18. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Physical PostgreSQL design for all platform entities

**Classification:** NORMATIVE. Normative owner of the physical schema: table names, columns, types, constraints, and DDL shape. The per-domain schema documents (`database/04–09`) elaborate usage patterns and query paths for their table groups but may not alter names/types/constraints defined here. The financial core tables (float account, ledger, exposure, hold, PendingReversal, external-reference registry) are specified here at inventory level and owned in full detail by `database/03-FINANCIAL-LEDGER-SCHEMA.md`.
**Source requirements:** Spec §4.2, §29.4, §29.15, §30.9, §33, §38 (all), §46; master prompt §11–§12.
**Depends on:** `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` (the transaction/locking behavior this schema must make safe), `database/11-MIGRATION-STANDARDS.md` (how any of this evolves).

---


---

<a id="src029-s004"></a>

## SRC029-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define the production PostgreSQL schema: every table's purpose, columns, types, nullability, keys, uniqueness, checks, indexes, immutability, encryption, versioning, retention, and partitioning posture — concretely enough that migrations can be written from this document without reinterpreting the product specification.


---

<a id="src029-s005"></a>

## SRC029-S005 — 2. Scope / Non-goals

Original source lines 23–26. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: all persistent entities of the platform. Not in scope: Redis key design (`infrastructure/05`), object-storage layout (`backend/09`), warehouse/analytics schemas (`infrastructure/10` when justified), and the transaction/locking semantics themselves (`backend/04`).


---

<a id="src029-s006"></a>

## SRC029-S006 — 3. Global conventions

Original source lines 27–58. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Global conventions

*Source requirement: Spec §4.2, §29.15, §38.*

1. **Primary keys.** `id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY` on every table. Public-facing identifiers are separate opaque reference strings (`DP-…`, `WD-…`, `MD-…`) or UUIDs, never the numeric PK. Numeric PKs keep index/FK footprint small at ledger volume; opaque references prevent enumeration (with §37A.21 uniform-404 handled at app layer). **Reference generation (DEC-001, audit P0-002):** `DP-`/`WD-`/`MD-` references are prefix + 26-char ULID — **globally unique by construction** (`UNIQUE (reference)` effective; `UNIQUE (tenant_id, reference)` retained for scoped lookups), never per-tenant-sequential or short-random; the finality index is additionally tenant-scoped (`database/03 §4`). **Currency catalog (CHG-0005; DDL relocated here by R4-001 — physical schema stays with this document, semantics with `backend/11 §3`):**

```sql
CREATE TABLE currencies (
  code         CHAR(3) PRIMARY KEY,          -- ISO 4217
  minor_units  SMALLINT NOT NULL CHECK (minor_units BETWEEN 0 AND 4),
  enabled      BOOLEAN NOT NULL DEFAULT FALSE,
  display_name TEXT NOT NULL
);
-- tenants.operating_currency REFERENCES currencies(code); the "enabled only" and
-- "minor_units ≤ column scale" gates are app+migration-lint enforced (backend/11 §3.2, §10.2 row).
```

`tenants.operating_currency` references `currencies(code)` (FK in §5.1) and may reference only an enabled row; seed values, the column-scale gate, and the per-currency `minor_units` rule are owned by `backend/11 §3`.
2. **Tenant key.** Every tenant-scoped table carries `tenant_id BIGINT NOT NULL REFERENCES tenants(id)`, positioned first in composite indexes ("tenant-leading indexes", Spec §38).
3. **Tenant-consistency FKs.** To make cross-tenant references *unrepresentable*, tenant-scoped parents expose `UNIQUE (tenant_id, id)` and children reference them compositely: `FOREIGN KEY (tenant_id, agent_id) REFERENCES agents (tenant_id, id)`. This is applied to every financial parent/child pair (master prompt §12 "tenant FK consistency"). The redundant unique index cost is accepted for the financial tables; low-risk config tables may use plain FKs (marked per table).
4. **Money.** `NUMERIC(18,2) NOT NULL` for all monetary amounts. Never `float`/`double`/`real` — a migration-lint rule rejects them. Currency scale is validated at the application boundary per tenant currency (Spec §30.10) under the `backend/11 §3.2/§6` rule (a currency is enableable only while `minor_units ≤` the column scale); if a future currency needs more scale the column is widened via EXPAND (never narrowed). Every money-bearing row carries `currency CHAR(3) NOT NULL`; currency-coherence checks are app+reconciliation-enforced (§10.4).
5. **Statuses.** `TEXT NOT NULL CHECK (status IN (…))` — **never PostgreSQL native ENUM** for evolving application state machines (Spec §29.15.1). CHECK lists are widened in EXPAND steps before writers emit new values.
6. **Timestamps.** `TIMESTAMPTZ` everywhere, stored UTC, server/DB time authoritative (Spec §37.10). Standard columns: `created_at TIMESTAMPTZ NOT NULL DEFAULT now()`, `updated_at TIMESTAMPTZ NOT NULL DEFAULT now()` (updated by app; absent on append-only tables, which have no updates).
7. **Immutability tiers.**
   - **Append-only:** `agent_float_ledger_entries`, `audit_events`, `transaction_state_events`, `*_snapshots`, `inbound_provider_callbacks`, `webhook_deliveries` result rows. The application DB role has **no UPDATE/DELETE grant** on these (except narrowly whitelisted status columns where noted); a belt-and-braces trigger raises on UPDATE/DELETE of protected columns (`database/03 §7`).
   - **Insert-then-controlled-update:** transaction tables (status/version columns mutate under CAS; snapshot columns never mutate — trigger-protected where cheap).
   - **Mutable config:** tenant settings/branding etc., always paired with audit events, and with `*_history` tables where the spec requires historical fidelity.
8. **Soft delete.** Nothing financial is ever deleted. Config rows use `active BOOLEAN` / `deactivated_at`, never row deletion (agents, payment accounts, reasons, methods).
9. **Naming.** `snake_case` plural tables; FK columns `<singular>_id`; partial indexes named `ix_<table>_<cols>__<predicate>`; check constraints `ck_<table>_<rule>`; uniques `ux_<table>_<cols>`.
10. **PII split.** Sensitive payout/player values live in dedicated side tables with masked rendering columns, keyed-HMAC search tokens, and encrypted full values supporting crypto-erasure (Spec §38.6). Main financial rows store only the side-table reference + masked display string, so financial/audit rows stay immutable while PII retention is independently satisfiable.
11. **Retention & partitioning posture** per table is listed in its spec row; partitioning is *prepared* (keys chosen) but only *enabled* when volume thresholds in `database/10` are met.


---

<a id="src029-s007"></a>

## SRC029-S007 — 4. Entity inventory by domain

Original source lines 59–62. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Entity inventory by domain

Depth legend: ★ full DDL below · ● column-spec table · ○ inventory + owning doc.


---

<a id="src029-s008"></a>

## SRC029-S008 — 4.1 Platform / Tenant

Original source lines 63–75. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.1 Platform / Tenant

| Table | Depth | Purpose |
|---|---|---|
| `tenants` | ★ | Tenant registry, isolation root |
| `tenant_branding` | ● | White-label fields (Spec §4.1) |
| `tenant_settings` | ● | Operational config (expiry, SLA, presence, limits defaults) |
| `tenant_settings_history` | ● | Immutable prior versions of settings |
| `tenant_payment_methods` | ● | Tenant-enabled method config over SaaS catalog |
| `payment_methods_catalog` | ● | SaaS master catalog (Spec §7) |
| `tenant_presence_policies`, `tenant_routing_policies`, `tenant_ranking_policies` | ● | Per-domain policy config with INHERIT/CUSTOM |
| `tenant_withdrawal_reasons` | ★ | Reason engine config (Spec §16.17) |


---

<a id="src029-s009"></a>

## SRC029-S009 — 4.2 Authorization / Identity

Original source lines 76–88. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.2 Authorization / Identity

| Table | Depth | Purpose |
|---|---|---|
| `saas_users`, `tenant_users` | ● | Staff identities (separate tables; separate auth realms) |
| `permissions` | ● | Global permission catalog rows (string keys from Spec §5.4) |
| `roles`, `role_permissions` | ● | Tenant role templates + grants |
| `user_roles`, `user_permission_overrides` | ● | Assignment + per-user ALLOW/DENY (deny wins, Spec §5.5.3) |
| `platform_grant_boundaries` | ● | SaaS ceiling of tenant-grantable permissions (Spec §5.5.1) |
| `dual_approval_requests` | ★ | Maker/checker records for dual-controlled actions |
| `mfa_reauth_events` | ● | Recorded step-up authentications for dangerous actions |
| `api_credentials` | ● | Provider/API credential metadata (secrets in KMS, Spec §37.3) |


---

<a id="src029-s010"></a>

## SRC029-S010 — 4.3 Player

Original source lines 89–95. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.3 Player

| Table | Depth | Purpose |
|---|---|---|
| `player_refs` | ● | (tenant, integration, provider player id), masked display, first_seen |
| `player_pii_vault` | ● | §38.6 side table: encrypted values + HMAC search tokens |


---

<a id="src029-s011"></a>

## SRC029-S011 — 4.4 Agent

Original source lines 96–108. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.4 Agent

| Table | Depth | Purpose |
|---|---|---|
| `agents` | ★ | Lifecycle status, identity; never deleted |
| `agent_hierarchy_current`, `agent_hierarchy_history` | ● | Parent links now / at any time (Spec §19) |
| `agent_limit_overrides` | ● | Per-agent limit overrides (Spec §20 inheritance) |
| `agent_presence_aggregates` | ● | Durable presence rollups (raw presence lives in Redis) |
| `agent_telegram_connections` | ● | Numeric Telegram IDs, primary/secondary, disconnectable |
| `agent_payment_accounts`, `agent_payment_account_versions` | ★ | Stored accounts + immutable identifier versions (Spec §9.5) |
| `agent_payment_account_approvals` | ● | Pending/approved decisions + actor |
| `agent_ranking_snapshots`, `agent_ranking_overrides` | ● | Published ranks + expiring overrides (Spec §18) |


---

<a id="src029-s012"></a>

## SRC029-S012 — 4.5 Finance (full detail in `database/03`)

Original source lines 109–123. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.5 Finance (full detail in `database/03`)

| Table | Depth | Purpose |
|---|---|---|
| `agent_float_accounts` | ○★(03) | Balance projection + monotonic sequence |
| `agent_float_ledger_entries` | ○★(03) | Append-only ledger |
| `pending_reversals` | ○★(03) | Outstanding full-reversal obligations |
| `routing_exposures` | ○★(03) | Deposit routing exposure |
| `float_holds` | ○★(03) | Hard holds |
| `external_transaction_refs` | ○★(03) | Unified external-reference registry |
| `debt_resolution_policies`, `debt_write_off_cases`, `debt_write_off_case_notes`, `debt_write_off_recoveries`, `obligation_evaluation_runs` | ★ | Versioned loss policy, obligation-only resolution, permanent staff-evaluation receipts (§5.17) |
| `float_transfer_policies`, `float_transfers` | ★ | Direct-child/correction transfer policy and balanced operation (§5.18) |
| Reporting capture/checkpoint/day/revision/notice tables | ★ | Durable canonical statement and control capture (§5.19) |
| `cap_consumptions` | ★ | Immutable player and on-behalf cap consumption events (§5.20) |


---

<a id="src029-s013"></a>

## SRC029-S013 — 4.6 Deposit

Original source lines 124–134. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.6 Deposit

| Table | Depth | Purpose |
|---|---|---|
| `deposit_requests` | ★ | State machine row |
| `deposit_assignments` | ● | Assignment record (deposits: exactly one, never redirected) |
| `deposit_payment_account_snapshots` | ● | Immutable account shown to player (Spec §12.5) |
| `deposit_payment_submissions` | ● | External ref + optional proof pointer + submitted_at |
| `deposit_customization_metadata` | ● | NONE/DOWNWARD/UPWARD immutable record (Spec §13) |
| `manual_deposits` | ★ | Separate entity — structural KPI exclusion (Spec §15.5) |


---

<a id="src029-s014"></a>

## SRC029-S014 — 4.7 Withdrawal

Original source lines 135–143. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.7 Withdrawal

| Table | Depth | Purpose |
|---|---|---|
| `withdrawal_requests` | ★ | State machine row incl. FROZEN_FOR_REVIEW, `agent_confirmed_unpaid` |
| `withdrawal_assignments` | ★ | Assignment history; one unrevoked; pairwise-distinct assignees |
| `withdrawal_payout_destination_snapshots` | ● | Immutable destination (+ PII vault ref) |
| `withdrawal_reason_snapshots` | ● | Reason code/version/action/impact at use time (Spec §16.17.10) |


---

<a id="src029-s015"></a>

## SRC029-S015 — 4.8 Provider integration

Original source lines 144–157. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.8 Provider integration

| Table | Depth | Purpose |
|---|---|---|
| `provider_definitions`, `provider_adapter_versions` | ● | Catalog of adapters |
| `tenant_provider_integrations` | ● | Tenant↔provider binding + environment |
| `provider_capabilities` | ● | Declared matrix incl. `withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics` (Spec §26.4, §26.7–26.8) |
| `provider_operations` | ★ | Outbound financial-call journal (Spec §30.2) |
| `inbound_provider_callbacks` | ★ | Inbox / replay shield (Spec §30.4) |
| `idempotency_records` | ★ | Expiring response cache (Spec §30.9) |
| `provider_intents` | ● | Permanent `(integration_id, provider_intent_reference)` uniqueness (Spec §30.9) |
| `webhook_endpoints`, `webhook_deliveries` | ● | Outbound delivery config + log |
| `api_logs` | ● | Redacted request/response log (retention-bounded, partition candidate) |


---

<a id="src029-s016"></a>

## SRC029-S016 — 4.9 Iframe / checkout

Original source lines 158–165. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.9 Iframe / checkout

| Table | Depth | Purpose |
|---|---|---|
| `tenant_iframe_configurations`, `iframe_allowed_origins` | ● | SaaS-only editable technical config |
| `checkout_sessions` | ★ | Server-created sessions; sole authority for iframe context |
| `checkout_events` | ● | Session UI event log |


---

<a id="src029-s017"></a>

## SRC029-S017 — 4.10 Risk / audit / events

Original source lines 166–174. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.10 Risk / audit / events

| Table | Depth | Purpose |
|---|---|---|
| `fraud_rules`, `fraud_signals`, `fraud_flags` | ● | Rule config, computed signals, staff flags |
| `audit_events` | ★ | Immutable audit (Spec §35) |
| `transaction_state_events` | ★ | Per-transition event stream |
| `outbox_messages` | ★ | Transactional outbox (Spec §30.4) |


---

<a id="src029-s018"></a>

## SRC029-S018 — 5. Full DDL — key tables

Original source lines 175–178. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Full DDL — key tables

DDL is the normative shape; migrations may split into EXPAND-safe steps per `database/11`.


---

<a id="src029-s019"></a>

## SRC029-S019 — 5.1 `tenants`

Original source lines 179–194. Mapping: section-level. Review queue: E1.02, E1.06. Basis: Tenant registry DDL supplies provisioning identity, currency, timezone and lifecycle status.

### 5.1 `tenants`

```sql
CREATE TABLE tenants (
  id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  public_ref     TEXT NOT NULL UNIQUE,                 -- opaque external identifier
  name           TEXT NOT NULL,
  status         TEXT NOT NULL DEFAULT 'ACTIVE'
                   CHECK (status IN ('ACTIVE','SUSPENDED','OFFBOARDING','TERMINATED')),
  operating_currency CHAR(3) NOT NULL REFERENCES currencies(code),  -- one per tenant (Spec §4.2); catalog §3.1 / backend/11 §3 (R4-001)
  timezone       TEXT NOT NULL,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at     TIMESTAMPTZ NOT NULL DEFAULT now()
);
```


---

<a id="src029-s020"></a>

## SRC029-S020 — 5.2 `agents`

Original source lines 195–217. Mapping: section-level. Review queue: E4.01, E4.02. Basis: Agent DDL defines tenant-bound identity and the lifecycle status catalog.

### 5.2 `agents`

```sql
CREATE TABLE agents (
  id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id      BIGINT NOT NULL REFERENCES tenants(id),
  public_ref     TEXT NOT NULL,
  display_name   TEXT NOT NULL,
  status         TEXT NOT NULL DEFAULT 'PENDING'
                   CHECK (status IN
                     ('PENDING','ACTIVE','SUSPENDED','BLOCKED','RISK_FROZEN')),
  is_sub_agent   BOOLEAN NOT NULL DEFAULT FALSE,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),                              -- tenant-consistency anchor (§3.3)
  UNIQUE (tenant_id, public_ref)
);
CREATE INDEX ix_agents_tenant_status ON agents (tenant_id, status);
-- No DELETE grant for app role: agents are never deleted (Spec §3.4).
-- Lifecycle transitions are app-guarded (permission matrix, Spec §3.5);
-- fraud-workflow restriction (only BLOCKED/RISK_FROZEN) is app-enforced (§10.4).
```


---

<a id="src029-s021"></a>

## SRC029-S021 — 5.3 `tenant_withdrawal_reasons`

Original source lines 218–246. Mapping: section-level. Review queue: E7.03. Basis: Reason DDL enforces permanent codes, versioned actions and protected-action immutability.

### 5.3 `tenant_withdrawal_reasons`

*Source requirement: Spec §16.17–16.18, §38.*

```sql
CREATE TABLE tenant_withdrawal_reasons (
  id                 BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id          BIGINT NOT NULL REFERENCES tenants(id),
  code               TEXT NOT NULL,          -- immutable from creation, never reused
  display_label      TEXT NOT NULL,
  category           TEXT NOT NULL,
  action             TEXT NOT NULL CHECK (action IN ('CANCEL','REDIRECT')),
  performance_impact TEXT NOT NULL CHECK (performance_impact IN ('NONE','NEGATIVE')),
  active             BOOLEAN NOT NULL DEFAULT TRUE,
  version            INTEGER NOT NULL DEFAULT 1,
  protected_by_saas  BOOLEAN NOT NULL DEFAULT FALSE,
  sort_order         INTEGER NOT NULL DEFAULT 0,
  description        TEXT,
  created_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  CONSTRAINT ux_withdrawal_reason_code UNIQUE (tenant_id, code)  -- unconditional, permanent
);
-- Trigger tg_reason_code_immutable: RAISE on UPDATE changing code (database/03 §7 pattern).
-- Protected-action lock (protected_by_saas ⇒ action immutable) is trigger-assisted:
--   RAISE on UPDATE changing action WHERE protected_by_saas; full protected-reason
--   semantics (tenant cannot deactivate/delete) remain app-enforced (§10.4).
```


---

<a id="src029-s022"></a>

## SRC029-S022 — 5.4 `agent_payment_accounts` + versions

Original source lines 247–288. Mapping: section-level. Review queue: E4.04, E4.05. Basis: Account and immutable version DDL covers vaulted identifiers, active-account uniqueness and configurable ceilings.

### 5.4 `agent_payment_accounts` + versions

*Source requirement: Spec §9.*

```sql
CREATE TABLE agent_payment_accounts (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT NOT NULL,
  agent_id         BIGINT NOT NULL,
  payment_method_id BIGINT NOT NULL REFERENCES tenant_payment_methods(id),
  status           TEXT NOT NULL DEFAULT 'PENDING_APPROVAL'
                     CHECK (status IN
                       ('PENDING_APPROVAL','ACTIVE','INACTIVE','REMOVED')),
  current_version_id BIGINT,                          -- FK added after versions table
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  FOREIGN KEY (tenant_id, agent_id) REFERENCES agents (tenant_id, id)
);
-- Stored/active count ceilings (≤6 stored/method, ≤3 active total, ≤1 active/method
-- defaults, tenant-configurable — Spec §9.1) are app-enforced under a per-agent
-- advisory/row lock because the limits are tenant-configurable values (§10.4).
CREATE UNIQUE INDEX ux_one_active_per_method
  ON agent_payment_accounts (tenant_id, agent_id, payment_method_id)
  WHERE status = 'ACTIVE';
-- DB-enforces the DEFAULT one-active-per-method rule; if a tenant later enables >1,
-- this index is dropped for that deployment via EXPAND migration (database/11) and
-- the rule moves fully to the app layer. Documented trade-off.

CREATE TABLE agent_payment_account_versions (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  account_id       BIGINT NOT NULL REFERENCES agent_payment_accounts(id),
  version_no       INTEGER NOT NULL,
  account_holder   TEXT NOT NULL,
  account_number_masked TEXT NOT NULL,
  pii_vault_id     BIGINT REFERENCES player_pii_vault(id), -- same vault mechanism
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (account_id, version_no)
);
-- Identifier edits create a NEW version row (Spec §9.5); version rows are append-only.
```


---

<a id="src029-s023"></a>

## SRC029-S023 — 5.5 `deposit_requests`

Original source lines 289–338. Mapping: section-level. Review queue: E6.01, E6.07. Basis: Deposit request DDL includes the state machine and provider-reversal case fields.

### 5.5 `deposit_requests`

```sql
CREATE TABLE deposit_requests (
  id                BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id         BIGINT NOT NULL,
  reference         TEXT NOT NULL,                    -- 'DP-…' public reference
  player_ref_id     BIGINT NOT NULL REFERENCES player_refs(id),
  integration_id    BIGINT NOT NULL REFERENCES tenant_provider_integrations(id),
  checkout_session_id BIGINT NOT NULL,
  payment_method_id BIGINT NOT NULL,
  requested_amount  NUMERIC(18,2) NOT NULL CHECK (requested_amount > 0),
  confirmed_amount  NUMERIC(18,2) CHECK (confirmed_amount > 0),
  currency          CHAR(3) NOT NULL,
  status            TEXT NOT NULL DEFAULT 'CREATED'
                      CHECK (status IN
                        ('CREATED','NO_AGENT_AVAILABLE','AGENT_ASSIGNED',
                         'AWAITING_PAYMENT','EXPIRED','PAYMENT_SUBMITTED',
                         'PAYMENT_NOT_FOUND','PROVIDER_CREDIT_PENDING',
                         'RECOVERY_PENDING','FAILED_PROVIDER','CONFIRMED')),
  customization_type TEXT NOT NULL DEFAULT 'NONE'
                      CHECK (customization_type IN ('NONE','DOWNWARD','UPWARD')),
  expiry_at         TIMESTAMPTZ,                      -- snapshotted duration (Spec §12.6)
  provider_finality_ref TEXT,
  resolved_on_behalf BOOLEAN NOT NULL DEFAULT FALSE,  -- §12.13 marker
  finalized_at      TIMESTAMPTZ,                       -- finality instant = admitted terminal event timestamp (not commit time) (domains/20 §2.9); set once in Phase C / terminal CAS; feed + statements read it (api/02 §7; index R21)
  provider_reversal_status TEXT NOT NULL DEFAULT 'NONE'
                      CHECK (provider_reversal_status IN
                        ('NONE','REPORTED','RESOLVED_AGENT_RECREDITED','RESOLVED_NO_RECREDIT')),  -- domains/25 §4.1 (write-once, CAS)
  provider_reversal_event_ref TEXT,
  provider_reversal_case_id   BIGINT,
  provider_reversal_reported_at TIMESTAMPTZ,
  created_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  UNIQUE (checkout_session_id),
  FOREIGN KEY(tenant_id,checkout_session_id) REFERENCES checkout_sessions(tenant_id,id),
  UNIQUE (tenant_id, reference),
  UNIQUE (reference),                                 -- global (ULID rule §3.1; R2-009)
  FOREIGN KEY (tenant_id, integration_id)
    REFERENCES tenant_provider_integrations (tenant_id, id)
);
CREATE INDEX ix_deposit_tenant_status_created
  ON deposit_requests (tenant_id, status, created_at);
CREATE INDEX ix_deposit_expiry
  ON deposit_requests (expiry_at) WHERE status = 'AWAITING_PAYMENT'; -- expiry worker scan
-- CHECK ck_deposit_confirmed_requires_terminal:
--   (status='CONFIRMED') = (confirmed_amount IS NOT NULL AND provider_finality_ref IS NOT NULL)
```


---

<a id="src029-s024"></a>

## SRC029-S024 — 5.6 `manual_deposits`

Original source lines 339–389. Mapping: section-level. Review queue: E8.01, E8.02, E3.08. Basis: Manual deposit DDL separates drafts from financial acceptance and stores permanent cap-day and reversal evidence.

### 5.6 `manual_deposits`

```sql
CREATE TABLE manual_deposits (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT NOT NULL,
  reference        TEXT NOT NULL,                     -- 'MD-…'
  agent_id         BIGINT NOT NULL,
  player_ref_id    BIGINT NOT NULL REFERENCES player_refs(id),
  payment_method_id BIGINT NOT NULL,
  amount           NUMERIC(18,2) NOT NULL CHECK (amount > 0),
  currency         CHAR(3) NOT NULL,
  external_ref_id  BIGINT REFERENCES external_transaction_refs(id),
  reason_code      TEXT NOT NULL,
  related_deposit_id BIGINT REFERENCES deposit_requests(id),
  status           TEXT NOT NULL DEFAULT 'DRAFT'
                     CHECK (status IN
                       ('DRAFT','HARD_HOLD_CREATED','PROVIDER_CREDIT_PENDING',
                        'RECOVERY_PENDING','FAILED_PROVIDER','CONFIRMED')),
  provider_finality_ref TEXT,
  cap_day          DATE,                     -- tenant-local consumption day (domains/24 §4.3)
  cap_event_at     TIMESTAMPTZ,               -- sampled after admission/locks in Phase A
  cap_settings_history_id BIGINT,
  cap_window_from  TIMESTAMPTZ, cap_window_to TIMESTAMPTZ,
  CHECK((status='DRAFT' AND cap_day IS NULL AND cap_event_at IS NULL AND cap_settings_history_id IS NULL
         AND cap_window_from IS NULL AND cap_window_to IS NULL AND external_ref_id IS NULL) OR
        (status<>'DRAFT' AND cap_day IS NOT NULL AND cap_event_at IS NOT NULL AND cap_settings_history_id IS NOT NULL
         AND cap_window_from IS NOT NULL AND cap_window_to IS NOT NULL AND external_ref_id IS NOT NULL
         AND cap_window_from<=cap_event_at AND cap_event_at<cap_window_to)),
  FOREIGN KEY(tenant_id,cap_settings_history_id) REFERENCES tenant_settings_history(tenant_id,id),
  finalized_at     TIMESTAMPTZ,                       -- finality instant (domains/20 §2.9); set once at terminal transition after admission
  provider_reversal_status TEXT NOT NULL DEFAULT 'NONE'
                     CHECK (provider_reversal_status IN
                       ('NONE','REPORTED','RESOLVED_AGENT_RECREDITED','RESOLVED_NO_RECREDIT')),  -- domains/25 §4.1
  provider_reversal_event_ref TEXT,
  provider_reversal_case_id   BIGINT,
  provider_reversal_reported_at TIMESTAMPTZ,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  UNIQUE (tenant_id, reference),
  UNIQUE (reference),                                 -- global (ULID rule §3.1; R2-009)
  FOREIGN KEY (tenant_id, agent_id) REFERENCES agents (tenant_id, id)
);
-- Separate table = structural KPI exclusion (Spec §15.5): no report can accidentally
-- join manual deposits into main-deposit KPIs; "All sources" views UNION explicitly.
```


DRAFT reserves no daily cap or external registry entry. Flow5 accepted PhaseA writes cap metadata and the external reference together; the metadata is immutable thereafter. A draft saved before midnight and accepted afterward consumes the acceptance day, not the draft creation day. Failed validation/approval does not set these fields.


---

<a id="src029-s025"></a>

## SRC029-S025 — 5.7 `withdrawal_requests`

Original source lines 390–442. Mapping: section-level. Review queue: E7.01. Basis: Withdrawal request DDL establishes immutable request identity, destination links, assignment versions and full status authority.

### 5.7 `withdrawal_requests`

```sql
CREATE TABLE withdrawal_requests (
  id                 BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id          BIGINT NOT NULL,
  reference          TEXT NOT NULL,                   -- 'WD-…'
  player_ref_id      BIGINT NOT NULL REFERENCES player_refs(id),
  checkout_session_id BIGINT NOT NULL,
  integration_id     BIGINT NOT NULL,
  payment_method_id  BIGINT NOT NULL,
  amount             NUMERIC(18,2) NOT NULL CHECK (amount > 0),
  currency           CHAR(3) NOT NULL,
  status             TEXT NOT NULL DEFAULT 'CREATED'
                       CHECK (status IN
                         ('CREATED','HOLD_PENDING','HOLD_FAILED',
                          'PLAYER_BALANCE_HELD','AGENT_ASSIGNED','PROCESSING',
                          'FROZEN_FOR_REVIEW','PAYOUT_CLAIMED',
                          'PROVIDER_CONFIRM_PENDING','RECOVERY_PENDING',
                          'CANCEL_PENDING','PROVIDER_RELEASE_PENDING',
                          'CANCELLED','CONFIRMED',
                          'EXCEPTION_REVIEW','EXCEPTION_RESOLVED_CREDIT_AGENT',
                          'EXCEPTION_RESOLVED_UNPAID')),          -- post-payout definitive failure (audit P0-004)
  assignment_version INTEGER NOT NULL DEFAULT 0,      -- increments per redirect (§17.7)
  redirect_count     INTEGER NOT NULL DEFAULT 0,
  max_reassignments  INTEGER NOT NULL,                -- snapshotted at creation
  provider_hold_ref  TEXT,
  hold_expires_at    TIMESTAMPTZ,
  hold_disposition   TEXT CHECK (hold_disposition IN ('LAPSED_OR_NOT_FOUND','LIVE_CONFIRM_REJECTED')),  -- EXCEPTION_REVIEW entry evidence (P1-011)
  payout_external_ref_id BIGINT REFERENCES external_transaction_refs(id),
  provider_finality_ref  TEXT,
  agent_confirmed_unpaid BOOLEAN,                     -- §16.16 snapshot, nullable
  frozen_at          TIMESTAMPTZ,                     -- age-escalation input (§16.15)
  finalized_at       TIMESTAMPTZ,                     -- finality instant (domains/20 §2.9); set once at terminal transition after admission; feed/statement basis (api/02 §7)
  resolved_by_staff  BOOLEAN NOT NULL DEFAULT FALSE,
  created_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  UNIQUE (checkout_session_id),
  FOREIGN KEY(tenant_id,checkout_session_id) REFERENCES checkout_sessions(tenant_id,id),
  UNIQUE (tenant_id, reference),
  UNIQUE (reference),                                 -- global (ULID rule §3.1; recheck R-009)
  CHECK (redirect_count <= max_reassignments)         -- invariant §46.5.6 (count side)
);
CREATE INDEX ix_withdrawal_tenant_status ON withdrawal_requests (tenant_id, status, created_at);
CREATE INDEX ix_withdrawal_frozen ON withdrawal_requests (frozen_at)
  WHERE status = 'FROZEN_FOR_REVIEW';                 -- Health Center age histogram
-- CHECK ck_withdrawal_payout_requires_ref:
--   status IN ('PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING','CONFIRMED',
--              'EXCEPTION_REVIEW','EXCEPTION_RESOLVED_CREDIT_AGENT','EXCEPTION_RESOLVED_UNPAID')
--     ⇒ payout_external_ref_id IS NOT NULL
```


---

<a id="src029-s026"></a>

## SRC029-S026 — 5.8 `withdrawal_assignments`

Original source lines 443–473. Mapping: section-level. Review queue: E7.04, E3.08. Basis: Assignment DDL enforces distinct assignees, one unrevoked assignment and historical cap consumption.

### 5.8 `withdrawal_assignments`

```sql
CREATE TABLE withdrawal_assignments (
  id                 BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id          BIGINT NOT NULL,
  withdrawal_id      BIGINT NOT NULL,
  agent_id           BIGINT NOT NULL,
  assignment_version INTEGER NOT NULL,
  assigned_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
  cap_day            DATE NOT NULL,                  -- THIS assignment's consumed day, never request creation
  cap_event_at       TIMESTAMPTZ NOT NULL,             -- after admission + old/new account locks
  cap_settings_history_id BIGINT NOT NULL,
  cap_window_from    TIMESTAMPTZ NOT NULL, cap_window_to TIMESTAMPTZ NOT NULL,
  CHECK(cap_window_from<=cap_event_at AND cap_event_at<cap_window_to),
  CHECK(assigned_at=cap_event_at),
  FOREIGN KEY(tenant_id,cap_settings_history_id) REFERENCES tenant_settings_history(tenant_id,id),
  revoked_at         TIMESTAMPTZ,
  revoke_cause       TEXT,                            -- reason snapshot id / system cause
  FOREIGN KEY (tenant_id, withdrawal_id) REFERENCES withdrawal_requests (tenant_id, id),
  FOREIGN KEY (tenant_id, agent_id)      REFERENCES agents (tenant_id, id),
  CONSTRAINT ux_assignment_version UNIQUE (withdrawal_id, assignment_version),
  CONSTRAINT ux_assignee_once     UNIQUE (withdrawal_id, agent_id)   -- pairwise distinct
);
CREATE UNIQUE INDEX ux_one_unrevoked_assignment
  ON withdrawal_assignments (withdrawal_id) WHERE revoked_at IS NULL;
-- DB-enforces invariants §46.5.5 (one active assignment) and §46.5.6 (distinct
-- assignees). Redirect = revoke current + insert next in one transaction (backend/04
-- Flow 9); the partial unique index makes a second unrevoked row impossible.
```


---

<a id="src029-s027"></a>

## SRC029-S027 — 5.9 `provider_operations`

Original source lines 474–505. Mapping: section-level. Review queue: E5.03, E5.05. Basis: Provider journal DDL defines persistent intent identity and recovery scans including stale IN_FLIGHT operations.

### 5.9 `provider_operations`

```sql
CREATE TABLE provider_operations (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT NOT NULL,
  integration_id   BIGINT NOT NULL,
  transaction_ref  TEXT NOT NULL,                     -- DP-/WD-/MD- reference
  operation_type   TEXT NOT NULL
                     CHECK (operation_type IN
                       ('creditPlayer','holdWithdrawal','confirmWithdrawal',
                        'releaseWithdrawal','refundWithdrawal','lookupPlayer',
                        'getTransactionStatus','reportPaymentResult')),
  idempotency_key  TEXT NOT NULL,
  payload_hash     TEXT NOT NULL,
  status           TEXT NOT NULL DEFAULT 'PENDING'
                     CHECK (status IN ('PENDING','IN_FLIGHT','SUCCESS',
                                       'FAILED','AMBIGUOUS')),
  attempt_count    INTEGER NOT NULL DEFAULT 0,
  provider_ref     TEXT,
  last_attempt_at  TIMESTAMPTZ,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (integration_id, idempotency_key, operation_type)
);
CREATE INDEX ix_provop_recovery
  ON provider_operations (status, last_attempt_at)
  WHERE status IN ('PENDING','IN_FLIGHT','AMBIGUOUS'); -- recovery scan; stale IN_FLIGHT (> class timeout + margin) is CAS'd to AMBIGUOUS by the scan (audit P1-001/INV-018)
-- Timeout ⇒ status AMBIGUOUS, never FAILED (Spec §30.2). Retention: permanent for
-- financial ops (finality evidence); lookup-type rows retention-bounded.
```


---

<a id="src029-s028"></a>

## SRC029-S028 — 5.10 `inbound_provider_callbacks` (inbox / replay shield)

Original source lines 506–525. Mapping: section-level. Review queue: E5.04. Basis: Callback inbox DDL supplies event-reference deduplication and controlled processing metadata.

### 5.10 `inbound_provider_callbacks` (inbox / replay shield)

```sql
CREATE TABLE inbound_provider_callbacks (
  id                 BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id          BIGINT NOT NULL,
  integration_id     BIGINT NOT NULL,
  provider_event_ref TEXT NOT NULL,
  event_type         TEXT NOT NULL,
  body_digest        TEXT NOT NULL,
  signature_valid    BOOLEAN NOT NULL,
  received_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
  processed_at       TIMESTAMPTZ,
  processing_result  TEXT,
  CONSTRAINT ux_inbox_event UNIQUE (integration_id, provider_event_ref)
);
-- A replayed valid callback hits ux_inbox_event ⇒ acknowledged, zero re-processing
-- (Spec §37A.10). Append-only except processed_at/processing_result.
```


---

<a id="src029-s029"></a>

## SRC029-S029 — 5.11 `idempotency_records` + `provider_intents`

Original source lines 526–563. Mapping: section-level. Review queue: E5.02. Basis: The section separates expiring response-cache identity from permanent provider-intent uniqueness.

### 5.11 `idempotency_records` + `provider_intents`

```sql
CREATE TABLE idempotency_records (                    -- EXPIRING response cache
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT,                            -- NULL for SaaS-scope only
  scope_realm      TEXT NOT NULL CHECK (scope_realm IN
                     ('PROVIDER','IFRAME','AGENT','TENANT_USER','SAAS_USER','SYSTEM')),
  scope_id         TEXT NOT NULL,                      -- credential id / session id / actor id (audit P0-003)
  integration_id   BIGINT,                             -- informational where PROVIDER realm
  api_credential_id BIGINT,                            -- informational where PROVIDER realm
  operation_type   TEXT NOT NULL,
  idempotency_key  TEXT NOT NULL,
  request_hash     TEXT NOT NULL,
  response_status  INTEGER,
  response_body    JSONB,
  expires_at       TIMESTAMPTZ NOT NULL,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT ux_idem UNIQUE (scope_realm, scope_id,
                             operation_type, idempotency_key)  -- binds for every surface (audit P0-003); claim-first serialization now true for staff/agent/iframe
);
CREATE INDEX ix_idem_expiry ON idempotency_records (expires_at);

CREATE TABLE provider_intents (                       -- PERMANENT finality dedup
  id                        BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id                 BIGINT NOT NULL,
  integration_id            BIGINT NOT NULL,
  provider_intent_reference TEXT NOT NULL,
  bound_resource_type       TEXT NOT NULL,            -- checkout_session / deposit / withdrawal
  bound_resource_id         BIGINT NOT NULL,
  created_at                TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT ux_provider_intent UNIQUE (integration_id, provider_intent_reference)
);
-- Spec §30.9 / §39.27: cache-miss after credential rotation is by design;
-- provider-intent uniqueness survives rotation and prevents a second live intent.
-- provider_intents rows NEVER expire; idempotency_records purge on expires_at.
```


---

<a id="src029-s030"></a>

## SRC029-S030 — 5.12 `checkout_sessions`

Original source lines 564–591. Mapping: section-level. Review queue: E9.01. Basis: Checkout session DDL permanently binds financial context to the creating integration and credential.

### 5.12 `checkout_sessions`

```sql
CREATE TABLE checkout_sessions (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT NOT NULL,
  integration_id   BIGINT NOT NULL,
  api_credential_id BIGINT NOT NULL,                  -- immutable creating credential; inherits stable lineage
  session_token_hash TEXT NOT NULL UNIQUE,            -- opaque token stored hashed
  direction        TEXT NOT NULL CHECK (direction IN ('DEPOSIT','WITHDRAWAL')),
  player_ref_id    BIGINT NOT NULL,
  amount_policy    JSONB NOT NULL,                    -- fixed/range per provider contract
  currency         CHAR(3) NOT NULL,
  allowed_methods  JSONB,
  provider_intent_id BIGINT REFERENCES provider_intents(id),
  status           TEXT NOT NULL DEFAULT 'ACTIVE'
                     CHECK (status IN ('ACTIVE','CONSUMED','EXPIRED','REVOKED')),
  expires_at       TIMESTAMPTZ NOT NULL,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id,id),
  FOREIGN KEY (tenant_id,api_credential_id) REFERENCES api_credentials(tenant_id,id),
  FOREIGN KEY (tenant_id, integration_id)
    REFERENCES tenant_provider_integrations (tenant_id, id)
);
-- The session row is the ONLY financial-context authority for the iframe
-- (Spec §28.1); browser parameters never override it.
```


---

<a id="src029-s031"></a>

## SRC029-S031 — 5.13 `dual_approval_requests`

Original source lines 592–625. Mapping: section-level. Review queue: E2.05. Basis: Approval DDL binds exact payloads to distinct actors and supports in-commit execution settlement.

### 5.13 `dual_approval_requests`

```sql
CREATE TABLE dual_approval_requests (
  id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  public_ref     UUID NOT NULL UNIQUE DEFAULT gen_random_uuid(),
  tenant_id      BIGINT NOT NULL REFERENCES tenants(id),
  action_type    TEXT NOT NULL,          -- e.g. RESOLVE_ON_BEHALF_CONFIRM,
                                         -- FROZEN_EXIT_VERIFIED_PAID, …
  resource_type  TEXT NOT NULL,
  resource_id    BIGINT NOT NULL,
  payload_hash   TEXT NOT NULL,          -- second approver approves EXACT payload
  initiated_by   BIGINT NOT NULL,
  approved_by    BIGINT,
  status         TEXT NOT NULL DEFAULT 'PENDING'
                   CHECK (status IN ('PENDING','APPROVED','REJECTED','EXPIRED','EXECUTED')),
  evidence_refs  JSONB,
  reason         TEXT NOT NULL,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  decided_at     TIMESTAMPTZ,
  executed_at    TIMESTAMPTZ,
  UNIQUE (tenant_id,id),
  FOREIGN KEY (tenant_id,initiated_by) REFERENCES tenant_users(tenant_id,id),
  FOREIGN KEY (tenant_id,approved_by) REFERENCES tenant_users(tenant_id,id),
  CHECK (approved_by IS NULL OR approved_by <> initiated_by)  -- two distinct approvers
);
CREATE UNIQUE INDEX ux_one_pending_dual
  ON dual_approval_requests (resource_type, resource_id, action_type)
  WHERE status = 'PENDING';
-- backend/04 Flows 14–16 and confirm-on-behalf guardDualApproval() require an
-- APPROVED row matching payload_hash inside the executing transaction, then mark
-- EXECUTED under the same commit (prevents replaying one approval twice).
```


---

<a id="src029-s032"></a>

## SRC029-S032 — 5.14 `audit_events`, `transaction_state_events`, `outbox_messages`

Original source lines 626–692. Mapping: section-level. Review queue: E0.05, E5.06, E11.01. Basis: Audit, state-event and outbox DDL covers append contracts, event envelopes and publisher lifecycle storage.

### 5.14 `audit_events`, `transaction_state_events`, `outbox_messages`

```sql
CREATE TABLE audit_events (
  id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id      BIGINT,                              -- NULL for SaaS-scope events
  actor_type     TEXT NOT NULL CHECK (actor_type IN ('SAAS_USER','TENANT_USER',
                                                     'AGENT','SYSTEM','PROVIDER')),
  actor_id       BIGINT,
  action         TEXT NOT NULL,
  entity_type    TEXT NOT NULL,
  entity_id      BIGINT,
  before_value   JSONB,
  after_value    JSONB,
  reason         TEXT,
  ip             INET,
  device_session TEXT,
  correlation_id TEXT NOT NULL,
  occurred_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX ix_audit_tenant_time  ON audit_events (tenant_id, occurred_at);
CREATE INDEX ix_audit_entity       ON audit_events (entity_type, entity_id, occurred_at);
-- Append-only: app role has INSERT+SELECT only. Partition candidate: RANGE (occurred_at)
-- monthly. Retention per legal class (Spec §48.2). No tenant user can delete (Spec §35).

CREATE TABLE transaction_state_events (
  id              BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id       BIGINT NOT NULL,
  resource_type   TEXT NOT NULL CHECK (resource_type IN
                    ('DEPOSIT','MANUAL_DEPOSIT','WITHDRAWAL')),
  resource_id     BIGINT NOT NULL,
  from_status     TEXT,
  to_status       TEXT NOT NULL,
  assignment_version INTEGER,
  cause           TEXT NOT NULL,                      -- AGENT_ACTION / STAFF / SYSTEM / PROVIDER
  actor_id        BIGINT,
  correlation_id  TEXT NOT NULL,
  occurred_at     TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX ix_tse_resource ON transaction_state_events (resource_type, resource_id, id);
-- Append-only. The immutable timeline behind Support Lookup (Spec §25).

CREATE TABLE outbox_messages (
  id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id      BIGINT NOT NULL,
  event_id       UUID NOT NULL DEFAULT gen_random_uuid(),
  event_type     TEXT NOT NULL,
  schema_version INTEGER NOT NULL DEFAULT 1,
  resource_type  TEXT NOT NULL,
  resource_id    BIGINT NOT NULL,
  resource_version BIGINT,                            -- for frontend re-fetch guards (§11A)
  payload        JSONB NOT NULL,                      -- minimal projection
  status         TEXT NOT NULL DEFAULT 'PENDING'
                   CHECK (status IN ('PENDING','PUBLISHED','FAILED','DEAD')),
  attempt_count  INTEGER NOT NULL DEFAULT 0,
  available_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
  published_at   TIMESTAMPTZ,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (event_id)
);
CREATE INDEX ix_outbox_pending ON outbox_messages (available_at)
  WHERE status IN ('PENDING','FAILED');
-- Written ONLY inside financial/state commits (Spec §29.12); publisher workers poll
-- ix_outbox_pending with SKIP LOCKED. Consumers dedupe on event_id (at-least-once).
-- Retention: PUBLISHED rows purged after policy window; DEAD rows alert + retain.
```


---

<a id="src029-s033"></a>

## SRC029-S033 — 5.15 Feature toggles (`feature_catalog`, `platform_feature_boundaries`, `tenant_features`, `tenant_features_history`, `agent_feature_allowances`) — CHG-0005

Original source lines 693–733. Mapping: section-level. Review queue: E1.05. Basis: Feature DDL defines catalog keys, platform boundaries, tenant history and agent allowances.

### 5.15 Feature toggles (`feature_catalog`, `platform_feature_boundaries`, `tenant_features`, `tenant_features_history`, `agent_feature_allowances`) — CHG-0005

Semantics (catalog, resolution, gating) are owned by `domains/28`; the physical DDL lives here (relocated by R4-001). The `feature_catalog` CHECK list **is** the `domains/28 §3` key list — parity is docs-lint-checked; `TEXT + CHECK`, never native ENUM.

```sql
CREATE TABLE feature_catalog (
  key            TEXT PRIMARY KEY CHECK (key IN ('manual_deposits','deposit_proof_upload','outbound_webhooks',
                   'telegram_notifications','psp_callback_deposits','withdrawal_payout_proof_required',
                   'player_withdrawal_cancel','agent_topup_requests','agent_cashout_requests','tenant_reconciliation_feed','parent_subagent_transfers')),
  feature_class  TEXT NOT NULL CHECK (feature_class IN ('OPTIONAL','CAPABILITY_GATED')),
  saas_default   BOOLEAN NOT NULL,
  agent_allowance BOOLEAN NOT NULL DEFAULT FALSE,
  dependencies   JSONB NOT NULL DEFAULT '[]',
  owner_doc      TEXT NOT NULL
);
CREATE TABLE platform_feature_boundaries (
  tenant_id BIGINT NOT NULL REFERENCES tenants(id),
  key       TEXT NOT NULL REFERENCES feature_catalog(key),
  PRIMARY KEY (tenant_id, key)                      -- presence = enableable
);
CREATE TABLE tenant_features (
  tenant_id  BIGINT NOT NULL REFERENCES tenants(id),
  key        TEXT NOT NULL REFERENCES feature_catalog(key),
  enabled    BOOLEAN NOT NULL,
  config     JSONB,                                 -- per-key settings (e.g., proof threshold, funding min/max as money strings)
  version    INTEGER NOT NULL DEFAULT 1,
  updated_by BIGINT NOT NULL,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, key)
);
-- tenant_features_history: append-only full prior row + actor per change (tenant_settings_history pattern, §6)
CREATE TABLE agent_feature_allowances (
  tenant_id  BIGINT NOT NULL, agent_id BIGINT NOT NULL, key TEXT NOT NULL REFERENCES feature_catalog(key),
  enabled    BOOLEAN NOT NULL, granted_by BIGINT NOT NULL, granted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, agent_id, key),
  FOREIGN KEY (tenant_id, agent_id) REFERENCES agents (tenant_id, id)
);
```

Conventions applied here: `tenant_features` / `agent_feature_allowances` carry composite tenant FKs (`agent_feature_allowances (tenant_id, agent_id)` → `agents (tenant_id, id)`); `tenant_features_history` is append-only (full prior row + actor + version, the `tenant_settings_history` pattern, §6) and is on the `database/11 §4.3` additive-only list; retention: config class, never deleted; `tenant_features.version` is the optimistic guard (`STALE_RESOURCE_VERSION`). Indexes: `database/10 §4` R20.


---

<a id="src029-s034"></a>

## SRC029-S034 — 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10)

Original source lines 734–794. Mapping: section-level. Review queue: E8.03, E8.04, E8.05. Basis: Funding DDL spans submitted proof identity, review lifecycle, proof blocklisting and exactly-one executed ledger linkage.

### 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10)

Non-financial workflow rows (`domains/29`); money moves **only** through Flows 17/18, whose ledger row this table links to once executed.

```sql
CREATE TABLE float_funding_requests (
  id                 BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id          BIGINT NOT NULL,
  reference          TEXT NOT NULL,                   -- 'FR-' + 26-char ULID (§3.1 rule; public ref)
  agent_id           BIGINT NOT NULL,
  kind               TEXT NOT NULL CHECK (kind IN ('TOPUP','CASHOUT')),
  amount             NUMERIC(18,2) NOT NULL CHECK (amount > 0),
  currency           CHAR(3) NOT NULL,
  agent_bank_ref     TEXT,                            -- agent's stated off-platform reference (bank slip / transfer id)
  proof_object_key   TEXT,                            -- Files pipeline key, class proof (backend/09); AVAILABLE (scanned) before review
  proof_digest       TEXT,                            -- sha256 of the stored proof object, computed at upload-persist (backend/09 §5, RV-002) and bound at submission; dedup across requests (domains/29 §6)
  payload_hash       TEXT NOT NULL,                   -- sha256 over (kind, amount, currency, agent_bank_ref, proof_digest) at submission; immutable
  status             TEXT NOT NULL DEFAULT 'SUBMITTED'
                       CHECK (status IN ('SUBMITTED','UNDER_REVIEW','APPROVED','REJECTED','EXECUTED','WITHDRAWN')),
  reviewer_id        BIGINT,                          -- UNDER_REVIEW claimant (tenant_users)
  decided_by         BIGINT,
  decided_at         TIMESTAMPTZ,
  decision_reason    TEXT,
  rejection_resubmittable BOOLEAN,                  -- set on REJECTED: TRUE = timing/format rejection, agent may resubmit the same proof (R4-002)
  dual_approval_request_id BIGINT REFERENCES dual_approval_requests(id),   -- present when D-50.9 requires maker/checker
  executed_ledger_entry_id BIGINT UNIQUE REFERENCES agent_float_ledger_entries(id),  -- exactly one entry per executed request
  executed_at        TIMESTAMPTZ,
  review_sla_at      TIMESTAMPTZ NOT NULL,            -- snapshotted at submission from tenant setting (DEC-022; Spec §2.6)
  created_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  UNIQUE (tenant_id, reference),
  UNIQUE (reference),
  FOREIGN KEY (tenant_id, agent_id) REFERENCES agents (tenant_id, id),
  CHECK ((status = 'EXECUTED') = (executed_ledger_entry_id IS NOT NULL))       -- ck_ffr_executed_requires_entry
);
CREATE UNIQUE INDEX ux_ffr_one_open_per_agent_kind
  ON float_funding_requests (tenant_id, agent_id, kind)
  WHERE status IN ('SUBMITTED','UNDER_REVIEW','APPROVED');    -- one open request per agent per kind (domains/29 §3)
CREATE UNIQUE INDEX ux_ffr_proof_digest
  ON float_funding_requests (tenant_id, proof_digest)
  WHERE proof_digest IS NOT NULL
    AND status IN ('SUBMITTED','UNDER_REVIEW','APPROVED','EXECUTED');   -- a proof backs at most one live/executed request; reuse is possible only after every prior request with that digest is WITHDRAWN or REJECTED (R4-002; cross-agent reuse of a rejected proof stays visible to reviewers via the digest-match flag + S22 — domains/29 §6)
-- Finance queue index: database/10 §4 R22. The ledger row written by the approval carries
-- operation_reference = 'FFR-' || reference (ux_ledger_operation_ref, database/03 §4) — the permanent Kind-2.
-- The requesting agent is never decided_by/approved_by: agents have no staff identity (security/03 §7) — structural.
CREATE TABLE funding_proof_blocklist (                -- RV-005: enforceable non-resubmittable rejections
  tenant_id         BIGINT NOT NULL,
  proof_digest      TEXT NOT NULL,
  source_request_id BIGINT NOT NULL,
  created_by        BIGINT NOT NULL,
  created_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, proof_digest)
);
-- Inserted by the rejecting commit when rejection_resubmittable = false; submissions take
-- pg_advisory_xact_lock(hashtext(tenant_id||':proofdigest:'||digest)) — as does the blocklisting
-- rejection — and check this table inside the transaction (domains/29 §6; race test R44).
```

Retention: workflow class — never deleted; proofs follow the `proof` file class (`backend/09 §7`). Status transitions and the approval→execution commit are in `domains/29 §4–§5`.


---

<a id="src029-s035"></a>

## SRC029-S035 — 5.17 Debt resolution (owners: domains/30, database/03)

Original source lines 795–903. Mapping: section-level. Review queue: E13.03, E13.04, E13.05, E3.07. Basis: The section defines debt policies, write-off and external-recovery cases plus permanent Flow23 obligation-evaluation receipts.

### 5.17 Debt resolution (owners: domains/30, database/03)

The following DDL is specification, not a runnable migration. Create parents first, then add cyclic FKs as indicated. All tenant-scoped references use composite keys. Policy contents become immutable on submission; APPROVED→RETIRED changes status/effective interval only with a separately dual-approved action. The loss bearer is never implied by a default. Referenced document/evidence storage obeys Files authorization and retention rules.

```sql
CREATE TABLE debt_resolution_policies (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 public_ref UUID NOT NULL UNIQUE DEFAULT gen_random_uuid(),
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), version BIGINT NOT NULL,
 status TEXT NOT NULL CHECK(status IN ('DRAFT','APPROVAL_PENDING','APPROVED','RETIRED')),
 writeoff_enabled BOOLEAN NOT NULL DEFAULT FALSE,
 loss_bearer_type TEXT CHECK(loss_bearer_type IN ('TENANT','LALAPAY','OTHER')),
 loss_bearer_reference TEXT, policy_document_ref TEXT, recovery_policy_document_ref TEXT,
 allow_full_external_recovery BOOLEAN NOT NULL DEFAULT FALSE,
 partial_collections_enabled BOOLEAN NOT NULL DEFAULT FALSE CHECK(NOT partial_collections_enabled),
 payload_hash TEXT, dual_approval_request_id BIGINT,
 approved_at TIMESTAMPTZ, effective_from TIMESTAMPTZ, effective_to TIMESTAMPTZ,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,version),
 FOREIGN KEY(tenant_id,dual_approval_request_id) REFERENCES dual_approval_requests(tenant_id,id),
 CHECK(NOT writeoff_enabled OR (loss_bearer_type IS NOT NULL AND loss_bearer_reference IS NOT NULL AND policy_document_ref IS NOT NULL)),
 CHECK(NOT allow_full_external_recovery OR recovery_policy_document_ref IS NOT NULL),
 CHECK(status NOT IN ('APPROVAL_PENDING','APPROVED','RETIRED') OR (payload_hash IS NOT NULL AND dual_approval_request_id IS NOT NULL)),
 CHECK(status NOT IN ('APPROVED','RETIRED') OR (approved_at IS NOT NULL AND effective_from IS NOT NULL)),
 CHECK(effective_to IS NULL OR effective_to>=effective_from)
);
CREATE UNIQUE INDEX ux_debt_policy_active ON debt_resolution_policies(tenant_id) WHERE status='APPROVED';

CREATE TABLE debt_write_off_cases (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), reference TEXT NOT NULL UNIQUE,
 pending_reversal_id BIGINT NOT NULL, float_account_id BIGINT NOT NULL,
 original_ledger_entry_id BIGINT NOT NULL, policy_id BIGINT NOT NULL,
 currency CHAR(3) NOT NULL, amount NUMERIC(18,2) NOT NULL CHECK(amount>0),
 status TEXT NOT NULL DEFAULT 'OPEN' CHECK(status IN ('OPEN','APPROVAL_PENDING','APPROVED','EXECUTED','REJECTED','WITHDRAWN','SUPERSEDED')),
 version BIGINT NOT NULL DEFAULT 1, payload_hash TEXT, reason TEXT NOT NULL, evidence_refs JSONB NOT NULL,
 created_by BIGINT NOT NULL, dual_approval_request_id BIGINT, executed_at TIMESTAMPTZ,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(), updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,reference),
 FOREIGN KEY(tenant_id,pending_reversal_id) REFERENCES pending_reversals(tenant_id,id),
 FOREIGN KEY(tenant_id,float_account_id) REFERENCES agent_float_accounts(tenant_id,id),
 FOREIGN KEY(tenant_id,original_ledger_entry_id) REFERENCES agent_float_ledger_entries(tenant_id,id),
 FOREIGN KEY(tenant_id,policy_id) REFERENCES debt_resolution_policies(tenant_id,id),
 FOREIGN KEY(tenant_id,created_by) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,dual_approval_request_id) REFERENCES dual_approval_requests(tenant_id,id),
 CHECK((status='EXECUTED')=(executed_at IS NOT NULL)),
 CHECK(status NOT IN ('APPROVAL_PENDING','APPROVED','EXECUTED') OR (payload_hash IS NOT NULL AND dual_approval_request_id IS NOT NULL))
);
CREATE UNIQUE INDEX ux_debt_case_open ON debt_write_off_cases(tenant_id,pending_reversal_id)
 WHERE status IN ('OPEN','APPROVAL_PENDING','APPROVED');
CREATE UNIQUE INDEX ux_debt_case_executed ON debt_write_off_cases(tenant_id,pending_reversal_id) WHERE status='EXECUTED';
ALTER TABLE pending_reversals ADD FOREIGN KEY(tenant_id,written_off_case_id) REFERENCES debt_write_off_cases(tenant_id,id);

CREATE TABLE debt_write_off_case_notes (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), case_id BIGINT NOT NULL, actor_id BIGINT NOT NULL,
 note TEXT NOT NULL, evidence_refs JSONB NOT NULL DEFAULT '[]', occurred_at TIMESTAMPTZ NOT NULL,
 UNIQUE(tenant_id,id),
 FOREIGN KEY(tenant_id,case_id) REFERENCES debt_write_off_cases(tenant_id,id),
 FOREIGN KEY(tenant_id,actor_id) REFERENCES tenant_users(tenant_id,id)
);

CREATE TABLE debt_write_off_recoveries (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), reference TEXT NOT NULL UNIQUE,
 write_off_case_id BIGINT NOT NULL, policy_id BIGINT NOT NULL, amount NUMERIC(18,2) NOT NULL CHECK(amount>0), currency CHAR(3) NOT NULL,
 status TEXT NOT NULL DEFAULT 'OPEN' CHECK(status IN ('OPEN','APPROVAL_PENDING','APPROVED','RECORDED','REJECTED','WITHDRAWN')),
 version BIGINT NOT NULL DEFAULT 1, external_scope TEXT NOT NULL, external_reference_token TEXT NOT NULL,
 received_at TIMESTAMPTZ NOT NULL,
 recipient_party_type TEXT NOT NULL CHECK(recipient_party_type IN ('TENANT','LALAPAY','OTHER')),
 recipient_party_reference TEXT NOT NULL,
 evidence_refs JSONB NOT NULL, reason TEXT NOT NULL, payload_hash TEXT,
 created_by BIGINT NOT NULL, dual_approval_request_id BIGINT, recorded_at TIMESTAMPTZ,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(), updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,reference), UNIQUE(tenant_id,external_scope,external_reference_token),
 FOREIGN KEY(tenant_id,write_off_case_id) REFERENCES debt_write_off_cases(tenant_id,id),
 FOREIGN KEY(tenant_id,policy_id) REFERENCES debt_resolution_policies(tenant_id,id),
 FOREIGN KEY(tenant_id,created_by) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,dual_approval_request_id) REFERENCES dual_approval_requests(tenant_id,id),
 CHECK((status='RECORDED')=(recorded_at IS NOT NULL)),
 CHECK(status NOT IN ('APPROVAL_PENDING','APPROVED','RECORDED') OR (payload_hash IS NOT NULL AND dual_approval_request_id IS NOT NULL))
);
CREATE UNIQUE INDEX ux_debt_full_recovery ON debt_write_off_recoveries(tenant_id,write_off_case_id) WHERE status='RECORDED';

CREATE TABLE obligation_evaluation_runs (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), operation_reference TEXT NOT NULL,
 float_account_id BIGINT NOT NULL, actor_id BIGINT NOT NULL,
 payload_hash TEXT NOT NULL, reason TEXT NOT NULL,
 outcome TEXT NOT NULL CHECK(outcome IN ('POSTED','NO_OP')),
 posted_items JSONB NOT NULL CHECK(jsonb_typeof(posted_items)='array'),
 stopped_at_obligation_id BIGINT, available_before NUMERIC(18,2) NOT NULL CHECK(available_before>=0),
 available_after NUMERIC(18,2) NOT NULL CHECK(available_after>=0),
 executed_at TIMESTAMPTZ NOT NULL,
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,operation_reference),
 FOREIGN KEY(tenant_id,float_account_id) REFERENCES agent_float_accounts(tenant_id,id),
 FOREIGN KEY(tenant_id,actor_id) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,stopped_at_obligation_id) REFERENCES pending_reversals(tenant_id,id),
 CHECK((outcome='POSTED')=(jsonb_array_length(posted_items)>0)),
 CHECK(available_after<=available_before)
);
```

Cross-table equality constraints enforced by deferred invariant checks: case amount/currency/account/original match its immutable obligation; EXECUTED iff that obligation is WRITTEN_OFF with this case; recovery amount equals the full executed case amount and currency, and its recipient matches the approved recovery allocation. Application checks under the shared account lock plus independent reconciliation verify no ledger effect and no false recovered classification. Direct financial reversal after WRITTEN_OFF is refused. Notes and final outcomes are append-only; proofs/evidence are immutable references. Erroneous recorded recovery gets an append-only recovery-entity audit event and operational escalation, never a delete or invented refund. Its live verification projection becomes DISPUTED; receipt status stays RECORDED. External reference remains reserved even after rejected proposal. Replacing a recorded receipt or restoring verified status is disabled pending explicit policy (`domains/30`); only review notes/evidence may be appended.

Deferred approval checks bind each submitted case/recovery/policy to its same-tenant dual request, correct action/resource identifiers and exact payload_hash. An APPROVED actionable case/recovery requires that request APPROVED; EXECUTED/RECORDED requires its request EXECUTED, two distinct authorized actors and matching execution time in the same commit. Policy APPROVED requires the activating request EXECUTED; retirement requires its own linked, audited dual action and preserves the original activation evidence. APPROVAL_PENDING may retain an EXPIRED request while awaiting an explicitly renewed approval; it never permits execution. Hash/approval fields cannot be cleared by later rejection/withdrawal/supersession. State changes, approval settlement and their audit/outbox records commit together.

`obligation_evaluation_runs` is the permanent Kind-2 receipt for `EvaluateOutstandingObligations`, not a queue or a new obligation. Its canonical `posted_items` array contains ordered `{pending_reversal_id, ledger_entry_id, amount}` decimal-string amounts. Deferred checks validate each item's tenant/account, full amount and POSTED linkage, no duplicate items, and AVAILABLE reduction equal to the summed debit amounts. The receipt is INSERT+SELECT only and never expires. The handler takes report admission then the account lock, checks tenant/operation_reference before any evaluation, and binds the payload to actor, account and reason. Same intent returns the stored receipt; changed actor/account/payload is rejected. Concurrent same-account retries serialize; cross-account reference collisions roll back the losing transaction. A NO_OP is also persisted, so cache expiry cannot cause an old intent to rescan new debt. New evaluation needs a new reference. `stopped_at_obligation_id` identifies the first unaffordable obligation, if any; no newer obligation can be selected instead.


---

<a id="src029-s036"></a>

## SRC029-S036 — 5.18 Parent/sub-agent transfers (owner domains/31)

Original source lines 904–990. Mapping: section-level. Review queue: E8.06, E8.07, E8.08. Basis: Transfer policy and intent DDL enforce balanced posting, historical consumption and full independently approved corrections.

### 5.18 Parent/sub-agent transfers (owner domains/31)

```sql
CREATE TABLE float_transfer_policies (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 public_ref UUID NOT NULL UNIQUE DEFAULT gen_random_uuid(),
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), version BIGINT NOT NULL,
 status TEXT NOT NULL CHECK(status IN ('DRAFT','APPROVAL_PENDING','APPROVED','RETIRED')),
 currency CHAR(3) NOT NULL, min_amount NUMERIC(18,2) NOT NULL CHECK(min_amount>0),
 max_amount NUMERIC(18,2) NOT NULL CHECK(max_amount>=min_amount),
 daily_amount_cap NUMERIC(18,2) NOT NULL CHECK(daily_amount_cap>=max_amount),
 daily_count_cap INTEGER NOT NULL CHECK(daily_count_cap>0),
 transfer_allow_risk_frozen_recipient BOOLEAN NOT NULL DEFAULT FALSE,
 policy_document_ref TEXT NOT NULL, payload_hash TEXT, dual_approval_request_id BIGINT,
 approved_by BIGINT, approved_at TIMESTAMPTZ,
 effective_from TIMESTAMPTZ, effective_to TIMESTAMPTZ,
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,version),
 FOREIGN KEY(tenant_id,approved_by) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,dual_approval_request_id) REFERENCES dual_approval_requests(tenant_id,id),
 CHECK(status NOT IN ('APPROVED','RETIRED') OR (approved_by IS NOT NULL AND approved_at IS NOT NULL AND effective_from IS NOT NULL AND payload_hash IS NOT NULL)),
 CHECK(status<>'APPROVAL_PENDING' OR (transfer_allow_risk_frozen_recipient AND payload_hash IS NOT NULL AND dual_approval_request_id IS NOT NULL)),
 CHECK(NOT transfer_allow_risk_frozen_recipient OR status='DRAFT' OR dual_approval_request_id IS NOT NULL),
 CHECK(effective_to IS NULL OR (effective_from IS NOT NULL AND effective_to>=effective_from))
);
CREATE UNIQUE INDEX ux_transfer_policy_active ON float_transfer_policies(tenant_id) WHERE status='APPROVED';

CREATE TABLE float_transfers (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), reference TEXT NOT NULL UNIQUE,
 client_intent_reference UUID NOT NULL, payload_hash TEXT NOT NULL,
 preview_hash TEXT, preview_account_versions JSONB, preview_obligation_versions JSONB,
 kind TEXT NOT NULL CHECK(kind IN ('PARENT_TO_CHILD','CORRECTION')),
 source_agent_id BIGINT NOT NULL, source_account_id BIGINT NOT NULL,
 destination_agent_id BIGINT NOT NULL, destination_account_id BIGINT NOT NULL,
 currency CHAR(3) NOT NULL, amount NUMERIC(18,2) NOT NULL CHECK(amount>0),
 status TEXT NOT NULL DEFAULT 'DRAFT' CHECK(status IN ('DRAFT','APPROVAL_PENDING','APPROVED','POSTED','REJECTED','WITHDRAWN','SUPERSEDED')),
 version BIGINT NOT NULL DEFAULT 1, hierarchy_history_id BIGINT, policy_version_id BIGINT,
 cap_day DATE, cap_settings_history_id BIGINT,
 cap_window_from TIMESTAMPTZ, cap_window_to TIMESTAMPTZ,
 confirmed_at TIMESTAMPTZ, created_by_actor_type TEXT NOT NULL CHECK(created_by_actor_type IN ('AGENT','TENANT_USER')),
 actor_agent_id BIGINT, actor_staff_id BIGINT, reason TEXT, evidence_refs JSONB NOT NULL DEFAULT '[]',
 dual_approval_request_id BIGINT, correction_of_transfer_id BIGINT,
 out_entry_id BIGINT UNIQUE, in_entry_id BIGINT UNIQUE, completed_at TIMESTAMPTZ,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(), updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,reference), UNIQUE(tenant_id,client_intent_reference),
 FOREIGN KEY(tenant_id,source_agent_id) REFERENCES agents(tenant_id,id),
 FOREIGN KEY(tenant_id,destination_agent_id) REFERENCES agents(tenant_id,id),
 FOREIGN KEY(tenant_id,source_account_id) REFERENCES agent_float_accounts(tenant_id,id),
 FOREIGN KEY(tenant_id,destination_account_id) REFERENCES agent_float_accounts(tenant_id,id),
 FOREIGN KEY(tenant_id,actor_agent_id) REFERENCES agents(tenant_id,id),
 FOREIGN KEY(tenant_id,actor_staff_id) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,policy_version_id) REFERENCES float_transfer_policies(tenant_id,id),
 FOREIGN KEY(tenant_id,cap_settings_history_id) REFERENCES tenant_settings_history(tenant_id,id),
 FOREIGN KEY(tenant_id,dual_approval_request_id) REFERENCES dual_approval_requests(tenant_id,id),
 FOREIGN KEY(tenant_id,correction_of_transfer_id) REFERENCES float_transfers(tenant_id,id),
 FOREIGN KEY(tenant_id,out_entry_id) REFERENCES agent_float_ledger_entries(tenant_id,id) DEFERRABLE INITIALLY DEFERRED,
 FOREIGN KEY(tenant_id,in_entry_id) REFERENCES agent_float_ledger_entries(tenant_id,id) DEFERRABLE INITIALLY DEFERRED,
 CHECK(source_agent_id<>destination_agent_id AND source_account_id<>destination_account_id),
 CHECK((created_by_actor_type='AGENT' AND actor_agent_id IS NOT NULL AND actor_staff_id IS NULL) OR
       (created_by_actor_type='TENANT_USER' AND actor_staff_id IS NOT NULL AND actor_agent_id IS NULL)),
 CHECK((kind='CORRECTION')=(correction_of_transfer_id IS NOT NULL)),
 CHECK((kind='PARENT_TO_CHILD' AND created_by_actor_type='AGENT' AND dual_approval_request_id IS NULL AND status NOT IN ('APPROVAL_PENDING','APPROVED')) OR
       (kind='CORRECTION' AND created_by_actor_type='TENANT_USER' AND reason IS NOT NULL)),
 CHECK(kind<>'CORRECTION' OR status NOT IN ('APPROVAL_PENDING','APPROVED','POSTED') OR dual_approval_request_id IS NOT NULL),
 CHECK((status='POSTED' AND out_entry_id IS NOT NULL AND in_entry_id IS NOT NULL AND completed_at IS NOT NULL AND confirmed_at IS NOT NULL) OR
       (status<>'POSTED' AND out_entry_id IS NULL AND in_entry_id IS NULL AND completed_at IS NULL)),
 CHECK(out_entry_id IS NULL OR out_entry_id<>in_entry_id),
 CHECK((kind='PARENT_TO_CHILD' AND status='POSTED' AND cap_day IS NOT NULL AND cap_settings_history_id IS NOT NULL
        AND cap_window_from IS NOT NULL AND cap_window_to IS NOT NULL
        AND cap_window_from<=confirmed_at AND confirmed_at<cap_window_to
        AND hierarchy_history_id IS NOT NULL AND policy_version_id IS NOT NULL) OR
       ((kind='CORRECTION' OR status<>'POSTED') AND cap_day IS NULL AND cap_settings_history_id IS NULL
        AND cap_window_from IS NULL AND cap_window_to IS NULL))
);
CREATE UNIQUE INDEX ux_transfer_corrected_once ON float_transfers(tenant_id,correction_of_transfer_id) WHERE status='POSTED' AND kind='CORRECTION';
CREATE UNIQUE INDEX ux_transfer_open_correction ON float_transfers(tenant_id,correction_of_transfer_id) WHERE kind='CORRECTION' AND status IN ('DRAFT','APPROVAL_PENDING','APPROVED');
ALTER TABLE agent_float_ledger_entries ADD FOREIGN KEY(tenant_id,transfer_id) REFERENCES float_transfers(tenant_id,id) DEFERRABLE INITIALLY DEFERRED;
```

`agent_hierarchy_history` exposes UNIQUE(tenant_id,id), child agent_id and parent_agent_id composite tenant FKs; add the composite FK from float_transfers.hierarchy_history_id after its EXPAND. The record snapshots the relationship used at normal execution. Policy approval uses `settings.features.edit` with MFA, explicit configured bounds and recorded owner sign-off per DEC-026; defaults do not silently grant unlimited transfers. Published policy content is immutable; retirement closes effective interval.

Ordinary policy activation is DRAFT→APPROVED with the authorized approving actor/time and sealed payload; it does not invent a second approval. A risk-frozen-recipient opt-in instead uses DRAFT→APPROVAL_PENDING→APPROVED: deferred checks require its exact `TRANSFER_POLICY_APPROVE` request EXECUTED, matching tenant/resource/payload and the distinct risk-authorized checker from `security/03 §14.1`. DRAFT approval fields may be NULL. No enabled policy may rely on a pending/expired approval; retirement preserves its activation evidence. Correction requests likewise require a matching transfer-correction approval; POSTED correction and approval EXECUTED must commit together with the exact approved hash and both signed legs. Submitted/posted preview, policy and original-transfer binding are immutable; renewed authorization after material drift creates a new correction intent.

`created_by_actor_type/id` in domain prose maps to the two typed nullable actor FK columns above; there is no unvalidated polymorphic ID. Domain `policy_version_id` refers to the immutable policy-row id, with human version returned in views. `corrected_by_transfer_id` is a derived relation from the unique POSTED correction, not a mutable field on the original transfer. Corrections derive source/destination and full amount from the original and require independent approval; they cannot correct a correction. Under transaction locks verify actor/source relationship, agent/account correspondence, currency, policy and same original links; deferred transfer pair checks at `database/03 §12B` and independent reconciliation backstop them. Original/posting payload and entries never mutate. All new financial/workflow rows and policy history are permanent; evidence retention follows its existing class.

Normal POSTED transfer cap_day, cap_settings_history_id and cap_window_from/to are sampled at admitted confirmed_at under the source-account lock and remain immutable. They identify the exact historical tenant-local allowance window (`domains/24`); later timezone/policy changes cannot recalculate prior consumption. Unposted intents and all corrections have NULL consumption fields. Corrections neither consume normal transfer allowance nor restore the original allowance.


---

<a id="src029-s037"></a>

## SRC029-S037 — 5.19 Report admission, durable captures and statement revisions (owner domains/20)

Original source lines 991–1135. Mapping: section-level. Review queue: E14.02, E14.03, E14.04, E14.05, E1.03. Basis: Capture, publication and notice DDL spans complete scoped admission, revisions, feeds, float control and immutable historical day windows.

### 5.19 Report admission, durable captures and statement revisions (owner domains/20)

The report gate and timestamp algorithm belong to `domains/20 §2.9` and `database/01`; tables below make its published evidence durable. Each capture is a complete bounded scope under `domains/20 §2.9.4`, not an incremental source-event batch. Schema definitions are documentation only. Settings/history IDs use BIGINT; opaque capture/lineage/artifact IDs use UUID generated before insertion. Tables expose `(tenant_id,id)` for composite references; no cross-tenant or cross-lineage capture can satisfy a publication. The tenant checkpoint is admission evidence and a writer timestamp floor; capture scope/range and complete contents are the separate proof of materialized coverage.

```sql
CREATE TABLE credential_lineages (
 id UUID PRIMARY KEY, tenant_id BIGINT NOT NULL REFERENCES tenants(id), integration_id BIGINT NOT NULL,
 root_credential_id BIGINT NOT NULL, created_at TIMESTAMPTZ NOT NULL,
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,root_credential_id),
 FOREIGN KEY(tenant_id,integration_id) REFERENCES tenant_provider_integrations(tenant_id,id)
);
-- api_credentials gains UNIQUE(tenant_id,id) and lineage_id UUID;
-- add composite FKs in both directions after credential_lineages exists.
-- Lineage is immutable; rotation inherits it; a new credential family does not.
-- checkout_sessions.api_credential_id is immutable. Its credential must match session tenant/integration.
-- Each request composite-FKs its checkout_session_id; UNIQUE forbids multiple same-direction requests,
-- and a deferred guard verifies request direction = session.direction, ruling out cross-table reuse.

CREATE TABLE statement_day_windows (
 id UUID PRIMARY KEY, tenant_id BIGINT NOT NULL REFERENCES tenants(id), day DATE NOT NULL,
 timezone TEXT NOT NULL, settings_history_id BIGINT NOT NULL,
 window_from TIMESTAMPTZ NOT NULL, window_to TIMESTAMPTZ NOT NULL,
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,day), CHECK(window_from<window_to),
 FOREIGN KEY(tenant_id,settings_history_id) REFERENCES tenant_settings_history(tenant_id,id)
);
CREATE TABLE report_closure_checkpoints (
 tenant_id BIGINT PRIMARY KEY REFERENCES tenants(id), safe_through TIMESTAMPTZ NOT NULL DEFAULT '-infinity',
 generation BIGINT NOT NULL DEFAULT 0 CHECK(generation>=0), latest_capture_id UUID,
 updated_at TIMESTAMPTZ NOT NULL,
 CHECK((generation=0 AND safe_through='-infinity'::timestamptz AND latest_capture_id IS NULL) OR
       (generation>0 AND isfinite(safe_through) AND latest_capture_id IS NOT NULL))
);
CREATE TABLE report_captures (
 id UUID PRIMARY KEY, tenant_id BIGINT NOT NULL REFERENCES tenants(id),
 scope_kind TEXT NOT NULL CHECK(scope_kind IN ('PROVIDER_LINEAGE','FLOAT_CONTROL','FEED')),
 credential_lineage_id UUID, day_window_id UUID,
 query_from TIMESTAMPTZ NOT NULL, query_to TIMESTAMPTZ NOT NULL,
 direction TEXT CHECK(direction IN ('DEPOSIT','WITHDRAWAL')),
 horizon TIMESTAMPTZ NOT NULL, checkpoint_generation BIGINT NOT NULL,
 schema_version INTEGER NOT NULL CHECK(schema_version=2), captured_at TIMESTAMPTZ NOT NULL,
 totals JSONB NOT NULL, control_inputs JSONB, row_count BIGINT NOT NULL CHECK(row_count>=0),
 UNIQUE(tenant_id,id),
 FOREIGN KEY(tenant_id,credential_lineage_id) REFERENCES credential_lineages(tenant_id,id),
 FOREIGN KEY(tenant_id,day_window_id) REFERENCES statement_day_windows(tenant_id,id),
 CHECK(query_from<query_to AND query_to<=horizon),
 CHECK((scope_kind='FLOAT_CONTROL')=(credential_lineage_id IS NULL)),
 CHECK((scope_kind='FEED')=(day_window_id IS NULL)),
 CHECK(scope_kind='FEED' OR direction IS NULL)
);
ALTER TABLE report_closure_checkpoints ADD FOREIGN KEY(tenant_id,latest_capture_id) REFERENCES report_captures(tenant_id,id);
CREATE TABLE report_capture_rows (
 tenant_id BIGINT NOT NULL REFERENCES tenants(id), capture_id UUID NOT NULL, ordinal BIGINT NOT NULL CHECK(ordinal>=0),
 source_type TEXT NOT NULL, source_id TEXT NOT NULL, source_version BIGINT,
 canonical_row JSONB NOT NULL,
 PRIMARY KEY(tenant_id,capture_id,ordinal), UNIQUE(tenant_id,capture_id,source_type,source_id),
 FOREIGN KEY(tenant_id,capture_id) REFERENCES report_captures(tenant_id,id)
);
CREATE TABLE statement_publications (
 id UUID PRIMARY KEY, tenant_id BIGINT NOT NULL REFERENCES tenants(id),
 scope_kind TEXT NOT NULL CHECK(scope_kind IN ('PROVIDER_LINEAGE','FLOAT_CONTROL')),
 credential_lineage_id UUID, day_window_id UUID NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('OPEN','CLOSING','FINAL')),
 latest_revision INTEGER, pending_capture_id UUID, status_reason TEXT,
 preview_available BOOLEAN NOT NULL DEFAULT FALSE, updated_at TIMESTAMPTZ NOT NULL,
 UNIQUE(tenant_id,id),
 FOREIGN KEY(tenant_id,credential_lineage_id) REFERENCES credential_lineages(tenant_id,id),
 FOREIGN KEY(tenant_id,day_window_id) REFERENCES statement_day_windows(tenant_id,id),
 FOREIGN KEY(tenant_id,pending_capture_id) REFERENCES report_captures(tenant_id,id),
 CHECK((scope_kind='FLOAT_CONTROL')=(credential_lineage_id IS NULL)),
 CHECK(state<>'FINAL' OR latest_revision IS NOT NULL)
);
CREATE UNIQUE INDEX ux_statement_lineage_day ON statement_publications(tenant_id,credential_lineage_id,day_window_id) WHERE scope_kind='PROVIDER_LINEAGE';
CREATE UNIQUE INDEX ux_statement_control_day ON statement_publications(tenant_id,day_window_id) WHERE scope_kind='FLOAT_CONTROL';

CREATE TABLE statement_artifacts (
 id UUID PRIMARY KEY, tenant_id BIGINT NOT NULL REFERENCES tenants(id), publication_id UUID NOT NULL,
 revision INTEGER NOT NULL CHECK(revision>=1), supersedes_revision INTEGER,
 capture_id UUID NOT NULL, canonical_header JSONB NOT NULL, canonical_content_bytes BYTEA NOT NULL,
 digest TEXT NOT NULL, canonicalization TEXT NOT NULL CHECK(canonicalization='RFC8785'),
 generated_at TIMESTAMPTZ NOT NULL, correction_reason TEXT,
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,publication_id,revision),
 FOREIGN KEY(tenant_id,publication_id) REFERENCES statement_publications(tenant_id,id),
 FOREIGN KEY(tenant_id,capture_id) REFERENCES report_captures(tenant_id,id),
 FOREIGN KEY(tenant_id,publication_id,supersedes_revision) REFERENCES statement_artifacts(tenant_id,publication_id,revision),
 CHECK((revision=1 AND supersedes_revision IS NULL) OR (revision>1 AND supersedes_revision=revision-1 AND correction_reason IS NOT NULL))
);
-- latest_revision references the artifact of this exact publication, never another day/scope.
ALTER TABLE statement_publications ADD FOREIGN KEY(tenant_id,id,latest_revision)
 REFERENCES statement_artifacts(tenant_id,publication_id,revision) DEFERRABLE INITIALLY DEFERRED;

CREATE TABLE statement_notice_cursors (
 tenant_id BIGINT NOT NULL, credential_lineage_id UUID NOT NULL, last_sequence BIGINT NOT NULL DEFAULT 0,
 PRIMARY KEY(tenant_id,credential_lineage_id),
 FOREIGN KEY(tenant_id,credential_lineage_id) REFERENCES credential_lineages(tenant_id,id)
);
CREATE TABLE statement_revision_notices (
 notice_id UUID PRIMARY KEY, tenant_id BIGINT NOT NULL, credential_lineage_id UUID NOT NULL,
 sequence BIGINT NOT NULL CHECK(sequence>0), publication_id UUID NOT NULL,
 day DATE NOT NULL, revision INTEGER NOT NULL, supersedes_revision INTEGER NOT NULL,
 digest TEXT NOT NULL, published_at TIMESTAMPTZ NOT NULL, reason TEXT NOT NULL,
 UNIQUE(tenant_id,credential_lineage_id,sequence), UNIQUE(tenant_id,publication_id,revision),
 FOREIGN KEY(tenant_id,credential_lineage_id) REFERENCES credential_lineages(tenant_id,id),
 FOREIGN KEY(tenant_id,publication_id,revision) REFERENCES statement_artifacts(tenant_id,publication_id,revision)
);
CREATE TABLE statement_correction_requests (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, tenant_id BIGINT NOT NULL, publication_id UUID NOT NULL,
 source_type TEXT NOT NULL, source_id TEXT NOT NULL, source_version BIGINT NOT NULL,
 reason TEXT NOT NULL, evidence_refs JSONB NOT NULL,
 requested_by_actor_type TEXT NOT NULL CHECK(requested_by_actor_type IN ('SYSTEM','TENANT_USER')),
 requested_by BIGINT, approved_by BIGINT, dual_approval_request_id BIGINT, payload_hash TEXT,
 version BIGINT NOT NULL DEFAULT 1 CHECK(version>0),
 state TEXT NOT NULL DEFAULT 'PENDING' CHECK(state IN ('PENDING','CAPTURED','PUBLISHED','REJECTED','WITHDRAWN')),
 capture_id UUID, revision INTEGER, created_at TIMESTAMPTZ NOT NULL, updated_at TIMESTAMPTZ NOT NULL,
 UNIQUE(tenant_id,id), UNIQUE(tenant_id,publication_id,source_type,source_id,source_version),
 FOREIGN KEY(tenant_id,publication_id) REFERENCES statement_publications(tenant_id,id),
 FOREIGN KEY(tenant_id,capture_id) REFERENCES report_captures(tenant_id,id),
 FOREIGN KEY(tenant_id,requested_by) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,approved_by) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,dual_approval_request_id) REFERENCES dual_approval_requests(tenant_id,id),
 CHECK((requested_by_actor_type='SYSTEM' AND requested_by IS NULL AND approved_by IS NULL AND dual_approval_request_id IS NULL) OR
       (requested_by_actor_type='TENANT_USER' AND requested_by IS NOT NULL AND dual_approval_request_id IS NOT NULL AND payload_hash IS NOT NULL)),
 CHECK(approved_by IS NULL OR approved_by<>requested_by),
 CHECK(state NOT IN ('CAPTURED','PUBLISHED') OR capture_id IS NOT NULL),
 CHECK(state<>'PUBLISHED' OR revision IS NOT NULL)
);
```

`tenant_settings_history` must expose `(tenant_id,id)` and immutable full versions keyed by effective_from; effective_to for the currently open version is derived from the next effective version, rather than rewriting past content; initial tenant creation writes its first history version. Day windows are generated from the historical effective schedule once, with no overlap, gap or duplicate local date permitted. A timezone edit that would make its boundary ambiguous is rejected with VALIDATION_FAILED until a future contiguous schedule is selected; old windows never move.

**Bootstrap:** provision the checkpoint before enabling any tenant financial writer, with generation0/safe_through−infinity/latest_capture_id null. This is UNPROVEN, never an API horizon. The first on-demand or scheduled exclusive drain/complete scoped capture establishes a finite checkpoint; a missing checkpoint is an initialization failure. It establishes contents only for that capture's scope, not all days or lineages. Migration quiesces old writers, verifies guarded paths and reconciles source timestamps/history before capturing separate bounded historical scopes with release/cooldown between attempts; never copy all history under one gate, seed safe_through from the current clock or import a prior `closed` flag as proof. Other scopes stay uncaptured until individually complete, even with a finite tenant horizon. Outside-gate staging of immutable verified evidence cannot certify mutable-source completeness; missing opening/control history leaves its period CLOSING. OPEN publications exist for known lineage/day before first capture (first terminal event or zero-day generation, including migration backfill). A source update queues even before the first FINAL revision, so capture/publication races cannot lose a change.

**Manual correction approval binding:** `statement_correction_requests.id` is BIGINT specifically to fit `dual_approval_requests.resource_id`; capture/publication IDs remain UUID. A manual request requires permission `reports.statements.correct`, tenant-user maker, evidence, and action `STATEMENT_CORRECTION` with resource_type `STATEMENT_CORRECTION_REQUEST`, resource_id this request id. Its payload hash covers tenant/publication/day, expected latest revision, source type/id/version, reason and evidence hashes. Recheck exact payload, current source evidence and distinct checker under the publication/approval locks; consume the approved dual row once when marking this request CAPTURED. A PENDING manual request with unapproved/mismatched/expired dual cannot enter a capture. An automatic SYSTEM source-version correction has no human dual row; it must prove the originating guarded source update. A newer source change remains PENDING until a capture demonstrably contains it; status updates may not bulk-clear by publication id. PUBLISHED requires a same-publication artifact/capture revision link, enforced by deferred checks.

**State and immutability enforcement:** captures, capture rows, day windows, final artifacts and notices deny UPDATE/DELETE and use thin mutation-rejection triggers. One capture commit inserts its complete rows/totals/control inputs; orphan or wrong row_count/ordinal coverage is rejected by deferred integrity checks. The capture cannot be extended after commit. Publication pointers/checkpoints are controlled CAS state, never the evidence itself. Pending correction uses pending_capture_id/status_reason while an existing latest FINAL revision remains retrievable. RFC8785 hash input is the exact body defined by `api/02`; digest never comes from a rejoin to live rows.

**Complete scope and budget enforcement (CHG-0008):** non-feed captures reference one stored day; feed captures have their normalized query bounds/direction and no day-window identity. Deferred scope checks require day captures' query bounds to equal the stored day interval capped at the capture horizon, and a FINAL artifact's range to cover that entire stored day with horizon at least window_to. A feed scope contains every eligible row in its normalized `[query_from,query_to)` interval; page size never limits capture membership. Application capture/source checks must prove this membership, not merely compare two self-declared counts. Mutable projected rows require their source version and full canonical values in `report_capture_rows`; control captures retain all required historical inputs. A different lineage/filter/range cannot reuse this evidence as its own complete capture.

Configured per-tier row/byte ceilings and the proposed acquisition/hold/cancellation budgets are owned by `infrastructure/12 §11`, enforced through `domains/20 §2.9.4` and `database/01 §6`. Actual limits include all captured rows and control-input payload on the documented byte-accounting basis. A size/deadline refusal before commit rolls back rows, correction consumption and checkpoint together; an uncertain commit must be resolved by stable capture ID before retry. Cancellation failure or release beyond the deadline target suspends further tenant captures and alerts. No partial checkpoint/capture, per-page checkpoint, or silent timestamp-window narrowing is permitted. Persist the effective policy version and observed scope/count/byte/timing outcome in capture audit/telemetry so acceptance evidence can be attributed to its tested configuration; no successful benchmark is implied by this schema.

Deferred checks verify artifact scope/day/lineage equals its publication/capture, notice lineage/day/digest/revision equals its artifact, latest_revision advances exactly once, and an artifact cannot claim a mismatched horizon. Source event writers enqueue correction requests in the same transaction as an eligible post-finality projected-field change; the unique source-version key deduplicates, and workers capture/publish under `domains/20` gate. A correction capture includes the complete eligible historical scope with current canonical row values and demonstrably included source versions, even though the row's original finalized_at predates the previous tenant checkpoint. Correction-request IDs/version references alone are not immutable row after-images. The checkpoint cannot replace this coverage check or mark unseen changes CAPTURED. Detector scans independently for missing correction requests; no original historical artifact is edited. Human corrections require source evidence through authorized original-domain actions, not arbitrary report edits. Source actor metadata is audited and tenant-user IDs are checked in tenant context.

`statement_notice_cursors` row is locked and incremented in the same publication transaction as the notice insertion, preserving commit order per lineage. Do not use a naked global identity as a resumable notice cursor. The client replaces the matching day/revision in its reconciliation store, never repeats financial instructions. FLOAT_CONTROL notices use the tenant staff notification channel and the publication revision; public provider feeds cannot see tenant control captures.

Authoritative scoped source reads/materialization for closure use the primary under the gate; final canonicalization, hashing, artifact assembly and serving retained content occur outside it. Replicas may serve already published immutable artifacts only after their presence is verified. Failover/restore requires checkpoint/capture/financial reconciliation before publication resumes. Source/control capture is complete for its declared scope and cutoff; mutable live memo lines are retained from the required historical facts, not claimed derivable later from the ledger alone. Report captures used by a final artifact are retained for the financial-evidence duration, no shorter than the served revision history; feed-only snapshots have an explicit expiration returned to clients, whose expired cursor fails without silently switching snapshots. No capture is deleted while referenced by an artifact or another retained evidence dependency; feed-only expiry never purges shared publication evidence. Auxiliary append-only horizon scans use `[previous_safe_through,H)`, but this schema does not supply the base/dependency/after-image protocol needed for a delta-only replacement of complete scoped captures (`domains/20 §2.9.4`).


---

<a id="src029-s038"></a>

## SRC029-S038 — 5.20 Durable player and on-behalf cap consumption (owner domains/24)

Original source lines 1136–1174. Mapping: section-level. Review queue: E3.08, E6.02, E6.06, E7.01, E7.05. Basis: Append-only cap-consumption facts support player request and cancellation limits plus staff and tenant on-behalf limits.

### 5.20 Durable player and on-behalf cap consumption (owner domains/24)

Assignment/manual/delta source rows remain authoritative for agent caps (§5.6/§5.8/§6). This append-only table supplies the missing durable consumption basis for player creation/cancellation and staff/tenant on-behalf totals; it does not duplicate agent assignment sums or financial ledger entries. Live-cap membership still comes from current guarded request/assignment states.

```sql
CREATE TABLE cap_consumptions (
 id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 tenant_id BIGINT NOT NULL REFERENCES tenants(id),
 subject_realm TEXT NOT NULL CHECK(subject_realm IN ('PLAYER','STAFF','TENANT')),
 player_ref_id BIGINT, staff_user_id BIGINT,
 subject_id BIGINT GENERATED ALWAYS AS (coalesce(player_ref_id,staff_user_id,tenant_id)) STORED,
 limit_key TEXT NOT NULL, origin_kind TEXT NOT NULL CHECK(origin_kind IN ('DEPOSIT_REQUEST','WITHDRAWAL_REQUEST','ON_BEHALF_EXECUTION')),
 origin_id BIGINT NOT NULL, origin_event_version BIGINT NOT NULL,
 event_at TIMESTAMPTZ NOT NULL, settings_history_id BIGINT NOT NULL,
 window_kind TEXT NOT NULL CHECK(window_kind IN ('DAILY','ROLLING')),
 cap_day DATE, window_from TIMESTAMPTZ NOT NULL, window_to TIMESTAMPTZ NOT NULL,
 consumed_count INTEGER NOT NULL CHECK(consumed_count=1),
 consumed_amount NUMERIC(18,2) CHECK(consumed_amount>0), currency CHAR(3),
 resolved_bound TEXT NOT NULL, resolved_level TEXT NOT NULL,
 UNIQUE(tenant_id,id),
 UNIQUE(tenant_id,subject_realm,subject_id,limit_key,origin_kind,origin_id),
 FOREIGN KEY(tenant_id,player_ref_id) REFERENCES player_refs(tenant_id,id),
 FOREIGN KEY(tenant_id,staff_user_id) REFERENCES tenant_users(tenant_id,id),
 FOREIGN KEY(tenant_id,settings_history_id) REFERENCES tenant_settings_history(tenant_id,id),
 CHECK((subject_realm='PLAYER' AND player_ref_id IS NOT NULL AND staff_user_id IS NULL) OR
       (subject_realm='STAFF' AND player_ref_id IS NULL AND staff_user_id IS NOT NULL) OR
       (subject_realm='TENANT' AND player_ref_id IS NULL AND staff_user_id IS NULL)),
 CHECK((consumed_amount IS NULL)=(currency IS NULL)),
 CHECK((window_kind='DAILY' AND cap_day IS NOT NULL AND window_from<=event_at AND event_at<window_to) OR
       (window_kind='ROLLING' AND cap_day IS NULL AND window_from<event_at AND window_to=event_at))
);
CREATE INDEX ix_cap_consumption_day ON cap_consumptions(tenant_id,subject_realm,subject_id,limit_key,cap_day);
CREATE INDEX ix_cap_consumption_rolling ON cap_consumptions(tenant_id,subject_realm,subject_id,limit_key,event_at);
```

Tenant+origin lookup and a deferred guard prove `origin_id` is the appropriate same-tenant deposit/withdrawal and `origin_event_version` the accepted event, not an arbitrary polymorphic reference. ON_BEHALF_EXECUTION points to its deposit request and carries accepted Phase-A event version; one execution writes STAFF and TENANT amount-C rows for their respective daily cap, atomically with the successful flow. Player rows consume count1 at actual unpaid creation or accepted cancel CAS as `domains/24 §5.1` specifies. Rolling windows query event_at, not the old row's window bounds; those bounds record the decision evidence. The registered key fixes amount/count and origin semantics; mismatched realm/key/basis is rejected. Config-disabled keys may still record authoritative consumption for future lower caps; a missing row cannot silently reset historical usage on enablement.

All fields are immutable; runtime UPDATE/DELETE denied and append guard required. Failure rolls back consumption with the source event; retries hit origin uniqueness and do not add another count. These daily/rolling count and on-behalf consumption rows are never released under the §5 policy; no negative row or edit is permitted. Queries run under stable player or tenant+staff locks (report admission first), then sample event time and historical window. Historical backfill must prove original event/settings basis; unresolved history prevents cap-dependent enablement, never fabricates spare headroom. Daily cap evaluation applies the conservative timezone transition rule of `domains/24 §4.2`; snapshot from/to is retained even if a setting changes.


---

<a id="src029-s039"></a>

## SRC029-S039 — 6. Column-spec summaries for ● tables

Original source lines 1175–1210. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Column-spec summaries for ● tables

Compact specification; migrations derive full DDL applying §3 conventions.

**`tenant_branding`** — tenant_id (UQ), the ~26 branding fields of Spec §4.1 as TEXT/asset-storage refs, updated_at; all edits audited; XSS handling app-side (no raw HTML persisted, Spec §37A.6).

**`tenant_settings` / `tenant_settings_history`** — typed columns for financially relevant settings (deposit_expiry_seconds, agent_action_sla_seconds, max_reassignments, presence thresholds, player-side request limits per Spec §20.1) rather than a JSON blob, because these values are snapshotted into transactions and must be queryable; history table preserves the initial version and every effective version with tenant/id, version, timezone, effective_from and actor. Effective_to is derived from the next effective version. Prior version content is immutable; new future versions can never invalidate a stored day/cap window.

**`tenant_settings` (CHG-0005 additions):** `player_withdrawal_cancels_per_day INTEGER NOT NULL DEFAULT 3` (`domains/27 §6`, DEC-019; key registered in `domains/24 §3`) · `funding_request_review_sla_seconds INTEGER NOT NULL DEFAULT 14400` and `funding_full_cashout_only BOOLEAN NOT NULL DEFAULT FALSE` (`domains/29`, DEC-022). Tenant timezone changes are recorded in `tenant_settings_history` with their effective instant (`domains/24 §4.2`).

**`emergency_controls` / `emergency_controls_history`** (config group; owner of semantics `domains/23 §2`; added to this schema by CHG-0005 — the 1.4.0 library had described activations as rows without a table spec) — tenant_id nullable (NULL = platform-level), `scope_kind TEXT NOT NULL CHECK (scope_kind IN ('DIRECTION','METHOD','RAIL','INTEGRATION','AGENT','THRESHOLD','TENANT','PLATFORM'))`, `direction TEXT CHECK (IN ('DEPOSITS','WITHDRAWALS','BOTH'))`, `payment_method_id` (tenant method, composite FK), `rail_code` (→ `payment_methods_catalog.code`, platform only), `integration_id`, `agent_id` (composite tenant FK), `block_above NUMERIC(18,2)`, `block_below NUMERIC(18,2)`, `reason TEXT NOT NULL`, `activated_by`, `activated_at`, `auto_expires_at`, `deactivated_by`, `deactivated_at`, `status CHECK (IN ('ACTIVE','EXPIRED','DEACTIVATED'))`, `dual_approval_request_id` (rail/platform-wide); `CHECK` per scope_kind that exactly the relevant scope columns are non-null; partial index `(tenant_id, status) WHERE status='ACTIVE'` for the gate read (R23, `database/10 §4`). History table append-only. Rows are never deleted (deactivation is timestamped).

**`payment_methods_catalog` / `tenant_payment_methods`** — stable `code` (immutable), display fields, deposit_enabled/withdrawal_enabled, min/max NUMERIC(18,2), instructions, validation_regex, maintenance BOOLEAN, sort_order; tenant table FKs catalog and carries `UNIQUE (tenant_id, catalog_id)` + `UNIQUE (tenant_id, id)`.

**`saas_users` / `tenant_users`** — identity, password hash (current Laravel-supported algorithm), MFA enrollment refs, status; tenant_users carries tenant_id + UNIQUE(tenant_id, id) + UNIQUE(tenant_id, email). Sessions/devices live in the session store with a `user_sessions` visibility table (revocation support, Spec §37.1).

**`permissions` / `roles` / `role_permissions` / `user_roles` / `user_permission_overrides`** — permission `key TEXT UNIQUE` matching Spec §5.4 strings exactly; overrides carry `effect TEXT CHECK (effect IN ('ALLOW','DENY'))` with `UNIQUE (user_id, permission_id)`; resolution order and deny-wins live in `security/03`. `platform_grant_boundaries`: UNIQUE (permission_id) rows marking tenant-grantable ceilings; absence = not grantable (deny-by-default, Spec §5.5.4).

**`player_refs`** — UNIQUE (tenant_id,id) for composite source/cap FKs; UNIQUE (tenant_id, integration_id, provider_player_id); masked display fields only; `pii_vault_id` for full values. **`player_pii_vault`** — class TEXT, `value_encrypted BYTEA`, `search_token TEXT` (keyed HMAC; index for exact-match lookup), `key_ref TEXT` (per-tenant/per-class key id enabling crypto-erasure), created_at; masked columns never depend on the encrypted value at render time (Spec §38.6).

**`agent_hierarchy_current`** — UNIQUE(agent_id); parent_agent_id nullable (tenant/main level); cycle prevention app-enforced under lock (§10.4). **`agent_hierarchy_history`** — immutable relationship contents with controlled effective_to closure (id, tenant_id, agent_id, parent_agent_id, effective_from, effective_to, actor), UNIQUE(tenant_id,id); transactions snapshot `effective_parent_agent_id` directly on assignment rows so historical reports never join current hierarchy (Spec §38.1).

**`agent_telegram_connections`** — UNIQUE (tenant_id, agent_id, telegram_numeric_id); is_primary BOOLEAN; disconnected_at; numeric ID only, never username (Spec §10.1).

**`agent_ranking_snapshots`** — (tenant_id, agent_id, domain CHECK IN ('DEPOSIT','WITHDRAWAL'), period_key, rank, score NUMERIC(12,6), config_version, calculated_at) UNIQUE (tenant_id, domain, period_key, agent_id); append-only. **`agent_ranking_overrides`** — automatic/override/effective values, actor, reason, expires_at_ranking_run, `version INTEGER` with optimistic-concurrency update guard (Spec §18.5), history preserved via append + superseded_by.

**Deposit satellites** — `deposit_assignments`: UNIQUE(deposit_id) (deposits assign exactly once, never redirect — DB-enforces Spec §12.5); snapshot FK; `effective_parent_agent_id`; `cap_day DATE NOT NULL`, `cap_event_at TIMESTAMPTZ NOT NULL`, `cap_settings_history_id BIGINT NOT NULL`, `cap_window_from/cap_window_to TIMESTAMPTZ NOT NULL`, plus direct `tenant_id/agent_id` composite FKs — the after-lock assignment event and effective historical window, the deposit's cap-consumption day (`domains/24 §4.3`, RV-004; index R17). `deposit_payment_account_snapshots`: copies method, account_version_id, holder, masked number (+vault ref), amount, assigned_at; append-only, trigger-protected. `deposit_payment_submissions`: UNIQUE(deposit_id); external_ref_id FK to registry; proof_object_key nullable; submitted_at. `deposit_customization_metadata`: UNIQUE(deposit_id); type/requested/confirmed/difference/pct immutable; direct `tenant_id/agent_id` composite FK; `delta_cap_day DATE`, `delta_cap_event_at TIMESTAMPTZ`, `delta_cap_settings_history_id BIGINT`, `delta_cap_window_from/delta_cap_window_to TIMESTAMPTZ` — all non-null iff C>R, otherwise all null. For C>R sample the confirmation event after locks and store its historically resolved window (`domains/24 §4.3`); delta consumes that day. Composite history FK and CHECK window_from<=event_at<window_to; deferred check agent matches the deposit's unique assignment. A rejected increase inserts no metadata. A downward confirmation releases against the original assignment day. For all assignment/manual/delta rows, cap_day equals event_at's local date in the linked historical timezone; assigned_at equals cap_event_at; manual cap_event_at itself is the Phase-A acceptance timestamp, never a default now() evaluated before waiting for locks.

**Withdrawal satellites** — `withdrawal_payout_destination_snapshots`: UNIQUE(withdrawal_id); method, masked destination, holder, vault ref; immutable (destination is never edited — wrong destination ⇒ cancel + new request, Spec §16.2). `withdrawal_reason_snapshots`: (withdrawal_id, assignment_version) UNIQUE; code, version, label, category, action, performance_impact, agent_confirmed_unpaid; append-only; ranking reads ONLY this table (Spec §16.17.11).

**Provider group** — `provider_definitions`/`provider_adapter_versions`: catalog + semver; `tenant_provider_integrations`: UNIQUE (tenant_id, id), environment CHECK IN ('SANDBOX','PRODUCTION'), status; `provider_capabilities`: one row per integration with typed columns `withdrawal_mode CHECK IN ('RESERVE_CONFIRM_RELEASE','DEBIT_AND_REFUND','PSP_CALLBACK')`, `status_lookup_visibility CHECK IN ('COMPLETED_ONLY','ACCEPTED_AND_COMPLETED')`, `callback_ack_semantics CHECK IN ('FINANCIAL_FINALITY','RECEIVED_ONLY')`, boolean capability flags; gating logic in `domains/19`. `api_credentials`: metadata + KMS key refs only — **no secret material in PostgreSQL**. `webhook_endpoints`/`webhook_deliveries`: config + append-only delivery log (attempt, code, latency, next_retry, final_state; Spec §30.6). `api_logs`: redacted-at-write JSONB, RANGE-partitioned by month, retention-bounded.

**Iframe group** — `tenant_iframe_configurations`: UNIQUE(tenant_id); editable only through SaaS-permissioned endpoints (app-enforced + audited; Spec §6). `iframe_allowed_origins`: UNIQUE (tenant_id, origin). `checkout_events`: append-only UI event log per session.

**Fraud group** — `fraud_rules`: tenant_id nullable (SaaS templates), rule_key, config JSONB, thresholds, active, version; `fraud_signals`: append-only computed signals (rule_key, subject_type/ID, severity, evidence JSONB, window); `fraud_flags`: staff flags with status workflow. Cross-tenant analytics read paths use the audited SaaSContext escape hatch only (Spec §22.4).


---

<a id="src029-s040"></a>

## SRC029-S040 — 7. Index strategy summary

Original source lines 1211–1217. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Index strategy summary

- Tenant-leading composite indexes on every operational read path (`(tenant_id, status, created_at)` pattern).
- Partial indexes for worker scans: deposit expiry, outbox pending, provider-op recovery, frozen withdrawals, PENDING dual approvals, ACTIVE exposures/holds per account (see `database/03`).
- Uniqueness that encodes invariants is preferred over app checks wherever the rule is configuration-independent (assignments, ledger, registry, inbox, intents); configuration-dependent rules stay app-enforced (§10.4).
- Large-table index creation is `CREATE INDEX CONCURRENTLY` in deploy pipelines (Spec §29.15.7). Full sizing/partitioning thresholds: `database/10`.


---

<a id="src029-s041"></a>

## SRC029-S041 — 8. Retention & partitioning register

Original source lines 1218–1236. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Retention & partitioning register

| Table | Growth | Partition key (prepared) | Retention |
|---|---|---|---|
| `agent_float_ledger_entries` | high | RANGE (created_at) yearly | permanent (legal) |
| `transaction_state_events` | high | RANGE (occurred_at) monthly | long (audit class) |
| `audit_events` | high | RANGE (occurred_at) monthly | per legal class |
| `api_logs` | very high | RANGE (occurred_at) monthly | short (config) |
| `webhook_deliveries` | high | RANGE (created_at) monthly | medium |
| `outbox_messages` | high, self-purging | none (delete published) | days |
| `checkout_sessions` / `checkout_events` | high | RANGE (created_at) monthly | short–medium |
| `fraud_signals` | high | RANGE (occurred_at) monthly | medium |
| transaction tables | medium | none in V1; RANGE (created_at) prepared | permanent |
| `idempotency_records` | medium | none | expires_at purge |
| `tenant_features_history`, `emergency_controls_history` | low | none | config class — permanent |
| `float_funding_requests` | low–medium | none in V1 | workflow class — permanent (proofs per `proof` file class) |

Retention durations per data class are OPEN BUSINESS DECISION (ODR: Spec §50.8); the schema supports any choice.


---

<a id="src029-s042"></a>

## SRC029-S042 — 9. Authorization at the database layer

Original source lines 1237–1240. Mapping: section-level. Review queue: E0.04. Basis: Database authorization separates runtime, migration and read-only roles with append-only and no-DDL restrictions.

## 9. Authorization at the database layer

Two application roles minimum: `app_rw` (normal service role — INSERT/SELECT/UPDATE per-table grants, **no UPDATE/DELETE on append-only tables, no DELETE on financial/config-soft-delete tables, no DDL**) and `app_migrate` (DDL, used only by the migration pipeline). Reporting replicas use a `app_ro` role. Least privilege per Spec §37A.5; the ledger's REVOKE set is detailed in `database/03 §7`.


---

<a id="src029-s043"></a>

## SRC029-S043 — 10. Constraint catalog (master prompt §12) — where each rule is enforced

Original source lines 1241–1242. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Constraint catalog (master prompt §12) — where each rule is enforced


---

<a id="src029-s044"></a>

## SRC029-S044 — 10.1 DB-enforced (constraint/unique/check/trigger)

Original source lines 1243–1272. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 10.1 DB-enforced (constraint/unique/check/trigger)

| Rule | Mechanism |
|---|---|
| One float account per (tenant, agent, currency) | `ux_float_account` (database/03) |
| Monotonic ledger sequence | `UNIQUE (float_account_id, sequence)` + app assigns seq under account lock (database/03) |
| Exactly one ledger finality per transaction type | partial `UNIQUE (transaction_reference, entry_type)` (database/03) |
| One PendingReversal per original entry | `UNIQUE (original_ledger_entry_id)` (database/03) |
| Permanent reason-code uniqueness | `ux_withdrawal_reason_code` (§5.3) |
| One active withdrawal assignment | `ux_one_unrevoked_assignment` (§5.8) |
| Pairwise-distinct assignees | `ux_assignee_once` (§5.8) |
| External reference uniqueness | registry unique scope (database/03) |
| Provider intent uniqueness | `ux_provider_intent` (§5.11) |
| Idempotency response uniqueness | `ux_idem` (§5.11) |
| Inbox callback dedup | `ux_inbox_event` (§5.10) |
| No duplicate payout reference | payout refs go through the registry (Flow 11) — same registry uniqueness |
| Tenant FK consistency | composite `(tenant_id, id)` FKs (§3.3) |
| amount > 0 | CHECK on every money column where applicable |
| Valid status values / reason action | TEXT + CHECK lists |
| Two distinct dual approvers | CHECK on `dual_approval_requests` (§5.13) |
| Deposits assigned exactly once | `UNIQUE (deposit_id)` on deposit_assignments (§6) |
| One active payment account per method (default config) | `ux_one_active_per_method` (§5.4, with documented drop path) |
| redirect_count ≤ max_reassignments | CHECK (§5.7) |
| Append-only ledger/audit/events | grant revocation + triggers (database/03 §7) |
| Feature key ∈ catalog; one tenant setting per key | `feature_catalog` CHECK list; `tenant_features` PK (§5.15, `domains/28 §7`) |
| Staff-op / funding-request replay appends nothing | `ux_ledger_operation_ref` (database/03 §4) — `FFR-` reference for `domains/29` |
| One ledger entry per executed funding request; EXECUTED ⇔ entry linked | `executed_ledger_entry_id UNIQUE` + `ck_ffr_executed_requires_entry` (§5.16) |
| One open funding request per agent per kind; no proof reuse | `ux_ffr_one_open_per_agent_kind`, `ux_ffr_proof_digest` (§5.16) |
| Provider-reversal status values | CHECK on `provider_reversal_status` (§5.5/§5.6) |


---

<a id="src029-s045"></a>

## SRC029-S045 — 10.2 Application-enforced (SQL alone impractical) — with compensating detection

Original source lines 1273–1291. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 10.2 Application-enforced (SQL alone impractical) — with compensating detection

| Rule | Why not SQL | Enforcement + detection |
|---|---|---|
| AVAILABLE ≥ 0 across exposure/hold/ledger | spans three tables + configurable semantics; a CHECK can't see sibling rows atomically | `backend/04 §6` check under account lock; reconciliation recomputes AVAILABLE per account and alerts on negative (P1) |
| Valid state-machine *transitions* (not just values) | CHECK sees the new value only | CAS predicates (`backend/04 §30.1`); `transaction_state_events` stream verified by reconciliation for illegal from→to pairs |
| Currency coherence tenant↔account↔ledger↔transaction↔provider op | cross-table | app guard at posting + reconciliation sweep (invariant §46.5.10) |
| Hold/state coupling (active holds only in permitted states) | cross-table | app + hold/exposure hygiene sweep: terminal transaction with ACTIVE hold/exposure ⇒ P1 (Spec §34.2, §46.3) |
| balance_after chain correctness | expression over previous row | app computes under lock; property test + full-replay reconciliation equality (Spec §34.1) |
| Lifecycle transition permissions & fraud-workflow restriction | permission-dependent | Policies (`security/03`) + audit anomaly detection |
| Protected-reason full semantics (undeletable, action lock beyond trigger) | policy-dependent | app + trigger assist (§5.3) + config audit |
| Payment-account stored/active ceilings (tenant-configurable values) | config-dependent | app under per-agent lock; drift detector job |
| Hierarchy cycle prevention | recursive | app recursive check under lock; periodic cycle-detection sweep |
| PendingReversal oldest-first, full-amount, stop-at-first-unfit | procedural | Flow 23 serialization inside credit closure; reconciliation cross-checks POSTED ordering |
| Snapshot immutability beyond trigger coverage | breadth | append-only grants + migration-lint (no UPDATE paths generated) + audit |
| Agent-level daily/live caps (sum/count vs resolved limit) | configurable resolution + window arithmetic | decided under the agent's float-account row lock in the consuming closure (`domains/24 §6`); `cap_day` indexed sums (R17–R19); reconciliation boundary/over-cap detector |
| Player-level caps | spans requests; players own no financial row | `pg_advisory_xact_lock` keyed on `(tenant_id, player_ref_id)` taken first in the creation transaction (`domains/24 §6`) |
| Funding-request SoD (requester ≠ approver; reviewer ≠ approver on cash-outs) and dual threshold | permission-dependent | Policies + `dual_approval_requests` distinct-approver CHECK (§5.13) + `SOD_CONFLICT` detection (`security/13 §5`) |


---

<a id="src029-s046"></a>

## SRC029-S046 — 11. Edge cases / failure modes

Original source lines 1292–1298. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Edge cases / failure modes

- **Unknown status value read** (mid-rollout): readers render safely and offer no actions (Spec §29.15.3); CHECK widening precedes writer enablement (`database/11`).
- **Partial satellite insert** impossible by construction: satellites are written in the same Phase-A/C commits as their parent transitions (`backend/04`).
- **Registry false positives** from provider-side reference reuse: scope key includes method/provider scope and may be widened per adapter (Spec §12.8); terminal-failed reuse is policy-gated at app layer, the registry row records usage outcome.
- **Sequence gaps** in `GENERATED ALWAYS` identity are expected and meaningless; the *ledger* `sequence` column (per account, app-assigned under lock) is the gapless one.


---

<a id="src029-s047"></a>

## SRC029-S047 — 12. Tests / acceptance criteria

Original source lines 1299–1302. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests / acceptance criteria

`qa/03` + `qa/05` must include: constraint-violation tests for every §10.1 row (attempt the forbidden insert/update, assert rejection); append-only grant tests (UPDATE/DELETE as `app_rw` fails on protected tables); composite-FK cross-tenant insertion tests (foreign tenant_id combinations rejected); unknown-status tolerance tests; migration-lint tests (float columns, native ENUMs, destructive changes on financial tables all rejected). Acceptance: every invariant in Spec §46 maps to at least one §10.1 constraint or one §10.2 detection job, with the mapping recorded in `97-CONSISTENCY-MATRIX.md`.


---

<a id="src029-s048"></a>

## SRC029-S048 — 13. Open decisions

Original source lines 1303–1306. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Open decisions

Retention durations (ODR/Spec §50.8); dual-control threshold amount for top-up/deduction (ODR/Spec §50.9 — schema ready via `dual_approval_requests`); active-account default totals (ODR/Spec §50.1 item 1 — schema supports any ceiling).


---

<a id="src029-s049"></a>

## SRC029-S049 — 14. Dependencies / implementation notes

Original source lines 1307–1311. Mapping: document-level fallback. Review queue: E0.04, E1.01, E1.02, E1.03, E1.05, E2.05, E2.07, E3.01, E3.02, E3.03, E3.07, E3.08, E3.09, E4.01, E4.03, E4.04, E4.05, E5.01, E5.02, E5.06, E6.01, E7.01, E7.03, E8.01, E8.03, E9.01, E11.01, E12.02, E12.03, E12.05, E13.03, E14.02, E15.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Dependencies / implementation notes

Migrations follow `database/11` strictly; the financial-core DDL in `database/03` deploys first (Foundation epic, `implementation/01`). All triggers are intentionally thin (immutability raises only) — business logic never lives in triggers. `schema.sql` snapshots are committed per release for drift detection.



---

<a id="src029-s050"></a>

## SRC029-S050 — Addendum (R-005) — typed tenant settings added by the audit corrections

Original source lines 1312–1314. Mapping: section-level. Review queue: E1.03, E7.10, E10.05. Basis: The addendum supplies typed hold-headroom, withdrawal SLA and routing retry-window settings.

## Addendum (R-005) — typed tenant settings added by the audit corrections

`tenant_settings` gains typed columns (EXPAND migrations, defaults noted): `min_hold_headroom_seconds INTEGER NOT NULL DEFAULT 900` (routing hold-horizon gate) · `withdrawal_accept_sla_seconds INTEGER NOT NULL DEFAULT 300` · `withdrawal_processing_sla_seconds INTEGER NOT NULL DEFAULT 900` (DEC-005 defaults; snapshotted into requests at creation per Spec §2.6) · `withdrawal_routing_retry_seconds INTEGER NOT NULL DEFAULT 30` and `withdrawal_routing_max_window_seconds INTEGER NOT NULL DEFAULT 600` (P1-007: retry cadence and parking window before `ROUTING_EXHAUSTED`; player sees the parked-state copy per `frontend/05`).
