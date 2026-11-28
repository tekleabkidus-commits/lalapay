# U18 source list — Onboarding, training and production UI readiness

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

## implementation/07

[Full source guide](../../reference/source-guides/implementation-07.md)

- SRC086-S001: Document preamble and metadata
- SRC086-S002: IMPLEMENTATION 07 — GO-LIVE CHECKLIST
- SRC086-S003: First-production cutover and first-tenant activation
- SRC086-S004: 1. Purpose
- SRC086-S005: 2. Roles for the go-live window
- SRC086-S006: 3. T-minus (days before)
- SRC086-S007: 4. Cutover (T-0)
- SRC086-S008: 5. Progressive opening
- SRC086-S009: 6. Hypercare (first 2 weeks, adjustable)
- SRC086-S010: 7. Abort/rollback rules during the window
- SRC086-S011: 8. Subsequent tenant activations (abbreviated run)
- SRC086-S012: 9. Go-live record
- SRC086-S013: 10. Open decisions
- SRC086-S014: 11. Dependencies / implementation notes
- SRC086-S015: 12. Release-2.0 activation checks (CHG-0007)

## docs-external/tenant/07

[Full source guide](../../reference/source-guides/docs-external-tenant-07.md)

- SRC155-S001: Document preamble and metadata
- SRC155-S002: Lala Pay — Tenant Onboarding Guide
- SRC155-S003: From signed agreement to first live transaction, step by step
- SRC155-S004: 1. What you get as a tenant
- SRC155-S005: 2. Onboarding stages
- SRC155-S006: Stage 1 — Commercial & compliance (before any configuration)
- SRC155-S007: Stage 2 — Tenant configuration (Lala Pay + you, ~1 session)
- SRC155-S008: Stage 3 — Staff onboarding
- SRC155-S009: Stage 4 — Agent onboarding
- SRC155-S010: Stage 5 — Integration
- SRC155-S011: Stage 6 — Controlled go-live
- SRC155-S012: 3. The rules that surprise new tenants (read twice)
- SRC155-S013: 4. Ongoing operations rhythm
- SRC155-S014: 5. Support
- SRC155-S015: 6. Release-2.0 onboarding checks

## docs-external/tenant/08

[Full source guide](../../reference/source-guides/docs-external-tenant-08.md)

- SRC156-S001: Document preamble and metadata
- SRC156-S002: Lala Pay — Backoffice User Guide
- SRC156-S003: What each role does, screen by screen
- SRC156-S004: 1. Orientation (all roles)
- SRC156-S005: 2. Finance role
- SRC156-S006: 3. Agent Manager role
- SRC156-S007: 4. Support role
- SRC156-S008: 5. Risk / Fraud role
- SRC156-S009: 6. Tenant Admin role
- SRC156-S010: 7. Things the backoffice will refuse to do (and why)
- SRC156-S011: 8. Daily statements you can finish reconciling
- SRC156-S012: 9. Daily-limit examples
- SRC156-S013: 10. Debt Write-offs (approved policy required)
- SRC156-S014: 11. Parent-to-sub-agent Float Transfers (optional)

## docs-external/agent/10

[Full source guide](../../reference/source-guides/docs-external-agent-10.md)

- SRC141-S001: Document preamble and metadata
- SRC141-S002: Lala Pay — Agent Handbook
- SRC141-S003: Your guide to earning with Lala Pay — and the rules that protect your money
- SRC141-S004: 1. How you earn
- SRC141-S005: 2. Your float — the one balance that matters
- SRC141-S006: 3. Being available
- SRC141-S007: 4. Handling a deposit
- SRC141-S008: 5. Handling a withdrawal
- SRC141-S009: 6. The five rules that are never negotiable
- SRC141-S010: 7. Your accounts, Telegram, and security
- SRC141-S011: 8. When things go wrong
- SRC141-S012: 9. Getting help
- SRC141-S013: 10. Sending float to your sub-agent (when enabled)
- SRC141-S014: 11. Understanding daily allowances and statements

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
