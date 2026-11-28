# E10 source list — Live routing, presence and operational eligibility

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

## domains/12

[Full source guide](../../reference/source-guides/domains-12.md)

- SRC050-S001: Document preamble and metadata
- SRC050-S002: DOMAINS 12 — ROUTING
- SRC050-S003: Candidate eligibility and weighted selection for deposits and withdrawals
- SRC050-S004: 1. Purpose
- SRC050-S005: 2. Architecture (normative separation)
- SRC050-S006: 3. Deposit eligibility (hard gates; all must hold at Stage 2)
- SRC050-S007: 4. Withdrawal eligibility (hard gates)
- SRC050-S008: 5. Weighted selection (policy layer)
- SRC050-S009: 6. Race handling (normative)
- SRC050-S010: 7. Exhaustion & no-candidate outcomes
- SRC050-S011: 8. Authorization / Errors
- SRC050-S012: 9. Observability
- SRC050-S013: 10. Edge cases
- SRC050-S014: 11. Tests / acceptance criteria
- SRC050-S015: 12. Dependencies / implementation notes

## domains/13

[Full source guide](../../reference/source-guides/domains-13.md)

- SRC051-S001: Document preamble and metadata
- SRC051-S002: DOMAINS 13 — PRESENCE
- SRC051-S003: Agent availability truth: states, inputs, grace, Redis semantics, synthetic-activity defense, fail-closed routing
- SRC051-S004: 1. Purpose
- SRC051-S005: 2. Authority model (normative)
- SRC051-S006: 3. States (normative)
- SRC051-S007: 4. Inputs
- SRC051-S008: 5. Grace policy (normative)
- SRC051-S009: 6. Routing eligibility mapping
- SRC051-S010: 7. Synthetic-activity defense
- SRC051-S011: 8. Durable aggregates
- SRC051-S012: 9. Failure modes
- SRC051-S013: 10. Observability
- SRC051-S014: 11. Tests / acceptance criteria
- SRC051-S015: 12. Dependencies / implementation notes

## domains/24

[Full source guide](../../reference/source-guides/domains-24.md)

- SRC062-S001: Document preamble and metadata
- SRC062-S002: DOMAINS 24 — LIMITS, CAPS, AND TIME WINDOWS
- SRC062-S003: One owner for every limit: resolution order, window boundaries, what counts and when, and how caps are serialized
- SRC062-S004: 1. Purpose
- SRC062-S005: 2. Scope / Non-goals
- SRC062-S006: 3. Limit catalog and resolution (Spec §20)
- SRC062-S007: 4. Window boundary rule (normative — `DEC-017`, interim default in force)
- SRC062-S008: 4.1 The rule
- SRC062-S009: 4.2 DST and timezone edits
- SRC062-S010: 4.3 `cap_day` is snapshotted **on the consumption row** (schema addition; corrected by RV-004)
- SRC062-S011: 5. What counts, and when (normative consumption/release table)
- SRC062-S012: 5.1 Per-key decision and date basis (normative)
- SRC062-S013: 5.2 Confirmation examples and refused changes
- SRC062-S014: 6. Serialization (normative)
- SRC062-S015: 7. Player-side caps (Spec §20.1)
- SRC062-S016: 8. Limit changes
- SRC062-S017: 9. Errors
- SRC062-S018: 10. Observability
- SRC062-S019: 11. Edge cases
- SRC062-S020: 12. Tests / acceptance criteria
- SRC062-S021: 13. Open decisions
- SRC062-S022: 14. Dependencies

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

## api/04

[Full source guide](../../reference/source-guides/api-04.md)

- SRC010-S001: Document preamble and metadata
- SRC010-S002: API 04 — AGENT PORTAL API
- SRC010-S003: The `agent` surface: everything the portal calls
- SRC010-S004: 1. Purpose
- SRC010-S005: 2. Reads
- SRC010-S006: 3. Mutations (command bindings; all carry mandatory idempotency keys where flagged in `api/08 §3`)
- SRC010-S007: 4. Worked example — `POST /withdrawals/{ref}/claim-payout`
- SRC010-S008: 5. Cross-cutting
- SRC010-S009: 6. Tests / acceptance criteria
- SRC010-S010: 7. Dependencies
- SRC010-S011: 8. Direct-child transfer contract (CHG-0007)

## api/05

[Full source guide](../../reference/source-guides/api-05.md)

