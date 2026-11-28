# E5 source list — Provider abstraction, FakeProvider, idempotency and durable messaging

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## api/08

[Full source guide](../../reference/source-guides/api-08.md)

- SRC014-S001: Document preamble and metadata
- SRC014-S002: API 08 — IDEMPOTENCY STANDARD
- SRC014-S003: The two kinds of idempotency and where each is mandatory
- SRC014-S004: 1. Purpose
- SRC014-S005: 2. The two kinds (normative — never conflate)
- SRC014-S006: 3. Key requirements per surface/endpoint family
- SRC014-S007: 4. Semantics (normative behavior table)
- SRC014-S008: 5. Interaction with CAS guards
- SRC014-S009: 6. Provider-side (outbound) key policy
- SRC014-S010: 7. Credential rotation semantics
- SRC014-S011: 8. Retention & purge
- SRC014-S012: 9. Errors
- SRC014-S013: 10. Observability
- SRC014-S014: 11. Tests / acceptance criteria
- SRC014-S015: 12. Dependencies / implementation notes
- SRC014-S016: 12.1 Transfer, write-off and later-recovery contracts (CHG-0007)
- SRC014-S017: Addendum (audit P0-003/R-003) — staff/batch Kind-2

## database/08

[Full source guide](../../reference/source-guides/database-08.md)

- SRC035-S001: Document preamble and metadata
- SRC035-S002: DATABASE 08 — PROVIDER INTEGRATION SCHEMA
- SRC035-S003: Provider + integration + iframe/checkout table group: definitions, capabilities, operation journal, inbox, idempotency, webhooks, API logs, checkout sessions
- SRC035-S004: 1. Purpose
- SRC035-S005: 2. Scope / Non-goals
- SRC035-S006: 3. Catalog & binding tables
- SRC035-S007: 4. `provider_operations` — the outbound journal
- SRC035-S008: 5. `inbound_provider_callbacks` — the inbox
- SRC035-S009: 6. Idempotency stores
- SRC035-S010: 7. Webhooks & API logs
- SRC035-S011: 8. Iframe / checkout group
- SRC035-S012: 9. Query paths and indexes
- SRC035-S013: 10. Authorization
- SRC035-S014: 11. Concurrency
- SRC035-S015: 12. Audit & observability
- SRC035-S016: 13. Edge cases / failure modes
- SRC035-S017: 14. Tests / acceptance criteria
- SRC035-S018: 15. Open decisions
- SRC035-S019: 16. Dependencies / implementation notes
- SRC035-S020: 17. Reconciliation v2 lineage and evidence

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

## qa/08

[Full source guide](../../reference/source-guides/qa-08.md)

- SRC118-S001: Document preamble and metadata
- SRC118-S002: QA 08 — PROVIDER CONTRACT TESTS
- SRC118-S003: The adapter certification suite: proving declared capabilities against real sandbox behavior
- SRC118-S004: 1. Method
- SRC118-S005: 2. Certification battery (`domains/19 §9` executable)
- SRC118-S006: 3. Conflict & recovery scenarios
- SRC118-S007: 4. Paydrom rule (normative)
- SRC118-S008: 5. Acceptance criteria
- SRC118-S009: 6. Dependencies
- SRC118-S010: 7. Reconciliation v2 contract fixtures (CHG-0007)
- SRC118-S011: 8. Closure, mutation and consumer scenarios
- SRC118-S012: 9. Required evidence and acceptance

## security/06

[Full source guide](../../reference/source-guides/security-06.md)

- SRC128-S001: Document preamble and metadata
- SRC128-S002: SECURITY 06 — API / WEBHOOK SECURITY
- SRC128-S003: The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership
- SRC128-S004: 1. Purpose
- SRC128-S005: 2. Hardening catalog (class → mechanism → owner → test hook)
- SRC128-S006: 3. Throttle-profile value register (normative values; tunable-class config)
- SRC128-S007: 4. Tests / acceptance criteria
- SRC128-S008: 5. Dependencies
- SRC128-S009: Release 2.0 surfaces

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

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS
- SRC020-S003: Normative money-mutation architecture for all modules
- SRC020-S004: 1. Purpose
- SRC020-S005: 2. Scope
- SRC020-S006: 3. Non-goals
- SRC020-S007: 4. The canonical financial transaction pattern
- SRC020-S008: 4.1 Recovery machinery (shared by all Phase-B ambiguity)
- SRC020-S009: 5. Canonical financial lock order
- SRC020-S010: 6. AVAILABLE float — formula and closed check list
- SRC020-S011: THE 25 FLOWS
- SRC020-S012: Flow 1 — Deposit routing (assignment + routing exposure)
- SRC020-S013: Flow 2 — Exact deposit confirm
- SRC020-S014: Flow 3 — Downward customized deposit
- SRC020-S015: Flow 4 — Upward customized deposit
- SRC020-S016: Flow 5 — Manual Deposit
- SRC020-S017: Flow 6 — Payment Not Found
- SRC020-S018: Flow 7 — Withdrawal request + provider hold
- SRC020-S019: Flow 8 — Withdrawal assignment
- SRC020-S020: Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason)
- SRC020-S021: Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED)
- SRC020-S022: Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED)
- SRC020-S023: Flow 12 — Withdrawal provider finalization
- SRC020-S024: Flow 13 — FROZEN_FOR_REVIEW entry
- SRC020-S025: Flow 14 — VERIFIED PAID exit
- SRC020-S026: Flow 15 — VERIFIED UNPAID → REDIRECT exit
- SRC020-S027: Flow 16 — VERIFIED UNPAID → CANCEL exit
- SRC020-S028: Flow 17 — ADMIN_TOPUP
- SRC020-S029: Flow 18 — ADMIN_DEDUCTION
- SRC020-S030: Flow 19 — COMMISSION_CREDIT
- SRC020-S031: Flow 20 — ADJUSTMENT (credit / debit)
- SRC020-S032: Flow 21 — REVERSAL (immediate, balance-sufficient)
- SRC020-S033: Flow 22 — PendingReversal creation
- SRC020-S034: Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery)
- SRC020-S035: 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction
- SRC020-S036: 30. Cross-cutting guard tables
- SRC020-S037: 30.1 CAS predicates (complete set used above)
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops
- SRC020-S039: 30.3 Crash-point matrix (generalized)
- SRC020-S040: 31. Authorization
- SRC020-S041: 32. Audit & observability
- SRC020-S042: 33. Tests (binding acceptance criteria)
- SRC020-S043: 34. Open decisions touching this document
- SRC020-S044: 35. Dependencies
- SRC020-S045: 36. Implementation notes
- SRC020-S046: 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path)

