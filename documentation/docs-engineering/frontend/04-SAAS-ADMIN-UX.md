---
doc_id: frontend/04
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# FRONTEND 04 — SAAS ADMIN UX
## The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health

**Classification:** NORMATIVE for page inventory and SaaS-scope action gating. Inherits `frontend/01`, `frontend/06/08`. SaaS realm permissions: `security/03 §3`; cross-tenant reads only via SaaSContext capabilities (`backend/07 §8`) — every cross-tenant view below names its capability.
**Source requirements:** Spec §2 (SaaS layer), §4, §6, §7, §16.18, §22.4, §26, §36; master prompt §7.9.

---

## 1. Purpose

Keep platform-operator concerns strictly separated from tenant operations: SaaS staff run the platform (tenants, catalogs, integrations, boundaries, platform health) and analyze cross-tenant risk — they do not do tenants' daily work except through explicit, audited impersonation.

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

## 3. Separation rules (normative)

No SaaS page renders tenant transaction detail outside capability-gated analytics or impersonation; no tenant-operational mutation exists in this app (freezes, resolves, ledger ops are backoffice-only — impersonation reaches them *as* the backoffice with the banner); catalogs/boundaries/iframe/providers/protected-reasons are SaaS-only mutations and absent from the backoffice. This bidirectional exclusivity is a generated route-audit test in both apps.

## 4. Tests / acceptance criteria

Capability-render matrix (SaaS permission × page/action); SaaSContext audit-emission assertions on every cross-tenant view; impersonation journey (banner, bounds, exit, dual audit trails); capability-editor certification gate; onboarding wizard seeds verified (protected set present post-create); exclusivity route audits green in both apps.

## 5. Dependencies

`security/03`, `backend/07 §8`, `domains/11 §5/§7`, `domains/19`, `api/05-adjacent SaaS endpoints (api/03 internal)`, `frontend/01/06/08/09/10`.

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

