# E8 source list — Manual deposits, funding requests and direct-child float transfers

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/28

[Full source guide](../../reference/source-guides/domains-28.md)

- SRC066-S001: Document preamble and metadata
- SRC066-S002: DOMAINS 28 — TENANT FEATURE TOGGLES
- SRC066-S003: The feature catalog, the boundary→default→tenant→allowance model, and entry-gating semantics
- SRC066-S004: 1. Purpose
- SRC066-S005: 2. Scope / Non-goals
- SRC066-S006: 3. Feature catalog (closed list — `TEXT + CHECK`, never native ENUM)
- SRC066-S007: 4. Resolution model (normative — mirrors `security/03 §2`)
- SRC066-S008: 5. Gating semantics (normative)
- SRC066-S009: 6. Governance
- SRC066-S010: 7. Schema (`database/02 §5.15`, EXPAND)
- SRC066-S011: 8. Errors / Observability
- SRC066-S012: 9. Tests / acceptance criteria
- SRC066-S013: 10. Open decisions
- SRC066-S014: 11. Dependencies
- SRC066-S015: 12. Transfer gating and debt-policy separation (CHG-0007)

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

## domains/19

[Full source guide](../../reference/source-guides/domains-19.md)

- SRC057-S001: Document preamble and metadata
- SRC057-S002: DOMAINS 19 — PROVIDER INTEGRATIONS
- SRC057-S003: The provider abstraction: adapter contract, capability matrix, operation journal, ambiguity handling, certification
- SRC057-S004: 1. Purpose
- SRC057-S005: 2. Scope / Non-goals
- SRC057-S006: 3. Adapter contract (normative interface)
- SRC057-S007: 4. ProviderOperation journal lifecycle
- SRC057-S008: 5. Capability matrix (normative gating)
- SRC057-S009: 6. Ambiguity recovery & conflict policy (normative)
- SRC057-S010: 7. Environments & configuration
- SRC057-S011: 8. Observability
- SRC057-S012: 9. Adapter certification (normative checklist)
- SRC057-S013: 10. Errors
- SRC057-S014: 11. Tests / acceptance criteria
- SRC057-S015: 12. Open decisions
- SRC057-S016: 13. Dependencies / implementation notes

## backend/09

[Full source guide](../../reference/source-guides/backend-09.md)

- SRC025-S001: Document preamble and metadata
- SRC025-S002: BACKEND 09 — FILE STORAGE
- SRC025-S003: Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay
- SRC025-S004: 1. Purpose
- SRC025-S005: 2. Scope / Non-goals
- SRC025-S006: 3. File classes
- SRC025-S007: 4. Key layout (normative)
- SRC025-S008: 5. Upload flow
- SRC025-S009: 6. Read flow
- SRC025-S010: 7. Retention, lifecycle, and erasure
- SRC025-S011: 8. Hygiene & failure modes
- SRC025-S012: 9. Authorization summary
- SRC025-S013: 10. Observability
- SRC025-S014: 11. Tests / acceptance criteria
- SRC025-S015: 12. Open decisions
- SRC025-S016: 13. Dependencies / implementation notes
- SRC025-S017: 14. Retained artifacts and evidence bindings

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

## domains/25

[Full source guide](../../reference/source-guides/domains-25.md)

