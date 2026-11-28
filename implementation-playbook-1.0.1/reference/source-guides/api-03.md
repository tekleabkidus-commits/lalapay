# Source guide — api/03

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/api/03-INTERNAL-API.md](../baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md). SHA-256: `e92fc9634463925ddc444e5dc4d1a0fbb8d42afe04ab36833be8f607edb06b9b`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E1.02](../../engineering/E01/E1.02/README.md), [E1.03](../../engineering/E01/E1.03/README.md), [E1.04](../../engineering/E01/E1.04/README.md), [E5.01](../../engineering/E05/E5.01/README.md), [E14.06](../../engineering/E14/E14.06/README.md), [E15.02](../../engineering/E15/E15.02/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U2.05](../../ui/U02/U2.05/README.md), [U5.01](../../ui/U05/U5.01/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U5.04](../../ui/U05/U5.04/README.md), [U7.03](../../ui/U07/U7.03/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md), [U17.01](../../ui/U17/U17.01/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC009-S001: Document preamble and metadata](#src009-s001)
- [SRC009-S002: API 03 — INTERNAL API](#src009-s002)
- [SRC009-S003: The SaaS-admin surface and the ops/internal surface](#src009-s003)
- [SRC009-S004: 1. Purpose](#src009-s004)
- [SRC009-S005: 2. SaaS surface catalog (`/saas/v1/…`, auth:saas_user + permission per row)](#src009-s005)
- [SRC009-S006: 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth)](#src009-s006)
- [SRC009-S007: 4. Errors / rate limits](#src009-s007)
- [SRC009-S008: 5. Tests / acceptance criteria](#src009-s008)
- [SRC009-S009: 6. Dependencies](#src009-s009)
- [SRC009-S010: 7. SaaS business metrics (CHG-0007)](#src009-s010)

<a id="src009-s001"></a>

## SRC009-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: api/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.1
---


---

<a id="src009-s002"></a>

## SRC009-S002 — API 03 — INTERNAL API

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# API 03 — INTERNAL API

---

<a id="src009-s003"></a>

## SRC009-S003 — The SaaS-admin surface and the ops/internal surface

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The SaaS-admin surface and the ops/internal surface

**Classification:** NORMATIVE endpoint catalog for the `saas` and `internal` surfaces. Conventions inherit `api/01`; SaaS realm auth `backend/08`; SaaSContext rules `backend/07 §8`; page-level consumers `frontend/04`.
**Source requirements:** Spec §2, §4, §6, §7, §16.18, §22.4, §26, §36; `security/03 §3` SaaS realm.

---


---

<a id="src009-s004"></a>

## SRC009-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Catalog the platform-operator API (everything `frontend/04` renders) and the network-restricted ops endpoints — keeping both strictly outside tenant-operational mutation (`frontend/04 §3` exclusivity, enforced here at the route layer).


---

<a id="src009-s005"></a>

## SRC009-S005 — 2. SaaS surface catalog (`/saas/v1/…`, auth:saas_user + permission per row)

Original source lines 22–40. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. SaaS surface catalog (`/saas/v1/…`, auth:saas_user + permission per row)

| Group | Endpoints (compact) | Permission / notes |
|---|---|---|
| Tenants | CRUD-lifecycle: list/get/create/suspend/reactivate/offboard; settings snapshot get | `saas.tenants.*`; create runs the seeding pipeline (protected reasons + defaults) with a **verification response** listing seeded artifacts (`domains/11 §5`); offboard gated on the disposition checklist (`domains/06 §13`) |
| Grant boundaries | get/put per tenant | **`saas.grant_boundaries.manage`**; put is full-set replace with diff-audit |
| Iframe config | get/put origins+params per tenant | **`saas.iframe.configure`**; version-guarded (`STALE_RESOURCE_VERSION`) |
| Method catalog | catalog CRUD; tenant-adoption views | `saas.methods.catalog`; codes immutable (edit rejects code changes) |
| Providers | definitions/versions list; integration create/config; **capability declaration put**; certification-evidence attach; circuit views/reset | **`saas.providers.configure`**; capability put validates against certification evidence — mismatch ⇒ 422 with the failing capability rows (`domains/19 §9` gate); credential refs are KMS pointers only |
| Protected reasons | template get/put (text fields only); per-tenant seed-status | **`saas.protected_reasons.manage`**; action fields absent from the writable schema entirely |
| SaaS users/roles | realm identity admin | `saas` realm org permissions; WebAuthn status surfaced |
| Cross-tenant analytics | duplicate-ref clusters, token-reuse, pattern dashboards (read-only) | capability-gated (`cross_tenant.fraud_analytics`); every call executes under SaaSContext and returns an `audit_ref` in meta (the audited-access receipt) |
| Impersonation | start/end | **`saas.impersonate`**; start: target tenant + reason + TTL → scoped session exchange; both events audited both-realms |
| Platform health | aggregates, per-tenant heatmap, alert-routing config | `saas.health.view` / config perms |
| Platform emergency | scope activations/deactivations | **`saas.emergency.platform`**; widest scopes demand dual approval; frozen-exemption is server-enforced regardless of caller |
| Platform audit | SaaS-scope event browser incl. SaaSContext executions | `audit.view_<category>` (SaaS realm) |

Route-layer rule: no `/saas` route dispatches a tenant-operational command from `backend/03 §4`'s financial inventory — architecture test (the exclusivity audit's server half).


---

<a id="src009-s006"></a>

## SRC009-S006 — 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth)

Original source lines 41–52. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth)

| Endpoint | Purpose |
|---|---|
| `GET /internal/health/live` · `/ready` | liveness/readiness (no data) |
| `GET /internal/health/deep` | dependency checks (DB/Redis/queues/outbox lag) — Health Center feeder |
| `GET /internal/metrics` | metrics scrape endpoint (`infrastructure/08`) |
| `POST /internal/ops/outbox/republish/{id}` · `/jobs/retry-dead/{id}` | runbook actions (`operations/04/08`) — audited, ops-auth, idempotent |
| `POST /internal/ops/reconciliation/run/{suite}` | on-demand suite trigger (`operations/03`) |

No business mutations exist here beyond the enumerated runbook actions; everything is audited with operator identity.


---

<a id="src009-s007"></a>

## SRC009-S007 — 4. Errors / rate limits

Original source lines 53–56. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Errors / rate limits

Standard catalog; SaaS surface uses staff throttle profile; internal surface unthrottled but network-fenced. Impersonation failures and capability denials are S-events.


---

<a id="src009-s008"></a>

## SRC009-S008 — 5. Tests / acceptance criteria

Original source lines 57–60. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Tests / acceptance criteria

Permission matrix per row; capability-put certification-gate tests; seeding-verification contract; impersonation lifecycle incl. TTL expiry + dual-audit; cross-tenant `audit_ref` presence on every analytics response; exclusivity route audit; internal-surface network-fence integration test. Acceptance: OpenAPI parity; `frontend/04` renders exclusively from this catalog.


---

<a id="src009-s009"></a>

## SRC009-S009 — 6. Dependencies

Original source lines 61–67. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`api/01/09`, `backend/07 §8`, `security/03`, `domains/11/19`, `frontend/04`, `infrastructure/03/08`, `operations/03–08`.


**CHG-0005 additions:** platform emergency scopes gain `scope_kind: RAIL` (`rail_code` from `payment_methods_catalog`; dual-approved like platform-wide, `domains/23 §3.3/§4`) and `THRESHOLD` at platform level; SaaS feature boundaries: `GET/PUT /saas/tenants/{ref}/feature-boundaries` (`saas.feature_boundaries.manage`, dangerous; presence = enableable, `domains/28 §4` Layer 0; audited, emits `tenant.feature_changed` when an excision changes an effective value); on-demand reconciliation runs (§3) include the 1.5.0 suites of `operations/03 §2`.


---

<a id="src009-s010"></a>

## SRC009-S010 — 7. SaaS business metrics (CHG-0007)

Original source lines 68–74. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E5.01, E14.06, E15.02, E15.03, U1.04, U2.05, U5.01, U5.02, U5.03, U5.04, U7.03, U9.07, U13.03, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. SaaS business metrics (CHG-0007)

`GET /saas/v1/business-metrics?from&to&tenant_ref&granularity=day|month` requires `saas.business_metrics.view` AND `cross_tenant.health`; operational catalog and definitions → `domains/20`. `GET /saas/v1/commercial-metrics` with the same filter shape requires `saas.commercial_metrics.view` AND `cross_tenant.business_metrics`. Every call uses audited SaaSContext and returns `meta.audit_ref`, source/data-as-of, basis and completeness metadata.

Filters use bounded half-open UTC windows (maximum366 days, default30) and named tenant-local grouping only where the metric explicitly declares it; unsupported filters/granularity return VALIDATION_FAILED. Money is never summed across currencies; return per-currency groups. Operational activity is based on existing transaction and tenant records; commercial measures require the approved source contract in `domains/20`. Response values distinguish AVAILABLE, STALE, NOT_CONFIGURED and UNAVAILABLE; missing source/configuration has value null and a reason, not zero. All metric IDs, exact envelope and fixture semantics defer to `domains/20`, preventing a second catalog here.

These are read-only routes. No SaaS route initiates write-off, transfer, or correction. No billing import, invoicing, or collection API is introduced by the dashboard extension. Tests: realm/capability matrix, tenant filter restrictions, basis/zero/null semantics, mixed currency, source lag, audit receipt.
