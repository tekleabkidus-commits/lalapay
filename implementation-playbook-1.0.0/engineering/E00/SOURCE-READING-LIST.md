# E0 source list — Foundation, documentation baseline and delivery pipeline

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification
- SRC080-S004: 1. Purpose
- SRC080-S005: 2. Sequencing principles
- SRC080-S006: 3. Epic map (overview)
- SRC080-S007: 4. Epics in detail
- SRC080-S008: E0 — Foundation & CI skeleton
- SRC080-S009: E1 — Tenancy & TenantContext
- SRC080-S010: E2 — Identity, IAM/RBAC, dual approval
- SRC080-S011: E3 — Digital Float Ledger core
- SRC080-S012: E4 — Agents, hierarchy, payment accounts
- SRC080-S013: E5 — Provider abstraction, FakeProvider, idempotency & journal
- SRC080-S014: E6 — Deposits
- SRC080-S015: E7 — Withdrawals
- SRC080-S016: E8 — Manual Deposits
- SRC080-S017: E9 — Iframe checkout
- SRC080-S018: E10 — Routing & Presence
- SRC080-S019: E11 — Realtime, notifications, Manual Refresh, Telegram
- SRC080-S020: E12 — Ranking
- SRC080-S021: E13 — Fraud & Risk Center
- SRC080-S022: E14 — Reporting, Support Lookup, Closing
- SRC080-S023: E15 — Reconciliation, Health Center, Emergency Controls
- SRC080-S024: E16 — Hardening
- SRC080-S025: E17 — Real provider adapters & certification [Paydrom-gated]
- SRC080-S026: E18 — Production readiness & go-live
- SRC080-S027: 5. Cross-epic tracks (continuous)
- SRC080-S028: 6. Suggested team allocation
- SRC080-S029: 7. Open decisions affecting the roadmap
- SRC080-S030: 8. Acceptance criteria for this roadmap
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007)
- SRC080-S033: Release-2.1 review follow-up (CHG-0008)

## implementation/02

[Full source guide](../../reference/source-guides/implementation-02.md)

- SRC081-S001: Document preamble and metadata
- SRC081-S002: IMPLEMENTATION 02 — MODULE DEPENDENCY MAP
- SRC081-S003: Allowed dependency edges between modules, build order, and violation policy
- SRC081-S004: 1. Purpose
- SRC081-S005: 2. Layered graph
- SRC081-S006: 3. NORMATIVE allowed-edge rules
- SRC081-S007: 4. Enforcement
- SRC081-S008: 5. Build order derivation
- SRC081-S009: 6. Failure modes this map prevents
- SRC081-S010: 7. Tests / acceptance criteria
- SRC081-S011: 8. Open decisions
- SRC081-S012: 9. Dependencies / implementation notes
- SRC081-S013: Addendum (CHG-0005) — placement of the release-1.5.0 modules
- SRC081-S014: Release-2.0 edges and closure boundary (CHG-0007)

## implementation/03

[Full source guide](../../reference/source-guides/implementation-03.md)

- SRC082-S001: Document preamble and metadata
- SRC082-S002: IMPLEMENTATION 03 — DEVELOPMENT STANDARDS
- SRC082-S003: Binding Laravel/PHP and React/TypeScript coding rules for this platform
- SRC082-S004: 1. Purpose
- SRC082-S005: 2. Backend — Laravel/PHP rules (DS-B)
- SRC082-S006: 3. Frontend — React/TypeScript rules (DS-F)
- SRC082-S007: 4. Testing standards (both stacks)
- SRC082-S008: 5. Code review & merge
- SRC082-S009: 6. Error handling
- SRC082-S010: 7. Observability standards
- SRC082-S011: 8. Edge cases / failure modes
- SRC082-S012: 9. Tests / acceptance criteria
- SRC082-S013: 9.1 Repeatable documentation regressions
- SRC082-S014: 10. Open decisions
- SRC082-S015: 11. Dependencies / implementation notes
- SRC082-S016: 12. Additional release-2.0 standards (CHG-0007)