## qa/06

[Full source guide](../../reference/source-guides/qa-06.md)

- SRC116-S001: Document preamble and metadata
- SRC116-S002: QA 06 — CONCURRENCY / RACE TESTS
- SRC116-S003: The named-race inventory, the harness, and crash-window recovery proof
- SRC116-S004: 1. Harness design
- SRC116-S005: 2. Named-race inventory (complete — every race the library names)
- SRC116-S006: 3. Crash-window recovery testing
- SRC116-S007: 4. Standards & gating
- SRC116-S008: 5. Acceptance criteria
- SRC116-S009: 6. Dependencies
- SRC116-S010: 7. New release races (CHG-0007)
- SRC116-S011: 8. Capture-scope and availability regression cases (CHG-0008; RW-001)

## database/03

[Full source guide](../../reference/source-guides/database-03.md)

- SRC030-S001: Document preamble and metadata
- SRC030-S002: DATABASE 03 — FINANCIAL LEDGER SCHEMA
- SRC030-S003: Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry
- SRC030-S004: 1. Purpose
- SRC030-S005: 2. Scope / Non-goals
- SRC030-S006: 3. `agent_float_accounts`
- SRC030-S007: 4. `agent_float_ledger_entries`
- SRC030-S008: 4.1 Immutability enforcement
- SRC030-S009: 5. `routing_exposures` and `float_holds`
- SRC030-S010: 6. `pending_reversals`
- SRC030-S011: 7. `external_transaction_refs` (unified registry)
- SRC030-S012: 8. Concurrency posture summary
- SRC030-S013: 9. Observability
- SRC030-S014: 10. Tests / acceptance criteria
- SRC030-S015: 11. Open decisions
- SRC030-S016: 12. Dependencies / implementation notes
- SRC030-S017: 12A. External-reference registry outcome transitions (MR-017)
- SRC030-S018: Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0
- SRC030-S019: 12B. Transfer and debt integrity extensions (CHG-0007)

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

## infrastructure/06

[Full source guide](../../reference/source-guides/infrastructure-06.md)

- SRC093-S001: Document preamble and metadata
- SRC093-S002: INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE
- SRC093-S003: Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set
- SRC093-S004: 1. Pool topology (normative)
- SRC093-S005: 2. Timeout pairing (normative)
- SRC093-S006: 3. Daemon set
- SRC093-S007: 4. Deploy behavior
- SRC093-S008: 5. Scaling
- SRC093-S009: 6. Failure isolation
- SRC093-S010: 7. Tests / acceptance criteria
- SRC093-S011: 8. Dependencies

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK
- SRC107-S003: Workers, the outbox publisher, and DEAD letters
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007)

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

## docs-external/integration/03

[Full source guide](../../reference/source-guides/docs-external-integration-03.md)

- SRC145-S001: Document preamble and metadata
- SRC145-S002: Lala Pay — Certification Guide
- SRC145-S003: The sandbox test suite every integration passes before production credentials issue
- SRC145-S004: 1. How certification works
- SRC145-S005: 2. Scenario suite
- SRC145-S006: A. Foundations
- SRC145-S007: B. Player & session
- SRC145-S008: C. Deposits
- SRC145-S009: D. Withdrawals
- SRC145-S010: E. Events
- SRC145-S011: E6. Reconciliation v2 (all integrations)
- SRC145-S012: E6A. Capture-limit and historical-correction behavior (CHG-0008)
- SRC145-S013: E7. Reversal / revocation events (only if you declared them)
- SRC145-S014: F. Recovery & status
- SRC145-S015: G. Non-functional
- SRC145-S016: 3. Applicability
- SRC145-S017: 4. Go-live checklist
- SRC145-S018: 5. Recertification triggers

## docs-external/integration/04

[Full source guide](../../reference/source-guides/docs-external-integration-04.md)

- SRC146-S001: Document preamble and metadata
- SRC146-S002: Lala Pay — Provider Capability Questionnaire
- SRC146-S003: Tell us what your wallet/PAM API supports; we build the adapter from your answers
- SRC146-S004: Part 1 — Identity & environments
- SRC146-S005: Part 2 — Player operations
- SRC146-S006: Part 3 — Deposits (crediting the player)
- SRC146-S007: Part 4 — Withdrawals (the critical section)
- SRC146-S008: Part 5 — Asynchronous events (if applicable)
- SRC146-S009: Part 6 — Status & reconciliation
- SRC146-S010: Part 7 — Errors, limits, operations
- SRC146-S011: Part 8 — Declaration
