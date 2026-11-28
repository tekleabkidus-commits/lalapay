---
doc_id: qa/01
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---

# QA 01 — QA STRATEGY
## Test taxonomy, coverage philosophy, and the map from every "binding test" to its suite

**Classification:** NORMATIVE. Owns the test taxonomy and the coverage philosophy; the per-suite documents (`qa/02–12`) own their inventories. Gate wiring: `security/12` + `infrastructure/11`.
**Source requirements:** master prompt §41–42; Spec §37A.15–37A.17, §46; every "Tests" section across the library.

---

## 1. Philosophy (normative)

This is a financial platform: **correctness under concurrency and failure is the product**, so the test investment inverts the usual pyramid's *emphasis* — unit tests are the base by count, but the **state-machine, financial-invariant, concurrency, and tenant-isolation suites are the ones that gate money** and receive disproportionate design effort (master prompt §41 "do not merely say write unit tests"). A feature is not done because it works once; it is done when it survives every adversarial interleaving and crash window its flow defines (`backend/04 §33`).

## 2. Taxonomy → suite → what it proves

| Layer | Suite | Proves |
|---|---|---|
| Unit | `qa/02` | pure logic: value objects, guards, derivations, gate functions |
| Integration | `qa/03` | Laravel+Postgres+Redis wiring, validation/policy/error mapping |
| State machine | `qa/04` | every legal transition + every illegal one rejected |
| Financial invariant (property) | `qa/05` | Spec §46 invariants hold over generated inputs |
| Concurrency/race | `qa/06` | exactly-one-effect under the named races |
| Tenant isolation | `qa/07` | the 17-surface inventory (`security/04 §3`) |
| Provider contract | `qa/08` | adapter certification (`domains/19 §9`) |
| Security | `qa/09` | authz/injection/XSS/CSRF/replay classes (`security/06 §2`) |
| E2E | `qa/10` | golden journeys across the full stack |
| Load/performance | `qa/11` | tier targets *with correctness under load* (`infrastructure/10 §5`) |
| Chaos/failure | `qa/12` | safe outcomes under dependency loss (`backend/04 §30.3` at system scale) |

## 3. Coverage philosophy

Not line-coverage targets (gameable) but **obligation coverage**: every invariant in Spec §46 traces to ≥1 property/constraint test; every state transition to a `qa/04` case; every `backend/04 §30.3` crash window to a `qa/06`/`qa/12` recovery test; every `security/05` attack to a harness; every `api/09` error code to a rendering+emission test; every tenant-data surface to a `qa/07` case. These trace-obligations are the `97-CONSISTENCY-MATRIX.md` rows — coverage is *proven by the matrix*, not asserted by a percentage.

## 4. Shared infrastructure

Real Postgres+Redis in integration/concurrency/isolation suites (no substitutes — `infrastructure/02 §3`); deterministic seeds + a fixture factory per domain; the concurrency harness (barrier-synchronized parallel actors) shared by `qa/06` and `security/10 §3`; production-shaped data generators (`infrastructure/02 §4`) for load; crash-injection hooks (kill points at the `backend/04 §30.3` windows) for chaos.

## 5. Gate mapping

Per-PR (CI): unit, integration, state-machine, invariant, tenant-isolation, security, architecture, migration-lint. Per-merge (staging): E2E, DAST, provider-contract, concurrency (full), chaos-smoke. Per-release-train: load (at tier), full chaos, the security harness deep-dive. Blocking rules: `security/12 §3` (the four no-acceptable-risk classes never merge red).

## 6. Acceptance criteria

The taxonomy↔suite map is complete; obligation-coverage is matrix-tracked (not %); shared harness/fixtures exist before feature suites depend on them (Foundation deliverable); gate mapping wired in branch protection.

## 7. Dependencies

`qa/02–12`, `security/12`, `infrastructure/11`, `97-CONSISTENCY-MATRIX.md`.
