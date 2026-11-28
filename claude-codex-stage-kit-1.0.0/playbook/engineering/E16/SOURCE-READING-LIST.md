# E16 source list — Security, concurrency, resilience and capacity qualification

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

## qa/01

[Full source guide](../../reference/source-guides/qa-01.md)

- SRC111-S001: Document preamble and metadata
- SRC111-S002: QA 01 — QA STRATEGY
- SRC111-S003: Test taxonomy, coverage philosophy, and the map from every "binding test" to its suite
- SRC111-S004: 1. Philosophy (normative)
- SRC111-S005: 2. Taxonomy → suite → what it proves
- SRC111-S006: 3. Coverage philosophy
- SRC111-S007: 4. Shared infrastructure
- SRC111-S008: 5. Gate mapping
- SRC111-S009: 6. Acceptance criteria
- SRC111-S010: 7. Dependencies

## qa/04

[Full source guide](../../reference/source-guides/qa-04.md)

- SRC114-S001: Document preamble and metadata
- SRC114-S002: QA 04 — STATE MACHINE TESTS
- SRC114-S003: Exhaustive transition coverage: every legal path proven, every illegal path rejected
- SRC114-S004: 1. Method (normative)
- SRC114-S005: 2. Per-machine additions
- SRC114-S006: 3. Cross-machine coupling tests
- SRC114-S007: 4. Acceptance criteria
- SRC114-S008: 5. Dependencies
- SRC114-S009: Release 2.0 conformance obligations (CHG-0007)

## qa/05

[Full source guide](../../reference/source-guides/qa-05.md)

- SRC115-S001: Document preamble and metadata
- SRC115-S002: QA 05 — FINANCIAL INVARIANT TESTS
- SRC115-S003: Property-based proof of the Spec §46 invariant set
- SRC115-S004: 1. Method
- SRC115-S005: 2. Invariant battery (Spec §46 → executable property)
- SRC115-S006: 3. Standards
- SRC115-S007: 4. Acceptance criteria
- SRC115-S008: 5. Dependencies
- SRC115-S009: Release 2.0 conformance obligations (CHG-0007)

## qa/06

[Full source guide](../../reference/source-guides/qa-06.md)

- SRC116-S001: Document preamble and metadata
- SRC116-S002: QA 06 — CONCURRENCY / RACE TESTS
- SRC116-S003: The named-race inventory, the harness, and crash-window recovery proof
- SRC116-S004: 1. Harness design
- SRC116-S005: 2. Named-race inventory (complete — every race the library names)
- SRC116-S006: 3. Crash-window recovery testing
- SRC116-S007: 4. Standards & gating
- SRC116-S008: 5. Acceptance criteria
- SRC116-S009: 6. Dependencies
- SRC116-S010: 7. New release races (CHG-0007)
- SRC116-S011: 8. Capture-scope and availability regression cases (CHG-0008; RW-001)

## qa/07

[Full source guide](../../reference/source-guides/qa-07.md)

- SRC117-S001: Document preamble and metadata
- SRC117-S002: QA 07 — TENANT ISOLATION TESTS
- SRC117-S003: The 17-surface isolation suite, generated from the inventory
- SRC117-S004: 1. Method
- SRC117-S005: 2. Suite (per inventory row)
- SRC117-S006: 3. Compensating-detection tests
- SRC117-S007: 4. Acceptance criteria
- SRC117-S008: 5. Dependencies
- SRC117-S009: Addendum (CHG-0005) — release 1.5.0 rows
- SRC117-S010: Release 2.0 conformance obligations (CHG-0007)

## qa/08

[Full source guide](../../reference/source-guides/qa-08.md)

- SRC118-S001: Document preamble and metadata
- SRC118-S002: QA 08 — PROVIDER CONTRACT TESTS
- SRC118-S003: The adapter certification suite: proving declared capabilities against real sandbox behavior
- SRC118-S004: 1. Method
- SRC118-S005: 2. Certification battery (`domains/19 §9` executable)
- SRC118-S006: 3. Conflict & recovery scenarios
- SRC118-S007: 4. Paydrom rule (normative)
- SRC118-S008: 5. Acceptance criteria
- SRC118-S009: 6. Dependencies
- SRC118-S010: 7. Reconciliation v2 contract fixtures (CHG-0007)
- SRC118-S011: 8. Closure, mutation and consumer scenarios
- SRC118-S012: 9. Required evidence and acceptance

## qa/09

[Full source guide](../../reference/source-guides/qa-09.md)

- SRC119-S001: Document preamble and metadata
- SRC119-S002: QA 09 — SECURITY TESTS
- SRC119-S003: The automated security suite: authz matrices, injection/XSS/CSRF/replay, isolation, and leakage
- SRC119-S004: 1. Scope
- SRC119-S005: 2. Suite (by catalog class)
- SRC119-S006: 3. Gating
- SRC119-S007: 4. Acceptance criteria
- SRC119-S008: 5. Dependencies
- SRC119-S009: Addendum (CHG-0005) — release 1.5.0 obligations
- SRC119-S010: Release 2.0 conformance obligations (CHG-0007)

