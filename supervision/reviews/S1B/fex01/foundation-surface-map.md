# FEX01 — foundation surface and security-entry map

**Proposed mapping for a source-owner decision; no lane, stage, deployment or E1 entry is approved.** Prepared from the actual application tree and exact source after the lead's FOUNDATION-DECISION-QUEUE. Application error/log changes are in progress and not yet independently accepted. This is source/code inspection only: no route execution, suite, DB, deployment or new framework. Input identities accompany the map.

## Actual foundation boundary

| Observed implementation | Required observable security evidence and present limit |
|---|---|
| One module endpoint declaration: `GET /internal/health`, through the internal route wrapper. InternalAccess always aborts403; HealthPolicy additionally requires server request attribute `ops_authorized === true`. | Verify actual route registration/cached routes, denial without the selected ops/network mechanism and no client-controlled attribute bypass. Direct handler/test middleware access is not deployed health success. The current URI is a scaffold, not the catalog's `/internal/health/live`, `/ready`, `/deep` implementation. |
| Health handler returns boot status, UTC time and correlation; it reads no tenant or DB state. | Response-shape/identifier/leakage checks, safe invalid-input/exception behavior and correlation trust/propagation apply now. Actual DB/Redis readiness, authenticated isolation and dependency-failure handling remain absent. Source backend07 §§5/12 explicitly allows contextless internal health. |
| Six surface registration wrappers exist; agent/backoffice/saas/iframe/provider use SurfaceDisabled503, with no module endpoint declarations presently found there. | Assert no unintended public/framework storage/debug/business routes and no enabled tenant mutations. An absent route or disabled wrapper is exposure evidence only, not its future authentication/authorization/tenant suite passing. Auth config has no identity providers. |
| No actual migrations except `.gitkeep`; DB connections/Redis config empty. TenantContext/model/FK/write paths are absent. | Current role/constraint/migration/atomicity and tenant DB evidence remains FAIL/BLOCKED. For the FEX03 proof, require the named owned schema and actual app_rw/app_ro/app_migrate negative probes, append-only guards, failed migration recovery and N−1 EXPAND tolerance. |
| Array cache/session; private local filesystem disk with `serve=false`, no links; queue default disabled with no connections; no tenant worker/scheduler implementation found. | Config-cache/refs-only/no-fallback/exposure tests apply now. Array/private-local settings do not establish tenant cache separation, signed-object authorization, Redis durability or worker isolation. Preserve SUP-G001 queue/publisher gates. |
| Store/auditor default unavailable; candidate error/correlation/log boundary work; `make:module` developer command. | Secret single-path and wrong-namespace/plane negatives, failure without secret-bearing output, safe logs and source-aligned errors apply now. A synthetic MISSING_TENANT_CONTEXT exception tests formatting only, not real missing-context enforcement or paging. The scaffolding command does not operate tenant data; any future tenant ops command needs explicit context. |

## Isolation inventory allocation

Every row below remains an obligation in security04 §3 / qa07. “Later” identifies its implementation owner and disabled activation boundary; it is not N/A or a passed test. Current foundation checks can establish exposure restrictions and source-preserving scaffolding only.

| Row | Current foundation evidence to require | Later owner / before activation |
|---|---|---|
| R1 HTTP/IDOR | Internal health contains no tenant resource; deny unintended endpoints. | E1 context/foreign-vs-missing404 and E2 real credentials; each owning API's resource fuzz before exposure. |
| R2 writes/FKs | No actual DB schema yet; preserve blocked status. | FEX03/E0 DB proof must first meet backend07 §15; E1 composite-FK bypass tests before tenant-keyed writes. |
| R3 workers | Queue connections disabled; no sync dispatch fallback. | E1 bind/clear/missing-or-forged context tests; E5 actual worker reuse/transport integration before workers run. |
| R4 scheduler/CLI | Developer generator touches no tenant data; inventory tenant-touching commands as added. | E1 explicit tenant/SaaS context and E5 iteration/leader integration before tenant commands schedule. |
| R5 reports/exports | No export route/worker or tenant artifacts. | E14 scoped queries/download re-auth; E2 Files/E5 jobs before exports. |
| R6 cache/Redis | Test refs/config/failure boundaries; no tenant cache use inferred. | E1 scoped facade/prefix lint and actual runtime samples at first tenant cache use; E0 actual Redis readiness separately. |
| R7 realtime | No channel/auth surface. | E11 tenant subscription denial/security events; E2 credentials and E5 transport prerequisites. |
| R8 notification/Telegram | No enabled notification worker. | E11 recipient/context/misdelivery matrix plus E5 workers and secret authority. |
| R9 object storage | No public framework storage routes; private local config only. | E2/E5 actual private-object, signed-URL authorization, scanning/cleanup; all tenant consumers preserve prefixes. |
| R10 provider callbacks | No callback endpoints; provider wrapper denied. | E5/E17 credential-derived tenant, mismatch event, inbox/isolation before adapter activation. |
| R11 iframe | No checkout session/API endpoints. | E9 session-row authority/origin-param spoof matrix; E2/E5 credential dependencies. |
| R12 external-ref oracle | No registry query API. | E3/E5 idempotency/registry primitives and each consumer's scoped existence tests before exposure. |
| R13 search | Health accepts only the owned boot probe; no tenant search. | Each search owner, including E4/E14, tests filter scope/allowlists with E1/E2. |
| R14 audit/support | DB audit contract still pending; no timeline endpoint. | E0 in-commit writer semantics, E1 context, E2 permission controls and E14 scoped timeline; preserve SUP-G003 placement. |
| R15 SaaS | SaaS wrapper denied; no cross-tenant query. | E1 explicit capability/audit context plus E2 real authorization before protected SaaS mutations; respective analytics owners later. |
| R16 backups/replicas/logs | Log leakage/correlation checks apply now; no DB backup/replica proof. | E0 selected environment/log access evidence, E16/E18 DR/soak and infrastructure09 extraction checks before applicable release acceptance. |
| R17 IDs | Scan actual health/error envelope for numeric PK/tenant identifiers; no public data IDs expected. | Every later API/resource/catalog adds shape/oracle tests; current absence cannot discharge future rows. |

