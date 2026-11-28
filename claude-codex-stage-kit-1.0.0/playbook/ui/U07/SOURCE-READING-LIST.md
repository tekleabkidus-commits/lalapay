# U7 source list — Withdrawals, reasons, frozen review and cancellation

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## api/09

[Full source guide](../../reference/source-guides/api-09.md)

- SRC015-S001: Document preamble and metadata
- SRC015-S002: API 09 — ERROR CATALOG
- SRC015-S003: Stable problem codes: status, meaning, retryability, UX, audit
- SRC015-S004: 1. Envelope (normative)
- SRC015-S005: 2. Uniform-404 rule
- SRC015-S006: 3. Catalog
- SRC015-S007: 3.1 State & concurrency
- SRC015-S008: 3.2 Financial guards
- SRC015-S009: 3.3 AuthN/AuthZ
- SRC015-S010: 3.4 Resources & validation
- SRC015-S011: 3.5 Routing & availability
- SRC015-S012: 3.6 Internal (alarm-class; bodies still safe)
- SRC015-S013: 4. Mapping rules
- SRC015-S014: 5. Tests / acceptance criteria
- SRC015-S015: 6. Dependencies / implementation notes
- SRC015-S016: Addendum (DEC-014) — public projection of EXCEPTION states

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

## domains/23

[Full source guide](../../reference/source-guides/domains-23.md)

- SRC061-S001: Document preamble and metadata
- SRC061-S002: DOMAINS 23 — EMERGENCY CONTROLS
- SRC061-S003: Scoped pause switches: what they stop, what they must never touch, and their governance
- SRC061-S004: 1. Purpose
- SRC061-S005: 2. Scope model (normative)
- SRC061-S006: 3. Semantics (normative — the entry-gating rule)
- SRC061-S007: 3.1 Agent scope — "stop one agent" (normative)
- SRC061-S008: 3.2 Threshold scope (normative)
- SRC061-S009: 3.3 Rail scope (normative)
- SRC061-S010: 3.4 Internal float transfers and corrections (CHG-0007)
- SRC061-S011: 4. Governance
- SRC061-S012: 5. Observability / Tests
- SRC061-S013: 6. Open decisions
- SRC061-S014: 7. Dependencies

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

## operations/09

[Full source guide](../../reference/source-guides/operations-09.md)

- SRC108-S001: Document preamble and metadata
- SRC108-S002: OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK
- SRC108-S003: Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails
- SRC108-S004: Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A)
- SRC108-S005: Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED`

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