- SRC011-S001: Document preamble and metadata
- SRC011-S002: API 05 — BACKOFFICE API
- SRC011-S003: The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints
- SRC011-S004: 1. Purpose
- SRC011-S005: 2. Operational reads (compact)
- SRC011-S006: 3. Mutation catalog (permission → command)
- SRC011-S007: 4. Dual-control workflow shape (normative contract)
- SRC011-S008: 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID)
- SRC011-S009: 6. Cross-cutting
- SRC011-S010: 7. Tests / acceptance criteria
- SRC011-S011: 8. Dependencies
- SRC011-S012: 9. Debt resolution and transfer corrections (CHG-0007)
- SRC011-S013: 9.1 Manual statement correction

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

## backend/07

[Full source guide](../../reference/source-guides/backend-07.md)

- SRC023-S001: Document preamble and metadata
- SRC023-S002: BACKEND 07 — TENANT CONTEXT
- SRC023-S003: Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit
- SRC023-S004: 1. Purpose
- SRC023-S005: 2. Scope / Non-goals
- SRC023-S006: 3. The context object
- SRC023-S007: 4. Enforcement (normative)
- SRC023-S008: 5. Derivation per surface (normative table)
- SRC023-S009: 6. Propagation into async modes
- SRC023-S010: 7. Scoping of adjacent systems
- SRC023-S011: 8. SaaSContext — the cross-tenant escape hatch (normative)
- SRC023-S012: 9. Errors
- SRC023-S013: 10. Concurrency
- SRC023-S014: 11. Audit & observability
- SRC023-S015: 12. Edge cases
- SRC023-S016: 13. Failure modes
- SRC023-S017: 14. Tests / acceptance criteria
- SRC023-S018: 15. Dependencies / implementation notes
- SRC023-S019: 16. Release 2.0 scope boundaries

## frontend/06

[Full source guide](../../reference/source-guides/frontend-06.md)

- SRC075-S001: Document preamble and metadata
- SRC075-S002: FRONTEND 06 — REALTIME UI AND NOTIFICATIONS
- SRC075-S003: Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX
- SRC075-S004: 1. Purpose
- SRC075-S005: 2. Connection states (normative display)
- SRC075-S006: 3. Event handling (normative client model)
- SRC075-S007: 4. Manual Refresh (normative UX contract)
- SRC075-S008: 5. Multi-tab / multi-device (normative)
- SRC075-S009: 6. Degraded modes
- SRC075-S010: 7. Notification UX
- SRC075-S011: 8. Failure modes
- SRC075-S012: 9. Tests / acceptance criteria
- SRC075-S013: 10. Dependencies / implementation notes
- SRC075-S014: 11. Transfer, debt-case and statement updates (CHG-0007)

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

## backend/05

[Full source guide](../../reference/source-guides/backend-05.md)

- SRC021-S001: Document preamble and metadata
- SRC021-S002: BACKEND 05 — QUEUE JOBS AND OUTBOX
- SRC021-S003: Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register
- SRC021-S004: 1. Purpose
- SRC021-S005: 2. Scope / Non-goals
- SRC021-S006: 3. The outbox pipeline (normative)
- SRC021-S007: 4. Queue topology
- SRC021-S008: 5. Job coding standards (normative)
- SRC021-S009: 6. Consumer dedup & fan-out examples
- SRC021-S010: 7. Scheduler inventory (consolidated)
- SRC021-S011: 8. Laravel hazard register (normative mitigations)
- SRC021-S012: 9. Failure modes
- SRC021-S013: 10. Observability
- SRC021-S014: 11. Tests / acceptance criteria
- SRC021-S015: 12. Open decisions
- SRC021-S016: 13. Dependencies / implementation notes
- SRC021-S017: Addendum (audit corrections) — new scheduled-task inventory rows
- SRC021-S018: 14. Release 2.0 worker contracts

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal

## domains/02

[Full source guide](../../reference/source-guides/domains-02.md)

- SRC040-S001: Document preamble and metadata
- SRC040-S002: DOMAINS 02 — AGENTS
- SRC040-S003: Agent lifecycle, transition governance, and the status × transaction disposition matrix
- SRC040-S004: 1. Purpose
- SRC040-S005: 2. Lifecycle (normative)
- SRC040-S006: 3. Status × transaction disposition matrix (normative)
- SRC040-S007: 4. Onboarding & identity
- SRC040-S008: 5. Authorization / Errors / Concurrency
- SRC040-S009: 6. Audit & observability
- SRC040-S010: 7. Edge cases
- SRC040-S011: 8. Tests / acceptance criteria
- SRC040-S012: 9. Dependencies / implementation notes

## domains/04

[Full source guide](../../reference/source-guides/domains-04.md)

- SRC042-S001: Document preamble and metadata
- SRC042-S002: DOMAINS 04 — AGENT PAYMENT ACCOUNTS
- SRC042-S003: Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption
- SRC042-S004: 1. Purpose
- SRC042-S005: 2. Lifecycle
- SRC042-S006: 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1)
- SRC042-S007: 4. Routing coupling
- SRC042-S008: 5. Security & PII
- SRC042-S009: 6. Authorization / Errors / Concurrency
- SRC042-S010: 7. Observability / Tests
- SRC042-S011: 8. Open decisions
- SRC042-S012: 9. Dependencies / implementation notes

