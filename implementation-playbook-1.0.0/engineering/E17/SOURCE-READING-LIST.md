# E17 source list — Evidence-based provider integration and certification

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## docs-external/integration/03

[Full source guide](../../reference/source-guides/docs-external-integration-03.md)

- SRC145-S001: Document preamble and metadata
- SRC145-S002: Lala Pay — Certification Guide
- SRC145-S003: The sandbox test suite every integration passes before production credentials issue
- SRC145-S004: 1. How certification works
- SRC145-S005: 2. Scenario suite
- SRC145-S006: A. Foundations
- SRC145-S007: B. Player & session
- SRC145-S008: C. Deposits
- SRC145-S009: D. Withdrawals
- SRC145-S010: E. Events
- SRC145-S011: E6. Reconciliation v2 (all integrations)
- SRC145-S012: E6A. Capture-limit and historical-correction behavior (CHG-0008)
- SRC145-S013: E7. Reversal / revocation events (only if you declared them)
- SRC145-S014: F. Recovery & status
- SRC145-S015: G. Non-functional
- SRC145-S016: 3. Applicability
- SRC145-S017: 4. Go-live checklist
- SRC145-S018: 5. Recertification triggers

## docs-external/integration/04

[Full source guide](../../reference/source-guides/docs-external-integration-04.md)

- SRC146-S001: Document preamble and metadata
- SRC146-S002: Lala Pay — Provider Capability Questionnaire
- SRC146-S003: Tell us what your wallet/PAM API supports; we build the adapter from your answers
- SRC146-S004: Part 1 — Identity & environments
- SRC146-S005: Part 2 — Player operations
- SRC146-S006: Part 3 — Deposits (crediting the player)
- SRC146-S007: Part 4 — Withdrawals (the critical section)
- SRC146-S008: Part 5 — Asynchronous events (if applicable)
- SRC146-S009: Part 6 — Status & reconciliation
- SRC146-S010: Part 7 — Errors, limits, operations
- SRC146-S011: Part 8 — Declaration

## docs-external/partners/05

[Full source guide](../../reference/source-guides/docs-external-partners-05.md)

- SRC153-S001: Document preamble and metadata
- SRC153-S002: Lala Pay — Partner Brief for Paydrom / Digitain
- SRC153-S003: One PSP integration. Every Ethiopian payment rail underneath it.
- SRC153-S004: 1. Who we are
- SRC153-S005: 2. What we propose
- SRC153-S006: 3. What the integration looks like technically
- SRC153-S007: 4. What we need from Paydrom
- SRC153-S008: 5. Why this is worth Paydrom's time
- SRC153-S009: 6. Proposed next steps

## docs-external/partners/06

[Full source guide](../../reference/source-guides/docs-external-partners-06.md)

- SRC154-S001: Document preamble and metadata
- SRC154-S002: Lala Pay — Formal Capability Questions to Paydrom
- SRC154-S003: The written answers that unblock our integration build
- SRC154-S004: A. PSP onboarding model
- SRC154-S005: B. Methods under one PSP
- SRC154-S006: C. Checkout experience
- SRC154-S007: D. Deposit flow contract
- SRC154-S008: E. Withdrawal flow contract
- SRC154-S009: F. Security & operations
- SRC154-S010: G. Commercial & process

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

## backend/11

[Full source guide](../../reference/source-guides/backend-11.md)

- SRC027-S001: Document preamble and metadata
- SRC027-S002: BACKEND 11 — MONEY: SCALE, ROUNDING, AND THE MONEY VALUE OBJECT
- SRC027-S003: The one arithmetic contract for every amount in the platform
- SRC027-S004: 1. Purpose
- SRC027-S005: 2. Scope / Non-goals
- SRC027-S006: 3. Currency scale
- SRC027-S007: 3.1 Catalog (SaaS-owned)
- SRC027-S008: 3.2 Column scale vs currency scale
- SRC027-S009: 4. `Money` value object (normative contract)
- SRC027-S010: 5. Rounding rules (normative)
- SRC027-S011: 6. Wire exactness (amends `api/01 §2` and the OpenAPI `Money` schema)
- SRC027-S012: 7. Adapter scale fidelity (amends `domains/19 §9` item 8)
- SRC027-S013: 8. Display
- SRC027-S014: 9. Errors / Observability
- SRC027-S015: 10. Tests / acceptance criteria
- SRC027-S016: 11. Open decisions
- SRC027-S017: 12. Dependencies

## api/07

[Full source guide](../../reference/source-guides/api-07.md)

- SRC013-S001: Document preamble and metadata
- SRC013-S002: API 07 — WEBHOOKS & CALLBACKS
- SRC013-S003: Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery
- SRC013-S004: 1. Purpose
- SRC013-S005: 2. Inbound callbacks — pipeline (normative)
- SRC013-S006: 3. Ordering & out-of-order events
- SRC013-S007: 4. Idempotent effect chain
- SRC013-S008: 5. Ack semantics policy (normative)
- SRC013-S009: 6. Duplicate/replay handling summary
- SRC013-S010: 7. Outbound tenant webhooks
- SRC013-S011: 8. Errors & observability
- SRC013-S012: 9. Tests / acceptance criteria
- SRC013-S013: 10. Dependencies / implementation notes
- SRC013-S014: Addendum (audit P1-005/INV-020/DEC-012) — callback content validation
- SRC013-S015: 12. Versioned statement notices (CHG-0007)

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

