# U15 source list — Health, reconciliation and emergency controls

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## operations/02

[Full source guide](../../reference/source-guides/operations-02.md)

- SRC101-S001: Document preamble and metadata
- SRC101-S002: OPERATIONS 02 — HEALTH CENTER
- SRC101-S003: The operational health product: panels, thresholds, escalation, and the two audiences
- SRC101-S004: 1. Purpose
- SRC101-S005: 2. Tenant Health Center panels (normative content)
- SRC101-S006: 3. SaaS/platform Health Center
- SRC101-S007: 4. Threshold governance
- SRC101-S008: 5. Acceptance criteria
- SRC101-S009: 6. Dependencies
- SRC101-S010: Addendum (CHG-0005) — panels added by release 1.5.0
- SRC101-S011: 7. Release-2.0 panel and metric governance (CHG-0007)

## operations/03

[Full source guide](../../reference/source-guides/operations-03.md)

- SRC102-S001: Document preamble and metadata
- SRC102-S002: OPERATIONS 03 — RECONCILIATION
- SRC102-S003: The verification suites: mismatch classes, severity, repair policy
- SRC102-S004: 1. Principles (normative)
- SRC102-S005: 2. Suite inventory (cadence · checks · mismatch classes)
- SRC102-S006: 3. Mismatch taxonomy & severity
- SRC102-S007: 4. Repair policy (normative)
- SRC102-S008: 5. Acceptance criteria
- SRC102-S009: 6. Dependencies
- SRC102-S010: Addendum (P2-015) — provider-side reconciliation, stated explicitly
- SRC102-S011: Release-2.0 detector extensions (CHG-0007)
- SRC102-S012: 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001)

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

## infrastructure/12

[Full source guide](../../reference/source-guides/infrastructure-12.md)

- SRC099-S001: Document preamble and metadata
- SRC099-S002: INFRASTRUCTURE 12 — SCALE TARGETS
- SRC099-S003: The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against
- SRC099-S004: 1. Purpose
- SRC099-S005: 2. Derivation model
- SRC099-S006: 3. Launch envelope (interim)
- SRC099-S007: 4. M12 envelope (interim)
- SRC099-S008: 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`)
- SRC099-S009: 6. Hot-path implications this envelope settles
- SRC099-S010: 7. Tests / acceptance criteria
- SRC099-S011: 8. Open decisions
- SRC099-S012: 9. Dependencies
- SRC099-S013: 10. New-workload qualification
- SRC099-S014: 11. Bounded statement-capture budgets (CHG-0008; RW-001)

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

## operations/04

[Full source guide](../../reference/source-guides/operations-04.md)

- SRC103-S001: Document preamble and metadata
- SRC103-S002: OPERATIONS 04 — RUNBOOKS
- SRC103-S003: Index, shared template, and the general runbooks
- SRC103-S004: RB-A — Ledger drift / value-integrity mismatch (M1)
- SRC103-S005: RB-B — Deposit credit ambiguity (persistent AMBIGUOUS / RECOVERY_PENDING)
- SRC103-S006: RB-C — High RECOVERY_PENDING count (either direction)
- SRC103-S007: RB-D — Webhook delivery failure (outbound)
- SRC103-S008: RB-E — Realtime outage
- SRC103-S009: RB-F — Telegram failure
- SRC103-S010: RB-G — Suspicious staff activity (S14–S17 signals / anomaly alerts)
- SRC103-S011: RB-H — Compromised API credential
- SRC103-S012: RB-I — Cross-tenant security alert (TenantMismatch / isolation probe hits)
- SRC103-S013: RB-J — Bad deployment
- SRC103-S014: RB-K — Database high latency (non-outage)
- SRC103-S015: RB-L — Provider-initiated reversal / hold revocation case (CHG-0005)
- SRC103-S016: RB-M — Funding-request queue breach or execution mismatch (CHG-0005)
- SRC103-S017: RB-N — Statement remains Closing or needs correction (CHG-0007)
- SRC103-S018: RB-O — Float transfer uncertainty, mismatch or correction (CHG-0007)
- SRC103-S019: RB-P — Business dashboard data missing or stale (CHG-0007)

## operations/05

[Full source guide](../../reference/source-guides/operations-05.md)

- SRC104-S001: Document preamble and metadata
- SRC104-S002: OPERATIONS 05 — PROVIDER OUTAGE RUNBOOK
- SRC104-S003: A betting provider / PSP is down, degraded, or answering ambiguously

## operations/06

[Full source guide](../../reference/source-guides/operations-06.md)

- SRC105-S001: Document preamble and metadata
- SRC105-S002: OPERATIONS 06 — DATABASE OUTAGE RUNBOOK
- SRC105-S003: PostgreSQL (the financial authority) is unavailable or degraded toward it
- SRC105-S004: Statement and new financial-flow recovery (CHG-0007)

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK
- SRC107-S003: Workers, the outbox publisher, and DEAD letters
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007)

## operations/09

[Full source guide](../../reference/source-guides/operations-09.md)

- SRC108-S001: Document preamble and metadata
- SRC108-S002: OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK
- SRC108-S003: Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails
- SRC108-S004: Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A)
- SRC108-S005: Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED`

## operations/10

[Full source guide](../../reference/source-guides/operations-10.md)

- SRC109-S001: Document preamble and metadata
- SRC109-S002: OPERATIONS 10 — PENDING REVERSAL RUNBOOK
- SRC109-S003: Creating, monitoring, and releasing PendingReversal obligations
- SRC109-S004: Debt write-off and later recovery procedure (CHG-0007)

## operations/11

[Full source guide](../../reference/source-guides/operations-11.md)

- SRC110-S001: Document preamble and metadata
- SRC110-S002: OPERATIONS 11 — SECURITY INCIDENT RUNBOOK
- SRC110-S003: Operational execution of the IR framework: containment levers, forensics, comms
