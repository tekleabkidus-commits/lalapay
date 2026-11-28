---
doc_id: api/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.1
---

# API 03 — INTERNAL API
## The SaaS-admin surface and the ops/internal surface

**Classification:** NORMATIVE endpoint catalog for the `saas` and `internal` surfaces. Conventions inherit `api/01`; SaaS realm auth `backend/08`; SaaSContext rules `backend/07 §8`; page-level consumers `frontend/04`.
**Source requirements:** Spec §2, §4, §6, §7, §16.18, §22.4, §26, §36; `security/03 §3` SaaS realm.

---

## 1. Purpose

Catalog the platform-operator API (everything `frontend/04` renders) and the network-restricted ops endpoints — keeping both strictly outside tenant-operational mutation (`frontend/04 §3` exclusivity, enforced here at the route layer).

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

## 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth)

| Endpoint | Purpose |
|---|---|
| `GET /internal/health/live` · `/ready` | liveness/readiness (no data) |
| `GET /internal/health/deep` | dependency checks (DB/Redis/queues/outbox lag) — Health Center feeder |
| `GET /internal/metrics` | metrics scrape endpoint (`infrastructure/08`) |
| `POST /internal/ops/outbox/republish/{id}` · `/jobs/retry-dead/{id}` | runbook actions (`operations/04/08`) — audited, ops-auth, idempotent |
| `POST /internal/ops/reconciliation/run/{suite}` | on-demand suite trigger (`operations/03`) |

No business mutations exist here beyond the enumerated runbook actions; everything is audited with operator identity.

## 4. Errors / rate limits

Standard catalog; SaaS surface uses staff throttle profile; internal surface unthrottled but network-fenced. Impersonation failures and capability denials are S-events.

## 5. Tests / acceptance criteria

Permission matrix per row; capability-put certification-gate tests; seeding-verification contract; impersonation lifecycle incl. TTL expiry + dual-audit; cross-tenant `audit_ref` presence on every analytics response; exclusivity route audit; internal-surface network-fence integration test. Acceptance: OpenAPI parity; `frontend/04` renders exclusively from this catalog.

## 6. Dependencies

`api/01/09`, `backend/07 §8`, `security/03`, `domains/11/19`, `frontend/04`, `infrastructure/03/08`, `operations/03–08`.


**CHG-0005 additions:** platform emergency scopes gain `scope_kind: RAIL` (`rail_code` from `payment_methods_catalog`; dual-approved like platform-wide, `domains/23 §3.3/§4`) and `THRESHOLD` at platform level; SaaS feature boundaries: `GET/PUT /saas/tenants/{ref}/feature-boundaries` (`saas.feature_boundaries.manage`, dangerous; presence = enableable, `domains/28 §4` Layer 0; audited, emits `tenant.feature_changed` when an excision changes an effective value); on-demand reconciliation runs (§3) include the 1.5.0 suites of `operations/03 §2`.

## 7. SaaS business metrics (CHG-0007)

`GET /saas/v1/business-metrics?from&to&tenant_ref&granularity=day|month` requires `saas.business_metrics.view` AND `cross_tenant.health`; operational catalog and definitions → `domains/20`. `GET /saas/v1/commercial-metrics` with the same filter shape requires `saas.commercial_metrics.view` AND `cross_tenant.business_metrics`. Every call uses audited SaaSContext and returns `meta.audit_ref`, source/data-as-of, basis and completeness metadata.

Filters use bounded half-open UTC windows (maximum366 days, default30) and named tenant-local grouping only where the metric explicitly declares it; unsupported filters/granularity return VALIDATION_FAILED. Money is never summed across currencies; return per-currency groups. Operational activity is based on existing transaction and tenant records; commercial measures require the approved source contract in `domains/20`. Response values distinguish AVAILABLE, STALE, NOT_CONFIGURED and UNAVAILABLE; missing source/configuration has value null and a reason, not zero. All metric IDs, exact envelope and fixture semantics defer to `domains/20`, preventing a second catalog here.

These are read-only routes. No SaaS route initiates write-off, transfer, or correction. No billing import, invoicing, or collection API is introduced by the dashboard extension. Tests: realm/capability matrix, tenant filter restrictions, basis/zero/null semantics, mixed currency, source lag, audit receipt.
