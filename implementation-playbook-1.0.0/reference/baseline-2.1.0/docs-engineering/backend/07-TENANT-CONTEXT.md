---
doc_id: backend/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# BACKEND 07 — TENANT CONTEXT
## Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit

**Classification:** NORMATIVE. Normative owner of the TenantContext standard: derivation per surface, throw-on-missing semantics, propagation into every execution mode, and the SaaSContext cross-tenant escape hatch. Isolation *testing* obligations: `qa/07`; isolation threat analysis: `security/04`.
**Source requirements:** Spec §29.13, §37A.1–37A.4, §22.4, §5.5; `backend/02 §6`; `backend/05 §5.2`.

---

## 1. Purpose

Make cross-tenant data access impossible-by-default in every execution mode — including the modes where Laravel's auth-derived habits silently fail (queue workers, schedulers, CLI, exports) — and make every sanctioned cross-tenant operation explicit, permissioned, and audited.

## 2. Scope / Non-goals

Context object, derivation, propagation, enforcement, escape hatch, scoping of cache/storage/notifications/audit. Not: the composite-FK schema defense (`database/02 §3.3`), RBAC resolution (`security/03`), tenant lifecycle (`domains/01`).

## 3. The context object

```php
final class TenantContext {
    private function __construct(public readonly int $tenantId) {}
    public static function bind(int $tenantId): void      // container-scoped, once
    public static function current(): self                 // THROWS MissingTenantContext
    public static function currentOrNull(): ?self          // rare, read-only UX paths
    public static function clear(): void                   // end of request/job
}
final class SaaSContext { /* explicit cross-tenant capability token, §8 */ }
```

Properties: bound once per execution unit (request/job/chunk); rebinding without clear throws (catches leakage between queue jobs on the same worker); carried in the DI container scope, not a global static (octane/worker safety); serialized nowhere — always re-derived or re-bound from explicit payload fields.

## 4. Enforcement (normative)

1. **Every tenant-scoped Eloquent model** applies a `BelongsToTenant` global scope that reads `TenantContext::current()` — which **throws** when unbound. There is no silent-unscoped fallback and no "return empty" fallback: missing context is a programming error surfaced loudly (Spec §29.13.2: tenant-scoped query with missing context must throw; never silently return unscoped data).
2. **Writes:** the scope also fills/validates `tenant_id` on create; a mismatch between payload tenant_id and context throws.
3. **The scope is defense layer 2 of 4:** (1) surface derivation below, (2) this scope, (3) composite tenant-consistency FKs (`database/02 §3.3`), (4) uniform-404 resource resolution (no cross-tenant existence oracle — Spec §37A.21; resource binding resolves within scope only).
4. **Raw queries**: sanctioned repositories only; each raw statement must include the tenant predicate and is review-flagged (`implementation/04`); reporting read models use context-derived predicates injected centrally.

## 5. Derivation per surface (normative table)

| Surface | Tenant derived from | Never from |
|---|---|---|
| agent | authenticated agent's tenant_id | any request parameter |
| backoffice | authenticated tenant_user's tenant_id | headers/params |
| saas | **unbound by default**; per-request SaaSContext or explicit single-tenant impersonation binding (audited) | ambient defaults |
| iframe | checkout session row | URL/query/origin (validated separately, not authoritative — Spec §28.1) |
| provider | API credential's integration → tenant | payload-claimed tenant fields (cross-checked, rejected on mismatch) |
| internal | none / explicit per-command | — |

Middleware order per `backend/02 §6`: derivation happens before any controller/query executes. A payload/URL tenant identifier that disagrees with derived context is a **security event**, not a fallback (Spec §37A.2).

## 6. Propagation into async modes

- **Queue jobs:** `tenant_id` mandatory in payload (`backend/05 §5.1`); `TenantAwareJob` middleware binds before `handle()`, clears after — including on failure paths (finally). Jobs asserting the wrong shape fail fast in CI (base-class contract test).
- **Schedulers:** tenant-iterating tasks chunk tenants and bind per chunk inside the loop (`backend/05 §7`); a scheduled task touching tenant data without an explicit iteration strategy is an architecture-test failure.
- **Exports/reports:** the export job carries tenant_id; generated artifacts are stored under tenant-prefixed object keys (§7) and access-checked on download.
- **CLI/ops commands:** require `--tenant=` or `--saas-context` explicitly; no default tenant ever.
- **Callbacks/webhooks in:** derived from credential/integration (provider surface row above) before the inbox insert.

## 7. Scoping of adjacent systems

