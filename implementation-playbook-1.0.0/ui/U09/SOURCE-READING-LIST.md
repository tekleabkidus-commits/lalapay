# U9 source list — Complete embedded checkout journeys

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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