## qa/10

[Full source guide](../../reference/source-guides/qa-10.md)

- SRC120-S001: Document preamble and metadata
- SRC120-S002: QA 10 — FRONTEND E2E TESTS
- SRC120-S003: Golden journeys across the full stack: player → agent → provider, with realtime and resume
- SRC120-S004: 1. Method
- SRC120-S005: 2. Golden journeys (the release-gating set)
- SRC120-S006: 3. Accessibility E2E (keyboard-only)
- SRC120-S007: 4. Standards
- SRC120-S008: 5. Acceptance criteria
- SRC120-S009: 6. Dependencies
- SRC120-S010: Addendum (CHG-0005) — release 1.5.0 journeys
- SRC120-S011: Release 2.0 conformance obligations (CHG-0007)

## qa/11

[Full source guide](../../reference/source-guides/qa-11.md)

- SRC121-S001: Document preamble and metadata
- SRC121-S002: QA 11 — LOAD / PERFORMANCE TESTS
- SRC121-S003: Per-tier load suites — with correctness asserted under load, not just latency
- SRC121-S004: 1. The rule that separates this from a benchmark (normative)
- SRC121-S005: 2. Scenario inventory (per tier target, `infrastructure/10 §2`)
- SRC121-S006: 3. Method & data
- SRC121-S007: 4. Acceptance criteria
- SRC121-S008: 5. Dependencies
- SRC121-S009: Addendum (CHG-0005) — parameterization
- SRC121-S010: Release 2.0 conformance obligations (CHG-0007)
- SRC121-S011: 6. Bounded capture qualification (CHG-0008; RW-001)

## qa/12

[Full source guide](../../reference/source-guides/qa-12.md)

- SRC122-S001: Document preamble and metadata
- SRC122-S002: QA 12 — CHAOS / FAILURE TESTS
- SRC122-S003: Dependency-loss and crash injection with defined safe outcomes
- SRC122-S004: 1. Method
- SRC122-S005: 2. Failure inventory → expected safe outcome (master prompt §42)
- SRC122-S006: 3. DR-scale scenario
- SRC122-S007: 4. Standards & gating
- SRC122-S008: 5. Acceptance criteria
- SRC122-S009: 6. Dependencies
- SRC122-S010: Release 2.0 conformance obligations (CHG-0007)

## security/10

[Full source guide](../../reference/source-guides/security-10.md)

- SRC132-S001: Document preamble and metadata
- SRC132-S002: SECURITY 10 — SECURITY TESTING & PENTEST
- SRC132-S003: The testing program: tool mapping, business-logic focus, and custom financial-race harnesses
- SRC132-S004: 1. Philosophy
- SRC132-S005: 2. Tool → authorized test-case mapping
- SRC132-S006: 3. Custom race/business-logic harness suite (normative — the differentiator)
- SRC132-S007: 4. Program cadence
- SRC132-S008: 5. Finding management
- SRC132-S009: 6. Acceptance criteria
- SRC132-S010: 7. Dependencies

## infrastructure/12

[Full source guide](../../reference/source-guides/infrastructure-12.md)

