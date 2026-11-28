# E9 source list — Secure checkout sessions, iframe APIs and player journeys

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

## domains/18

[Full source guide](../../reference/source-guides/domains-18.md)

- SRC056-S001: Document preamble and metadata
- SRC056-S002: DOMAINS 18 — IFRAME
- SRC056-S003: Checkout-session authority, embedding security, and the parent-frame protocol
- SRC056-S004: 1. Purpose
- SRC056-S005: 2. Session lifecycle (normative)
- SRC056-S006: 3. Authority rules (normative, the anti-tamper core)
- SRC056-S007: 4. Origin & embedding policy
- SRC056-S008: 5. Rate limiting & abuse
- SRC056-S009: 6. Status-view mode
- SRC056-S010: 7. postMessage protocol (normative)
- SRC056-S011: 8. Failure modes
- SRC056-S012: 9. Observability
- SRC056-S013: 10. Tests / acceptance criteria
- SRC056-S014: 11. Dependencies / implementation notes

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

## domains/27

[Full source guide](../../reference/source-guides/domains-27.md)

- SRC065-S001: Document preamble and metadata
- SRC065-S002: DOMAINS 27 — PLAYER-INITIATED WITHDRAWAL CANCEL
- SRC065-S003: Feature `player_withdrawal_cancel`: letting a player release their own held balance before any payout can have begun
- SRC065-S004: 1. Purpose
- SRC065-S005: 2. Scope / Non-goals
- SRC065-S006: 3. Legality window (normative)
- SRC065-S007: 4. Mechanics (Flow 10, verbatim)
- SRC065-S008: 5. Races (normative single-winner outcomes; `qa/06` rows)
- SRC065-S009: 6. Abuse controls (Spec §20.1)
- SRC065-S010: 7. Surfaces
- SRC065-S011: 8. Toggle semantics (`domains/28 §5`)
- SRC065-S012: 9. Authorization / Errors / Audit
- SRC065-S013: 10. Adversarial
- SRC065-S014: 11. Tests / acceptance criteria
- SRC065-S015: 12. Open decisions
- SRC065-S016: 13. Dependencies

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

## frontend/08

[Full source guide](../../reference/source-guides/frontend-08.md)

- SRC077-S001: Document preamble and metadata
- SRC077-S002: FRONTEND 08 — FRONTEND STATE MANAGEMENT
- SRC077-S003: State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle
- SRC077-S004: 1. Purpose
- SRC077-S005: 2. State taxonomy (normative)
- SRC077-S006: 3. Server-state cache rules
- SRC077-S007: 4. Version plumbing (normative)
- SRC077-S008: 5. Idempotency-key lifecycle (normative)
- SRC077-S009: 6. Mutation UX states
- SRC077-S010: 7. Persistence & hygiene
- SRC077-S011: 8. Tests / acceptance criteria
- SRC077-S012: 9. Dependencies / implementation notes
- SRC077-S013: 10. Immutable artifact and financial-preview caches (CHG-0007)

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

## docs-external/integration/01

[Full source guide](../../reference/source-guides/docs-external-integration-01.md)

- SRC143-S001: Complete schema or fixture
