# E1 source list — Tenancy, historical settings and feature-gate infrastructure

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## security/13

[Full source guide](../../reference/source-guides/security-13.md)

- SRC135-S001: Document preamble and metadata
- SRC135-S002: SECURITY 13 — DEFAULT ROLE TEMPLATES
- SRC135-S003: The SaaS-provided role templates: permission matrix, separation-of-duties rules, and the activation gate
- SRC135-S004: 1. Purpose
- SRC135-S005: 2. Scope / Non-goals
- SRC135-S006: 3. Templates (Spec §5.2)
- SRC135-S007: 4. Matrix (normative interim default)
- SRC135-S008: 5. Separation of duties (normative)
- SRC135-S009: 6. Tenant activation gate (normative)
- SRC135-S010: 7. Extension register completion (normative — supersedes the prose shorthand)
- SRC135-S011: 8. Authorization / Errors / Audit
- SRC135-S012: 9. Tests / acceptance criteria
- SRC135-S013: 10. Open decisions
- SRC135-S014: 11. Dependencies
- SRC135-S015: 12. Extension template matrix (CHG-0007; canonical meanings → security/03 §14)
- SRC135-S016: 12.1 Statement replacement role mapping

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