Security04 §4 requires new tenant-data subsystems to update inventory/tests in the same change; §§5–6 retain full-suite, canary and soak requirements. qa07 addenda/release obligations remain with their feature owners. No17-row completeness result is established here.

## Security gates that already apply

Under security12 §§1–4 and qa09 §§2–4, the foundation still needs real blocking architecture/SAST, locked dependency and repo/diff/built-artifact secret scans, seeded negatives and signed revision/owner provenance. Current local runner has explicit BLOCKED scan lanes; no empty scan can count as success. Actual migration/PG failure must prevent aggregate success. Error/validation/log responses require leakage and catalog tests at Laravel boundaries, not only helpers. Tenant/security audit events and required paging remain distinct from formatting a safe error. Missing stores and runtime credentials must fail safely; no direct credential config or unauthorized issuance is permitted.

For the chosen deployed health surface, test host mismatch/network fence, allowed authentication behavior, TLS/headers and safe information content against its actual target. Later CSRF/authz/iframe/SSRF/provider/financial-race matrices remain tied to the surfaces and capabilities they protect. security12's high/critical and correctness blocking rules remain unchanged; only the explicitly source-conditional financial-touching/provider checks have their stated conditions. This map does not introduce a general “harmless code” waiver.

## Decisions the source owners must resolve

**D1 — Entry and gate granularity.** Planning E1/E1.01 depends on E0, E2 depends on E1, and E1 protected mutations require E2 before deployment. E1.01 allows synthetic credentials only inside tests, with protected endpoints unavailable. Normative security12/infrastructure11 require tenant/security pipeline gates whose qa07/qa09 inventories span later stages. Lead/source owners must record whether and on which exact evidence bounded E1 preparation may proceed while full E0/deployment stays pending, and what complete applicable gate is required for the health-only rehearsal. Keep the current combined security_tenant_tests lane BLOCKED until a supported decision and implementation exist; do not equate its “E2 incomplete” reason with an order to implement all E2 first or with permission to drop the lane.

**D2 — TenantContext precedes tenant-keyed schema.** backend07 §15 explicitly says to ship the context foundation before any tenant-keyed table exists. This sharpens FEX03: audit/outbox/state schemas cannot postpone missing context merely because their owning business modules are later stages. Name any needed context/scoping primitive and tests in the DB proof worksheet, or obtain a source-owner resolution of a narrower truly contextless proof. Source-defined contextless internal health does not exempt tenant-keyed outbox data. No HEALTH transaction-state enum or fake financial history is permitted.

**D3 — Exact health access and endpoint contract.** api03 §3 labels `/internal/health/live`, `/ready`, `/deep` as network-restricted plus ops auth; infrastructure03 §1 says health endpoints are unauthenticated but information-free, while restricting the internal surface. Both are normative. A possible limited live/ready exception versus authenticated deep/ops interpretation must be confirmed by the responsible API/security/infrastructure owners; B does not adopt it. Select exact URI, exposure, auth and response fields, preserving real V8/target requirements. Current `/internal/health` denial is safe preparatory behavior, not resolution or deployment readiness.

## Distinct completion claims

| Claim | Minimum meaning; current disposition |
|---|---|
| Bounded E1 preparation | Source-backed test-only contracts may be authored under a specific lead decision; no E1 entry acceptance or protected endpoint enablement inferred. D1 remains open. |
| Foundation backend readiness | Actual E0.01–05 implementation and required evidence, including authorized PG/schema/roles/audit/outbox, source allocations and independent review. Current DB/source/owner gaps prevent this claim. |
| Non-production health deployment | D1/D3 resolved, selected target/VERIFY/credential authority, actual applicable blocking CI, network/auth/TLS/readiness and N−1 EXPAND rehearsal. Neither a direct handler pass nor denial-only route supplies it. |
| Full E0 / original epic acceptance | Every E0 substage's actual ACs, integrated U0 evidence, allocated source obligations, reviews and applicable enablement gates. Backend-ready is not full epic completion; all presently open failures/gates remain. |

The smallest next FEX01 decision is the lead/source-owner disposition of D1–D3 against this inventory, not another framework or broad suite. The application packet review remains priority when frozen; FEX03 follows separately.
