# E12 source list — Ranking, confidence, overrides and routing weight

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/11

[Full source guide](../../reference/source-guides/domains-11.md)

- SRC049-S001: Document preamble and metadata
- SRC049-S002: DOMAINS 11 — WITHDRAWAL REASON ENGINE
- SRC049-S003: Tenant-configurable cancellation/redirect reasons: model, versioning, protection, handshake, analytics
- SRC049-S004: 1. Purpose
- SRC049-S005: 2. Scope / Non-goals
- SRC049-S006: 3. Definitions
- SRC049-S007: 4. Lifecycle rules (normative)
- SRC049-S008: 5. Provisioning
- SRC049-S009: 6. The submission handshake (normative)
- SRC049-S010: 7. SaaS-protected reasons (normative set)
- SRC049-S011: 8. Snapshots and consumption
- SRC049-S012: 9. Cherry-picking detection without historical reclassification
- SRC049-S013: 10. Authorization
- SRC049-S014: 11. Errors
- SRC049-S015: 12. Concurrency & idempotency
- SRC049-S016: 13. Audit & observability
- SRC049-S017: 14. Edge cases
- SRC049-S018: 15. Failure modes
- SRC049-S019: 16. Tests
- SRC049-S020: 17. Acceptance criteria
- SRC049-S021: 18. Open decisions
- SRC049-S022: 19. Dependencies
- SRC049-S023: 20. Implementation notes
- SRC049-S024: Addendum (R-005) — protected system reason `HOLD_HORIZON_SYSTEM`
- SRC049-S025: Addendum (CHG-0005) — protected system reasons `PLAYER_CANCELLED_SYSTEM` and `PROVIDER_HOLD_REVOKED_SYSTEM`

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

## domains/09

[Full source guide](../../reference/source-guides/domains-09.md)

- SRC047-S001: Document preamble and metadata
- SRC047-S002: DOMAINS 09 — MANUAL DEPOSITS
- SRC047-S003: Agent-initiated player credits for verified corrections, outside the routed flow
- SRC047-S004: 1. Purpose
- SRC047-S005: 2. Scope / Non-goals
- SRC047-S006: 3. Definitions
- SRC047-S007: 4. Lifecycle (normative)
- SRC047-S008: 5. Creation inputs & validation
- SRC047-S009: 6. Financial semantics
- SRC047-S010: 7. Late-payment recovery pattern (primary use case)
- SRC047-S011: 8. Structural performance exclusion (normative)
- SRC047-S012: 9. Fraud posture (signal set)
- SRC047-S013: 10. Authorization
- SRC047-S014: 11. Errors
- SRC047-S015: 12. Concurrency & idempotency
- SRC047-S016: 13. Audit & observability
- SRC047-S017: 14. Edge cases
- SRC047-S018: 15. Failure modes
- SRC047-S019: 16. Tests
- SRC047-S020: 17. Acceptance criteria
- SRC047-S021: 18. Open decisions
- SRC047-S022: 19. Dependencies / implementation notes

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

## domains/29

[Full source guide](../../reference/source-guides/domains-29.md)

- SRC067-S001: Document preamble and metadata
- SRC067-S002: DOMAINS 29 — AGENT FUNDING REQUESTS
- SRC067-S003: Features `agent_topup_requests` and `agent_cashout_requests`: letting an agent ask for float in-platform, while the money still moves only by finance's hand
- SRC067-S004: 1. Purpose
- SRC067-S005: 2. Scope / Non-goals
- SRC067-S006: 3. The request (normative)
- SRC067-S007: 4. Lifecycle (normative)
- SRC067-S008: 5. Approval executes the ledger flow (normative — the one money rule)
- SRC067-S009: 6. Proof integrity (normative)
- SRC067-S010: 7. Surfaces
- SRC067-S011: 8. Reporting
- SRC067-S012: 9. Toggle semantics (`domains/28 §5`)
- SRC067-S013: 10. Authorization / Errors / Audit
- SRC067-S014: 11. Adversarial
- SRC067-S015: 12. Tests / acceptance criteria
- SRC067-S016: 13. Open decisions
- SRC067-S017: 14. Dependencies
- SRC067-S018: 15. Approval-state compatibility and optional proof (CHG-0007)

## database/02

