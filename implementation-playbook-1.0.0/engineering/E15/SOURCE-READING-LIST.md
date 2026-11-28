# E15 source list — Reconciliation, health and operational control

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

## operations/01

[Full source guide](../../reference/source-guides/operations-01.md)

- SRC100-S001: Document preamble and metadata
- SRC100-S002: OPERATIONS 01 — OPERATIONS GUIDE
- SRC100-S003: The operating rhythm: roles, on-call, standing procedures
- SRC100-S004: 1. Roles & on-call
- SRC100-S005: 2. Operating rhythm
- SRC100-S006: 3. Standing procedures (the non-incident operator actions)
- SRC100-S007: 4. Operator training hooks
- SRC100-S008: 5. Acceptance criteria
- SRC100-S009: 6. Release-2.0 operating responsibilities (CHG-0007)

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

## infrastructure/08

[Full source guide](../../reference/source-guides/infrastructure-08.md)

- SRC095-S001: Document preamble and metadata
- SRC095-S002: INFRASTRUCTURE 08 — OBSERVABILITY
- SRC095-S003: Logs, metrics, traces, security events: correlation, the metric catalog, alert philosophy, dashboards
- SRC095-S004: 1. Signals model
- SRC095-S005: 2. Correlation (normative)
- SRC095-S006: 3. Metric catalog (index — definitions in owners)
- SRC095-S007: 4. Alert philosophy (normative)
- SRC095-S008: 5. Dashboards
- SRC095-S009: 6. Tests / acceptance criteria
- SRC095-S010: 7. Dependencies
- SRC095-S011: 8. Release 2.0 metric index
- SRC095-S012: 9. Admission and capture alerts (CHG-0008; RW-001)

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

## qa/05

[Full source guide](../../reference/source-guides/qa-05.md)

- SRC115-S001: Document preamble and metadata
- SRC115-S002: QA 05 — FINANCIAL INVARIANT TESTS
- SRC115-S003: Property-based proof of the Spec §46 invariant set
- SRC115-S004: 1. Method
- SRC115-S005: 2. Invariant battery (Spec §46 → executable property)
- SRC115-S006: 3. Standards
- SRC115-S007: 4. Acceptance criteria
- SRC115-S008: 5. Dependencies
- SRC115-S009: Release 2.0 conformance obligations (CHG-0007)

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

## backend/05

[Full source guide](../../reference/source-guides/backend-05.md)

- SRC021-S001: Document preamble and metadata
- SRC021-S002: BACKEND 05 — QUEUE JOBS AND OUTBOX
- SRC021-S003: Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register
- SRC021-S004: 1. Purpose
- SRC021-S005: 2. Scope / Non-goals
- SRC021-S006: 3. The outbox pipeline (normative)
- SRC021-S007: 4. Queue topology
- SRC021-S008: 5. Job coding standards (normative)
- SRC021-S009: 6. Consumer dedup & fan-out examples
- SRC021-S010: 7. Scheduler inventory (consolidated)
- SRC021-S011: 8. Laravel hazard register (normative mitigations)
- SRC021-S012: 9. Failure modes
- SRC021-S013: 10. Observability
- SRC021-S014: 11. Tests / acceptance criteria
- SRC021-S015: 12. Open decisions
- SRC021-S016: 13. Dependencies / implementation notes
- SRC021-S017: Addendum (audit corrections) — new scheduled-task inventory rows
- SRC021-S018: 14. Release 2.0 worker contracts

## domains/02

[Full source guide](../../reference/source-guides/domains-02.md)

- SRC040-S001: Document preamble and metadata
- SRC040-S002: DOMAINS 02 — AGENTS
- SRC040-S003: Agent lifecycle, transition governance, and the status × transaction disposition matrix
- SRC040-S004: 1. Purpose
- SRC040-S005: 2. Lifecycle (normative)
- SRC040-S006: 3. Status × transaction disposition matrix (normative)
- SRC040-S007: 4. Onboarding & identity
- SRC040-S008: 5. Authorization / Errors / Concurrency
- SRC040-S009: 6. Audit & observability
- SRC040-S010: 7. Edge cases
- SRC040-S011: 8. Tests / acceptance criteria
- SRC040-S012: 9. Dependencies / implementation notes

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

## backend/06

[Full source guide](../../reference/source-guides/backend-06.md)

- SRC022-S001: Document preamble and metadata
- SRC022-S002: BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES
- SRC022-S003: Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats
- SRC022-S004: 1. Purpose
- SRC022-S005: 2. Scope / Non-goals
- SRC022-S006: 3. Runtime model
- SRC022-S007: 4. Singleton and overlap guarantees
- SRC022-S008: 5. Tenant iteration pattern
- SRC022-S009: 6. Timezone-aware schedules
- SRC022-S010: 7. Missed-run and catch-up semantics
- SRC022-S011: 8. Heartbeats and watchdogs
- SRC022-S012: 9. Per-task design template (normative)
- SRC022-S013: 10. Interaction rules with financial state
- SRC022-S014: 11. Tests / acceptance criteria
- SRC022-S015: 12. Open decisions
- SRC022-S016: 13. Dependencies / implementation notes