## implementation/04

[Full source guide](../../reference/source-guides/implementation-04.md)

- SRC083-S001: Document preamble and metadata
- SRC083-S002: IMPLEMENTATION 04 — CODE REVIEW CHECKLISTS
- SRC083-S003: Per-PR-type review checklists; the Financial PR checklist is strict by design
- SRC083-S004: 1. General rules for all reviews
- SRC083-S005: 2. Financial PR checklist (strict)
- SRC083-S006: 3. API PR checklist
- SRC083-S007: 4. Frontend PR checklist
- SRC083-S008: 5. Security PR checklist
- SRC083-S009: 6. Migration PR checklist
- SRC083-S010: 7. Provider adapter PR checklist
- SRC083-S011: 8. Queue/worker PR checklist
- SRC083-S012: 9. Realtime PR checklist
- SRC083-S013: 10. Acceptance criteria for this document
- SRC083-S014: 11. Open decisions
- SRC083-S015: 12. Dependencies / implementation notes
- SRC083-S016: 13. Release-2.0 review additions (CHG-0007)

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

## implementation/08

[Full source guide](../../reference/source-guides/implementation-08.md)

- SRC087-S001: Document preamble and metadata
- SRC087-S002: IMPLEMENTATION 08 — DOCUMENT VERSIONING AND CHANGE CONTROL
- SRC087-S003: Front-matter, bump rules, the docs manifest, review quorum, and the library changelog
- SRC087-S004: 1. Purpose
- SRC087-S005: 2. Scope / Non-goals
- SRC087-S006: 3. Front-matter schema (normative — every document)
- SRC087-S007: 4. Bump rules (normative)
- SRC087-S008: 5. Library release and manifest
- SRC087-S009: 6. Docs-lint obligations (CI, blocking)
- SRC087-S010: 7. Review quorum (normative)
- SRC087-S011: 8. Tests / acceptance criteria
- SRC087-S012: 9. Open decisions
- SRC087-S013: 10. Dependencies
- SRC087-S014: 11. Review record versus activation evidence

## backend/01

[Full source guide](../../reference/source-guides/backend-01.md)

- SRC017-S001: Document preamble and metadata
- SRC017-S002: BACKEND 01 — BACKEND ARCHITECTURE
- SRC017-S003: The modular monolith: layering, module inventory, ownership, and dependency rules
- SRC017-S004: 1. Purpose
- SRC017-S005: 2. Architecture decision
- SRC017-S006: 3. Layering (per module)
- SRC017-S007: 4. Module inventory & ownership matrix
- SRC017-S008: 5. Dependency rules
- SRC017-S009: 6. Transaction boundary philosophy
- SRC017-S010: 7. Failure-mode overview (per layer)
- SRC017-S011: 8. Observability
- SRC017-S012: 9. Tests / acceptance criteria
- SRC017-S013: 10. Open decisions
- SRC017-S014: 11. Dependencies / implementation notes

## backend/02

[Full source guide](../../reference/source-guides/backend-02.md)

- SRC018-S001: Document preamble and metadata
- SRC018-S002: BACKEND 02 — LARAVEL MODULE STRUCTURE
- SRC018-S003: Concrete project layout realizing the modular monolith
- SRC018-S004: 1. Purpose
- SRC018-S005: 2. Top-level layout
- SRC018-S006: 3. Per-module skeleton (worked example: Withdrawals)
- SRC018-S007: 4. Naming & conventions
- SRC018-S008: 5. Service provider responsibilities
- SRC018-S009: 6. Guard/middleware stacks per surface
- SRC018-S010: 7. Tests / acceptance criteria
- SRC018-S011: 8. Dependencies / implementation notes
- SRC018-S012: 11. Release 2.0 module placement

## database/11

[Full source guide](../../reference/source-guides/database-11.md)