[Full source guide](../../reference/source-guides/database-02.md)

- SRC029-S001: Document preamble and metadata
- SRC029-S002: DATABASE 02 — FULL DATABASE SCHEMA
- SRC029-S003: Physical PostgreSQL design for all platform entities
- SRC029-S004: 1. Purpose
- SRC029-S005: 2. Scope / Non-goals
- SRC029-S006: 3. Global conventions
- SRC029-S007: 4. Entity inventory by domain
- SRC029-S008: 4.1 Platform / Tenant
- SRC029-S009: 4.2 Authorization / Identity
- SRC029-S010: 4.3 Player
- SRC029-S011: 4.4 Agent
- SRC029-S012: 4.5 Finance (full detail in `database/03`)
- SRC029-S013: 4.6 Deposit
- SRC029-S014: 4.7 Withdrawal
- SRC029-S015: 4.8 Provider integration
- SRC029-S016: 4.9 Iframe / checkout
- SRC029-S017: 4.10 Risk / audit / events
- SRC029-S018: 5. Full DDL — key tables
- SRC029-S019: 5.1 `tenants`
- SRC029-S020: 5.2 `agents`
- SRC029-S021: 5.3 `tenant_withdrawal_reasons`
- SRC029-S022: 5.4 `agent_payment_accounts` + versions
- SRC029-S023: 5.5 `deposit_requests`
- SRC029-S024: 5.6 `manual_deposits`
- SRC029-S025: 5.7 `withdrawal_requests`
- SRC029-S026: 5.8 `withdrawal_assignments`
- SRC029-S027: 5.9 `provider_operations`
- SRC029-S028: 5.10 `inbound_provider_callbacks` (inbox / replay shield)
- SRC029-S029: 5.11 `idempotency_records` + `provider_intents`
- SRC029-S030: 5.12 `checkout_sessions`
- SRC029-S031: 5.13 `dual_approval_requests`
- SRC029-S032: 5.14 `audit_events`, `transaction_state_events`, `outbox_messages`
- SRC029-S033: 5.15 Feature toggles (`feature_catalog`, `platform_feature_boundaries`, `tenant_features`, `tenant_features_history`, `agent_feature_allowances`) — CHG-0005
- SRC029-S034: 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10)
- SRC029-S035: 5.17 Debt resolution (owners: domains/30, database/03)
- SRC029-S036: 5.18 Parent/sub-agent transfers (owner domains/31)
- SRC029-S037: 5.19 Report admission, durable captures and statement revisions (owner domains/20)
- SRC029-S038: 5.20 Durable player and on-behalf cap consumption (owner domains/24)
- SRC029-S039: 6. Column-spec summaries for ● tables
- SRC029-S040: 7. Index strategy summary
- SRC029-S041: 8. Retention & partitioning register
- SRC029-S042: 9. Authorization at the database layer
- SRC029-S043: 10. Constraint catalog (master prompt §12) — where each rule is enforced
- SRC029-S044: 10.1 DB-enforced (constraint/unique/check/trigger)
- SRC029-S045: 10.2 Application-enforced (SQL alone impractical) — with compensating detection
- SRC029-S046: 11. Edge cases / failure modes
- SRC029-S047: 12. Tests / acceptance criteria
- SRC029-S048: 13. Open decisions
- SRC029-S049: 14. Dependencies / implementation notes
- SRC029-S050: Addendum (R-005) — typed tenant settings added by the audit corrections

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

## 98

[Full source guide](../../reference/source-guides/98.md)

