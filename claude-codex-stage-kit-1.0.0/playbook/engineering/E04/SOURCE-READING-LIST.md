# E4 source list — Agents, hierarchy and versioned payment accounts

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/03

[Full source guide](../../reference/source-guides/domains-03.md)

- SRC041-S001: Document preamble and metadata
- SRC041-S002: DOMAINS 03 — AGENT HIERARCHY
- SRC041-S003: Parent/sub-agent structure: reporting lineage without permission or money inheritance
- SRC041-S004: 1. Purpose
- SRC041-S005: 2. Semantics (normative)
- SRC041-S006: 3. Structure rules
- SRC041-S007: 4. Historical fidelity (normative)
- SRC041-S008: 5. Authorization / Errors
- SRC041-S009: 6. Concurrency
- SRC041-S010: 7. Observability / Tests
- SRC041-S011: 8. Open decisions
- SRC041-S012: 9. Dependencies / implementation notes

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

## database/06

[Full source guide](../../reference/source-guides/database-06.md)

- SRC033-S001: Document preamble and metadata
- SRC033-S002: DATABASE 06 — AGENT SCHEMA
- SRC033-S003: Agent table group: lifecycle, hierarchy, payment accounts/versions, Telegram, presence aggregates, ranking rows
- SRC033-S004: 1. Purpose
- SRC033-S005: 2. Scope / Non-goals
- SRC033-S006: 3. `agents`
- SRC033-S007: 4. Hierarchy tables
- SRC033-S008: 5. `agent_limit_overrides`
- SRC033-S009: 6. `agent_presence_aggregates`
- SRC033-S010: 7. Payment accounts
- SRC033-S011: 8. Telegram connections
- SRC033-S012: 9. Ranking rows
- SRC033-S013: 10. Query paths and indexes
- SRC033-S014: 11. Authorization
- SRC033-S015: 12. Concurrency
- SRC033-S016: 13. Audit & observability
- SRC033-S017: 14. Edge cases / failure modes
- SRC033-S018: 15. Tests / acceptance criteria
- SRC033-S019: 16. Open decisions
- SRC033-S020: 17. Dependencies / implementation notes
- SRC033-S021: 18. Transfer relationship and policy snapshot contract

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

## backend/08

[Full source guide](../../reference/source-guides/backend-08.md)

- SRC024-S001: Document preamble and metadata
- SRC024-S002: BACKEND 08 — AUTHENTICATION & AUTHORIZATION
- SRC024-S003: Identity mechanics per realm: guards, sessions, MFA, credentials, and the authz wiring
- SRC024-S004: 1. Purpose
- SRC024-S005: 2. Realms & guards
- SRC024-S006: 3. Password & credential policy
- SRC024-S007: 4. Sessions
- SRC024-S008: 5. MFA
- SRC024-S009: 6. Machine credentials (provider API)
- SRC024-S010: 7. Authorization wiring
- SRC024-S011: 8. Errors
- SRC024-S012: 9. Observability
- SRC024-S013: 10. Edge cases / failure modes
- SRC024-S014: 11. Tests / acceptance criteria
- SRC024-S015: 12. Dependencies / implementation notes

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

## frontend/02

[Full source guide](../../reference/source-guides/frontend-02.md)

- SRC071-S001: Document preamble and metadata
- SRC071-S002: FRONTEND 02 — AGENT PORTAL UX
- SRC071-S003: Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs
- SRC071-S004: 1. Purpose
- SRC071-S005: 2. Global chrome
- SRC071-S006: 3. Screen inventory
- SRC071-S007: 4. Deposit Details (normative contract)
- SRC071-S008: 5. Withdrawal Details (normative contract)
- SRC071-S009: 6. Manual Deposit wizard (normative contract)
- SRC071-S010: 6A. Funding requests and release-1.5.0 rules (CHG-0005)
- SRC071-S011: 7. Responsive & PWA notes
- SRC071-S012: 8. Empty/loading/error states
- SRC071-S013: 9. Security notes
- SRC071-S014: 10. Tests / acceptance criteria
- SRC071-S015: 11. Dependencies
- SRC071-S016: 6B. Parent-to-sub-agent float transfers (CHG-0007)
- SRC071-S017: 6C. Day limits and statements (CHG-0007)

## frontend/03

[Full source guide](../../reference/source-guides/frontend-03.md)

- SRC072-S001: Document preamble and metadata
- SRC072-S002: FRONTEND 03 — TENANT BACKOFFICE UX
- SRC072-S003: The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces
- SRC072-S004: 1. Purpose
- SRC072-S005: 2. Global chrome
- SRC072-S006: 3. Page catalog
- SRC072-S007: 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts)
- SRC072-S008: 5. Resolve-on-behalf dialogs
- SRC072-S009: 6. Cross-cutting staff UX rules
- SRC072-S010: 7. Tests / acceptance criteria
- SRC072-S011: 8. Dependencies
- SRC072-S012: 6A. Final statements, corrections and limits (CHG-0007)
- SRC072-S013: 6B. Debt Write-offs workbench (CHG-0007)
- SRC072-S014: 6C. Float Transfers workbench (CHG-0007)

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