- SRC063-S001: Document preamble and metadata
- SRC063-S002: DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS
- SRC063-S003: When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked
- SRC063-S004: 1. Purpose
- SRC063-S005: 2. Scope / Non-goals
- SRC063-S006: 3. Capabilities and inbox event classes
- SRC063-S007: 4. Deposits (routed and manual)
- SRC063-S008: 4.1 The deposit stays terminal
- SRC063-S009: 4.2 On event
- SRC063-S010: 4.3 Resolution (staff, dual-controlled)
- SRC063-S011: 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)`
- SRC063-S012: 4.5 Reporting and fraud
- SRC063-S013: 5. Withdrawals — hold revoked by the provider
- SRC063-S014: 6. Concurrency & idempotency
- SRC063-S015: 7. Adversarial
- SRC063-S016: 8. Tests / acceptance criteria
- SRC063-S017: 9. Open decisions
- SRC063-S018: 10. Dependencies

## database/07

[Full source guide](../../reference/source-guides/database-07.md)

- SRC034-S001: Document preamble and metadata
- SRC034-S002: DATABASE 07 — AUTHORIZATION SCHEMA
- SRC034-S003: Identity + IAM table group: users, permissions, roles, overrides, grant boundaries, dual approval, MFA re-auth, API credentials, sessions
- SRC034-S004: 1. Purpose
- SRC034-S005: 2. Scope / Non-goals
- SRC034-S006: 3. Identity tables
- SRC034-S007: 4. Permission structure tables
- SRC034-S008: 4.1 Resolver support contract
- SRC034-S009: 5. `dual_approval_requests` usage
- SRC034-S010: 6. `mfa_reauth_events`
- SRC034-S011: 7. `api_credentials`
- SRC034-S012: 8. Query paths and indexes
- SRC034-S013: 9. Authorization (about these tables themselves)
- SRC034-S014: 10. Concurrency
- SRC034-S015: 11. Audit & observability
- SRC034-S016: 12. Edge cases / failure modes
- SRC034-S017: 13. Tests / acceptance criteria
- SRC034-S018: 14. Open decisions
- SRC034-S019: 15. Dependencies / implementation notes
- SRC034-S020: 16. New approval bindings (CHG-0007)
- SRC034-S021: 17. Stable credential lineage for revisioned reconciliation
- SRC034-S022: 17.1 Additional approval action types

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

## domains/05

[Full source guide](../../reference/source-guides/domains-05.md)

- SRC043-S001: Document preamble and metadata
- SRC043-S002: DOMAINS 05 — DIGITAL FLOAT / LEDGER
- SRC043-S003: Business semantics of the agent float ledger and the four balance concepts
- SRC043-S004: 1. Purpose
- SRC043-S005: 2. Scope / Non-goals
- SRC043-S006: 3. Definitions — the four numbers (normative)
- SRC043-S007: 4. Prepaid model boundaries (locked decisions, restated for implementers)
- SRC043-S008: 5. Top-up operational flow (business wrapper around Flow 17)
- SRC043-S009: 6. Entry-type catalog (normative)
- SRC043-S010: 6.1 `DEPOSIT_DEBIT`
- SRC043-S011: 6.2 `WITHDRAWAL_CREDIT`
- SRC043-S012: 6.3 `MANUAL_DEPOSIT_DEBIT`
- SRC043-S013: 6.4 `ADMIN_TOPUP`
- SRC043-S014: 6.5 `ADMIN_DEDUCTION`
- SRC043-S015: 6.6 `COMMISSION_CREDIT`
- SRC043-S016: 6.7 `ADJUSTMENT_CREDIT` / `ADJUSTMENT_DEBIT`
- SRC043-S017: 6.8 `REVERSAL`
- SRC043-S018: 6.9 `WITHDRAWAL_EXCEPTION_CREDIT`
- SRC043-S019: 6.10 `TRANSFER_OUT` / `TRANSFER_IN` (CHG-0007)
- SRC043-S020: 7. Ledger reading rules (normative for all consumers)
- SRC043-S021: 8. Authorization summary
- SRC043-S022: 9. Errors
- SRC043-S023: 10. Concurrency & idempotency
- SRC043-S024: 11. Audit & observability
- SRC043-S025: 12. Edge cases
- SRC043-S026: 13. Failure modes
- SRC043-S027: 14. Tests
- SRC043-S028: 15. Acceptance criteria
- SRC043-S029: 16. Open decisions
- SRC043-S030: 17. Dependencies / implementation notes

## api/08

[Full source guide](../../reference/source-guides/api-08.md)

- SRC014-S001: Document preamble and metadata
- SRC014-S002: API 08 — IDEMPOTENCY STANDARD
- SRC014-S003: The two kinds of idempotency and where each is mandatory
- SRC014-S004: 1. Purpose
- SRC014-S005: 2. The two kinds (normative — never conflate)
- SRC014-S006: 3. Key requirements per surface/endpoint family
- SRC014-S007: 4. Semantics (normative behavior table)
- SRC014-S008: 5. Interaction with CAS guards
- SRC014-S009: 6. Provider-side (outbound) key policy
- SRC014-S010: 7. Credential rotation semantics
- SRC014-S011: 8. Retention & purge
- SRC014-S012: 9. Errors
- SRC014-S013: 10. Observability
- SRC014-S014: 11. Tests / acceptance criteria
- SRC014-S015: 12. Dependencies / implementation notes
- SRC014-S016: 12.1 Transfer, write-off and later-recovery contracts (CHG-0007)
- SRC014-S017: Addendum (audit P0-003/R-003) — staff/batch Kind-2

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