- SRC005-S001: Document preamble and metadata
- SRC005-S002: 98 — OPEN DECISION REGISTER
- SRC005-S003: Every intentionally undecided business item, its owner-facing framing, interim default, and blast radius
- SRC005-S004: 1. How to use this register
- SRC005-S005: 2. Spec §50 items
- SRC005-S006: D-50.1 — Maximum total active payment accounts default
- SRC005-S007: D-50.2 — Parent → direct sub-agent float transfer
- SRC005-S008: D-50.3 — Commission destination
- SRC005-S009: D-50.4 — Withdrawal payout destination default source
- SRC005-S010: D-50.5 — Payment-account approval SaaS default
- SRC005-S011: D-50.6 — Deposit proof upload default
- SRC005-S012: D-50.7 — Agent MFA
- SRC005-S013: D-50.8 — Retention durations per legal/data class
- SRC005-S014: D-50.9 — Dual-control threshold for large top-up/deduction
- SRC005-S015: D-50.10 — Paydrom generic PSP connector behavior
- SRC005-S016: D-50.11 — Account-name matching evidence source
- SRC005-S017: 3. Spec §50.1 items (V4 remaining)
- SRC005-S018: D-50.1.1 — PendingReversal recourse and loss ownership
- SRC005-S019: D-50.1.2 — Blocked-agent PAYOUT_CLAIMED commercial default
- SRC005-S020: D-50.1.3 — Resolve-on-behalf caps
- SRC005-S021: D-50.1.4 — `ranking.run_now` vs overrides
- SRC005-S022: D-50.1.5 — Redirect handover visibility
- SRC005-S023: D-50.1.6 — DEBIT_AND_REFUND without cancellation: exception governance
- SRC005-S024: 4. Library-introduced items (not in Spec §50)
- SRC005-S025: D-L1 — RPO/RTO commitments
- SRC005-S026: D-L2 — Hypercare parameters
- SRC005-S027: 5. Cross-reference obligations
- SRC005-S028: 6. Status summary
- SRC005-S029: 7. Audit-added decisions (external adversarial audit, 2026-08-26 — DEC-001…DEC-013)
- SRC005-S030: 8. Library-introduced interpretations promoted to register rows (audit P1-009 — D-L3…D-L12)
- SRC005-S031: 9. Release 1.5.0 additions (CHG-0005 — gap batch A/B, feature toggles, items 10/11)
- SRC005-S032: 10. Release 2.0 decisions (CHG-0007)
- SRC005-S033: 11. DEC-024 implementation clarification (CHG-0008; RW-001)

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

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification
- SRC080-S004: 1. Purpose
- SRC080-S005: 2. Sequencing principles
- SRC080-S006: 3. Epic map (overview)
- SRC080-S007: 4. Epics in detail
- SRC080-S008: E0 — Foundation & CI skeleton
- SRC080-S009: E1 — Tenancy & TenantContext
- SRC080-S010: E2 — Identity, IAM/RBAC, dual approval
- SRC080-S011: E3 — Digital Float Ledger core
- SRC080-S012: E4 — Agents, hierarchy, payment accounts
- SRC080-S013: E5 — Provider abstraction, FakeProvider, idempotency & journal
- SRC080-S014: E6 — Deposits
- SRC080-S015: E7 — Withdrawals
- SRC080-S016: E8 — Manual Deposits
- SRC080-S017: E9 — Iframe checkout
- SRC080-S018: E10 — Routing & Presence
- SRC080-S019: E11 — Realtime, notifications, Manual Refresh, Telegram
- SRC080-S020: E12 — Ranking
- SRC080-S021: E13 — Fraud & Risk Center
- SRC080-S022: E14 — Reporting, Support Lookup, Closing
- SRC080-S023: E15 — Reconciliation, Health Center, Emergency Controls
- SRC080-S024: E16 — Hardening
- SRC080-S025: E17 — Real provider adapters & certification [Paydrom-gated]
- SRC080-S026: E18 — Production readiness & go-live
- SRC080-S027: 5. Cross-epic tracks (continuous)
- SRC080-S028: 6. Suggested team allocation
- SRC080-S029: 7. Open decisions affecting the roadmap
- SRC080-S030: 8. Acceptance criteria for this roadmap
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007)
- SRC080-S033: Release-2.1 review follow-up (CHG-0008)

## domains/15

[Full source guide](../../reference/source-guides/domains-15.md)

- SRC053-S001: Document preamble and metadata
- SRC053-S002: DOMAINS 15 — FRAUD & RISK
- SRC053-S003: Signal architecture, the signal catalog, case workflow, and the automatic-action boundary
- SRC053-S004: 1. Purpose
- SRC053-S005: 2. Pipeline architecture
- SRC053-S006: 3. Signal catalog
- SRC053-S007: 4. Automatic-action policy (normative)
- SRC053-S008: 5. Case workflow
- SRC053-S009: 6. Authorization / Observability / Tests
- SRC053-S010: 7. Dependencies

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