- SRC099-S001: Document preamble and metadata
- SRC099-S002: INFRASTRUCTURE 12 — SCALE TARGETS
- SRC099-S003: The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against
- SRC099-S004: 1. Purpose
- SRC099-S005: 2. Derivation model
- SRC099-S006: 3. Launch envelope (interim)
- SRC099-S007: 4. M12 envelope (interim)
- SRC099-S008: 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`)
- SRC099-S009: 6. Hot-path implications this envelope settles
- SRC099-S010: 7. Tests / acceptance criteria
- SRC099-S011: 8. Open decisions
- SRC099-S012: 9. Dependencies
- SRC099-S013: 10. New-workload qualification
- SRC099-S014: 11. Bounded statement-capture budgets (CHG-0008; RW-001)

## qa/02

[Full source guide](../../reference/source-guides/qa-02.md)

- SRC112-S001: Document preamble and metadata
- SRC112-S002: QA 02 — UNIT TESTS
- SRC112-S003: Pure-logic coverage: value objects, guards, gates, derivations
- SRC112-S004: 1. Scope
- SRC112-S005: 2. Inventory (representative-complete)
- SRC112-S006: 3. Standards
- SRC112-S007: 4. Acceptance criteria
- SRC112-S008: 5. Dependencies
- SRC112-S009: Release 2.0 conformance obligations (CHG-0007)

## qa/03

[Full source guide](../../reference/source-guides/qa-03.md)

- SRC113-S001: Document preamble and metadata
- SRC113-S002: QA 03 — INTEGRATION TESTS
- SRC113-S003: Framework + PostgreSQL + Redis: wiring, validation, policy, constraints, migrations
- SRC113-S004: 1. Scope
- SRC113-S005: 2. Inventory
- SRC113-S006: 3. Standards
- SRC113-S007: 4. Acceptance criteria
- SRC113-S008: 5. Dependencies
- SRC113-S009: Release 2.0 conformance obligations (CHG-0007)

## implementation/05

[Full source guide](../../reference/source-guides/implementation-05.md)

- SRC084-S001: Document preamble and metadata
- SRC084-S002: IMPLEMENTATION 05 — DEFINITION OF DONE
- SRC084-S003: Per-artifact-type completion bars; nothing ships on "works on my machine"
- SRC084-S004: 1. Purpose
- SRC084-S005: 2. Universal baseline (applies to every type below)
- SRC084-S006: 3. Backend feature DoD
- SRC084-S007: 4. Financial feature DoD (superset of §3)
- SRC084-S008: 5. Database migration DoD
- SRC084-S009: 6. API endpoint DoD
- SRC084-S010: 7. Provider adapter DoD
- SRC084-S011: 8. Queue job / worker DoD
- SRC084-S012: 9. Realtime event DoD
- SRC084-S013: 10. Report DoD
- SRC084-S014: 11. Fraud rule DoD
- SRC084-S015: 12. Security feature DoD
- SRC084-S016: 13. Frontend feature DoD
- SRC084-S017: 14. Acceptance criteria for this document
- SRC084-S018: 15. Open decisions
- SRC084-S019: 16. Dependencies / implementation notes
- SRC084-S020: 17. Release-2.0 feature completion bars (CHG-0007)
- SRC084-S021: 18. Review-follow-up evidence (CHG-0008)

## 97

[Full source guide](../../reference/source-guides/97.md)

- SRC004-S001: Document preamble and metadata
- SRC004-S002: 97 — CONSISTENCY MATRIX
- SRC004-S003: Core-requirement traceability: Spec → frontend → backend → database constraint → API → security control → test → observability
- SRC004-S004: 1. Reading the matrix
- SRC004-S005: 2. Financial invariants
- SRC004-S006: 3. Deposit rules
- SRC004-S007: 4. Withdrawal rules
- SRC004-S008: 5. Platform rules
- SRC004-S009: 5A. Release 1.5.0 rows (CHG-0005 — gap batch A/B, feature toggles, items 10/11)
- SRC004-S010: 6. Maintenance rules
- SRC004-S011: 7. Release 2.0 traceability (CHG-0007)
- SRC004-S012: 8. Independent-review follow-up traceability (CHG-0008)

## security/01

[Full source guide](../../reference/source-guides/security-01.md)

- SRC123-S001: Document preamble and metadata
- SRC123-S002: SECURITY 01 — SECURITY ARCHITECTURE
- SRC123-S003: The defense-in-depth model, trust boundaries, and the control-ownership map
- SRC123-S004: 1. Purpose
- SRC123-S005: 2. Trust boundaries
- SRC123-S006: 3. Layered model (per request/actor)
- SRC123-S007: 4. Control-ownership map (normative)
- SRC123-S008: 5. Residual-risk register (standing)
- SRC123-S009: 6. Acceptance criteria

## security/02

[Full source guide](../../reference/source-guides/security-02.md)

- SRC124-S001: Document preamble and metadata
- SRC124-S002: SECURITY 02 — THREAT MODEL
- SRC124-S003: Actors × assets × controls: the platform's adversary catalog
- SRC124-S004: 1. Assets
- SRC124-S005: 2. Actor catalog (goal → primary paths → control stack)
- SRC124-S006: 3. Cross-cutting observations (normative emphases)
- SRC124-S007: 4. Maintenance & acceptance

## security/03

[Full source guide](../../reference/source-guides/security-03.md)

- SRC125-S001: Document preamble and metadata
- SRC125-S002: SECURITY 03 — IAM / RBAC SECURITY
- SRC125-S003: Permission model, catalog, dangerous actions, dual control, MFA step-up, caches
- SRC125-S004: 1. Purpose
- SRC125-S005: 2. The model (normative)
- SRC125-S006: 3. Permission catalog
- SRC125-S007: 4. Self-escalation protections (normative)
- SRC125-S008: 5. Dangerous-permission regime
- SRC125-S009: 6. Dual control (maker/checker)
- SRC125-S010: 7. Agent-side authorization
- SRC125-S011: 8. Permission caches & invalidation
- SRC125-S012: 9. Authorization testing matrix (binding)
- SRC125-S013: 10. Observability
- SRC125-S014: 11. Edge cases / failure modes
- SRC125-S015: 12. Tests / acceptance criteria
- SRC125-S016: 13. Dependencies / implementation notes
- SRC125-S017: 14. Canonical 2.0 permission extensions (CHG-0007)
- SRC125-S018: 14.1 Statement correction and transfer-policy approval

## security/04

[Full source guide](../../reference/source-guides/security-04.md)

- SRC126-S001: Document preamble and metadata
- SRC126-S002: SECURITY 04 — MULTI-TENANT ISOLATION
- SRC126-S003: Threat-driven verification of tenant boundaries across every subsystem
- SRC126-S004: 1. Purpose
- SRC126-S005: 2. Threat actors & goals
- SRC126-S006: 3. Isolation surface inventory (threat → defense → test)
- SRC126-S007: 4. The completeness rule (normative)
- SRC126-S008: 5. Residual risks & compensating detection
- SRC126-S009: 6. Tests / acceptance criteria
- SRC126-S010: 7. Dependencies
- SRC126-S011: 12. Release 2.0 isolation surfaces

## security/05

[Full source guide](../../reference/source-guides/security-05.md)

- SRC127-S001: Document preamble and metadata
- SRC127-S002: SECURITY 05 — FINANCIAL SECURITY
- SRC127-S003: Attack catalog → controls → required tests for every money-threatening scenario
- SRC127-S004: 1. Purpose
- SRC127-S005: 2. Attack catalog
- SRC127-S006: A1 — Double deposit credit
- SRC127-S007: A2 — Over-reserved / phantom float
- SRC127-S008: A3 — Duplicate manual deposit / same-money-twice
- SRC127-S009: A4 — Fake withdrawal payout claim
- SRC127-S010: A5 — Duplicate withdrawal payout (two agents pay one player)
- SRC127-S011: A6 — Release-after-payout (player refunded though paid)
- SRC127-S012: A7 — Callback forgery / replay
- SRC127-S013: A8 — Provider timeout exploitation
- SRC127-S014: A9 — Queue/duplication artifacts
- SRC127-S015: A10 — Staff abuse: balance manipulation
- SRC127-S016: A11 — Staff abuse: resolve-on-behalf & frozen exits
- SRC127-S017: A12 — Permission escalation to financial capability
- SRC127-S018: A13 — Ledger tampering / history rewrite
- SRC127-S019: A14 — PendingReversal gaming
- SRC127-S020: A15 — Iframe/client-side money manipulation
- SRC127-S021: A16 — Cross-tenant financial access
- SRC127-S022: A17 — Reconciliation blind spots
- SRC127-S023: A18 — Player cancel storms / cancel-vs-payout races (CHG-0005)
- SRC127-S024: A19 — Forged / replayed provider reversal or hold revocation (CHG-0005)
- SRC127-S025: A20 — Emergency agent-stop bypass (CHG-0005)
- SRC127-S026: A21 — Cap boundary gaming (CHG-0005)
- SRC127-S027: A22 — Funding-request abuse (CHG-0005, `domains/29`)
- SRC127-S028: A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`)
- SRC127-S029: 3. Control-depth principle (normative)
- SRC127-S030: 4. Fraud-analytics coupling
- SRC127-S031: 5. Tests / acceptance criteria
- SRC127-S032: 6. Dependencies
- SRC127-S033: Release 2.0 adversarial extensions