## security/05

[Full source guide](../../reference/source-guides/security-05.md)

- SRC127-S001: Document preamble and metadata
- SRC127-S002: SECURITY 05 — FINANCIAL SECURITY
- SRC127-S003: Attack catalog → controls → required tests for every money-threatening scenario
- SRC127-S004: 1. Purpose
- SRC127-S005: 2. Attack catalog
- SRC127-S006: A1 — Double deposit credit
- SRC127-S007: A2 — Over-reserved / phantom float
- SRC127-S008: A3 — Duplicate manual deposit / same-money-twice
- SRC127-S009: A4 — Fake withdrawal payout claim
- SRC127-S010: A5 — Duplicate withdrawal payout (two agents pay one player)
- SRC127-S011: A6 — Release-after-payout (player refunded though paid)
- SRC127-S012: A7 — Callback forgery / replay
- SRC127-S013: A8 — Provider timeout exploitation
- SRC127-S014: A9 — Queue/duplication artifacts
- SRC127-S015: A10 — Staff abuse: balance manipulation
- SRC127-S016: A11 — Staff abuse: resolve-on-behalf & frozen exits
- SRC127-S017: A12 — Permission escalation to financial capability
- SRC127-S018: A13 — Ledger tampering / history rewrite
- SRC127-S019: A14 — PendingReversal gaming
- SRC127-S020: A15 — Iframe/client-side money manipulation
- SRC127-S021: A16 — Cross-tenant financial access
- SRC127-S022: A17 — Reconciliation blind spots
- SRC127-S023: A18 — Player cancel storms / cancel-vs-payout races (CHG-0005)
- SRC127-S024: A19 — Forged / replayed provider reversal or hold revocation (CHG-0005)
- SRC127-S025: A20 — Emergency agent-stop bypass (CHG-0005)
- SRC127-S026: A21 — Cap boundary gaming (CHG-0005)
- SRC127-S027: A22 — Funding-request abuse (CHG-0005, `domains/29`)
- SRC127-S028: A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`)
- SRC127-S029: 3. Control-depth principle (normative)
- SRC127-S030: 4. Fraud-analytics coupling
- SRC127-S031: 5. Tests / acceptance criteria
- SRC127-S032: 6. Dependencies
- SRC127-S033: Release 2.0 adversarial extensions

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

## security/11

[Full source guide](../../reference/source-guides/security-11.md)

- SRC133-S001: Document preamble and metadata
- SRC133-S002: SECURITY 11 — INCIDENT RESPONSE
- SRC133-S003: Severity model, response phases, financial-incident specifics, and forensics
- SRC133-S004: 1. Severity model
- SRC133-S005: 2. Phases (normative)
- SRC133-S006: 3. Financial-incident specifics (normative)
- SRC133-S007: 4. Communications
- SRC133-S008: 5. Forensics
- SRC133-S009: 6. Preparedness
- SRC133-S010: 7. Acceptance criteria
- SRC133-S011: 8. Dependencies

## docs-external/tenant/16

[Full source guide](../../reference/source-guides/docs-external-tenant-16.md)

- SRC159-S001: Document preamble and metadata
- SRC159-S002: Lala Pay — SLA Schedule & Incident Communications
- SRC159-S003: The service-level commitments template and the exact words we use when things break
- SRC159-S004: Part A — SLA Schedule (MSA attachment template)
- SRC159-S005: A1. Service availability
- SRC159-S006: A2. Support response & resolution targets
- SRC159-S007: A3. Transaction-processing service levels
- SRC159-S008: A4. Maintenance
- SRC159-S009: A5. Incident communication commitments
- SRC159-S010: Part B — Status page copy
- SRC159-S011: Part C — Incident notification templates
- SRC159-S012: Part D — Internal mapping (not distributed)

## implementation/06

[Full source guide](../../reference/source-guides/implementation-06.md)

- SRC085-S001: Document preamble and metadata
- SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST
- SRC085-S003: The gate between feature-complete and go-live preparation
- SRC085-S004: 1. Purpose
- SRC085-S005: 2. Financial integrity **[all BLOCKER]**
- SRC085-S006: 3. State machines & business rules
- SRC085-S007: 4. Security **[items 1–5 BLOCKER]**
- SRC085-S008: 5. Infrastructure & operations
- SRC085-S009: 6. Performance & capacity
- SRC085-S010: 7. Data & configuration readiness
- SRC085-S011: 8. Provider & integration readiness
- SRC085-S012: 9. Documentation & decision hygiene
- SRC085-S013: 10. Exit
- SRC085-S014: 11. Open decisions
- SRC085-S015: 12. Dependencies / implementation notes
- SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]**
- SRC085-S017: Capture and documentation follow-up gates (CHG-0008)
