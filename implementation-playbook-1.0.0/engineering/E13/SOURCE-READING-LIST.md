# E13 source list — Fraud, risk and governed debt resolution

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/06

[Full source guide](../../reference/source-guides/domains-06.md)

- SRC044-S001: Document preamble and metadata
- SRC044-S002: DOMAINS 06 — PENDING REVERSALS
- SRC044-S003: Deferred full-amount reversal obligations under the no-negative-float invariant
- SRC044-S004: 1. Purpose
- SRC044-S005: 2. Scope / Non-goals
- SRC044-S006: 3. Definitions
- SRC044-S007: 4. Why this design (decision record)
- SRC044-S008: 5. Creation
- SRC044-S009: 6. Evaluation (auto-posting)
- SRC044-S010: 7. Starvation, aging, recourse
- SRC044-S011: 8. Staff surfaces
- SRC044-S012: 9. Authorization
- SRC044-S013: 10. Errors
- SRC044-S014: 11. Concurrency & idempotency
- SRC044-S015: 12. Audit & observability
- SRC044-S016: 13. Edge cases
- SRC044-S017: 14. Failure modes
- SRC044-S018: 15. Tests
- SRC044-S019: 16. Acceptance criteria
- SRC044-S020: 17. Open decisions
- SRC044-S021: 18. Dependencies
- SRC044-S022: 19. Implementation notes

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

## database/09

[Full source guide](../../reference/source-guides/database-09.md)

- SRC036-S001: Document preamble and metadata
- SRC036-S002: DATABASE 09 — AUDIT, FRAUD & REPORTING SCHEMA
- SRC036-S003: Audit events, transaction state events, outbox, fraud rules/signals/flags, player refs + PII vault, and reporting read-model discipline
- SRC036-S004: 1. Purpose
- SRC036-S005: 2. Scope / Non-goals
- SRC036-S006: 3. `audit_events` — usage discipline
- SRC036-S007: 4. `transaction_state_events` — the timeline
- SRC036-S008: 5. `outbox_messages` — usage discipline
- SRC036-S009: 6. Fraud tables
- SRC036-S010: 7. Player refs & PII vault
- SRC036-S011: 8. `notification_deliveries`
- SRC036-S012: 9. Reporting read-model discipline (schema-level rules)
- SRC036-S013: 10. Query paths and indexes
- SRC036-S014: 11. Authorization
- SRC036-S015: 12. Concurrency
- SRC036-S016: 13. Observability
- SRC036-S017: 14. Edge cases / failure modes
- SRC036-S018: 15. Tests / acceptance criteria
- SRC036-S019: 16. Open decisions
- SRC036-S020: 17. Dependencies / implementation notes
- SRC036-S021: 18. Reporting captures, revision notices and debt evidence (CHG-0007)

## operations/10

[Full source guide](../../reference/source-guides/operations-10.md)

- SRC109-S001: Document preamble and metadata
- SRC109-S002: OPERATIONS 10 — PENDING REVERSAL RUNBOOK
- SRC109-S003: Creating, monitoring, and releasing PendingReversal obligations
- SRC109-S004: Debt write-off and later recovery procedure (CHG-0007)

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

## domains/08

[Full source guide](../../reference/source-guides/domains-08.md)

- SRC046-S001: Document preamble and metadata
- SRC046-S002: DOMAINS 08 — CUSTOMIZED DEPOSITS
- SRC046-S003: Confirming a different amount than requested: downward and upward semantics
- SRC046-S004: 1. Purpose
- SRC046-S005: 2. Scope / Non-goals
- SRC046-S006: 3. Definitions
- SRC046-S007: 4. Rules (normative)
- SRC046-S008: 5. Player experience
- SRC046-S009: 6. Limits & eligibility interactions
- SRC046-S010: 7. Fraud surface (signal set owned here; computation in `domains/15`)
- SRC046-S011: 8. Reporting & KPI treatment (normative)
- SRC046-S012: 9. Authorization / Errors / Concurrency
- SRC046-S013: 10. Audit & observability
- SRC046-S014: 11. Edge cases
- SRC046-S015: 12. Tests
- SRC046-S016: 13. Acceptance criteria
- SRC046-S017: 14. Open decisions
- SRC046-S018: 15. Dependencies / implementation notes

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