## security/06

[Full source guide](../../reference/source-guides/security-06.md)

- SRC128-S001: Document preamble and metadata
- SRC128-S002: SECURITY 06 — API / WEBHOOK SECURITY
- SRC128-S003: The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership
- SRC128-S004: 1. Purpose
- SRC128-S005: 2. Hardening catalog (class → mechanism → owner → test hook)
- SRC128-S006: 3. Throttle-profile value register (normative values; tunable-class config)
- SRC128-S007: 4. Tests / acceptance criteria
- SRC128-S008: 5. Dependencies
- SRC128-S009: Release 2.0 surfaces

## security/07

[Full source guide](../../reference/source-guides/security-07.md)

- SRC129-S001: Document preamble and metadata
- SRC129-S002: SECURITY 07 — IFRAME / BROWSER SECURITY
- SRC129-S003: The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers
- SRC129-S004: 1. Threat frame
- SRC129-S005: 2. Threat → containment analysis
- SRC129-S006: 3. Hardening inventory (this surface's specific set)
- SRC129-S007: 4. Tests / acceptance criteria
- SRC129-S008: 5. Dependencies

## security/08

[Full source guide](../../reference/source-guides/security-08.md)

- SRC130-S001: Document preamble and metadata
- SRC130-S002: SECURITY 08 — FILE AND PII SECURITY
- SRC130-S003: Data classification, the PII vault, crypto-erasure, and file-handling security
- SRC130-S004: 1. Classification scheme (normative)
- SRC130-S005: 2. C3 handling rules (normative)
- SRC130-S006: 3. Retention interplay
- SRC130-S007: 4. Exposure-minimization review (standing rule)
- SRC130-S008: 5. Tests / acceptance criteria
- SRC130-S009: 6. Dependencies

## security/09

[Full source guide](../../reference/source-guides/security-09.md)

- SRC131-S001: Document preamble and metadata
- SRC131-S002: SECURITY 09 — SECRETS & KEY MANAGEMENT
- SRC131-S003: The C4 tier: secret inventory, KMS model, rotation, and access
- SRC131-S004: 1. The refs-only axiom (normative)
- SRC131-S005: 2. Secret inventory (normative registry)
- SRC131-S006: 3. Access model
- SRC131-S007: 4. Rotation discipline
- SRC131-S008: 5. Tests / acceptance criteria
- SRC131-S009: 6. Dependencies

## security/12

[Full source guide](../../reference/source-guides/security-12.md)

- SRC134-S001: Document preamble and metadata
- SRC134-S002: SECURITY 12 — SECURE SDLC
- SRC134-S003: Security integrated into the development lifecycle: gates, blocking rules, provenance
- SRC134-S004: 1. The gated pipeline (security view of `infrastructure/11 §1`)
- SRC134-S005: 2. Per-stage security content (normative)
- SRC134-S006: 3. Blocking rules (normative)
- SRC134-S007: 4. Provenance & change integrity
- SRC134-S008: 5. Continuous posture
- SRC134-S009: 6. Acceptance criteria
- SRC134-S010: 7. Dependencies

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS
- SRC020-S003: Normative money-mutation architecture for all modules
- SRC020-S004: 1. Purpose
- SRC020-S005: 2. Scope
- SRC020-S006: 3. Non-goals
- SRC020-S007: 4. The canonical financial transaction pattern
- SRC020-S008: 4.1 Recovery machinery (shared by all Phase-B ambiguity)
- SRC020-S009: 5. Canonical financial lock order
- SRC020-S010: 6. AVAILABLE float — formula and closed check list
- SRC020-S011: THE 25 FLOWS
- SRC020-S012: Flow 1 — Deposit routing (assignment + routing exposure)
- SRC020-S013: Flow 2 — Exact deposit confirm
- SRC020-S014: Flow 3 — Downward customized deposit
- SRC020-S015: Flow 4 — Upward customized deposit
- SRC020-S016: Flow 5 — Manual Deposit
- SRC020-S017: Flow 6 — Payment Not Found
- SRC020-S018: Flow 7 — Withdrawal request + provider hold
- SRC020-S019: Flow 8 — Withdrawal assignment
- SRC020-S020: Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason)
- SRC020-S021: Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED)
- SRC020-S022: Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED)
- SRC020-S023: Flow 12 — Withdrawal provider finalization
- SRC020-S024: Flow 13 — FROZEN_FOR_REVIEW entry
- SRC020-S025: Flow 14 — VERIFIED PAID exit
- SRC020-S026: Flow 15 — VERIFIED UNPAID → REDIRECT exit
- SRC020-S027: Flow 16 — VERIFIED UNPAID → CANCEL exit
- SRC020-S028: Flow 17 — ADMIN_TOPUP
- SRC020-S029: Flow 18 — ADMIN_DEDUCTION
- SRC020-S030: Flow 19 — COMMISSION_CREDIT
- SRC020-S031: Flow 20 — ADJUSTMENT (credit / debit)
- SRC020-S032: Flow 21 — REVERSAL (immediate, balance-sufficient)
- SRC020-S033: Flow 22 — PendingReversal creation
- SRC020-S034: Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery)
- SRC020-S035: 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction
- SRC020-S036: 30. Cross-cutting guard tables
- SRC020-S037: 30.1 CAS predicates (complete set used above)
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops
- SRC020-S039: 30.3 Crash-point matrix (generalized)
- SRC020-S040: 31. Authorization
- SRC020-S041: 32. Audit & observability
- SRC020-S042: 33. Tests (binding acceptance criteria)
- SRC020-S043: 34. Open decisions touching this document
- SRC020-S044: 35. Dependencies
- SRC020-S045: 36. Implementation notes
- SRC020-S046: 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path)

