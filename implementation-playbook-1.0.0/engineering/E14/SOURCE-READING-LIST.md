# E14 source list — Reports, statements, closing and support

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/22

[Full source guide](../../reference/source-guides/domains-22.md)

- SRC060-S001: Document preamble and metadata
- SRC060-S002: DOMAINS 22 — SUPPORT LOOKUP
- SRC060-S003: The unified investigation surface: search, immutable timelines, sensitive gating, and the dispute posture
- SRC060-S004: 1. Purpose
- SRC060-S005: 2. Capability (normative)
- SRC060-S006: 3. Sensitive gating
- SRC060-S007: 4. Dispute posture (normative, V1-locked)
- SRC060-S008: 5. Errors / Observability / Tests
- SRC060-S009: 6. Dependencies

## api/02

[Full source guide](../../reference/source-guides/api-02.md)

- SRC008-S001: Document preamble and metadata
- SRC008-S002: API 02 — PROVIDER PUBLIC API
- SRC008-S003: The machine surface for betting providers/tenant backends: sessions, status, and callback ingress
- SRC008-S004: 1. Purpose
- SRC008-S005: 2. Authentication
- SRC008-S006: 3. Endpoint catalog
- SRC008-S007: 4. Worked example — `POST /v1/checkout-sessions`
- SRC008-S008: 5. Status projection rules
- SRC008-S009: 6. Tests / acceptance criteria
- SRC008-S010: 7. Reconciliation feed — `GET /v2/transactions` (CHG-0007)
- SRC008-S011: 7.1 Basis and version boundary
- SRC008-S012: 7.2 Request, snapshot and row contract
- SRC008-S013: 7.3 Consumer loop
- SRC008-S014: 8. Daily statement — `GET /v2/statements/{YYYY-MM-DD}`
- SRC008-S015: 8.1 Exact response and totals
- SRC008-S016: 8.2 Closure, canonical contents and retention
- SRC008-S017: 8.3 Corrections and durable notices
- SRC008-S018: 8.4 Feature, scope and relationship to float control
- SRC008-S019: 9. Required acceptance evidence
- SRC008-S020: 10. Adversarial requirements
- SRC008-S021: 11. Open decisions
- SRC008-S022: 12. Dependencies

## api/03

[Full source guide](../../reference/source-guides/api-03.md)

- SRC009-S001: Document preamble and metadata
- SRC009-S002: API 03 — INTERNAL API
- SRC009-S003: The SaaS-admin surface and the ops/internal surface
- SRC009-S004: 1. Purpose
- SRC009-S005: 2. SaaS surface catalog (`/saas/v1/…`, auth:saas_user + permission per row)
- SRC009-S006: 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth)
- SRC009-S007: 4. Errors / rate limits
- SRC009-S008: 5. Tests / acceptance criteria
- SRC009-S009: 6. Dependencies
- SRC009-S010: 7. SaaS business metrics (CHG-0007)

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

## operations/03

[Full source guide](../../reference/source-guides/operations-03.md)

- SRC102-S001: Document preamble and metadata
- SRC102-S002: OPERATIONS 03 — RECONCILIATION
- SRC102-S003: The verification suites: mismatch classes, severity, repair policy
- SRC102-S004: 1. Principles (normative)
- SRC102-S005: 2. Suite inventory (cadence · checks · mismatch classes)
- SRC102-S006: 3. Mismatch taxonomy & severity
- SRC102-S007: 4. Repair policy (normative)
- SRC102-S008: 5. Acceptance criteria
- SRC102-S009: 6. Dependencies
- SRC102-S010: Addendum (P2-015) — provider-side reconciliation, stated explicitly
- SRC102-S011: Release-2.0 detector extensions (CHG-0007)
- SRC102-S012: 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001)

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

## docs-external/integration/01

[Full source guide](../../reference/source-guides/docs-external-integration-01.md)

- SRC143-S001: Complete schema or fixture

## docs-external/integration/fixtures/customization-exception-final-v2

[Full source guide](../../reference/source-guides/docs-external-integration-fixtures-customization-exception-final-v2.md)

- SRC150-S001: Complete schema or fixture

## docs-external/integration/fixtures/five-withdrawals-final-v2

[Full source guide](../../reference/source-guides/docs-external-integration-fixtures-five-withdrawals-final-v2.md)

- SRC151-S001: Complete schema or fixture

## docs-external/integration/fixtures/zero-activity-final-v2