- SRC038-S001: Document preamble and metadata
- SRC038-S002: DATABASE 11 — MIGRATION STANDARDS
- SRC038-S003: How the schema evolves without breaking money, rolling deployments, or history
- SRC038-S004: 1. Purpose
- SRC038-S005: 2. Scope / Non-goals
- SRC038-S006: 3. The four-phase rule
- SRC038-S007: 4. Hard rules (migration lint enforces)
- SRC038-S008: 5. Status-value evolution protocol
- SRC038-S009: 6. Rollback compatibility
- SRC038-S010: 7. Queue payload compatibility
- SRC038-S011: 8. Migration hygiene
- SRC038-S012: 9. Edge cases / failure modes
- SRC038-S013: 10. Tests / acceptance criteria
- SRC038-S014: 11. Open decisions
- SRC038-S015: 12. Dependencies / implementation notes
- SRC038-S016: Addendum (CHG-0005) — notes for release 1.5.0 migrations
- SRC038-S017: 13. Release 2.0 conformance migration sequence

## security/12

[Full source guide](../../reference/source-guides/security-12.md)

- SRC134-S001: Document preamble and metadata
- SRC134-S002: SECURITY 12 — SECURE SDLC
- SRC134-S003: Security integrated into the development lifecycle: gates, blocking rules, provenance
- SRC134-S004: 1. The gated pipeline (security view of `infrastructure/11 §1`)
- SRC134-S005: 2. Per-stage security content (normative)
- SRC134-S006: 3. Blocking rules (normative)
- SRC134-S007: 4. Provenance & change integrity
- SRC134-S008: 5. Continuous posture
- SRC134-S009: 6. Acceptance criteria
- SRC134-S010: 7. Dependencies

## infrastructure/01

[Full source guide](../../reference/source-guides/infrastructure-01.md)

- SRC088-S001: Document preamble and metadata
- SRC088-S002: INFRASTRUCTURE 01 — LARAVEL CLOUD ARCHITECTURE
- SRC088-S003: Hosting topology on Laravel Cloud: components, allocation, and the verification register
- SRC088-S004: 1. Purpose
- SRC088-S005: 2. Topology
- SRC088-S006: 3. Verification register (the VERIFY list)
- SRC088-S007: 4. Environment/runtime baseline
- SRC088-S008: 5. Tests / acceptance criteria
- SRC088-S009: 6. Dependencies

## 00-README

[Full source guide](../../reference/source-guides/00-readme.md)

- SRC002-S001: Document preamble and metadata
- SRC002-S002: 00 — MASTER DOCUMENTATION INDEX
- SRC002-S003: Multi-Tenant Betting Agent Payment Platform — Engineering Documentation Library
- SRC002-S004: 1. Purpose
- SRC002-S005: 2. Directory structure
- SRC002-S006: 3. Normative ownership registry
- SRC002-S007: 4. Document classification
- SRC002-S008: 5. Reading paths per team
- SRC002-S009: 6. Terminology glossary
- SRC002-S010: 7. Entity & state-machine glossary
- SRC002-S011: 8. Financial terminology glossary
- SRC002-S012: 9. Generation tracker
- SRC002-S013: 10. Cross-reference map (core rules → consumers)
- SRC002-S014: 11. Conventions used across the library
- SRC002-S015: 12. Release 2.0 reading guide

## 97

[Full source guide](../../reference/source-guides/97.md)

- SRC004-S001: Document preamble and metadata
- SRC004-S002: 97 — CONSISTENCY MATRIX
- SRC004-S003: Core-requirement traceability: Spec → frontend → backend → database constraint → API → security control → test → observability
- SRC004-S004: 1. Reading the matrix
- SRC004-S005: 2. Financial invariants
- SRC004-S006: 3. Deposit rules
- SRC004-S007: 4. Withdrawal rules
- SRC004-S008: 5. Platform rules
- SRC004-S009: 5A. Release 1.5.0 rows (CHG-0005 — gap batch A/B, feature toggles, items 10/11)
- SRC004-S010: 6. Maintenance rules
- SRC004-S011: 7. Release 2.0 traceability (CHG-0007)
- SRC004-S012: 8. Independent-review follow-up traceability (CHG-0008)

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

