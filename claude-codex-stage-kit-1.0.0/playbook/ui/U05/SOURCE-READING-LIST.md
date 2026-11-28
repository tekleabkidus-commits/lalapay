# U5 source list — Provider configuration and integration diagnostics

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## domains/04

[Full source guide](../../reference/source-guides/domains-04.md)

- SRC042-S001: Document preamble and metadata
- SRC042-S002: DOMAINS 04 — AGENT PAYMENT ACCOUNTS
- SRC042-S003: Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption
- SRC042-S004: 1. Purpose
- SRC042-S005: 2. Lifecycle
- SRC042-S006: 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1)
- SRC042-S007: 4. Routing coupling
- SRC042-S008: 5. Security & PII
- SRC042-S009: 6. Authorization / Errors / Concurrency
- SRC042-S010: 7. Observability / Tests
- SRC042-S011: 8. Open decisions
- SRC042-S012: 9. Dependencies / implementation notes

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

## domains/27

[Full source guide](../../reference/source-guides/domains-27.md)

- SRC065-S001: Document preamble and metadata
- SRC065-S002: DOMAINS 27 — PLAYER-INITIATED WITHDRAWAL CANCEL
- SRC065-S003: Feature `player_withdrawal_cancel`: letting a player release their own held balance before any payout can have begun
- SRC065-S004: 1. Purpose
- SRC065-S005: 2. Scope / Non-goals
- SRC065-S006: 3. Legality window (normative)
- SRC065-S007: 4. Mechanics (Flow 10, verbatim)
- SRC065-S008: 5. Races (normative single-winner outcomes; `qa/06` rows)
- SRC065-S009: 6. Abuse controls (Spec §20.1)
- SRC065-S010: 7. Surfaces
- SRC065-S011: 8. Toggle semantics (`domains/28 §5`)
- SRC065-S012: 9. Authorization / Errors / Audit
- SRC065-S013: 10. Adversarial
- SRC065-S014: 11. Tests / acceptance criteria
- SRC065-S015: 12. Open decisions
- SRC065-S016: 13. Dependencies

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