## domains/14

[Full source guide](../../reference/source-guides/domains-14.md)

- SRC052-S001: Document preamble and metadata
- SRC052-S002: DOMAINS 14 — RANKING
- SRC052-S003: Agent performance scoring: published ranks, live routing weight, confidence, overrides, and input integrity
- SRC052-S004: 1. Purpose
- SRC052-S005: 2. The two outputs (normative distinction)
- SRC052-S006: 3. Input rules (normative — the integrity core)
- SRC052-S007: 4. Score structure (configurable architecture)
- SRC052-S008: 5. Confidence & probation
- SRC052-S009: 6. Live weight composition
- SRC052-S010: 7. Runs: schedule, timezone, run_now
- SRC052-S011: 8. Overrides (governance)
- SRC052-S012: 9. Authorization / Errors
- SRC052-S013: 10. Observability
- SRC052-S014: 11. Edge cases
- SRC052-S015: 12. Tests / acceptance criteria
- SRC052-S016: 13. Open decisions
- SRC052-S017: 14. Dependencies / implementation notes

## security/13

[Full source guide](../../reference/source-guides/security-13.md)

- SRC135-S001: Document preamble and metadata
- SRC135-S002: SECURITY 13 — DEFAULT ROLE TEMPLATES
- SRC135-S003: The SaaS-provided role templates: permission matrix, separation-of-duties rules, and the activation gate
- SRC135-S004: 1. Purpose
- SRC135-S005: 2. Scope / Non-goals
- SRC135-S006: 3. Templates (Spec §5.2)
- SRC135-S007: 4. Matrix (normative interim default)
- SRC135-S008: 5. Separation of duties (normative)
- SRC135-S009: 6. Tenant activation gate (normative)
- SRC135-S010: 7. Extension register completion (normative — supersedes the prose shorthand)
- SRC135-S011: 8. Authorization / Errors / Audit
- SRC135-S012: 9. Tests / acceptance criteria
- SRC135-S013: 10. Open decisions
- SRC135-S014: 11. Dependencies
- SRC135-S015: 12. Extension template matrix (CHG-0007; canonical meanings → security/03 §14)
- SRC135-S016: 12.1 Statement replacement role mapping

## domains/10

[Full source guide](../../reference/source-guides/domains-10.md)

- SRC048-S001: Document preamble and metadata
- SRC048-S002: DOMAINS 10 — WITHDRAWALS
- SRC048-S003: Full engineering design of the withdrawal lifecycle, including FROZEN_FOR_REVIEW
- SRC048-S004: 1. Purpose
- SRC048-S005: 2. Scope / Non-goals
- SRC048-S006: 3. Definitions
- SRC048-S007: 4. Architecture — the three money truths
- SRC048-S008: 5. State machine (normative)
- SRC048-S009: 6. Transition catalog
- SRC048-S010: 6.1 `CREATED → HOLD_PENDING → PLAYER_BALANCE_HELD | HOLD_FAILED`
- SRC048-S011: 6.2 `PLAYER_BALANCE_HELD → AGENT_ASSIGNED`
- SRC048-S012: 6.3 `AGENT_ASSIGNED → PROCESSING`
- SRC048-S013: 6.4 Redirect from `AGENT_ASSIGNED` / `PROCESSING`
- SRC048-S014: 6.5 Cancel from `AGENT_ASSIGNED` / `PROCESSING` (CANCEL-type reason)
- SRC048-S015: 6.6 `PROCESSING → PAYOUT_CLAIMED`
- SRC048-S016: 6.7 `PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → CONFIRMED | RECOVERY_PENDING`
- SRC048-S017: 6.8 Freeze and staff exits
- SRC048-S018: 7. The §16.16 unpaid-confirmation guard (PROCESSING cancel/redirect)
- SRC048-S019: 8. FROZEN_FOR_REVIEW — normative regime
- SRC048-S020: 8.1 Entry
- SRC048-S021: 8.2 During freeze (all normative)
- SRC048-S022: 8.3 Exit 1 — VERIFIED PAID
- SRC048-S023: 8.4 Exit 2 — VERIFIED UNPAID → REDIRECT
- SRC048-S024: 8.5 Exit 3 — VERIFIED UNPAID → CANCEL
- SRC048-S025: 8.6 No fourth exit
- SRC048-S026: 8.7 Wrong-verdict risk
- SRC048-S027: 9. Cross-cutting rules
- SRC048-S028: 9.1 Payout destination immutability
- SRC048-S029: 9.2 Name/account matching
- SRC048-S030: 9.3 Double-payout prevention (defense stack)
- SRC048-S031: 9.4 Float relationship
- SRC048-S032: 9.5 Performance attribution anchors
- SRC048-S033: 10. Authorization
- SRC048-S034: 11. Errors (catalog refs → `api/09`)
- SRC048-S035: 12. Concurrency & idempotency
- SRC048-S036: 13. Audit & observability
- SRC048-S037: 14. Edge cases (spec-anchored)
- SRC048-S038: 15. Failure modes
- SRC048-S039: 16. Tests (binding)
- SRC048-S040: 17. Acceptance criteria
- SRC048-S041: 18. Open decisions
- SRC048-S042: 19. Dependencies
- SRC048-S043: 20. Implementation notes
- SRC048-S044: 12A. Hold horizon & post-payout exception (external audit P0-004 — accepted corrections)