## CHANGELOG

[Full source guide](../../reference/source-guides/changelog.md)

- SRC001-S001: Document preamble and metadata
- SRC001-S002: CHANGELOG — Lala Pay Engineering Documentation Library
- SRC001-S003: 2.1.0 — 2026-09-06 — CHG-0008 — Independent-review follow-up
- SRC001-S004: RW-003 historical annotation
- SRC001-S005: Classification consistency found by the new verifier
- SRC001-S006: Changed live files
- SRC001-S007: Historical CHG-0000 baseline
- SRC001-S008: 2.0.0 — 2026-09-06 — CHG-0007 — Integrated six-item update
- SRC001-S009: 1.5.1 — 2026-09-05 — CHG-0006 — Correction release (external contract review RV-001…RV-006)
- SRC001-S010: 1.5.0 — 2026-08-26 — CHG-0005 — Gap batch A/B + feature-toggle framework
- SRC001-S011: 1.4.0 — 2026-08-26 — CHG-0004 — Converged (recheck-3 tail)
- SRC001-S012: 1.3.0 — 2026-08-26 — CHG-0003 — R2 closed
- SRC001-S013: 1.2.0 — 2026-08-26 — CHG-0002 — Recheck closed
- SRC001-S014: 1.1.0 — 2026-08-26 — CHG-0001 — P0 fixed
- SRC001-S015: 1.0.0 — 2026-08-26 — Original library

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

## infrastructure/02

[Full source guide](../../reference/source-guides/infrastructure-02.md)

- SRC089-S001: Document preamble and metadata
- SRC089-S002: INFRASTRUCTURE 02 — ENVIRONMENTS
- SRC089-S003: The environment set, separation guarantees, promotion path, and configuration discipline
- SRC089-S004: 1. Environment inventory (normative)
- SRC089-S005: 2. Separation guarantees (normative)
- SRC089-S006: 3. Configuration discipline
- SRC089-S007: 4. Promotion path
- SRC089-S008: 5. Tests / acceptance criteria
- SRC089-S009: 6. Dependencies

## infrastructure/03

[Full source guide](../../reference/source-guides/infrastructure-03.md)

- SRC090-S001: Document preamble and metadata
- SRC090-S002: INFRASTRUCTURE 03 — NETWORK AND EDGE
- SRC090-S003: Domains, TLS, surface exposure, IP controls, security headers at the edge, rate-limit placement, and static-asset delivery
- SRC090-S004: 1. Surface exposure model (normative)
- SRC090-S005: 2. TLS and domains
- SRC090-S006: 3. Edge vs application responsibilities (normative)
- SRC090-S007: 4. Static assets and the PWA
- SRC090-S008: 5. Egress
- SRC090-S009: 6. Tests / acceptance criteria
- SRC090-S010: 7. Dependencies

## infrastructure/04

[Full source guide](../../reference/source-guides/infrastructure-04.md)

- SRC091-S001: Document preamble and metadata
- SRC091-S002: INFRASTRUCTURE 04 — POSTGRESQL INFRASTRUCTURE
- SRC091-S003: The financial database: session settings, pooling, replicas, maintenance, health
- SRC091-S004: 1. Session settings (normative values — the `backend/04 §4.6` contract)
- SRC091-S005: 2. Pooling
- SRC091-S006: 3. Replicas
- SRC091-S007: 4. Maintenance & hygiene
- SRC091-S008: 5. Health & alerts
- SRC091-S009: 6. Tests / acceptance criteria
- SRC091-S010: 7. Dependencies
- SRC091-S011: 9. Statement admission deployment gate (CHG-0007)

## infrastructure/05

[Full source guide](../../reference/source-guides/infrastructure-05.md)