[Full source guide](../../reference/source-guides/docs-external-integration-fixtures-zero-activity-final-v2.md)

- SRC152-S001: Complete schema or fixture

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

## api/10

[Full source guide](../../reference/source-guides/api-10.md)

- SRC016-S001: Document preamble and metadata
- SRC016-S002: API 10 — API VERSIONING
- SRC016-S003: Version strategy, compatibility rules, and deprecation lifecycle across the six surfaces
- SRC016-S004: 1. Purpose
- SRC016-S005: 2. Version scheme (normative)
- SRC016-S006: 3. Compatibility rules within a major (normative)
- SRC016-S007: 4. Client tolerance obligations (normative — the contract's other half)
- SRC016-S008: 5. Deprecation lifecycle
- SRC016-S009: 6. Rollout interplay
- SRC016-S010: 7. OpenAPI governance
- SRC016-S011: 8. Tests / acceptance criteria
- SRC016-S012: 9. Dependencies
- SRC016-S013: 10. Release 2.0 reconciliation contract migration

## docs-external/integration/02

[Full source guide](../../reference/source-guides/docs-external-integration-02.md)

- SRC144-S001: Document preamble and metadata
- SRC144-S002: Lala Pay — Integration Guide
- SRC144-S003: For betting providers, PAMs, and payment orchestrators
- SRC144-S004: 1. What Lala Pay is
- SRC144-S005: 2. Environments & credentials
- SRC144-S006: 3. Authenticating requests
- SRC144-S007: 4. The deposit flow
- SRC144-S008: 5. The withdrawal flow
- SRC144-S009: 6. Webhooks to you (optional, recommended)
- SRC144-S010: 6A. Reconciliation v2 — snapshots and statement revisions
- SRC144-S011: 6A.1 Capture limits and retry behavior (CHG-0008)
- SRC144-S012: 7. Callbacks from you (if your model pushes events)
- SRC144-S013: 8. Idempotency — the rules that keep money safe
- SRC144-S014: 9. Errors
- SRC144-S015: 10. Going live
- SRC144-S016: 11. Support

## docs-external/integration/14

[Full source guide](../../reference/source-guides/docs-external-integration-14.md)

- SRC149-S001: Document preamble and metadata
- SRC149-S002: Lala Pay — API Versioning, Deprecation & Changelog Policy
- SRC149-S003: What changes without warning, what never changes without notice, and how you'll hear about it
- SRC149-S004: 1. Versioning model
- SRC149-S005: 2. What counts as non-breaking (may appear any time, no action required)
- SRC149-S006: 3. What counts as breaking (never inside a major version)
- SRC149-S007: 4. Deprecation lifecycle
- SRC149-S008: 5. The parts with special stability guarantees
- SRC149-S009: 6. Changelog
- SRC149-S010: 7. Your side of the contract
- SRC149-S011: 8. Reconciliation v2 migration (documentation release 2.0.0)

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

## frontend/04

[Full source guide](../../reference/source-guides/frontend-04.md)

- SRC073-S001: Document preamble and metadata
- SRC073-S002: FRONTEND 04 — SAAS ADMIN UX
- SRC073-S003: The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health
- SRC073-S004: 1. Purpose
- SRC073-S005: 2. Page catalog
- SRC073-S006: 3. Separation rules (normative)
- SRC073-S007: 4. Tests / acceptance criteria
- SRC073-S008: 5. Dependencies
- SRC073-S009: 2A. Platform business performance (CHG-0007)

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

## docs-external/tenant/08

[Full source guide](../../reference/source-guides/docs-external-tenant-08.md)

- SRC156-S001: Document preamble and metadata
- SRC156-S002: Lala Pay — Backoffice User Guide
- SRC156-S003: What each role does, screen by screen
- SRC156-S004: 1. Orientation (all roles)
- SRC156-S005: 2. Finance role
- SRC156-S006: 3. Agent Manager role
- SRC156-S007: 4. Support role
- SRC156-S008: 5. Risk / Fraud role
- SRC156-S009: 6. Tenant Admin role
- SRC156-S010: 7. Things the backoffice will refuse to do (and why)
- SRC156-S011: 8. Daily statements you can finish reconciling
- SRC156-S012: 9. Daily-limit examples
- SRC156-S013: 10. Debt Write-offs (approved policy required)
- SRC156-S014: 11. Parent-to-sub-agent Float Transfers (optional)