## domains/07

[Full source guide](../../reference/source-guides/domains-07.md)

- SRC045-S001: Document preamble and metadata
- SRC045-S002: DOMAINS 07 — DEPOSITS
- SRC045-S003: Full engineering design of the player deposit lifecycle
- SRC045-S004: 1. Purpose
- SRC045-S005: 2. Scope / Non-goals
- SRC045-S006: 3. Definitions
- SRC045-S007: 4. State machine (normative)
- SRC045-S008: 5. Transition catalog
- SRC045-S009: 5.1 `→ CREATED`
- SRC045-S010: 5.2 `CREATED → AGENT_ASSIGNED (→ AWAITING_PAYMENT)` — Flow 1
- SRC045-S011: 5.3 `AWAITING_PAYMENT → EXPIRED` — expiry worker
- SRC045-S012: 5.4 `AWAITING_PAYMENT → PAYMENT_SUBMITTED`
- SRC045-S013: 5.5 `PAYMENT_SUBMITTED → PROVIDER_CREDIT_PENDING → …` — confirmation (Flows 2–4)
- SRC045-S014: 5.6 `PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND` — Flow 6
- SRC045-S015: 6. PSP-callback-mode deposits (capability-gated variant)
- SRC045-S016: 7. Resolve-on-behalf (staff)
- SRC045-S017: 8. Cross-cutting rules
- SRC045-S018: 9. Authorization
- SRC045-S019: 10. Errors
- SRC045-S020: 11. Concurrency & idempotency
- SRC045-S021: 12. Audit & observability
- SRC045-S022: 13. Edge cases (spec-anchored)
- SRC045-S023: 14. Failure modes
- SRC045-S024: 15. Tests
- SRC045-S025: 16. Acceptance criteria
- SRC045-S026: 17. Open decisions
- SRC045-S027: 18. Dependencies
- SRC045-S028: 19. Implementation notes
- SRC045-S029: Addendum (audit P1-004/DEC-006) — FAILED_PROVIDER reachability and disposition

## backend/06

[Full source guide](../../reference/source-guides/backend-06.md)

- SRC022-S001: Document preamble and metadata
- SRC022-S002: BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES
- SRC022-S003: Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats
- SRC022-S004: 1. Purpose
- SRC022-S005: 2. Scope / Non-goals
- SRC022-S006: 3. Runtime model
- SRC022-S007: 4. Singleton and overlap guarantees
- SRC022-S008: 5. Tenant iteration pattern
- SRC022-S009: 6. Timezone-aware schedules
- SRC022-S010: 7. Missed-run and catch-up semantics
- SRC022-S011: 8. Heartbeats and watchdogs
- SRC022-S012: 9. Per-task design template (normative)
- SRC022-S013: 10. Interaction rules with financial state
- SRC022-S014: 11. Tests / acceptance criteria
- SRC022-S015: 12. Open decisions
- SRC022-S016: 13. Dependencies / implementation notes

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

## operations/02

[Full source guide](../../reference/source-guides/operations-02.md)

- SRC101-S001: Document preamble and metadata
- SRC101-S002: OPERATIONS 02 — HEALTH CENTER
- SRC101-S003: The operational health product: panels, thresholds, escalation, and the two audiences
- SRC101-S004: 1. Purpose
- SRC101-S005: 2. Tenant Health Center panels (normative content)
- SRC101-S006: 3. SaaS/platform Health Center
- SRC101-S007: 4. Threshold governance
- SRC101-S008: 5. Acceptance criteria
- SRC101-S009: 6. Dependencies
- SRC101-S010: Addendum (CHG-0005) — panels added by release 1.5.0
- SRC101-S011: 7. Release-2.0 panel and metric governance (CHG-0007)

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