- SRC092-S001: Document preamble and metadata
- SRC092-S002: INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE
- SRC092-S003: The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture
- SRC092-S004: 1. The rule above all
- SRC092-S005: 2. Usage inventory (normative — closed list; additions amend this table)
- SRC092-S006: 3. Persistence & eviction posture
- SRC092-S007: 4. Topology
- SRC092-S008: 5. Health & alerts
- SRC092-S009: 6. Tests / acceptance criteria
- SRC092-S010: 7. Dependencies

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

## database/01

[Full source guide](../../reference/source-guides/database-01.md)

- SRC028-S001: Document preamble and metadata
- SRC028-S002: DATABASE 01 — POSTGRESQL ARCHITECTURE
- SRC028-S003: The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority
- SRC028-S004: 1. Purpose
- SRC028-S005: 2. Scope / Non-goals
- SRC028-S006: 3. PostgreSQL as sole financial authority
- SRC028-S007: 4. Database roles
- SRC028-S008: 5. Transaction isolation
- SRC028-S009: 6. Timeout classes
- SRC028-S010: 7. Extensions
- SRC028-S011: 8. Connections and pooling
- SRC028-S012: 9. Logical layout
- SRC028-S013: 10. Time authority and closure admission
- SRC028-S014: 11. Concurrency
- SRC028-S015: 12. Security
- SRC028-S016: 13. Observability
- SRC028-S017: 14. Edge cases / failure modes
- SRC028-S018: 15. Tests / acceptance criteria
- SRC028-S019: 16. Open decisions
- SRC028-S020: 17. Dependencies / implementation notes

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

## database/10

[Full source guide](../../reference/source-guides/database-10.md)

- SRC037-S001: Document preamble and metadata
- SRC037-S002: DATABASE 10 — INDEXING, PARTITIONING & PERFORMANCE
- SRC037-S003: The consolidated index register, partition thresholds and procedure, hot-row strategy, vacuum posture, and replica offloading
- SRC037-S004: 1. Purpose
- SRC037-S005: 2. Prime directive
- SRC037-S006: 3. Indexing conventions
- SRC037-S007: 4. Consolidated secondary-index register
- SRC037-S008: 5. Hot-row strategy — `agent_float_accounts` and friends
- SRC037-S009: 6. Partitioning
- SRC037-S010: 7. Vacuum, bloat, and churn
- SRC037-S011: 8. Read offloading & optional defenses
- SRC037-S012: 9. Query budgets
- SRC037-S013: 10. Observability
- SRC037-S014: 11. Edge cases / failure modes
- SRC037-S015: 12. Tests / acceptance criteria
- SRC037-S016: 13. Open decisions
- SRC037-S017: 14. Dependencies / implementation notes
- SRC037-S018: 15. Release 2.0 secondary index register

## infrastructure/11

[Full source guide](../../reference/source-guides/infrastructure-11.md)

- SRC098-S001: Document preamble and metadata
- SRC098-S002: INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK
- SRC098-S003: The release pipeline, sequencing rules, and the rollback contract
- SRC098-S004: 1. Pipeline (normative stages)
- SRC098-S005: 2. Production sequencing (normative)
- SRC098-S006: 3. Post-deploy verification
- SRC098-S007: 4. Rollback contract (normative)
- SRC098-S008: 5. Emergency ("hotfix") path
- SRC098-S009: 6. Tests / acceptance criteria
- SRC098-S010: 7. Dependencies
- SRC098-S011: 8. Release 2.0 compatibility floor

## api/01

[Full source guide](../../reference/source-guides/api-01.md)

- SRC007-S001: Document preamble and metadata
- SRC007-S002: API 01 — API ARCHITECTURE
- SRC007-S003: Shared contract conventions for all six surfaces
- SRC007-S004: 1. Purpose
- SRC007-S005: 2. Money (normative — restated because everything depends on it)
- SRC007-S006: 3. Identifiers & references
- SRC007-S007: 4. Timestamps, versions, envelopes
- SRC007-S008: 5. Lists: pagination, filtering, sorting
- SRC007-S009: 6. Mutations
- SRC007-S010: 7. Rate limiting
- SRC007-S011: 8. Content & transport
- SRC007-S012: 9. Documentation & generation (normative toolchain rule)
- SRC007-S013: 10. Tests / acceptance criteria
- SRC007-S014: 11. Dependencies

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

