# U12 source list — Ranking and performance UI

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
