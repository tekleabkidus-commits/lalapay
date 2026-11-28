# U6 source list — Deposits and customization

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