## database/01

[Full source guide](../../reference/source-guides/database-01.md)

- SRC028-S001: Document preamble and metadata
- SRC028-S002: DATABASE 01 — POSTGRESQL ARCHITECTURE
- SRC028-S003: The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority
- SRC028-S004: 1. Purpose
- SRC028-S005: 2. Scope / Non-goals
- SRC028-S006: 3. PostgreSQL as sole financial authority
- SRC028-S007: 4. Database roles
- SRC028-S008: 5. Transaction isolation
- SRC028-S009: 6. Timeout classes
- SRC028-S010: 7. Extensions
- SRC028-S011: 8. Connections and pooling
- SRC028-S012: 9. Logical layout
- SRC028-S013: 10. Time authority and closure admission
- SRC028-S014: 11. Concurrency
- SRC028-S015: 12. Security
- SRC028-S016: 13. Observability
- SRC028-S017: 14. Edge cases / failure modes
- SRC028-S018: 15. Tests / acceptance criteria
- SRC028-S019: 16. Open decisions
- SRC028-S020: 17. Dependencies / implementation notes

## domains/30

[Full source guide](../../reference/source-guides/domains-30.md)

- SRC068-S001: Document preamble and metadata
- SRC068-S002: DOMAINS 30 — AGENT DEBT WRITE-OFF
- SRC068-S003: Resolve an unrecoverable obligation without changing float or erasing history
- SRC068-S004: 1. Purpose and example
- SRC068-S005: 2. Enablement and unresolved commercial policy
- SRC068-S006: 3. Case model and lifecycle
- SRC068-S007: 4. Permissions and approvals
- SRC068-S008: 5. Atomic execution and recovery race
- SRC068-S009: 6. Restrictions and reporting
- SRC068-S010: 7. Money arrives after write-off
- SRC068-S011: 8. API, audit, errors, and acceptance

