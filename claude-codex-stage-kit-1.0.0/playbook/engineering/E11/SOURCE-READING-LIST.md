# E11 source list — Realtime synchronization, notifications and tenant Telegram

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/16

[Full source guide](../../reference/source-guides/domains-16.md)

- SRC054-S001: Document preamble and metadata
- SRC054-S002: DOMAINS 16 — TELEGRAM
- SRC054-S003: Tenant-bot notification channel: linking, delivery, outage tolerance, and the notification-only boundary
- SRC054-S004: 1. Purpose
- SRC054-S005: 2. The boundary (normative, absolute)
- SRC054-S006: 3. Tenant bot model
- SRC054-S007: 4. Linking (normative flow)
- SRC054-S008: 5. Message content (minimal-PII rule)
- SRC054-S009: 6. Delivery & outage tolerance
- SRC054-S010: 7. Security
- SRC054-S011: 8. Observability / Tests
- SRC054-S012: 9. Dependencies / implementation notes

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

## qa/07

[Full source guide](../../reference/source-guides/qa-07.md)

- SRC117-S001: Document preamble and metadata
- SRC117-S002: QA 07 — TENANT ISOLATION TESTS
- SRC117-S003: The 17-surface isolation suite, generated from the inventory
- SRC117-S004: 1. Method
- SRC117-S005: 2. Suite (per inventory row)
- SRC117-S006: 3. Compensating-detection tests
- SRC117-S007: 4. Acceptance criteria
- SRC117-S008: 5. Dependencies
- SRC117-S009: Addendum (CHG-0005) — release 1.5.0 rows
- SRC117-S010: Release 2.0 conformance obligations (CHG-0007)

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

## backend/03

[Full source guide](../../reference/source-guides/backend-03.md)

- SRC019-S001: Document preamble and metadata
- SRC019-S002: BACKEND 03 — DOMAIN SERVICES AND COMMANDS
- SRC019-S003: Use-case patterns: commands, queries, handlers, validation, policies, DTOs, events
- SRC019-S004: 1. Purpose
- SRC019-S005: 2. The mutation pipeline (normative)
- SRC019-S006: 3. Validation split (who checks what)
- SRC019-S007: 4. Financial command inventory (complete; command → flow binding)
- SRC019-S008: 5. Non-financial command families (representative)
- SRC019-S009: 6. Policies
- SRC019-S010: 7. Domain events (outbox `event_type` registry excerpt)
- SRC019-S011: 8. Error handling
- SRC019-S012: 9. Concurrency & idempotency hooks
- SRC019-S013: 10. Audit & observability
- SRC019-S014: 11. Tests / acceptance criteria
- SRC019-S015: 12. Dependencies / implementation notes
- SRC019-S016: 13. Release 2.0 command bindings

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

## api/07

[Full source guide](../../reference/source-guides/api-07.md)

- SRC013-S001: Document preamble and metadata
- SRC013-S002: API 07 — WEBHOOKS & CALLBACKS
- SRC013-S003: Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery
- SRC013-S004: 1. Purpose
- SRC013-S005: 2. Inbound callbacks — pipeline (normative)
- SRC013-S006: 3. Ordering & out-of-order events
- SRC013-S007: 4. Idempotent effect chain
- SRC013-S008: 5. Ack semantics policy (normative)
- SRC013-S009: 6. Duplicate/replay handling summary
- SRC013-S010: 7. Outbound tenant webhooks
- SRC013-S011: 8. Errors & observability
- SRC013-S012: 9. Tests / acceptance criteria
- SRC013-S013: 10. Dependencies / implementation notes
- SRC013-S014: Addendum (audit P1-005/INV-020/DEC-012) — callback content validation
- SRC013-S015: 12. Versioned statement notices (CHG-0007)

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

## security/09

[Full source guide](../../reference/source-guides/security-09.md)

- SRC131-S001: Document preamble and metadata
- SRC131-S002: SECURITY 09 — SECRETS & KEY MANAGEMENT
- SRC131-S003: The C4 tier: secret inventory, KMS model, rotation, and access
- SRC131-S004: 1. The refs-only axiom (normative)
- SRC131-S005: 2. Secret inventory (normative registry)
- SRC131-S006: 3. Access model
- SRC131-S007: 4. Rotation discipline
- SRC131-S008: 5. Tests / acceptance criteria
- SRC131-S009: 6. Dependencies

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

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK
- SRC107-S003: Workers, the outbox publisher, and DEAD letters
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007)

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

## qa/12

[Full source guide](../../reference/source-guides/qa-12.md)

- SRC122-S001: Document preamble and metadata
- SRC122-S002: QA 12 — CHAOS / FAILURE TESTS
- SRC122-S003: Dependency-loss and crash injection with defined safe outcomes
- SRC122-S004: 1. Method
- SRC122-S005: 2. Failure inventory → expected safe outcome (master prompt §42)
- SRC122-S006: 3. DR-scale scenario
- SRC122-S007: 4. Standards & gating
- SRC122-S008: 5. Acceptance criteria
- SRC122-S009: 6. Dependencies
- SRC122-S010: Release 2.0 conformance obligations (CHG-0007)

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