## database/08

[Full source guide](../../reference/source-guides/database-08.md)

- SRC035-S001: Document preamble and metadata
- SRC035-S002: DATABASE 08 — PROVIDER INTEGRATION SCHEMA
- SRC035-S003: Provider + integration + iframe/checkout table group: definitions, capabilities, operation journal, inbox, idempotency, webhooks, API logs, checkout sessions
- SRC035-S004: 1. Purpose
- SRC035-S005: 2. Scope / Non-goals
- SRC035-S006: 3. Catalog & binding tables
- SRC035-S007: 4. `provider_operations` — the outbound journal
- SRC035-S008: 5. `inbound_provider_callbacks` — the inbox
- SRC035-S009: 6. Idempotency stores
- SRC035-S010: 7. Webhooks & API logs
- SRC035-S011: 8. Iframe / checkout group
- SRC035-S012: 9. Query paths and indexes
- SRC035-S013: 10. Authorization
- SRC035-S014: 11. Concurrency
- SRC035-S015: 12. Audit & observability
- SRC035-S016: 13. Edge cases / failure modes
- SRC035-S017: 14. Tests / acceptance criteria
- SRC035-S018: 15. Open decisions
- SRC035-S019: 16. Dependencies / implementation notes
- SRC035-S020: 17. Reconciliation v2 lineage and evidence

## docs-external/integration/12

[Full source guide](../../reference/source-guides/docs-external-integration-12.md)

- SRC147-S001: Document preamble and metadata
- SRC147-S002: Lala Pay — Sandbox Guide
- SRC147-S003: Test data, fault triggers, and how to drive every certification scenario yourself
- SRC147-S004: 1. Sandbox basics
- SRC147-S005: 2. Test players
- SRC147-S006: 3. Fault triggers — the amount convention
- SRC147-S007: 4. Driving the scripted player and agent
- SRC147-S008: 5. Testing your callback ingress (callback-model integrations)
- SRC147-S009: 6. Webhook testing toward you
- SRC147-S010: 7. Secret rotation drill (A3)
- SRC147-S011: 8. Rate-limit sandbox (G1)
- SRC147-S012: 9. Mapping to certification
- SRC147-S013: 10. Reconciliation v2 scenario controls (required sandbox build)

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

## infrastructure/02

[Full source guide](../../reference/source-guides/infrastructure-02.md)

- SRC089-S001: Document preamble and metadata
- SRC089-S002: INFRASTRUCTURE 02 — ENVIRONMENTS
- SRC089-S003: The environment set, separation guarantees, promotion path, and configuration discipline
- SRC089-S004: 1. Environment inventory (normative)
- SRC089-S005: 2. Separation guarantees (normative)
- SRC089-S006: 3. Configuration discipline
- SRC089-S007: 4. Promotion path
- SRC089-S008: 5. Tests / acceptance criteria
- SRC089-S009: 6. Dependencies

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

## docs-external/tenant/07

[Full source guide](../../reference/source-guides/docs-external-tenant-07.md)

- SRC155-S001: Document preamble and metadata
- SRC155-S002: Lala Pay — Tenant Onboarding Guide
- SRC155-S003: From signed agreement to first live transaction, step by step
- SRC155-S004: 1. What you get as a tenant
- SRC155-S005: 2. Onboarding stages
- SRC155-S006: Stage 1 — Commercial & compliance (before any configuration)
- SRC155-S007: Stage 2 — Tenant configuration (Lala Pay + you, ~1 session)
- SRC155-S008: Stage 3 — Staff onboarding
- SRC155-S009: Stage 4 — Agent onboarding
- SRC155-S010: Stage 5 — Integration
- SRC155-S011: Stage 6 — Controlled go-live
- SRC155-S012: 3. The rules that surprise new tenants (read twice)
- SRC155-S013: 4. Ongoing operations rhythm
- SRC155-S014: 5. Support
- SRC155-S015: 6. Release-2.0 onboarding checks

## implementation/06

[Full source guide](../../reference/source-guides/implementation-06.md)

- SRC085-S001: Document preamble and metadata
- SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST
- SRC085-S003: The gate between feature-complete and go-live preparation
- SRC085-S004: 1. Purpose
- SRC085-S005: 2. Financial integrity **[all BLOCKER]**
- SRC085-S006: 3. State machines & business rules
- SRC085-S007: 4. Security **[items 1–5 BLOCKER]**
- SRC085-S008: 5. Infrastructure & operations
- SRC085-S009: 6. Performance & capacity
- SRC085-S010: 7. Data & configuration readiness
- SRC085-S011: 8. Provider & integration readiness
- SRC085-S012: 9. Documentation & decision hygiene
- SRC085-S013: 10. Exit
- SRC085-S014: 11. Open decisions
- SRC085-S015: 12. Dependencies / implementation notes
- SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]**
- SRC085-S017: Capture and documentation follow-up gates (CHG-0008)
