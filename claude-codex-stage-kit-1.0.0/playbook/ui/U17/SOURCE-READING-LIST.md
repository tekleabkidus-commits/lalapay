# U17 source list — Provider certification and integration UX

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## frontend/05

[Full source guide](../../reference/source-guides/frontend-05.md)

- SRC074-S001: Document preamble and metadata
- SRC074-S002: FRONTEND 05 — IFRAME CHECKOUT UX
- SRC074-S003: The player-facing embedded checkout: every screen of both flows, resume behavior, and terminal-state contracts
- SRC074-S004: 1. Purpose
- SRC074-S005: 2. Global behavior
- SRC074-S006: 3. Deposit flow screens
- SRC074-S007: 4. Withdrawal flow screens
- SRC074-S008: 5. Resume & lifecycle resilience (normative)
- SRC074-S009: 6. Responsive/embedding notes
- SRC074-S010: 7. Tests / acceptance criteria
- SRC074-S011: 8. Dependencies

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

## api/06

[Full source guide](../../reference/source-guides/api-06.md)

- SRC012-S001: Document preamble and metadata
- SRC012-S002: API 06 — IFRAME API
- SRC012-S003: The session-token surface: everything the checkout iframe calls
- SRC012-S004: 1. Purpose
- SRC012-S005: 2. Authentication
- SRC012-S006: 3. Endpoint catalog
- SRC012-S007: 4. Projection rules (restated binding)
- SRC012-S008: 5. Errors
- SRC012-S009: 6. Tests / acceptance criteria
- SRC012-S010: 7. Dependencies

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

## docs-external/integration/13

[Full source guide](../../reference/source-guides/docs-external-integration-13.md)

- SRC148-S001: Document preamble and metadata
- SRC148-S002: Lala Pay — Iframe Embedding Reference
- SRC148-S003: For frontend teams embedding the Lala Pay checkout
- SRC148-S004: 1. Embedding
- SRC148-S005: 2. Origin registration
- SRC148-S006: 3. postMessage events — the contract
- SRC148-S007: 4. The one rule that matters
- SRC148-S008: 5. Sizing & responsive behavior
- SRC148-S009: 6. Reload, resume, multiple tabs
- SRC148-S010: 7. Errors & support handoff
- SRC148-S011: 8. Don'ts (each has broken a real integration somewhere)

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

## docs-external/integration/fixtures/five-withdrawals-final-v2

[Full source guide](../../reference/source-guides/docs-external-integration-fixtures-five-withdrawals-final-v2.md)

- SRC151-S001: Complete schema or fixture

## docs-external/integration/fixtures/zero-activity-final-v2

[Full source guide](../../reference/source-guides/docs-external-integration-fixtures-zero-activity-final-v2.md)

- SRC152-S001: Complete schema or fixture

## docs-external/integration/fixtures/customization-exception-final-v2

[Full source guide](../../reference/source-guides/docs-external-integration-fixtures-customization-exception-final-v2.md)

- SRC150-S001: Complete schema or fixture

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
