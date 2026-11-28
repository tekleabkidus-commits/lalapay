---
doc_id: qa/03
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---

# QA 03 — INTEGRATION TESTS
## Framework + PostgreSQL + Redis: wiring, validation, policy, constraints, migrations

**Classification:** NORMATIVE inventory of integration obligations. Real dependencies only (`infrastructure/02 §3` — no substitutes).
**Source requirements:** `qa/01 §2`; `backend/03 §11`, `database/02 §12`, `database/11 §10`, per-domain Tests sections.

---

## 1. Scope

Everything requiring the real stack but short of full-journey E2E: HTTP pipeline behavior, persistence + constraints, policies, queue/outbox wiring, scheduler tasks, cache/Redis interactions, migrations.

## 2. Inventory

**Per endpoint (all six surfaces):** FormRequest matrix (required/format/range, version-field presence), Policy matrix (permission present/absent, binding checks), error-code mapping (`api/09` rows produced), idempotency behavior (`api/08 §11` cases), response envelope/versions, rate-limit headers, audit emission for A/S-classed routes (`domains/21 §7`). Generated per route from the OpenAPI + catalog metadata so new endpoints inherit the matrix.

**Persistence & constraints (`database/02 §12`):** every §10.1 constraint's violating insert/update rejected; append-only grant tests (UPDATE/DELETE as `app_rw` fails); composite-FK cross-tenant insert attempts; CHECK lists; partial-unique semantics (one-unrevoked-assignment, one-active-per-method, finality index).

**Flow wiring (non-concurrent paths):** each `backend/04` flow's Phase A/C against real DB with a stubbed adapter — asserting rows written (state, exposure/hold, ProviderOperation, ledger, outbox, audit) exactly as the flow specifies, and nothing else.

**Queue/outbox (`backend/05 §11`):** outbox row → publisher claim (SKIP LOCKED under two publishers) → consumer dispatch → PUBLISHED; DEAD path; consumer idempotency on redelivery; job payload shape enforcement (no Eloquent models); TenantContext binding/clearing in job middleware incl. failure paths.

**Schedulers:** every registered task (generated from the current `backend/05 §7` inventory, including capture/checkpoint and revision-notice jobs) — idempotency, overlap guard, tenant-iteration binding, catch-up behavior after a missed window.

**Redis interactions:** presence key derivation (`domains/13 §11`), prefix discipline, permission-cache invalidation on grant change, throttle counters.

**Migrations (`database/11 §10`):** lint fixtures (every §4 rule with a failing example), unknown-status tolerance (seeded synthetic status renders safely across list/detail/report paths), rolling-window compatibility (N binaries vs N+1 schema and inverse), backfill idempotency.

**Provider-adapter wiring:** ProviderExecutor journal transitions per outcome class with a fake adapter (real adapters: `qa/08`).

## 3. Standards

Each test owns its data (factories, no shared mutable fixtures); transactions rolled back or database truncated per test with sequence-reset awareness; clock injected; no sleeps (event/queue assertions use synchronous dispatch or explicit worker invocation); tests assert *absence* as well as presence (no extra rows, no unexpected outbox events — over-emission is a real bug class here).

## 4. Acceptance criteria

Route-matrix generation covers 100% of routes; every `database/02 §10.1` row has a violating-case test; every flow has a wiring test asserting its exact write-set; migration-lint fixtures complete; zero substituted dependencies (import lint).

## 5. Dependencies

`qa/01/04/05`, `backend/03/04/05`, `database/02/11`, `api/*`, `domains/*`.

## Release 2.0 conformance obligations (CHG-0007)

Constraint-violation fixtures for every new database/02 §5.17–§5.19 rule and database/03 transfer pair: foreign-tenant FKs, orphan/mismatched legs, wrong full amount, duplicate writeoff/recovery/correction, frozen payload mutation, artifact/capture scope mismatch, revision gap and notice lineage mismatch. Validate all new endpoint→command→owner mappings. Apply EXPAND/TOLERATE rehearsal before ENABLE; these are executable-suite requirements, not claimed runs.
