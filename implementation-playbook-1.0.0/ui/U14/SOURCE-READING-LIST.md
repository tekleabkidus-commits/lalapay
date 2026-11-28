# U14 source list — Reporting, statements, support and SaaS business performance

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

## domains/14

[Full source guide](../../reference/source-guides/domains-14.md)

- SRC052-S001: Document preamble and metadata
- SRC052-S002: DOMAINS 14 — RANKING
- SRC052-S003: Agent performance scoring: published ranks, live routing weight, confidence, overrides, and input integrity
- SRC052-S004: 1. Purpose
- SRC052-S005: 2. The two outputs (normative distinction)
- SRC052-S006: 3. Input rules (normative — the integrity core)
- SRC052-S007: 4. Score structure (configurable architecture)
- SRC052-S008: 5. Confidence & probation
- SRC052-S009: 6. Live weight composition
- SRC052-S010: 7. Runs: schedule, timezone, run_now
- SRC052-S011: 8. Overrides (governance)
- SRC052-S012: 9. Authorization / Errors
- SRC052-S013: 10. Observability
- SRC052-S014: 11. Edge cases
- SRC052-S015: 12. Tests / acceptance criteria
- SRC052-S016: 13. Open decisions
- SRC052-S017: 14. Dependencies / implementation notes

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

## domains/21

[Full source guide](../../reference/source-guides/domains-21.md)

- SRC059-S001: Document preamble and metadata
- SRC059-S002: DOMAINS 21 — AUDIT
- SRC059-S003: The audit event model: what must be recorded, immutability, security events, retention, and access
- SRC059-S004: 1. Purpose
- SRC059-S005: 2. Event model
- SRC059-S006: 3. Mandatory-audit inventory (normative)
- SRC059-S007: 4. Immutability & self-protection
- SRC059-S008: 5. Retention & access
- SRC059-S009: 6. Correlation & forensics
- SRC059-S010: 7. Observability / Tests
- SRC059-S011: 8. Dependencies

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