## domains/31

[Full source guide](../../reference/source-guides/domains-31.md)

- SRC069-S001: Document preamble and metadata
- SRC069-S002: DOMAINS 31 — PARENT-TO-SUB-AGENT FLOAT TRANSFERS
- SRC069-S003: Atomic movement of existing float between two eligible accounts
- SRC069-S004: 1. Purpose and ordinary example
- SRC069-S005: 2. Enablement, permission, and eligibility
- SRC069-S006: 3. Preview, confirmation, and limits
- SRC069-S007: 4. Transfer record and lifecycle
- SRC069-S008: 5. Posting and recipient obligations
- SRC069-S009: 6. Mistakes and full staff correction
- SRC069-S010: 7. Reports, audit, and operations
- SRC069-S011: 8. Binding acceptance scenarios
- SRC069-S012: 9. Dependencies and decisions

## domains/20

[Full source guide](../../reference/source-guides/domains-20.md)

- SRC058-S001: Document preamble and metadata
- SRC058-S002: DOMAINS 20 — REPORTING
- SRC058-S003: Report catalog structure, basis labeling, source separation, projections, and exports
- SRC058-S004: 1. Purpose
- SRC058-S005: 2. Integrity rules (normative — every report obeys all)
- SRC058-S006: 2.9 Time basis, admission barrier, and publication (CHG-0007)
- SRC058-S007: 2.9.1 Writer contract and proven visibility
- SRC058-S008: 2.9.2 Historical day windows and state
- SRC058-S009: 2.9.3 Immutable contents and corrections
- SRC058-S010: 2.9.4 Bounded complete capture and admission policy (CHG-0008; RW-001)
- SRC058-S011: 3. Catalog structure
- SRC058-S012: 4. Projections / read models
- SRC058-S013: 5. Export pipeline
- SRC058-S014: 6. Errors / Observability / Tests
- SRC058-S015: 7. Dependencies
- SRC058-S016: 8. SaaS business performance catalog (CHG-0007)
- SRC058-S017: 9. New financial report dimensions
- SRC058-S018: 8.1 Production population and source completeness

## infrastructure/10

[Full source guide](../../reference/source-guides/infrastructure-10.md)

- SRC097-S001: Document preamble and metadata
- SRC097-S002: INFRASTRUCTURE 10 — SCALING & CAPACITY
- SRC097-S003: Growth tiers, hot-spot strategy, and the line that never moves
- SRC097-S004: 1. The line that never moves (normative)
- SRC097-S005: 2. Tier model (master prompt §43)
- SRC097-S006: 3. Hot-spot register & mitigations (all lock-preserving)
- SRC097-S007: 4. Load forecasting
- SRC097-S008: 5. Tests / acceptance criteria
- SRC097-S009: 6. Dependencies
- SRC097-S010: 7. Statement capture and transfer capacity
- SRC097-S011: 7.1 Scope qualification worksheet (CHG-0008; RW-001)

## infrastructure/04

[Full source guide](../../reference/source-guides/infrastructure-04.md)

- SRC091-S001: Document preamble and metadata
- SRC091-S002: INFRASTRUCTURE 04 — POSTGRESQL INFRASTRUCTURE
- SRC091-S003: The financial database: session settings, pooling, replicas, maintenance, health
- SRC091-S004: 1. Session settings (normative values — the `backend/04 §4.6` contract)
- SRC091-S005: 2. Pooling
- SRC091-S006: 3. Replicas
- SRC091-S007: 4. Maintenance & hygiene
- SRC091-S008: 5. Health & alerts
- SRC091-S009: 6. Tests / acceptance criteria
- SRC091-S010: 7. Dependencies
- SRC091-S011: 9. Statement admission deployment gate (CHG-0007)

## infrastructure/05

[Full source guide](../../reference/source-guides/infrastructure-05.md)

- SRC092-S001: Document preamble and metadata
- SRC092-S002: INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE
- SRC092-S003: The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture
- SRC092-S004: 1. The rule above all
- SRC092-S005: 2. Usage inventory (normative — closed list; additions amend this table)
- SRC092-S006: 3. Persistence & eviction posture
- SRC092-S007: 4. Topology
- SRC092-S008: 5. Health & alerts
- SRC092-S009: 6. Tests / acceptance criteria
- SRC092-S010: 7. Dependencies

