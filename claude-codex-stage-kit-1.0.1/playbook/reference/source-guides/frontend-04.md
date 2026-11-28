# Source guide — frontend/04

Baseline version: **1.2.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/04-SAAS-ADMIN-UX.md](../baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md). SHA-256: `08786501be97886a1cb641ecb7d3264a0176d25ba0cca329daae3e28ee6db411`.

Primary planning allocation: [U14](../../ui/U14/README.md). Consuming work packages: [E1.04](../../engineering/E01/E1.04/README.md), [E14.06](../../engineering/E14/E14.06/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U2.01](../../ui/U02/U2.01/README.md), [U2.02](../../ui/U02/U2.02/README.md), [U2.03](../../ui/U02/U2.03/README.md), [U2.04](../../ui/U02/U2.04/README.md), [U2.05](../../ui/U02/U2.05/README.md), [U4.05](../../ui/U04/U4.05/README.md), [U5.01](../../ui/U05/U5.01/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U5.04](../../ui/U05/U5.04/README.md), [U7.03](../../ui/U07/U7.03/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U13.01](../../ui/U13/U13.01/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md), [U17.01](../../ui/U17/U17.01/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U17.03](../../ui/U17/U17.03/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md), [U18.03](../../ui/U18/U18.03/README.md), [U18.04](../../ui/U18/U18.04/README.md), [U18.05](../../ui/U18/U18.05/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U16.03](../../ui/U16/U16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC073-S001: Document preamble and metadata](#src073-s001)
- [SRC073-S002: FRONTEND 04 — SAAS ADMIN UX](#src073-s002)
- [SRC073-S003: The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health](#src073-s003)
- [SRC073-S004: 1. Purpose](#src073-s004)
- [SRC073-S005: 2. Page catalog](#src073-s005)
- [SRC073-S006: 3. Separation rules (normative)](#src073-s006)
- [SRC073-S007: 4. Tests / acceptance criteria](#src073-s007)
- [SRC073-S008: 5. Dependencies](#src073-s008)
- [SRC073-S009: 2A. Platform business performance (CHG-0007)](#src073-s009)

<a id="src073-s001"></a>

## SRC073-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.04, E14.06, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U4.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/04
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---


---

<a id="src073-s002"></a>

## SRC073-S002 — FRONTEND 04 — SAAS ADMIN UX

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.04, E14.06, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U4.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 04 — SAAS ADMIN UX

---

<a id="src073-s003"></a>

## SRC073-S003 — The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.04, E14.06, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U4.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health

**Classification:** NORMATIVE for page inventory and SaaS-scope action gating. Inherits `frontend/01`, `frontend/06/08`. SaaS realm permissions: `security/03 §3`; cross-tenant reads only via SaaSContext capabilities (`backend/07 §8`) — every cross-tenant view below names its capability.
**Source requirements:** Spec §2 (SaaS layer), §4, §6, §7, §16.18, §22.4, §26, §36; master prompt §7.9.

---


---

<a id="src073-s004"></a>

## SRC073-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.04, E14.06, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U4.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Keep platform-operator concerns strictly separated from tenant operations: SaaS staff run the platform (tenants, catalogs, integrations, boundaries, platform health) and analyze cross-tenant risk — they do not do tenants' daily work except through explicit, audited impersonation.


---

<a id="src073-s005"></a>

## SRC073-S005 — 2. Page catalog

Original source lines 22–49. Mapping: document-level fallback. Review queue: E1.04, E14.06, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U4.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Page catalog

**Dashboard** — extend the existing platform dashboard with Operational Performance and Commercial Performance views under §2A; retain platform alerts and infrastructure health. Operational reads use `saas.business_metrics.view` + `cross_tenant.health`; commercial reads use `saas.commercial_metrics.view` + `cross_tenant.business_metrics`. Both are audited SaaSContext executions, with no implicit tenant transaction-detail access.

**Tenants** — registry: status, currency, created, activity summary; actions: **create/onboard** (wizard: identity, currency, timezone, seed protected reasons + defaults verification checklist — `domains/11 §5`), suspend/reactivate, **offboard** (checklist-gated: outstanding obligations disposition, data retention confirmation — `domains/06 §13`), all `saas.tenants.*`, dangerous-framed. Tenant Detail tabs: profile/settings snapshot (read), grant boundary editor (**`saas.grant_boundaries.manage`** — boundary rows with tenant-side lock preview), iframe config (§below), integrations, health, audit slice.

**Iframe Technical Config** — per tenant (**`saas.iframe.configure`**): allowed origins list, session parameters, method exposure; changes audited + version-displayed; tenant staff explicitly cannot edit (Spec §6) — page states this ownership.

**Payment Method Catalog** — platform master list (`saas.methods.catalog`): stable codes (immutable note), display defaults, validation regexes, enable flags; tenant adoption view (which tenants enabled what).

**Provider Definitions & Integrations** — adapter catalog + versions with certification status badges (`domains/19 §9` evidence links); per-tenant integration setup (**`saas.providers.configure`**): environment, credential KMS refs, **capability declaration editor** (typed fields per `domains/19 §5`) with "declarations must match certification evidence" gate — enablement blocked on mismatch; circuit states + operation health per integration. Paydrom entry renders its uncertified/fail-closed status explicitly.

**Protected Reasons** — the SaaS-owned set (**`saas.protected_reasons.manage`**): the five rows (`domains/11 §7`), per-tenant seeding status verification, text-template defaults; action fields rendered permanently locked with rationale copy.

**SaaS Users & Roles** — SaaS realm identity admin; WebAuthn enrollment status surfaced (`backend/08 §5` default-required posture).

**Cross-Tenant Risk Analytics** — capability-gated views (`cross_tenant.fraud_analytics`): duplicate external-reference clusters across tenants (flag-only presentation, Spec §12.8), cross-tenant account-token reuse, pattern dashboards; every view logs its SaaSContext execution (banner: "cross-tenant access is audited"); drill-down to a tenant requires impersonation or that tenant's cooperation — no silent tenant-data browsing.

**Impersonation** (**`saas.impersonate`**) — explicit target-tenant session: reason mandatory, time-bounded, banner-marked in the impersonated backoffice, full audit trail; entry/exit events surfaced in both audit streams.

**Platform Health** — infra + aggregate Health Center (`saas.health.view`): DB/Redis/queue/outbox/realtime metrics, per-tenant health heatmap, alert routing config; links to runbooks (`operations/*`).

**Platform Emergency Controls** (**`saas.emergency.platform`**) — platform-scope switches (provider-wide, platform-wide pauses, and — CHG-0005 — **rail** controls on a `payment_methods_catalog` code across all tenants and platform-level **threshold** bounds, `domains/23 §2/§3.2–3.3`) with blast-radius preview (tenant adoption of the rail listed), dual-framing on the widest scopes incl. rail; frozen-exemption notice as in tenant UI.

**Feature Boundaries** (CHG-0005, **`saas.feature_boundaries.manage`**, `domains/28 §4` Layer 0) — per tenant: the catalog keys with enableable/excised state, the tenant's current setting shown read-only beside it, and the effective result; excising a key the tenant has ON shows the "effectively OFF, tenant row preserved" preview; dangerous-framed, audited, version-displayed; `NORMATIVE:` the page never edits the tenant's own setting.

**Platform Audit** — SaaS-scope audit browser incl. SaaSContext executions per capability/actor (the `backend/07 §11` review surface).


---

<a id="src073-s006"></a>

## SRC073-S006 — 3. Separation rules (normative)

Original source lines 50–53. Mapping: section-level. Review queue: U0.03, U2.05, U16.03. Basis: SaaS and backoffice route exclusivity requires explicit capability-gated analytics or audited impersonation for tenant access.

## 3. Separation rules (normative)

No SaaS page renders tenant transaction detail outside capability-gated analytics or impersonation; no tenant-operational mutation exists in this app (freezes, resolves, ledger ops are backoffice-only — impersonation reaches them *as* the backoffice with the banner); catalogs/boundaries/iframe/providers/protected-reasons are SaaS-only mutations and absent from the backoffice. This bidirectional exclusivity is a generated route-audit test in both apps.


---

<a id="src073-s007"></a>

## SRC073-S007 — 4. Tests / acceptance criteria

Original source lines 54–57. Mapping: section-level. Review queue: U16.03, U2.05, U5.03, U18.01. Basis: SaaS acceptance checks capability rendering, audited impersonation, certification gates and onboarding seed verification.

## 4. Tests / acceptance criteria

Capability-render matrix (SaaS permission × page/action); SaaSContext audit-emission assertions on every cross-tenant view; impersonation journey (banner, bounds, exit, dual audit trails); capability-editor certification gate; onboarding wizard seeds verified (protected set present post-create); exclusivity route audits green in both apps.


---

<a id="src073-s008"></a>

## SRC073-S008 — 5. Dependencies

Original source lines 58–61. Mapping: document-level fallback. Review queue: E1.04, E14.06, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U4.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Dependencies

`security/03`, `backend/07 §8`, `domains/11 §5/§7`, `domains/19`, `api/05-adjacent SaaS endpoints (api/03 internal)`, `frontend/01/06/08/09/10`.


---

<a id="src073-s009"></a>

## SRC073-S009 — 2A. Platform business performance (CHG-0007)

Original source lines 62–79. Mapping: section-level. Review queue: U14.12, U14.13. Basis: Operational and commercial dashboards require distinct canonical sources, availability states and permission-gated aggregate views.

## 2A. Platform business performance (CHG-0007)

This extends the existing Dashboard; it is not a second tenant backoffice and does not implement billing. Definitions are owned by `domains/20 §8`, endpoints by `api/03`: `GET /saas/v1/business-metrics` and `GET /saas/v1/commercial-metrics`. Each card/drill-down shows its definition, source, `[from,to)` or as-of basis, currency, filters and last successful data timestamp. Missing data and zero are distinct; server values only, no frontend revenue arithmetic.

| View | Cards and meaning | Display contract |
|---|---|---|
| Operational | Onboarded tenant count (production tenants whose recorded first-ever ACTIVE transition is at or before as-of, including those subsequently inactive); active tenant count (at least one created player request in the interval); request counts and requested amounts by creation; finalized counts/confirmed amounts by finality, separated from provider-unfinalized exceptions; last activity and trends | Completed onboarding and current activity are different: an onboarded tenant can have no requests or be inactive. Manual deposits remain separate. Never label transaction volume as revenue or sum different currencies without an explicitly sourced FX policy. |
| Attention | Tenant last-activity changes, health indicators, anomalies using existing Health Center thresholds | Link only permitted aggregate health; inactive activity is a review cue, not proof of churn. No automatic suspension or message to a tenant. |
| Commercial | Billed fees by invoice issuance, collected payments by posted receipt, outstanding/overdue invoices as-of, normalized recurring contract revenue (MRR) | Defined dependencies on approved pricing and trusted billing/receipt/contract source. Usage charges and one-time fees are excluded from MRR. Billed amounts are not cash collected; agent float and payment volume are never revenue. |

The envelope's `availability` governs display: NOT_CONFIGURED ⇒ “Not configured,” null value and dependency explanation; UNAVAILABLE ⇒ unavailable with diagnostic correlation; STALE ⇒ last known value visibly marked stale with its timestamp; AVAILABLE with a true zero ⇒ “0.” Do not fill empty commercial cards with synthetic estimates or infer fees from payment volume. Configuration is a link to the owning policy process, not a pricing editor on this dashboard.

Examples: a tenant processes 100,000 birr but has no billing source ⇒ show operational volume 100,000 and commercial “Not configured.” An invoice of 3,000 with no recorded payment ⇒ billed 3,000, collected 0 only if the receipt source is complete, outstanding 3,000. A recurring monthly contract of 1,000 plus a one-time setup fee of 500 ⇒ MRR 1,000, with the invoice/collection amounts independently sourced. A tenant that stops activity is highlighted without claiming a lost subscription.

Acceptance: reconcile every card to the canonical source fixture; lifecycle-vs-activity difference; creation-vs-finality difference; no-billing, true-zero, stale/failed source cases; recurring/one-time separation; cross-currency grouping; permission denial and SaaSContext audit; no tenant operational mutations. Implementation and commercial activation remain separately evidenced gates, not claimed complete by this specification.

Production filters and missing-history behavior use `domains/20 §8.1` exactly: SANDBOX integrations are excluded even inside mixed tenants, and unproven classifications show Unavailable with coverage. Tenant lifecycle ACTIVE alone is neither the onboarded count nor the activity count.
