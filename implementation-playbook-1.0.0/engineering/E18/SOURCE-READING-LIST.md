# E18 source list — Production readiness, cutover and operating handover

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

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

## docs-external/business/96

[Full source guide](../../reference/source-guides/docs-external-business-96.md)

- SRC142-S001: Document preamble and metadata
- SRC142-S002: 96 — BUSINESS READINESS REGISTER
- SRC142-S003: Everything Lala Pay needs as a business that no engineering document can provide
- SRC142-S004: Tier 1 — Existential (block first real money)
- SRC142-S005: Tier 2 — Commercial model (block selling)
- SRC142-S006: Tier 3 — Operational & company readiness (block scaling, not building)
- SRC142-S007: Sequencing view
- SRC142-S008: Linkage rules
- SRC142-S009: Release-2.0 policy boundaries (CHG-0007)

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

## security/10

[Full source guide](../../reference/source-guides/security-10.md)

- SRC132-S001: Document preamble and metadata
- SRC132-S002: SECURITY 10 — SECURITY TESTING & PENTEST
- SRC132-S003: The testing program: tool mapping, business-logic focus, and custom financial-race harnesses
- SRC132-S004: 1. Philosophy
- SRC132-S005: 2. Tool → authorized test-case mapping
- SRC132-S006: 3. Custom race/business-logic harness suite (normative — the differentiator)
- SRC132-S007: 4. Program cadence
- SRC132-S008: 5. Finding management
- SRC132-S009: 6. Acceptance criteria
- SRC132-S010: 7. Dependencies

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

## infrastructure/09

[Full source guide](../../reference/source-guides/infrastructure-09.md)

- SRC096-S001: Document preamble and metadata
- SRC096-S002: INFRASTRUCTURE 09 — BACKUP & DISASTER RECOVERY
- SRC096-S003: Backup inventory, PITR posture, restore procedures, RPO/RTO targets, DR rehearsal, and the financial rules that constrain recovery
- SRC096-S004: 1. What is backed up (normative inventory)
- SRC096-S005: 2. Restore rules (normative — the financial constraints)
- SRC096-S006: 3. RPO / RTO targets
- SRC096-S007: 4. DR rehearsal (normative cadence)
- SRC096-S008: 5. Failure scenarios → procedures
- SRC096-S009: 6. Monitoring
- SRC096-S010: 7. Tests / acceptance criteria
- SRC096-S011: 8. Dependencies
- SRC096-S012: 9. Retained financial evidence added by release 2.0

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

## docs-external/tenant/09

[Full source guide](../../reference/source-guides/docs-external-tenant-09.md)

- SRC157-S001: Document preamble and metadata
- SRC157-S002: Lala Pay — Sales One-Pager
- SRC157-S003: Agent-powered deposits & withdrawals for betting operators in Ethiopia
- SRC157-S004: The problem
- SRC157-S005: The product
- SRC157-S006: How it works
- SRC157-S007: Why operators choose it
- SRC157-S008: What it isn't
- SRC157-S009: Numbers that matter to your finance team
- SRC157-S010: Commercial
- SRC157-S011: Next step

## docs-external/tenant/15

[Full source guide](../../reference/source-guides/docs-external-tenant-15.md)

- SRC158-S001: Document preamble and metadata
- SRC158-S002: Lala Pay — Product Deck Outline
- SRC158-S003: 13 slides for the operator sales conversation; talking points per slide

## docs-external/web/11

[Full source guide](../../reference/source-guides/docs-external-web-11.md)

- SRC160-S001: Document preamble and metadata
- SRC160-S002: Lala Pay — Website Copy
- SRC160-S003: Full copy deck for lalapay.example — placeholders marked [BLOCKED: …] where business inputs are pending
- SRC160-S004: HOME
- SRC160-S005: The payment rails behind Ethiopia's betting industry.
- SRC160-S006: HOW IT WORKS
- SRC160-S007: FOR OPERATORS
- SRC160-S008: Your brand. Our agent infrastructure.
- SRC160-S009: FOR AGENTS
- SRC160-S010: Earn by moving money you already know how to move.
- SRC160-S011: DEVELOPERS
- SRC160-S012: An API that respects your on-call rotation.
- SRC160-S013: SECURITY & TRUST
- SRC160-S014: Built like the financial system it is.
- SRC160-S015: CONTACT
- SRC160-S016: Publication gates (internal)