## infrastructure/06

[Full source guide](../../reference/source-guides/infrastructure-06.md)

- SRC093-S001: Document preamble and metadata
- SRC093-S002: INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE
- SRC093-S003: Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set
- SRC093-S004: 1. Pool topology (normative)
- SRC093-S005: 2. Timeout pairing (normative)
- SRC093-S006: 3. Daemon set
- SRC093-S007: 4. Deploy behavior
- SRC093-S008: 5. Scaling
- SRC093-S009: 6. Failure isolation
- SRC093-S010: 7. Tests / acceptance criteria
- SRC093-S011: 8. Dependencies

## infrastructure/09

[Full source guide](../../reference/source-guides/infrastructure-09.md)

- SRC096-S001: Document preamble and metadata
- SRC096-S002: INFRASTRUCTURE 09 — BACKUP & DISASTER RECOVERY
- SRC096-S003: Backup inventory, PITR posture, restore procedures, RPO/RTO targets, DR rehearsal, and the financial rules that constrain recovery
- SRC096-S004: 1. What is backed up (normative inventory)
- SRC096-S005: 2. Restore rules (normative — the financial constraints)
- SRC096-S006: 3. RPO / RTO targets
- SRC096-S007: 4. DR rehearsal (normative cadence)
- SRC096-S008: 5. Failure scenarios → procedures
- SRC096-S009: 6. Monitoring
- SRC096-S010: 7. Tests / acceptance criteria
- SRC096-S011: 8. Dependencies
- SRC096-S012: 9. Retained financial evidence added by release 2.0

## operations/04

[Full source guide](../../reference/source-guides/operations-04.md)

- SRC103-S001: Document preamble and metadata
- SRC103-S002: OPERATIONS 04 — RUNBOOKS
- SRC103-S003: Index, shared template, and the general runbooks
- SRC103-S004: RB-A — Ledger drift / value-integrity mismatch (M1)
- SRC103-S005: RB-B — Deposit credit ambiguity (persistent AMBIGUOUS / RECOVERY_PENDING)
- SRC103-S006: RB-C — High RECOVERY_PENDING count (either direction)
- SRC103-S007: RB-D — Webhook delivery failure (outbound)
- SRC103-S008: RB-E — Realtime outage
- SRC103-S009: RB-F — Telegram failure
- SRC103-S010: RB-G — Suspicious staff activity (S14–S17 signals / anomaly alerts)
- SRC103-S011: RB-H — Compromised API credential
- SRC103-S012: RB-I — Cross-tenant security alert (TenantMismatch / isolation probe hits)
- SRC103-S013: RB-J — Bad deployment
- SRC103-S014: RB-K — Database high latency (non-outage)
- SRC103-S015: RB-L — Provider-initiated reversal / hold revocation case (CHG-0005)
- SRC103-S016: RB-M — Funding-request queue breach or execution mismatch (CHG-0005)
- SRC103-S017: RB-N — Statement remains Closing or needs correction (CHG-0007)
- SRC103-S018: RB-O — Float transfer uncertainty, mismatch or correction (CHG-0007)
- SRC103-S019: RB-P — Business dashboard data missing or stale (CHG-0007)

## operations/06

[Full source guide](../../reference/source-guides/operations-06.md)

- SRC105-S001: Document preamble and metadata
- SRC105-S002: OPERATIONS 06 — DATABASE OUTAGE RUNBOOK
- SRC105-S003: PostgreSQL (the financial authority) is unavailable or degraded toward it
- SRC105-S004: Statement and new financial-flow recovery (CHG-0007)

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK
- SRC107-S003: Workers, the outbox publisher, and DEAD letters
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007)

## security/11

[Full source guide](../../reference/source-guides/security-11.md)

- SRC133-S001: Document preamble and metadata
- SRC133-S002: SECURITY 11 — INCIDENT RESPONSE
- SRC133-S003: Severity model, response phases, financial-incident specifics, and forensics
- SRC133-S004: 1. Severity model
- SRC133-S005: 2. Phases (normative)
- SRC133-S006: 3. Financial-incident specifics (normative)
- SRC133-S007: 4. Communications
- SRC133-S008: 5. Forensics
- SRC133-S009: 6. Preparedness
- SRC133-S010: 7. Acceptance criteria
- SRC133-S011: 8. Dependencies

## database/11

[Full source guide](../../reference/source-guides/database-11.md)

