---
doc_id: security/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# SECURITY 04 — MULTI-TENANT ISOLATION
## Threat-driven verification of tenant boundaries across every subsystem

**Classification:** NORMATIVE for isolation requirements and verification obligations. Mechanism ownership: TenantContext standard (`backend/07`), schema defenses (`database/02 §3.3`), RBAC realms (`security/03`). This document owns the threat mapping and the completeness argument — the checklist that proves no subsystem was forgotten.
**Source requirements:** Spec §29.13, §37A.1–37A.4, §37A.21, §22.4, §11A.6, §37.6; `qa/07` obligations.

---

## 1. Purpose

Enumerate every path by which tenant A's data or capability could reach tenant B, name the defense at each, and bind each to a test — so isolation is a verified property, not an architectural hope.

## 2. Threat actors & goals

Malicious/compromised tenant staff (read competitor tenants, escalate via SaaS paths); malicious agent (read other agents/tenants, act cross-tenant); malicious player/iframe embedder (session forging, tenant spoofing via params/origin); compromised provider credential (act as another tenant's integration); careless internal code (unscoped query in a worker/report — the statistically dominant risk).

## 3. Isolation surface inventory (threat → defense → test)

| # | Surface | Cross-tenant path | Defense | Test hook |
|---|---|---|---|---|
| 1 | HTTP resource access | ID guessing/IDOR | derivation-before-controller + global scope + uniform 404 (`backend/07 §4–5`; `api/09 §2`) | foreign-ID fuzz on every resource (`qa/07`) |
| 2 | Writes/references | FK to foreign tenant row | composite `(tenant_id, id)` FKs | forbidden-insert constraint tests (`database/02 §12`) |
| 3 | Queue workers | payload omits/forges tenant | mandatory tenant_id + job middleware bind; mismatch throws | worker bleed + forged-payload tests |
| 4 | Schedulers/CLI | ambient "current tenant" | explicit iteration/`--tenant` only | architecture test (`backend/07 §6`) |
| 5 | Reports/exports | unscoped aggregates | context-injected predicates; tenant-prefixed artifact keys; download re-auth | export scoping tests + object-key audit |
| 6 | Cache/Redis | key collision/read-across | mandatory `t:{id}:` prefix, lint | prefix lint + runtime sampling |
| 7 | Realtime channels | subscribe to foreign channel | channel-name tenant embed + auth callback verifying subscriber tenant (`domains/17`) | subscription-denial tests (`qa/07`) |
| 8 | Notifications/Telegram | delivery to foreign recipient | builders resolve recipients within context; Telegram links bound (tenant, agent, numeric id) | misdelivery unit matrix |
| 9 | Object storage | key guessing/shared bucket paths | `tenant/{id}/…` prefixes, private buckets, signed URLs post-authz, no public ACLs | signed-URL scope tests; bucket policy audit |
| 10 | Provider callbacks | credential of A claims tenant B refs | tenant from credential only; payload tenant claims cross-checked ⇒ mismatch = security event (`backend/07 §5`) | forged-callback tests (`qa/08`) |
| 11 | Iframe | origin/param spoofing | session row = sole authority; allowed-origin checks are hardening, not authority (`domains/18`) | spoofed-param/origin matrix |
| 12 | External-ref registry | cross-tenant ref probing (existence oracle) | registry scoped `(tenant_id, scope, ref)`; rejections reveal nothing cross-tenant; SaaS duplicate analytics only via SaaSContext, flag-only | oracle-absence test (same response shape) |
| 13 | Search/lookup endpoints | filter injection widening scope | parameter allowlists; predicates composed server-side | filter fuzz |
| 14 | Audit/support lookup | staff reading foreign tenant timelines | audit rows tenant-keyed; support lookup scoped; SaaS reads via capabilities | scoped-view tests |
| 15 | SaaS surfaces | over-broad cross-tenant reads | SaaSContext capability + audit + CrossTenantRepository-only + CODEOWNERS (`backend/07 §8`) | capability-denial + audit-emission tests |
| 16 | Backups/replicas/logs | out-of-band mixing | per-tenant restore procedure (`infrastructure/09`); logs carry tenant_id, access-controlled; replicas inherit scoping via app layer | DR drill includes single-tenant extraction check |
| 17 | ID space | sequential-ID enumeration | numeric PKs never exposed; opaque public refs; uniform 404 | API-shape scan: no `id` leakage in payloads |

## 4. The completeness rule (normative)

Any new subsystem that stores, caches, transmits, or renders tenant data must add a row to §3 **in the same PR** (consistency-matrix enforced). "We forgot exports/notifications/websockets" is the canonical isolation failure mode; this table is the antidote and `qa/07` is generated from it.

## 5. Residual risks & compensating detection

Application-layer scoping bugs despite layers 1–2 ⇒ layer 3 (composite FKs) blocks writes; reads rely on scope + tests, so: canary tenants in staging with sentinel rows + automated cross-read probes run per release; production anomaly detection on `TenantMismatch`/`MissingTenantContext` (both page). SaaSContext misuse ⇒ audit review + per-capability usage baselines (Spec §22.3-style staff analytics applied to SaaS actors).

## 6. Tests / acceptance criteria

`qa/07` implements every §3 test hook; release gate: full isolation suite green + canary probe clean. Acceptance: §3 rows ↔ `qa/07` suites parity (CI check); zero S-class tenant events in staging soak; pen-test scope (`security/10`) explicitly includes rows 1, 7, 9, 10, 11, 12, 17.

## 7. Dependencies

`backend/07`, `database/02`, `security/03`, `domains/17–18`, `infrastructure/07/09`, `qa/07`.

## 12. Release 2.0 isolation surfaces

Composite tenant references cover transfer policies/parties/paired entries/corrections, debt obligations/cases/approvals/receipt evidence and statement captures/publications. Agent recipient search is direct-child label selection, not access to child balance or debt; history is self-party only. Provider statement artifacts and notices additionally enforce immutable credential lineage and signed scope-bound cursors. SaaS commercial metrics require separate view permission+capability and audited filters. No table-id substitution, parent hierarchy, feature toggle or SaaS dashboard permission confers another realm's financial authority.