## domains/21

[Full source guide](../../reference/source-guides/domains-21.md)

- SRC059-S001: Document preamble and metadata
- SRC059-S002: DOMAINS 21 — AUDIT
- SRC059-S003: The audit event model: what must be recorded, immutability, security events, retention, and access
- SRC059-S004: 1. Purpose
- SRC059-S005: 2. Event model
- SRC059-S006: 3. Mandatory-audit inventory (normative)
- SRC059-S007: 4. Immutability & self-protection
- SRC059-S008: 5. Retention & access
- SRC059-S009: 6. Correlation & forensics
- SRC059-S010: 7. Observability / Tests
- SRC059-S011: 8. Dependencies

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

## database/03

[Full source guide](../../reference/source-guides/database-03.md)

- SRC030-S001: Document preamble and metadata
- SRC030-S002: DATABASE 03 — FINANCIAL LEDGER SCHEMA
- SRC030-S003: Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry
- SRC030-S004: 1. Purpose
- SRC030-S005: 2. Scope / Non-goals
- SRC030-S006: 3. `agent_float_accounts`
- SRC030-S007: 4. `agent_float_ledger_entries`
- SRC030-S008: 4.1 Immutability enforcement
- SRC030-S009: 5. `routing_exposures` and `float_holds`
- SRC030-S010: 6. `pending_reversals`
- SRC030-S011: 7. `external_transaction_refs` (unified registry)
- SRC030-S012: 8. Concurrency posture summary
- SRC030-S013: 9. Observability
- SRC030-S014: 10. Tests / acceptance criteria
- SRC030-S015: 11. Open decisions
- SRC030-S016: 12. Dependencies / implementation notes
- SRC030-S017: 12A. External-reference registry outcome transitions (MR-017)
- SRC030-S018: Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0
- SRC030-S019: 12B. Transfer and debt integrity extensions (CHG-0007)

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

## domains/26

[Full source guide](../../reference/source-guides/domains-26.md)

- SRC064-S001: Document preamble and metadata
- SRC064-S002: DOMAINS 26 — TENANT FLOAT CONTROL TOTALS AND CLOSING
- SRC064-S003: The identity that ties every agent ledger to the tenant's own books — as a projection, not a second ledger
- SRC064-S004: 1. Purpose
- SRC064-S005: 2. Scope / Non-goals
- SRC064-S006: 3. The control identity (normative)
- SRC064-S007: 4. Closing statement (Spec §34.4, §23.2)
- SRC064-S008: 5. Projection (read model — `domains/20 §4` discipline)
- SRC064-S009: 6. Reconciliation (`operations/03 §2` — new row "Tenant control totals", nightly + on demand)
- SRC064-S010: 7. Surfaces
- SRC064-S011: 8. Errors / Observability
- SRC064-S012: 9. Edge cases
- SRC064-S013: 10. Tests / acceptance criteria
- SRC064-S014: 11. Open decisions
- SRC064-S015: 12. Dependencies
- SRC064-S016: 13. Bounded daily capture and period assembly (CHG-0008; RW-001)

## domains/17

[Full source guide](../../reference/source-guides/domains-17.md)

- SRC055-S001: Document preamble and metadata
- SRC055-S002: DOMAINS 17 — REALTIME + NOTIFICATIONS
- SRC055-S003: Server-side realtime synchronization and the notification pipeline
- SRC055-S004: 1. Purpose
- SRC055-S005: 2. Authority & flow (normative)
- SRC055-S006: 3. Event envelope (normative)
- SRC055-S007: 4. Channels & authorization (normative)
- SRC055-S008: 5. Delivery semantics contract (what clients must assume)
- SRC055-S009: 6. Reconnect / reconciliation protocol (normative contract)
- SRC055-S010: 7. Notification pipeline
- SRC055-S011: 8. Failure modes
- SRC055-S012: 9. Observability
- SRC055-S013: 10. Tests / acceptance criteria
- SRC055-S014: 11. Dependencies / implementation notes
- SRC055-S015: 12. Release 2.0 event registry and audience rules
