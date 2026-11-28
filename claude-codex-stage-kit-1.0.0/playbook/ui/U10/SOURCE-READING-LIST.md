# U10 source list — Routing, presence and operational availability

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

## domains/12

[Full source guide](../../reference/source-guides/domains-12.md)

- SRC050-S001: Document preamble and metadata
- SRC050-S002: DOMAINS 12 — ROUTING
- SRC050-S003: Candidate eligibility and weighted selection for deposits and withdrawals
- SRC050-S004: 1. Purpose
- SRC050-S005: 2. Architecture (normative separation)
- SRC050-S006: 3. Deposit eligibility (hard gates; all must hold at Stage 2)
- SRC050-S007: 4. Withdrawal eligibility (hard gates)
- SRC050-S008: 5. Weighted selection (policy layer)
- SRC050-S009: 6. Race handling (normative)
- SRC050-S010: 7. Exhaustion & no-candidate outcomes
- SRC050-S011: 8. Authorization / Errors
- SRC050-S012: 9. Observability
- SRC050-S013: 10. Edge cases
- SRC050-S014: 11. Tests / acceptance criteria
- SRC050-S015: 12. Dependencies / implementation notes

## domains/13

[Full source guide](../../reference/source-guides/domains-13.md)

- SRC051-S001: Document preamble and metadata
- SRC051-S002: DOMAINS 13 — PRESENCE
- SRC051-S003: Agent availability truth: states, inputs, grace, Redis semantics, synthetic-activity defense, fail-closed routing
- SRC051-S004: 1. Purpose
- SRC051-S005: 2. Authority model (normative)
- SRC051-S006: 3. States (normative)
- SRC051-S007: 4. Inputs
- SRC051-S008: 5. Grace policy (normative)
- SRC051-S009: 6. Routing eligibility mapping
- SRC051-S010: 7. Synthetic-activity defense
- SRC051-S011: 8. Durable aggregates
- SRC051-S012: 9. Failure modes
- SRC051-S013: 10. Observability
- SRC051-S014: 11. Tests / acceptance criteria
- SRC051-S015: 12. Dependencies / implementation notes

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

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal

## frontend/06

[Full source guide](../../reference/source-guides/frontend-06.md)

- SRC075-S001: Document preamble and metadata
- SRC075-S002: FRONTEND 06 — REALTIME UI AND NOTIFICATIONS
- SRC075-S003: Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX
- SRC075-S004: 1. Purpose
- SRC075-S005: 2. Connection states (normative display)
- SRC075-S006: 3. Event handling (normative client model)
- SRC075-S007: 4. Manual Refresh (normative UX contract)
- SRC075-S008: 5. Multi-tab / multi-device (normative)
- SRC075-S009: 6. Degraded modes
- SRC075-S010: 7. Notification UX
- SRC075-S011: 8. Failure modes
- SRC075-S012: 9. Tests / acceptance criteria
- SRC075-S013: 10. Dependencies / implementation notes
- SRC075-S014: 11. Transfer, debt-case and statement updates (CHG-0007)
