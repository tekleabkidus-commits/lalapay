# Source guide — backend/07

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/07-TENANT-CONTEXT.md](../baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md). SHA-256: `2e27f5ad492ed4c31af19cb01f7ce883f067dbe81cc8f9844cb13cc6443919b3`.

Primary planning allocation: [E1](../../engineering/E01/README.md). Consuming work packages: [E1.01](../../engineering/E01/E1.01/README.md), [E1.04](../../engineering/E01/E1.04/README.md), [E1.06](../../engineering/E01/E1.06/README.md), [E2.01](../../engineering/E02/E2.01/README.md), [E9.01](../../engineering/E09/E9.01/README.md), [E10.01](../../engineering/E10/E10.01/README.md), [E11.02](../../engineering/E11/E11.02/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U2.05](../../ui/U02/U2.05/README.md), [U13.03](../../ui/U13/U13.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC023-S001: Document preamble and metadata](#src023-s001)
- [SRC023-S002: BACKEND 07 — TENANT CONTEXT](#src023-s002)
- [SRC023-S003: Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit](#src023-s003)
- [SRC023-S004: 1. Purpose](#src023-s004)
- [SRC023-S005: 2. Scope / Non-goals](#src023-s005)
- [SRC023-S006: 3. The context object](#src023-s006)
- [SRC023-S007: 4. Enforcement (normative)](#src023-s007)
- [SRC023-S008: 5. Derivation per surface (normative table)](#src023-s008)
- [SRC023-S009: 6. Propagation into async modes](#src023-s009)
- [SRC023-S010: 7. Scoping of adjacent systems](#src023-s010)
- [SRC023-S011: 8. SaaSContext — the cross-tenant escape hatch (normative)](#src023-s011)
- [SRC023-S012: 9. Errors](#src023-s012)
- [SRC023-S013: 10. Concurrency](#src023-s013)
- [SRC023-S014: 11. Audit & observability](#src023-s014)
- [SRC023-S015: 12. Edge cases](#src023-s015)
- [SRC023-S016: 13. Failure modes](#src023-s016)
- [SRC023-S017: 14. Tests / acceptance criteria](#src023-s017)
- [SRC023-S018: 15. Dependencies / implementation notes](#src023-s018)
- [SRC023-S019: 16. Release 2.0 scope boundaries](#src023-s019)

<a id="src023-s001"></a>

## SRC023-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src023-s002"></a>

## SRC023-S002 — BACKEND 07 — TENANT CONTEXT

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 07 — TENANT CONTEXT

---

<a id="src023-s003"></a>

## SRC023-S003 — Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit

**Classification:** NORMATIVE. Normative owner of the TenantContext standard: derivation per surface, throw-on-missing semantics, propagation into every execution mode, and the SaaSContext cross-tenant escape hatch. Isolation *testing* obligations: `qa/07`; isolation threat analysis: `security/04`.
**Source requirements:** Spec §29.13, §37A.1–37A.4, §22.4, §5.5; `backend/02 §6`; `backend/05 §5.2`.

---


---

<a id="src023-s004"></a>

## SRC023-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make cross-tenant data access impossible-by-default in every execution mode — including the modes where Laravel's auth-derived habits silently fail (queue workers, schedulers, CLI, exports) — and make every sanctioned cross-tenant operation explicit, permissioned, and audited.


---

<a id="src023-s005"></a>

## SRC023-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Context object, derivation, propagation, enforcement, escape hatch, scoping of cache/storage/notifications/audit. Not: the composite-FK schema defense (`database/02 §3.3`), RBAC resolution (`security/03`), tenant lifecycle (`domains/01`).


---

<a id="src023-s006"></a>

## SRC023-S006 — 3. The context object

Original source lines 26–40. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src023-s007"></a>

## SRC023-S007 — 4. Enforcement (normative)

Original source lines 41–47. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Enforcement (normative)

1. **Every tenant-scoped Eloquent model** applies a `BelongsToTenant` global scope that reads `TenantContext::current()` — which **throws** when unbound. There is no silent-unscoped fallback and no "return empty" fallback: missing context is a programming error surfaced loudly (Spec §29.13.2: tenant-scoped query with missing context must throw; never silently return unscoped data).
2. **Writes:** the scope also fills/validates `tenant_id` on create; a mismatch between payload tenant_id and context throws.
3. **The scope is defense layer 2 of 4:** (1) surface derivation below, (2) this scope, (3) composite tenant-consistency FKs (`database/02 §3.3`), (4) uniform-404 resource resolution (no cross-tenant existence oracle — Spec §37A.21; resource binding resolves within scope only).
4. **Raw queries**: sanctioned repositories only; each raw statement must include the tenant predicate and is review-flagged (`implementation/04`); reporting read models use context-derived predicates injected centrally.


---

<a id="src023-s008"></a>

## SRC023-S008 — 5. Derivation per surface (normative table)

Original source lines 48–60. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src023-s009"></a>

## SRC023-S009 — 6. Propagation into async modes

Original source lines 61–68. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Propagation into async modes

- **Queue jobs:** `tenant_id` mandatory in payload (`backend/05 §5.1`); `TenantAwareJob` middleware binds before `handle()`, clears after — including on failure paths (finally). Jobs asserting the wrong shape fail fast in CI (base-class contract test).
- **Schedulers:** tenant-iterating tasks chunk tenants and bind per chunk inside the loop (`backend/05 §7`); a scheduled task touching tenant data without an explicit iteration strategy is an architecture-test failure.
- **Exports/reports:** the export job carries tenant_id; generated artifacts are stored under tenant-prefixed object keys (§7) and access-checked on download.
- **CLI/ops commands:** require `--tenant=` or `--saas-context` explicitly; no default tenant ever.
- **Callbacks/webhooks in:** derived from credential/integration (provider surface row above) before the inbox insert.


---

<a id="src023-s010"></a>

## SRC023-S010 — 7. Scoping of adjacent systems

Original source lines 69–76. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Scoping of adjacent systems

- **Cache/Redis keys:** mandatory `t:{tenant_id}:` prefix via a scoped cache facade; unprefixed keys are lint-flagged. Presence, counters, rate limits all tenant-prefixed (Spec §37A.4).
- **Object storage:** keys `tenant/{tenant_id}/…`; signed URLs minted only after context+permission checks; no public buckets (`backend/09`, Spec §37.6).
- **Notifications/Telegram/realtime channels:** channel names embed tenant; channel authorization verifies subscriber's tenant = channel tenant (`domains/17 §auth`; Spec §11A.6). A notification builder without context throws like any query.
- **Audit:** every audit/state event row carries tenant_id from context (SaaS-scope events carry NULL + SaaSContext actor marker).
- **Idempotency/inbox:** keys scoped by integration (which implies tenant) — `database/02 §5.10–5.11`.


---

<a id="src023-s011"></a>

## SRC023-S011 — 8. SaaSContext — the cross-tenant escape hatch (normative)

Original source lines 77–93. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src023-s012"></a>

## SRC023-S012 — 9. Errors

Original source lines 94–97. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Errors

`MissingTenantContext` (500-class, alarmed — always a defect), `TenantMismatch` (security event + rejection), `TENANT_NOT_FOUND` (uniform 404 semantics per catalog), SaaSContext capability denial (403 + security event).


---

<a id="src023-s013"></a>

## SRC023-S013 — 10. Concurrency

Original source lines 98–101. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Concurrency

Container-scoped binding is per-request/per-job by construction; Octane/long-lived workers covered by bind/clear discipline + rebinding-throws (§3). No cross-request bleed is possible without hitting the rebind guard — and `qa/07` includes a worker-reuse bleed test.


---

<a id="src023-s014"></a>

## SRC023-S014 — 11. Audit & observability

Original source lines 102–105. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Audit & observability

Metrics: MissingTenantContext occurrences (target zero; any occurrence pages), TenantMismatch security events, SaaSContext execution counts per capability/actor. Logs: tenant_id on every structured line (NULL only under SaaSContext/internal).


---

<a id="src023-s015"></a>

## SRC023-S015 — 12. Edge cases

Original source lines 106–109. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Edge cases

Unauthenticated iframe bootstrap (session creation itself): tenant derived from the server-to-server session-create call's credential — the browser never supplies it. Multi-tenant staff users: not supported in V1 (one user ↔ one tenant); SaaS impersonation is the sanctioned alternative (explicit, audited, time-bounded binding). Health endpoints: internal surface, contextless by design.


---

<a id="src023-s016"></a>

## SRC023-S016 — 13. Failure modes

Original source lines 110–113. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Failure modes

Scope accidentally removed from a model ⇒ architecture test enumerates tenant-keyed tables vs scoped models (parity check) — removal fails CI. Middleware ordering regression ⇒ surface contract tests assert derivation precedes controllers.


---

<a id="src023-s017"></a>

## SRC023-S017 — 14. Tests / acceptance criteria

Original source lines 114–117. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Tests / acceptance criteria

`qa/07` (binding): per-surface derivation tests; throw-on-missing for every scoped model (generated matrix); worker bleed test; SaaSContext capability/audit tests; cross-tenant fuzz on every API resource (foreign-tenant IDs ⇒ uniform 404); parity check §13. Acceptance: four defense layers demonstrable per §4.3; zero MissingTenantContext in a full staging soak.


---

<a id="src023-s018"></a>

## SRC023-S018 — 15. Dependencies / implementation notes

Original source lines 118–121. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Dependencies / implementation notes

Kernel/Tenancy (`backend/02 §2`); consumed by every module, `backend/05`, `domains/17`, `backend/09`. Ship in Foundation before any tenant-keyed table exists, so no query is ever written unscoped.


---

<a id="src023-s019"></a>

## SRC023-S019 — 16. Release 2.0 scope boundaries

Original source lines 122–127. Mapping: document-level fallback. Review queue: E1.01, E1.04, E1.06, E2.01, E9.01, E10.01, E11.02, U1.01, U2.05, U13.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Release 2.0 scope boundaries

Report-admission locks are keyed by the authenticated tenant using the advisory namespace in `database/01`; a client-provided tenant or account key never determines the gate. Every financial/report-affecting callback, worker, administrative writer and recovery path establishes TenantContext before admission. Cross-tenant transfers are unrepresentable in the new schema and forbidden by `domains/31`.

SaaSContext adds `cross_tenant.business_metrics` for aggregate approved commercial-source reads only, paired with `saas.commercial_metrics.view`. Operational business metrics pair `cross_tenant.health` with `saas.business_metrics.view`. Audit identifies actor, capability, filters and source. Neither capability grants raw tenant operational mutation, full player evidence, or float transfer/write-off authority.