- SRC038-S001: Document preamble and metadata
- SRC038-S002: DATABASE 11 — MIGRATION STANDARDS
- SRC038-S003: How the schema evolves without breaking money, rolling deployments, or history
- SRC038-S004: 1. Purpose
- SRC038-S005: 2. Scope / Non-goals
- SRC038-S006: 3. The four-phase rule
- SRC038-S007: 4. Hard rules (migration lint enforces)
- SRC038-S008: 5. Status-value evolution protocol
- SRC038-S009: 6. Rollback compatibility
- SRC038-S010: 7. Queue payload compatibility
- SRC038-S011: 8. Migration hygiene
- SRC038-S012: 9. Edge cases / failure modes
- SRC038-S013: 10. Tests / acceptance criteria
- SRC038-S014: 11. Open decisions
- SRC038-S015: 12. Dependencies / implementation notes
- SRC038-S016: Addendum (CHG-0005) — notes for release 1.5.0 migrations
- SRC038-S017: 13. Release 2.0 conformance migration sequence

## infrastructure/11

[Full source guide](../../reference/source-guides/infrastructure-11.md)

- SRC098-S001: Document preamble and metadata
- SRC098-S002: INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK
- SRC098-S003: The release pipeline, sequencing rules, and the rollback contract
- SRC098-S004: 1. Pipeline (normative stages)
- SRC098-S005: 2. Production sequencing (normative)
- SRC098-S006: 3. Post-deploy verification
- SRC098-S007: 4. Rollback contract (normative)
- SRC098-S008: 5. Emergency ("hotfix") path
- SRC098-S009: 6. Tests / acceptance criteria
- SRC098-S010: 7. Dependencies
- SRC098-S011: 8. Release 2.0 compatibility floor

## frontend/07

[Full source guide](../../reference/source-guides/frontend-07.md)

- SRC076-S001: Document preamble and metadata
- SRC076-S002: FRONTEND 07 — PWA / MOBILE BEHAVIOR
- SRC076-S003: The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks
- SRC076-S004: 1. Purpose
- SRC076-S005: 2. Scope decision (normative)
- SRC076-S006: 3. Service-worker caching boundary (normative)
- SRC076-S007: 4. Install & manifest
- SRC076-S008: 5. Offline posture (normative)
- SRC076-S009: 6. App/bank-switching behavior
- SRC076-S010: 7. Platform quirks register
- SRC076-S011: 8. Update strategy (normative)
- SRC076-S012: 9. Tests / acceptance criteria
- SRC076-S013: 10. Dependencies

## frontend/09

[Full source guide](../../reference/source-guides/frontend-09.md)

- SRC078-S001: Document preamble and metadata
- SRC078-S002: FRONTEND 09 — FRONTEND SECURITY
- SRC078-S003: Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain
- SRC078-S004: 1. Purpose
- SRC078-S005: 2. XSS & output handling (normative)
- SRC078-S006: 3. CSP per app (normative split)
- SRC078-S007: 4. Tokens, sessions, CSRF
- SRC078-S008: 5. Clickjacking & UI redressing
- SRC078-S009: 6. Dangerous-action confirmation pattern (normative)
- SRC078-S010: 7. Data-at-rest & leakage hygiene
- SRC078-S011: 8. Supply chain (frontend-specific)
- SRC078-S012: 9. Tests / acceptance criteria
- SRC078-S013: 10. Dependencies

## frontend/10

[Full source guide](../../reference/source-guides/frontend-10.md)

- SRC079-S001: Document preamble and metadata
- SRC079-S002: FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS
- SRC079-S003: Baseline a11y and responsive rules baked into the design system
- SRC079-S004: 1. Purpose
- SRC079-S005: 2. Keyboard & focus (normative)
- SRC079-S006: 3. Semantics & ARIA
- SRC079-S007: 4. Forms & errors
- SRC079-S008: 5. Contrast, color, motion
- SRC079-S009: 6. Touch & mobile ergonomics
- SRC079-S010: 7. Responsive strategy (normative)
- SRC079-S011: 8. Localization interplay
- SRC079-S012: 9. Tests / acceptance criteria
- SRC079-S013: 10. Dependencies
- SRC079-S014: 11. New financial surfaces (CHG-0007)

## implementation/04

[Full source guide](../../reference/source-guides/implementation-04.md)

- SRC083-S001: Document preamble and metadata
- SRC083-S002: IMPLEMENTATION 04 — CODE REVIEW CHECKLISTS
- SRC083-S003: Per-PR-type review checklists; the Financial PR checklist is strict by design
- SRC083-S004: 1. General rules for all reviews
- SRC083-S005: 2. Financial PR checklist (strict)
- SRC083-S006: 3. API PR checklist
- SRC083-S007: 4. Frontend PR checklist
- SRC083-S008: 5. Security PR checklist
- SRC083-S009: 6. Migration PR checklist
- SRC083-S010: 7. Provider adapter PR checklist
- SRC083-S011: 8. Queue/worker PR checklist
- SRC083-S012: 9. Realtime PR checklist
- SRC083-S013: 10. Acceptance criteria for this document
- SRC083-S014: 11. Open decisions
- SRC083-S015: 12. Dependencies / implementation notes
- SRC083-S016: 13. Release-2.0 review additions (CHG-0007)