- **Cache/Redis keys:** mandatory `t:{tenant_id}:` prefix via a scoped cache facade; unprefixed keys are lint-flagged. Presence, counters, rate limits all tenant-prefixed (Spec §37A.4).
- **Object storage:** keys `tenant/{tenant_id}/…`; signed URLs minted only after context+permission checks; no public buckets (`backend/09`, Spec §37.6).
- **Notifications/Telegram/realtime channels:** channel names embed tenant; channel authorization verifies subscriber's tenant = channel tenant (`domains/17 §auth`; Spec §11A.6). A notification builder without context throws like any query.
- **Audit:** every audit/state event row carries tenant_id from context (SaaS-scope events carry NULL + SaaSContext actor marker).
- **Idempotency/inbox:** keys scoped by integration (which implies tenant) — `database/02 §5.10–5.11`.

## 8. SaaSContext — the cross-tenant escape hatch (normative)

*Source: Spec §22.4, §29.13.4.*

```php
SaaSContext::execute(
    capability: 'cross_tenant.fraud_analytics',   // from the SaaS permission catalog
    actorId: $saasUserId,
    reason: 'weekly duplicate-ref sweep',
    fn: function () { /* unscoped reads via CrossTenantRepository only */ }
);
```

Rules: (1) capability must be held by the actor (SaaS permission, `security/03`); (2) every execution writes an audit event (actor, capability, reason, correlation) — no silent cross-tenant reads; (3) only `CrossTenantRepository` classes may run inside (architecture-tested; normal repositories still throw — SaaSContext does not disable the tenant scope, it enables the dedicated cross-tenant read paths); (4) **read-only by default**: cross-tenant *writes* are limited to enumerated SaaS operations (tenant lifecycle, protected-reason seeding, platform emergency controls), each its own audited command; (5) code paths using SaaSContext require code-owner review (CODEOWNERS on the CrossTenant namespaces — master prompt §13 requirement).

Sanctioned uses: SaaS admin portal reads, cross-tenant risk analytics (flag-only, Spec §12.8/§22.4), platform health aggregation, tenant onboarding/offboarding operations.

## 9. Errors

`MissingTenantContext` (500-class, alarmed — always a defect), `TenantMismatch` (security event + rejection), `TENANT_NOT_FOUND` (uniform 404 semantics per catalog), SaaSContext capability denial (403 + security event).

## 10. Concurrency

Container-scoped binding is per-request/per-job by construction; Octane/long-lived workers covered by bind/clear discipline + rebinding-throws (§3). No cross-request bleed is possible without hitting the rebind guard — and `qa/07` includes a worker-reuse bleed test.

## 11. Audit & observability

Metrics: MissingTenantContext occurrences (target zero; any occurrence pages), TenantMismatch security events, SaaSContext execution counts per capability/actor. Logs: tenant_id on every structured line (NULL only under SaaSContext/internal).

## 12. Edge cases

Unauthenticated iframe bootstrap (session creation itself): tenant derived from the server-to-server session-create call's credential — the browser never supplies it. Multi-tenant staff users: not supported in V1 (one user ↔ one tenant); SaaS impersonation is the sanctioned alternative (explicit, audited, time-bounded binding). Health endpoints: internal surface, contextless by design.

## 13. Failure modes

Scope accidentally removed from a model ⇒ architecture test enumerates tenant-keyed tables vs scoped models (parity check) — removal fails CI. Middleware ordering regression ⇒ surface contract tests assert derivation precedes controllers.

## 14. Tests / acceptance criteria

`qa/07` (binding): per-surface derivation tests; throw-on-missing for every scoped model (generated matrix); worker bleed test; SaaSContext capability/audit tests; cross-tenant fuzz on every API resource (foreign-tenant IDs ⇒ uniform 404); parity check §13. Acceptance: four defense layers demonstrable per §4.3; zero MissingTenantContext in a full staging soak.

## 15. Dependencies / implementation notes

Kernel/Tenancy (`backend/02 §2`); consumed by every module, `backend/05`, `domains/17`, `backend/09`. Ship in Foundation before any tenant-keyed table exists, so no query is ever written unscoped.

## 16. Release 2.0 scope boundaries

Report-admission locks are keyed by the authenticated tenant using the advisory namespace in `database/01`; a client-provided tenant or account key never determines the gate. Every financial/report-affecting callback, worker, administrative writer and recovery path establishes TenantContext before admission. Cross-tenant transfers are unrepresentable in the new schema and forbidden by `domains/31`.

SaaSContext adds `cross_tenant.business_metrics` for aggregate approved commercial-source reads only, paired with `saas.commercial_metrics.view`. Operational business metrics pair `cross_tenant.health` with `saas.business_metrics.view`. Audit identifies actor, capability, filters and source. Neither capability grants raw tenant operational mutation, full player evidence, or float transfer/write-off authority.

