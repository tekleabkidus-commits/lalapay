# Source guide — domains/28

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md](../baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md). SHA-256: `491dd1cac305c83e38817a8b5c92f23b7159bfeea36f92647f718da9bd50aa38`.

Primary planning allocation: [E1](../../engineering/E01/README.md). Consuming work packages: [E1.05](../../engineering/E01/E1.05/README.md), [E5.01](../../engineering/E05/E5.01/README.md), [E6.03](../../engineering/E06/E6.03/README.md), [E7.05](../../engineering/E07/E7.05/README.md), [E7.06](../../engineering/E07/E7.06/README.md), [E8.01](../../engineering/E08/E8.01/README.md), [E8.03](../../engineering/E08/E8.03/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E9.03](../../engineering/E09/E9.03/README.md), [E9.04](../../engineering/E09/E9.04/README.md), [E11.04](../../engineering/E11/E11.04/README.md), [E11.05](../../engineering/E11/E11.05/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U8.01](../../ui/U08/U8.01/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U8.04](../../ui/U08/U8.04/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U11.03](../../ui/U11/U11.03/README.md), [U15.03](../../ui/U15/U15.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC066-S001: Document preamble and metadata](#src066-s001)
- [SRC066-S002: DOMAINS 28 — TENANT FEATURE TOGGLES](#src066-s002)
- [SRC066-S003: The feature catalog, the boundary→default→tenant→allowance model, and entry-gating semantics](#src066-s003)
- [SRC066-S004: 1. Purpose](#src066-s004)
- [SRC066-S005: 2. Scope / Non-goals](#src066-s005)
- [SRC066-S006: 3. Feature catalog (closed list — `TEXT + CHECK`, never native ENUM)](#src066-s006)
- [SRC066-S007: 4. Resolution model (normative — mirrors `security/03 §2`)](#src066-s007)
- [SRC066-S008: 5. Gating semantics (normative)](#src066-s008)
- [SRC066-S009: 6. Governance](#src066-s009)
- [SRC066-S010: 7. Schema (`database/02 §5.15`, EXPAND)](#src066-s010)
- [SRC066-S011: 8. Errors / Observability](#src066-s011)
- [SRC066-S012: 9. Tests / acceptance criteria](#src066-s012)
- [SRC066-S013: 10. Open decisions](#src066-s013)
- [SRC066-S014: 11. Dependencies](#src066-s014)
- [SRC066-S015: 12. Transfer gating and debt-policy separation (CHG-0007)](#src066-s015)

<a id="src066-s001"></a>

## SRC066-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/28
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.2
---


---

<a id="src066-s002"></a>

## SRC066-S002 — DOMAINS 28 — TENANT FEATURE TOGGLES

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 28 — TENANT FEATURE TOGGLES

---

<a id="src066-s003"></a>

## SRC066-S003 — The feature catalog, the boundary→default→tenant→allowance model, and entry-gating semantics

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The feature catalog, the boundary→default→tenant→allowance model, and entry-gating semantics

**Classification:** NORMATIVE. Normative owner of: the feature catalog (§3), the toggle resolution model (§4), gating semantics (§5), governance (§6), and the schema group (§7). Every feature document cites this one for "how it is turned on and off" and owns only its own behavior.
**Source requirements:** Spec §5.5 (grant-boundary pattern reused), §15.1 (manual-deposit enablement chain), §11A.7 (non-disablable critical notifications), §21 (emergency controls are not toggles), §2.6 (existing transactions preserve history); `domains/09 §3`, `domains/17 §7`, `api/07 §7`, `api/09 §3.4` (`FEATURE_DISABLED`), `security/03 §2`.

---


---

<a id="src066-s004"></a>

## SRC066-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Optional behavior existed in five places under five phrasings ("tenant toggle", "optional per tenant", "tenant config may enable", "capability-gated variant", "optional proof per tenant config"). This document makes them one mechanism with one catalog, so that turning a feature off is always safe, always audited, and never mutates money in flight.


---

<a id="src066-s005"></a>

## SRC066-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: catalog, resolution, gating, governance, schema, tests. Not in scope: the features' own rules (their documents), provider capabilities (`domains/19 §5` — a capability is a *fact about the provider*; a feature is a *tenant choice* and may depend on a capability), emergency controls (`domains/23` — human incident brakes, not configuration), permissions (`security/03` — a feature OFF makes permissions inert, it does not edit them).


---

<a id="src066-s006"></a>

## SRC066-S006 — 3. Feature catalog (closed list — `TEXT + CHECK`, never native ENUM)

Original source lines 26–45. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Feature catalog (closed list — `TEXT + CHECK`, never native ENUM)

| Key | Class | Owner doc | Boundary default | SaaS default | Agent allowance | Depends on |
|---|---|---|---|---|---|---|
| `manual_deposits` | OPTIONAL (retrofit) | `domains/09` | enableable | OFF | yes — `manual_deposits.create` grant + limits (unchanged chain) | provider `player_lookup` capability |
| `deposit_proof_upload` | OPTIONAL (retrofit, D-50.6) | `domains/07 §5.4`, `backend/09` | enableable | ON (optional-enabled) | — | Files pipeline |
| `outbound_webhooks` | OPTIONAL (retrofit) | `api/07 §7` | enableable | ON | — | ACTIVE provider credential |
| `telegram_notifications` | OPTIONAL (retrofit) | `domains/16` | enableable | ON | agent opt-in per tenant policy | tenant bot configured |
| `psp_callback_deposits` | CAPABILITY-GATED (retrofit) | `domains/07 §6` | enableable | OFF | — | `callback_ack_semantics = FINANCIAL_FINALITY` or status lookup |
| `withdrawal_payout_proof_required` | OPTIONAL (retrofit) | `domains/10 §6.6` | enableable | OFF (threshold config when ON) | — | Files pipeline |
| `player_withdrawal_cancel` | OPTIONAL (new) | `domains/27` | enableable | **ON** | — | — |
| `agent_topup_requests` | OPTIONAL (new; item 10) | `domains/29` | enableable | OFF | yes — `funding_requests.create` | Files pipeline |
| `agent_cashout_requests` | OPTIONAL (new; item 10) | `domains/29` | enableable | OFF | yes | `agent_topup_requests` framework tables |
| `parent_subagent_transfers` | OPTIONAL | `domains/31` | enableable | OFF | yes — `agent_float.transfer_to_child`, default absent | approved transfer policy with explicit limits; eligible direct hierarchy; MFA enrollment |
| `tenant_reconciliation_feed` | OPTIONAL (new; item 11) | `api/02` extension | enableable | ON | — | ACTIVE provider credential |

**CORE (never toggleable, spec-mandated — listed so no one adds a switch):** customized deposits (Spec §13), never-redirect deposits (§12.5), expiry (§12.6), external-reference registry (§12.8), agent-action SLA (§12.11), resolve-on-behalf (§12.13), PAYOUT_CLAIMED lock (§16.6), FROZEN_FOR_REVIEW and its three exits (§16.15), unpaid attestation (§16.16), reason engine and protected reasons (§16.17–16.18), PendingReversal (§38.4), ranking (§18), presence (§11), fraud center (§22), audit (§35), reconciliation (§34), emergency controls (§21), critical in-app assignment notifications (§11A.7), Flow 24 exception path (errata 2–3), provider-initiated reversal handling (`domains/25`, capability-gated but mandatory when declared).

Adding a key = amending this table, the `feature_catalog` seed, `98` (if a business default is involved), and the owner document in one PR.


---

<a id="src066-s007"></a>

## SRC066-S007 — 4. Resolution model (normative — mirrors `security/03 §2`)

Original source lines 46–59. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Resolution model (normative — mirrors `security/03 §2`)

```text
Layer 0  PLATFORM FEATURE BOUNDARY  (SaaS-controlled per tenant): keys a tenant MAY enable. Absent = not enableable.
Layer 1  SAAS DEFAULT               (catalog column): initial value for new tenants.
Layer 2  TENANT SETTING             (tenant_features): ON/OFF within the boundary; versioned.
Layer 3  AGENT ALLOWANCE            (agent_feature_allowances): only for keys marked "agent allowance";
                                    the manual-deposit chain (tenant toggle → agent grant → limits, domains/09 §3) is this layer.
effective(tenant, key)        = boundary(key) ∧ tenant(key) ∧ dependencies_met(key)
effective(tenant, agent, key) = effective(tenant, key) ∧ allowance(agent, key)   [allowance keys only]
```

Resolution is read from PostgreSQL at the deciding action (permission-cache pattern of `security/03 §8` applies: Redis cache is latency-only, invalidated by an epoch bump on every write; dangerous actions resolve from PostgreSQL directly). Boundary excision makes the tenant setting inert immediately; a nightly coverage row reports enabled-but-excised keys (`operations/03 §2` config suite).


---

<a id="src066-s008"></a>

## SRC066-S008 — 5. Gating semantics (normative)

Original source lines 60–69. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Gating semantics (normative)

1. **Entry-gating only.** A feature OFF stops *new* uses — new requests, new actions, new sessions in scope — and **never mutates flight**: in-flight requests, holds, exposures, funding requests under review, provider operations, recovery, expiries, and dual approvals complete under their normal machinery (the `domains/23 §3` principle applied to configuration). Each feature document states its "what continues when OFF" line.
2. **Live evaluation by default.** The toggle is evaluated at each gated action, not snapshotted, so an operator's OFF takes effect on the next attempt (Spec §2.6 protects *history*, not future actions). A feature document may declare snapshot-at-creation for a specific attribute (e.g., proof-required threshold captured on a withdrawal at creation) and must justify it.
3. **Permissions become inert, not removed.** Effective permissions are unchanged; the feature gate runs after the Policy check and answers `FEATURE_DISABLED` (`api/09 §3.4`) — one code, uniform body, no distinctive response on player surfaces (`domains/18 §3`). Roles, overrides, and templates are untouched by toggling.
4. **UI renders from the effective-feature projection** delivered with `/sync/state` (`domains/17 §6`) and the backoffice/session bootstraps; affordances are hidden when OFF; a stale UI hitting the API gets `FEATURE_DISABLED` and re-fetches (`frontend/06` invalidate-and-refetch).
5. **Dependencies** are declared per key (§3); enabling with an unmet dependency ⇒ `VALIDATION_FAILED` naming it; a dependency that later disappears (credential revoked, capability tightened) makes the feature *effectively OFF* with a Health entry — the tenant setting is not rewritten.
6. **Independence from emergency controls and circuit breakers:** three distinct gates at the same entry points; Health displays which one blocked (`domains/23 §3` last paragraph extended).
7. **Money-adjacent keys OFF by default** (`manual_deposits`, `psp_callback_deposits`, funding requests); read-only or player-protective keys default ON (`player_withdrawal_cancel`, `tenant_reconciliation_feed`).


---

<a id="src066-s009"></a>

## SRC066-S009 — 6. Governance

Original source lines 70–73. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Governance

Tenant: `settings.features.edit` (register in `security/13 §7`; **dangerous** for money-adjacent keys → MFA step-up; placed in the `OWN`/`ADM` templates). SaaS: `saas.feature_boundaries.manage` (dangerous; `OWN`-realm SaaS). Every change: audit with before/after + version delta; outbox `tenant.feature_changed` (register in `domains/17 §3`) → staff realtime, Health banner, agent-portal banner for agent-facing keys (`frontend/02` NORMATIVE: banner copy explains what stopped and that in-flight work continues). Optimistic `version` on `tenant_features` (`STALE_RESOURCE_VERSION` on concurrent edits).


---

<a id="src066-s010"></a>

## SRC066-S010 — 7. Schema (`database/02 §5.15`, EXPAND)

Original source lines 74–79. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Schema (`database/02 §5.15`, EXPAND)

Physical DDL for `feature_catalog`, `platform_feature_boundaries`, `tenant_features` (+ `tenant_features_history`), and `agent_feature_allowances` lives in `database/02 §5.15` (relocated there by R4-001; this document owns the semantics: the §3 key list **is** the `feature_catalog` CHECK list, `feature_class ∈ {OPTIONAL, CAPABILITY_GATED}`, `saas_default`, `agent_allowance`, `dependencies` JSONB, per-key `config` JSONB as money strings where applicable, optimistic `version`, composite tenant FK on allowances).

Retention: config class (never deleted; history append-only). The existing manual-deposit toggle and per-agent grant migrate into these tables in the EXPAND→ENABLE sequence with a parity check (old chain ↔ new resolution give identical answers for every agent) before the old columns CONTRACT.


---

<a id="src066-s011"></a>

## SRC066-S011 — 8. Errors / Observability

Original source lines 80–83. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Errors / Observability

`FEATURE_DISABLED` (existing), `VALIDATION_FAILED` (dependency), `STALE_RESOURCE_VERSION`. Metrics: toggle changes per key/tenant, `FEATURE_DISABLED` rejections per key (a spike right after an OFF = mis-communicated change), effective-vs-enabled divergence count (dependency lost), boundary excisions.


---

<a id="src066-s012"></a>

## SRC066-S012 — 9. Tests / acceptance criteria

Original source lines 84–87. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

Generated from the catalog: for every key — OFF ⇒ every gated endpoint rejects (`FEATURE_DISABLED`) on every surface; in-flight fixture completes; ON with unmet dependency ⇒ rejected; boundary excision ⇒ effective OFF with tenant row intact; allowance keys ⇒ tenant ON + agent OFF rejects agent entry; toggle-mid-flight scenario per feature document; manual-deposit chain parity test (retrofit). Acceptance: no code path checks a feature outside the single `FeatureGate` resolver (architecture test); catalog table ↔ this §3 ↔ `98` defaults parity (docs-lint).


---

<a id="src066-s013"></a>

## SRC066-S013 — 10. Open decisions

Original source lines 88–91. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Open decisions

`DEC-021` — SaaS defaults per key (interim per §3). Boundary policy (which tenants get which keys) is commercial (`business/96` B-5 pricing tier) — no engineering default beyond "all keys enableable" for pilot tenants.


---

<a id="src066-s014"></a>

## SRC066-S014 — 11. Dependencies

Original source lines 92–95. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Dependencies

`security/03/13`, `database/02 §5.15/§6`, `domains/07/09/10/16/17/18/23/27/29`, `api/02/06/07/09`, `backend/09`, `frontend/02/03/05/06/08`, `operations/03`.


---

<a id="src066-s015"></a>

## SRC066-S015 — 12. Transfer gating and debt-policy separation (CHG-0007)

Original source lines 96–100. Mapping: document-level fallback. Review queue: E1.05, E5.01, E6.03, E7.05, E7.06, E8.01, E8.03, E8.06, E9.03, E9.04, E11.04, E11.05, U1.01, U1.02, U1.03, U1.04, U1.05, U5.03, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U11.03, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Transfer gating and debt-policy separation (CHG-0007)

The catalog contains **11 toggleable keys** (10 OPTIONAL, 1 CAPABILITY-GATED); CORE behavior is listed separately and has no key row. `parent_subagent_transfers` is live-gated at normal transfer execution; an unposted draft confers no money entitlement. OFF rejects new normal execution and hides its initiation, while history remains readable and already committed transfers remain posted. Staff correction of a posted transfer is governed by `domains/31` and its independent dangerous permission even when the feature is OFF; no retry of an already posted intent creates another transfer. Policy changes invalidate/reconfirm unposted drafts; successful idempotent replays remain history reads.

Debt write-off has no feature-catalog key: its domain policy and two-person approval gate (`domains/30`) are independently required. Defaults remain non-executing until the documented loss-bearing policy is approved. Existing PendingReversal creation/recovery remains CORE and cannot be disabled by this policy. The new transfer capability does not grant manual-deposit or general administrative funding powers.