## backend/10

[Full source guide](../../reference/source-guides/backend-10.md)

- SRC026-S001: Document preamble and metadata
- SRC026-S002: BACKEND 10 — ERROR HANDLING
- SRC026-S003: Exception taxonomy, propagation rules, retry classification, surface boundaries, and the anti-patterns that are merge-blockers
- SRC026-S004: 1. Purpose
- SRC026-S005: 2. Scope / Non-goals
- SRC026-S006: 3. Exception taxonomy (normative)
- SRC026-S007: 4. Propagation rules
- SRC026-S008: 5. Retry classification
- SRC026-S009: 6. Surface boundaries
- SRC026-S010: 7. Observability of errors
- SRC026-S011: 8. Edge cases / failure modes
- SRC026-S012: 9. Prohibited patterns (merge-blockers)
- SRC026-S013: 10. Tests / acceptance criteria
- SRC026-S014: 11. Open decisions
- SRC026-S015: 12. Dependencies / implementation notes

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

## database/09

[Full source guide](../../reference/source-guides/database-09.md)

- SRC036-S001: Document preamble and metadata
- SRC036-S002: DATABASE 09 — AUDIT, FRAUD & REPORTING SCHEMA
- SRC036-S003: Audit events, transaction state events, outbox, fraud rules/signals/flags, player refs + PII vault, and reporting read-model discipline
- SRC036-S004: 1. Purpose
- SRC036-S005: 2. Scope / Non-goals
- SRC036-S006: 3. `audit_events` — usage discipline
- SRC036-S007: 4. `transaction_state_events` — the timeline
- SRC036-S008: 5. `outbox_messages` — usage discipline
- SRC036-S009: 6. Fraud tables
- SRC036-S010: 7. Player refs & PII vault
- SRC036-S011: 8. `notification_deliveries`
- SRC036-S012: 9. Reporting read-model discipline (schema-level rules)
- SRC036-S013: 10. Query paths and indexes
- SRC036-S014: 11. Authorization
- SRC036-S015: 12. Concurrency
- SRC036-S016: 13. Observability
- SRC036-S017: 14. Edge cases / failure modes
- SRC036-S018: 15. Tests / acceptance criteria
- SRC036-S019: 16. Open decisions
- SRC036-S020: 17. Dependencies / implementation notes
- SRC036-S021: 18. Reporting captures, revision notices and debt evidence (CHG-0007)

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

## qa/01

[Full source guide](../../reference/source-guides/qa-01.md)

- SRC111-S001: Document preamble and metadata
- SRC111-S002: QA 01 — QA STRATEGY
- SRC111-S003: Test taxonomy, coverage philosophy, and the map from every "binding test" to its suite
- SRC111-S004: 1. Philosophy (normative)
- SRC111-S005: 2. Taxonomy → suite → what it proves
- SRC111-S006: 3. Coverage philosophy
- SRC111-S007: 4. Shared infrastructure
- SRC111-S008: 5. Gate mapping
- SRC111-S009: 6. Acceptance criteria
- SRC111-S010: 7. Dependencies

## qa/03

[Full source guide](../../reference/source-guides/qa-03.md)

- SRC113-S001: Document preamble and metadata
- SRC113-S002: QA 03 — INTEGRATION TESTS
- SRC113-S003: Framework + PostgreSQL + Redis: wiring, validation, policy, constraints, migrations
- SRC113-S004: 1. Scope
- SRC113-S005: 2. Inventory
- SRC113-S006: 3. Standards
- SRC113-S007: 4. Acceptance criteria
- SRC113-S008: 5. Dependencies
- SRC113-S009: Release 2.0 conformance obligations (CHG-0007)
