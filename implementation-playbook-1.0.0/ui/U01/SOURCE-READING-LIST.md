# U1 source list — Tenant context, branding and settings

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

## domains/01

[Full source guide](../../reference/source-guides/domains-01.md)

- SRC039-S001: Document preamble and metadata
- SRC039-S002: DOMAINS 01 — TENANCY
- SRC039-S003: Tenant lifecycle, onboarding, settings/branding governance, suspension semantics, offboarding
- SRC039-S004: 1. Purpose
- SRC039-S005: 2. Lifecycle
- SRC039-S006: 3. Onboarding pipeline (normative sequence)
- SRC039-S007: 4. Settings model
- SRC039-S008: 5. Branding
- SRC039-S009: 6. Offboarding (checklist-gated, normative)
- SRC039-S010: 7. Authorization / Errors / Concurrency
- SRC039-S011: 8. Observability / Tests
- SRC039-S012: 9. Dependencies
- SRC039-S013: 10. New feature lifecycle and retention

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

## security/04

[Full source guide](../../reference/source-guides/security-04.md)

- SRC126-S001: Document preamble and metadata
- SRC126-S002: SECURITY 04 — MULTI-TENANT ISOLATION
- SRC126-S003: Threat-driven verification of tenant boundaries across every subsystem
- SRC126-S004: 1. Purpose
- SRC126-S005: 2. Threat actors & goals
- SRC126-S006: 3. Isolation surface inventory (threat → defense → test)
- SRC126-S007: 4. The completeness rule (normative)
- SRC126-S008: 5. Residual risks & compensating detection
- SRC126-S009: 6. Tests / acceptance criteria
- SRC126-S010: 7. Dependencies
- SRC126-S011: 12. Release 2.0 isolation surfaces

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

## infrastructure/07

[Full source guide](../../reference/source-guides/infrastructure-07.md)

- SRC094-S001: Document preamble and metadata
- SRC094-S002: INFRASTRUCTURE 07 — OBJECT STORAGE
- SRC094-S003: Bucket architecture, access policy, lifecycle implementation, scanning integration, and delivery paths
- SRC094-S004: 1. Bucket architecture (normative)
- SRC094-S005: 2. Access policy (normative)
- SRC094-S006: 3. Lifecycle implementation
- SRC094-S007: 4. Scanning integration
- SRC094-S008: 5. Delivery paths
- SRC094-S009: 6. Capacity & monitoring
- SRC094-S010: 7. Tests / acceptance criteria
- SRC094-S011: 8. Dependencies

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
