# E18 source list — Production readiness, cutover and operating handover

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Global authority sources always apply. The section queue below includes the reviewed mappings for this stage and explicitly unreviewed document fallbacks; it is navigation, not complete semantic or implementation coverage. Full text remains in the guides.

## 00-README

[Full source guide](../../reference/source-guides/00-readme.md)

- SRC002-S001: Document preamble and metadata — document-level fallback; queue E0.01
- SRC002-S002: 00 — MASTER DOCUMENTATION INDEX — document-level fallback; queue E0.01
- SRC002-S003: Multi-Tenant Betting Agent Payment Platform — Engineering Documentation Library — document-level fallback; queue E0.01
- SRC002-S004: 1. Purpose — document-level fallback; queue E0.01
- SRC002-S005: 2. Directory structure — document-level fallback; queue E0.01
- SRC002-S006: 3. Normative ownership registry — document-level fallback; queue E0.01
- SRC002-S007: 4. Document classification — document-level fallback; queue E0.01
- SRC002-S008: 5. Reading paths per team — document-level fallback; queue E0.01
- SRC002-S009: 6. Terminology glossary — document-level fallback; queue E0.01
- SRC002-S010: 7. Entity & state-machine glossary — document-level fallback; queue E0.01
- SRC002-S011: 8. Financial terminology glossary — document-level fallback; queue E0.01
- SRC002-S012: 9. Generation tracker — document-level fallback; queue E0.01
- SRC002-S013: 10. Cross-reference map (core rules → consumers) — document-level fallback; queue E0.01
- SRC002-S014: 11. Conventions used across the library — document-level fallback; queue E0.01
- SRC002-S015: 12. Release 2.0 reading guide — document-level fallback; queue E0.01

## spec/ERRATA-V4.4

[Full source guide](../../reference/source-guides/spec-errata-v4-4.md)

- SRC136-S001: Document preamble and metadata — document-level fallback; queue E0.01
- SRC136-S002: ERRATA — Authoritative V4.4 Specification — document-level fallback; queue E0.01
- SRC136-S003: Recorded deviations of the engineering library from the frozen prose baseline (R-001) — document-level fallback; queue E0.01
- SRC136-S004: Release 2.0 amendments (CHG-0007) — document-level fallback; queue E0.01
- SRC136-S005: Release 2.1 clarification of amendment 14 (CHG-0008; spec-conformant) — document-level fallback; queue E0.01

## spec/agent_payment_platform_authoritative_v4_4_Final

[Full source guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md)

- SRC139-S146: 16.20 Redirect Handover Context — section-level; queue E7.04,U7.01,E18.01
- SRC139-S202: 26.9 DEBIT_AND_REFUND Safe Cancellation Requirement — section-level; queue E7.02,E7.05,E17.03,E18.01
- SRC139-S215: 29.1 Locked technology direction — section-level; queue E0.02,E0.03,U0.03,E18.02
- SRC139-S287: 37A.17 Secure development pipeline — section-level; queue E0.06,E16.01,E18.02
- SRC139-S288: 37A.18 Production penetration testing — section-level; queue E16.02,E18.02
- SRC139-S289: 37A.19 Bug bounty / vulnerability disclosure — section-level; queue E18.05
- SRC139-S290: 37A.20 Security evidence — section-level; queue E16.01,E18.02
- SRC139-S310: 38.6 PII Snapshot Retention and Crypto-Erasure — section-level; queue E2.06,E4.04,E2.07,E18.01
- SRC139-S365: 45. Final Product Definition — section-level; queue E0.01,E18.02,U18.05
- SRC139-S373: 48. Non-Functional Requirements — section-level; queue E16.04,E16.05,E1.06,E15.05,E18.01,U18.02
- SRC139-S374: 48.1 Reliability / disaster recovery — section-level; queue E16.05,E18.02
- SRC139-S375: 48.2 Retention — section-level; queue E18.01,E2.07,E15.05
- SRC139-S376: 48.3 Tenant offboarding — section-level; queue E1.06,E18.03,U18.02
- SRC139-S412: 50. Open Business Decisions / Validation Items — section-level; queue E18.01
- SRC139-S413: 50.1 V4 Remaining Business Decisions — section-level; queue E18.01,E13.03,E12.05,E7.04
- SRC139-S414: 51. Laravel / Laravel Cloud Verification Notes — section-level; queue E0.03,E0.06,E18.02
- SRC139-S415: 52. Laravel-Specific Definition of Done — section-level; queue E16.01,E16.02,E16.03,E18.02

## implementation/06

[Full source guide](../../reference/source-guides/implementation-06.md)

- SRC085-S001: Document preamble and metadata — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S003: The gate between feature-complete and go-live preparation — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S004: 1. Purpose — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S005: 2. Financial integrity **[all BLOCKER]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S006: 3. State machines & business rules — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S007: 4. Security **[items 1–5 BLOCKER]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S008: 5. Infrastructure & operations — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S009: 6. Performance & capacity — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S010: 7. Data & configuration readiness — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S011: 8. Provider & integration readiness — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S012: 9. Documentation & decision hygiene — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S013: 10. Exit — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S014: 11. Open decisions — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S015: 12. Dependencies / implementation notes — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S017: Capture and documentation follow-up gates (CHG-0008) — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05

## implementation/07

[Full source guide](../../reference/source-guides/implementation-07.md)

- SRC086-S001: Document preamble and metadata — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S002: IMPLEMENTATION 07 — GO-LIVE CHECKLIST — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S003: First-production cutover and first-tenant activation — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S004: 1. Purpose — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S005: 2. Roles for the go-live window — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S006: 3. T-minus (days before) — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S007: 4. Cutover (T-0) — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S008: 5. Progressive opening — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S009: 6. Hypercare (first 2 weeks, adjustable) — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S010: 7. Abort/rollback rules during the window — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S011: 8. Subsequent tenant activations (abbreviated run) — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S012: 9. Go-live record — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S013: 10. Open decisions — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S014: 11. Dependencies / implementation notes — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC086-S015: 12. Release-2.0 activation checks (CHG-0007) — document-level fallback; queue E18.03,E18.04,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05

## docs-external/business/96

[Full source guide](../../reference/source-guides/docs-external-business-96.md)

- SRC142-S001: Document preamble and metadata — document-level fallback; queue E18.01
- SRC142-S002: 96 — BUSINESS READINESS REGISTER — document-level fallback; queue E18.01
- SRC142-S003: Everything Lala Pay needs as a business that no engineering document can provide — document-level fallback; queue E18.01
- SRC142-S004: Tier 1 — Existential (block first real money) — document-level fallback; queue E18.01
- SRC142-S005: Tier 2 — Commercial model (block selling) — document-level fallback; queue E18.01
- SRC142-S006: Tier 3 — Operational & company readiness (block scaling, not building) — document-level fallback; queue E18.01
- SRC142-S007: Sequencing view — document-level fallback; queue E18.01
- SRC142-S008: Linkage rules — document-level fallback; queue E18.01
- SRC142-S009: Release-2.0 policy boundaries (CHG-0007) — document-level fallback; queue E18.01

## docs-external/tenant/07

[Full source guide](../../reference/source-guides/docs-external-tenant-07.md)

- SRC155-S001: Document preamble and metadata — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S002: Lala Pay — Tenant Onboarding Guide — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S003: From signed agreement to first live transaction, step by step — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S004: 1. What you get as a tenant — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S005: 2. Onboarding stages — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S006: Stage 1 — Commercial & compliance (before any configuration) — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S007: Stage 2 — Tenant configuration (Lala Pay + you, ~1 session) — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S008: Stage 3 — Staff onboarding — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S009: Stage 4 — Agent onboarding — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S010: Stage 5 — Integration — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S011: Stage 6 — Controlled go-live — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S012: 3. The rules that surprise new tenants (read twice) — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S013: 4. Ongoing operations rhythm — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S014: 5. Support — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S015: 6. Release-2.0 onboarding checks — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05

## docs-external/tenant/16

[Full source guide](../../reference/source-guides/docs-external-tenant-16.md)

- SRC159-S001: Document preamble and metadata — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S002: Lala Pay — SLA Schedule & Incident Communications — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S003: The service-level commitments template and the exact words we use when things break — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S004: Part A — SLA Schedule (MSA attachment template) — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S005: A1. Service availability — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S006: A2. Support response & resolution targets — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S007: A3. Transaction-processing service levels — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S008: A4. Maintenance — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S009: A5. Incident communication commitments — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S010: Part B — Status page copy — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S011: Part C — Incident notification templates — document-level fallback; queue E15.05,E18.01,E18.05,U18.04
- SRC159-S012: Part D — Internal mapping (not distributed) — document-level fallback; queue E15.05,E18.01,E18.05,U18.04

## operations/01

[Full source guide](../../reference/source-guides/operations-01.md)

- SRC100-S001: Document preamble and metadata — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S002: OPERATIONS 01 — OPERATIONS GUIDE — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S003: The operating rhythm: roles, on-call, standing procedures — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S004: 1. Roles & on-call — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S005: 2. Operating rhythm — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S006: 3. Standing procedures (the non-incident operator actions) — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S007: 4. Operator training hooks — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S008: 5. Acceptance criteria — document-level fallback; queue E1.06,E15.05,E18.04,E18.05
- SRC100-S009: 6. Release-2.0 operating responsibilities (CHG-0007) — document-level fallback; queue E1.06,E15.05,E18.04,E18.05

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S019: 14. Open decisions — section-level; queue E18.01,E7.09
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S026: E18 — Production readiness & go-live — section-level; queue E18.01,E18.02,E18.03,E18.04,E18.05
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05
- SRC080-S033: Release-2.1 review follow-up (CHG-0008) — section-level; queue E0.01,E14.02,E14.03,E16.03,E16.05,E18.01

## 98

[Full source guide](../../reference/source-guides/98.md)

- SRC005-S001: Document preamble and metadata — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S002: 98 — OPEN DECISION REGISTER — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S003: Every intentionally undecided business item, its owner-facing framing, interim default, and blast radius — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S004: 1. How to use this register — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S005: 2. Spec §50 items — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S006: D-50.1 — Maximum total active payment accounts default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S007: D-50.2 — Parent → direct sub-agent float transfer — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S008: D-50.3 — Commission destination — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S009: D-50.4 — Withdrawal payout destination default source — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S010: D-50.5 — Payment-account approval SaaS default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S011: D-50.6 — Deposit proof upload default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S012: D-50.7 — Agent MFA — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S013: D-50.8 — Retention durations per legal/data class — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S014: D-50.9 — Dual-control threshold for large top-up/deduction — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S015: D-50.10 — Paydrom generic PSP connector behavior — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S016: D-50.11 — Account-name matching evidence source — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S017: 3. Spec §50.1 items (V4 remaining) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S018: D-50.1.1 — PendingReversal recourse and loss ownership — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S019: D-50.1.2 — Blocked-agent PAYOUT_CLAIMED commercial default — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S020: D-50.1.3 — Resolve-on-behalf caps — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S021: D-50.1.4 — `ranking.run_now` vs overrides — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S022: D-50.1.5 — Redirect handover visibility — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S023: D-50.1.6 — DEBIT_AND_REFUND without cancellation: exception governance — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S024: 4. Library-introduced items (not in Spec §50) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S025: D-L1 — RPO/RTO commitments — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S026: D-L2 — Hypercare parameters — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S027: 5. Cross-reference obligations — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S028: 6. Status summary — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S029: 7. Audit-added decisions (external adversarial audit, 2026-08-26 — DEC-001…DEC-013) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S030: 8. Library-introduced interpretations promoted to register rows (audit P1-009 — D-L3…D-L12) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S031: 9. Release 1.5.0 additions (CHG-0005 — gap batch A/B, feature toggles, items 10/11) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S032: 10. Release 2.0 decisions (CHG-0007) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05
- SRC005-S033: 11. DEC-024 implementation clarification (CHG-0008; RW-001) — document-level fallback; queue E0.01,E1.05,E3.05,E12.03,E14.06,E17.01,E18.01,U1.05,U14.13,U18.05

## implementation/05

[Full source guide](../../reference/source-guides/implementation-05.md)

- SRC084-S001: Document preamble and metadata — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S002: IMPLEMENTATION 05 — DEFINITION OF DONE — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S003: Per-artifact-type completion bars; nothing ships on "works on my machine" — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S004: 1. Purpose — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S005: 2. Universal baseline (applies to every type below) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S006: 3. Backend feature DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S007: 4. Financial feature DoD (superset of §3) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S008: 5. Database migration DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S009: 6. API endpoint DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S010: 7. Provider adapter DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S011: 8. Queue job / worker DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S012: 9. Realtime event DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S013: 10. Report DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S014: 11. Fraud rule DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S015: 12. Security feature DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S016: 13. Frontend feature DoD — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S017: 14. Acceptance criteria for this document — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S018: 15. Open decisions — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S019: 16. Dependencies / implementation notes — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S020: 17. Release-2.0 feature completion bars (CHG-0007) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05
- SRC084-S021: 18. Review-follow-up evidence (CHG-0008) — document-level fallback; queue E0.06,E6.08,E8.09,E9.06,E10.06,E11.07,E12.06,E16.01,E16.06,E18.02,U0.01,U0.02,U0.03,U0.04,U16.05

## implementation/04

[Full source guide](../../reference/source-guides/implementation-04.md)

- SRC083-S001: Document preamble and metadata — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S002: IMPLEMENTATION 04 — CODE REVIEW CHECKLISTS — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S003: Per-PR-type review checklists; the Financial PR checklist is strict by design — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S004: 1. General rules for all reviews — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S005: 2. Financial PR checklist (strict) — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S006: 3. API PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S007: 4. Frontend PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S008: 5. Security PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S009: 6. Migration PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S010: 7. Provider adapter PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S011: 8. Queue/worker PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S012: 9. Realtime PR checklist — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S013: 10. Acceptance criteria for this document — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S014: 11. Open decisions — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S015: 12. Dependencies / implementation notes — document-level fallback; queue E0.06,E16.06,E18.02
- SRC083-S016: 13. Release-2.0 review additions (CHG-0007) — document-level fallback; queue E0.06,E16.06,E18.02

## security/10

[Full source guide](../../reference/source-guides/security-10.md)

- SRC132-S001: Document preamble and metadata — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S002: SECURITY 10 — SECURITY TESTING & PENTEST — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S003: The testing program: tool mapping, business-logic focus, and custom financial-race harnesses — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S004: 1. Philosophy — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S005: 2. Tool → authorized test-case mapping — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S006: 3. Custom race/business-logic harness suite (normative — the differentiator) — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S007: 4. Program cadence — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S008: 5. Finding management — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S009: 6. Acceptance criteria — document-level fallback; queue E16.02,E18.02,U16.01
- SRC132-S010: 7. Dependencies — document-level fallback; queue E16.02,E18.02,U16.01

## infrastructure/12

[Full source guide](../../reference/source-guides/infrastructure-12.md)

- SRC099-S001: Document preamble and metadata — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S002: INFRASTRUCTURE 12 — SCALE TARGETS — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S003: The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S004: 1. Purpose — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S005: 2. Derivation model — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S006: 3. Launch envelope (interim) — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S007: 4. M12 envelope (interim) — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S008: 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`) — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S009: 6. Hot-path implications this envelope settles — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S010: 7. Tests / acceptance criteria — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S011: 8. Open decisions — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S012: 9. Dependencies — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S013: 10. New-workload qualification — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04
- SRC099-S014: 11. Bounded statement-capture budgets (CHG-0008; RW-001) — document-level fallback; queue E3.03,E10.06,E14.02,E16.04,E18.02,U15.02,U16.04

## infrastructure/11

[Full source guide](../../reference/source-guides/infrastructure-11.md)

- SRC098-S001: Document preamble and metadata — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S002: INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S003: The release pipeline, sequencing rules, and the rollback contract — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S004: 1. Pipeline (normative stages) — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S005: 2. Production sequencing (normative) — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S006: 3. Post-deploy verification — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S007: 4. Rollback contract (normative) — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S008: 5. Emergency ("hotfix") path — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S010: 7. Dependencies — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S011: 8. Release 2.0 compatibility floor — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05

## infrastructure/09

[Full source guide](../../reference/source-guides/infrastructure-09.md)

- SRC096-S001: Document preamble and metadata — document-level fallback; queue E16.05,E18.03
- SRC096-S002: INFRASTRUCTURE 09 — BACKUP & DISASTER RECOVERY — document-level fallback; queue E16.05,E18.03
- SRC096-S003: Backup inventory, PITR posture, restore procedures, RPO/RTO targets, DR rehearsal, and the financial rules that constrain recovery — document-level fallback; queue E16.05,E18.03
- SRC096-S004: 1. What is backed up (normative inventory) — document-level fallback; queue E16.05,E18.03
- SRC096-S005: 2. Restore rules (normative — the financial constraints) — document-level fallback; queue E16.05,E18.03
- SRC096-S006: 3. RPO / RTO targets — document-level fallback; queue E16.05,E18.03
- SRC096-S007: 4. DR rehearsal (normative cadence) — document-level fallback; queue E16.05,E18.03
- SRC096-S008: 5. Failure scenarios → procedures — document-level fallback; queue E16.05,E18.03
- SRC096-S009: 6. Monitoring — document-level fallback; queue E16.05,E18.03
- SRC096-S010: 7. Tests / acceptance criteria — document-level fallback; queue E16.05,E18.03
- SRC096-S011: 8. Dependencies — document-level fallback; queue E16.05,E18.03
- SRC096-S012: 9. Retained financial evidence added by release 2.0 — document-level fallback; queue E16.05,E18.03

## security/13

[Full source guide](../../reference/source-guides/security-13.md)

- SRC135-S001: Document preamble and metadata — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S002: SECURITY 13 — DEFAULT ROLE TEMPLATES — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S003: The SaaS-provided role templates: permission matrix, separation-of-duties rules, and the activation gate — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S004: 1. Purpose — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S005: 2. Scope / Non-goals — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S006: 3. Templates (Spec §5.2) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S007: 4. Matrix (normative interim default) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S008: 5. Separation of duties (normative) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S009: 6. Tenant activation gate (normative) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S010: 7. Extension register completion (normative — supersedes the prose shorthand) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S011: 8. Authorization / Errors / Audit — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S013: 10. Open decisions — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S014: 11. Dependencies — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S015: 12. Extension template matrix (CHG-0007; canonical meanings → security/03 §14) — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04
- SRC135-S016: 12.1 Statement replacement role mapping — document-level fallback; queue E1.02,E1.05,E1.06,E2.02,E2.03,E2.04,E2.05,E3.05,E4.02,E4.05,E8.03,E8.04,E8.06,E8.08,E10.04,E13.03,E14.06,E18.03,U2.01,U2.02,U2.03,U2.04,U2.05,U8.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U18.01,U18.04

## operations/02

[Full source guide](../../reference/source-guides/operations-02.md)

- SRC101-S001: Document preamble and metadata — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S002: OPERATIONS 02 — HEALTH CENTER — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S003: The operational health product: panels, thresholds, escalation, and the two audiences — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S004: 1. Purpose — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S005: 2. Tenant Health Center panels (normative content) — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S006: 3. SaaS/platform Health Center — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S007: 4. Threshold governance — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S008: 5. Acceptance criteria — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S009: 6. Dependencies — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S010: Addendum (CHG-0005) — panels added by release 1.5.0 — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC101-S011: 7. Release-2.0 panel and metric governance (CHG-0007) — document-level fallback; queue E4.06,E10.06,E15.02,E15.05,E18.04,U5.04,U15.01,U15.02,U15.03,U15.04,U15.05

## operations/03

[Full source guide](../../reference/source-guides/operations-03.md)

- SRC102-S001: Document preamble and metadata — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S002: OPERATIONS 03 — RECONCILIATION — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S003: The verification suites: mismatch classes, severity, repair policy — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S004: 1. Principles (normative) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S005: 2. Suite inventory (cadence · checks · mismatch classes) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S006: 3. Mismatch taxonomy & severity — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S007: 4. Repair policy (normative) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S008: 5. Acceptance criteria — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S009: 6. Dependencies — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S010: Addendum (P2-015) — provider-side reconciliation, stated explicitly — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S011: Release-2.0 detector extensions (CHG-0007) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC102-S012: 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001) — document-level fallback; queue E15.01,E15.05,E18.04,U15.01,U15.02,U15.03,U15.04,U15.05

## domains/23

[Full source guide](../../reference/source-guides/domains-23.md)

- SRC061-S001: Document preamble and metadata — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S002: DOMAINS 23 — EMERGENCY CONTROLS — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S003: Scoped pause switches: what they stop, what they must never touch, and their governance — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S004: 1. Purpose — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S005: 2. Scope model (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S006: 3. Semantics (normative — the entry-gating rule) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S007: 3.1 Agent scope — "stop one agent" (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S008: 3.2 Threshold scope (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S009: 3.3 Rail scope (normative) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S010: 3.4 Internal float transfers and corrections (CHG-0007) — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S011: 4. Governance — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S012: 5. Observability / Tests — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S013: 6. Open decisions — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC061-S014: 7. Dependencies — document-level fallback; queue E7.07,E15.03,E18.04,U4.02,U7.04,U8.07,U10.02,U15.01,U15.02,U15.03,U15.04,U15.05

## docs-external/agent/10

[Full source guide](../../reference/source-guides/docs-external-agent-10.md)

- SRC141-S001: Document preamble and metadata — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S002: Lala Pay — Agent Handbook — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S003: Your guide to earning with Lala Pay — and the rules that protect your money — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S004: 1. How you earn — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S005: 2. Your float — the one balance that matters — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S006: 3. Being available — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S007: 4. Handling a deposit — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S008: 5. Handling a withdrawal — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S009: 6. The five rules that are never negotiable — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S010: 7. Your accounts, Telegram, and security — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S011: 8. When things go wrong — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S012: 9. Getting help — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S013: 10. Sending float to your sub-agent (when enabled) — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC141-S014: 11. Understanding daily allowances and statements — document-level fallback; queue E18.05,U18.01,U18.02,U18.03,U18.04,U18.05

## docs-external/tenant/08

[Full source guide](../../reference/source-guides/docs-external-tenant-08.md)

- SRC156-S001: Document preamble and metadata — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S002: Lala Pay — Backoffice User Guide — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S003: What each role does, screen by screen — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S004: 1. Orientation (all roles) — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S005: 2. Finance role — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S006: 3. Agent Manager role — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S007: 4. Support role — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S008: 5. Risk / Fraud role — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S009: 6. Tenant Admin role — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S010: 7. Things the backoffice will refuse to do (and why) — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S011: 8. Daily statements you can finish reconciling — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S012: 9. Daily-limit examples — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S013: 10. Debt Write-offs (approved policy required) — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC156-S014: 11. Parent-to-sub-agent Float Transfers (optional) — document-level fallback; queue E14.07,E18.05,U18.01,U18.02,U18.03,U18.04,U18.05

## implementation/08

[Full source guide](../../reference/source-guides/implementation-08.md)

- SRC087-S001: Document preamble and metadata — document-level fallback; queue E0.01,E18.05
- SRC087-S002: IMPLEMENTATION 08 — DOCUMENT VERSIONING AND CHANGE CONTROL — document-level fallback; queue E0.01,E18.05
- SRC087-S003: Front-matter, bump rules, the docs manifest, review quorum, and the library changelog — document-level fallback; queue E0.01,E18.05
- SRC087-S004: 1. Purpose — document-level fallback; queue E0.01,E18.05
- SRC087-S005: 2. Scope / Non-goals — document-level fallback; queue E0.01,E18.05
- SRC087-S006: 3. Front-matter schema (normative — every document) — document-level fallback; queue E0.01,E18.05
- SRC087-S007: 4. Bump rules (normative) — document-level fallback; queue E0.01,E18.05
- SRC087-S008: 5. Library release and manifest — document-level fallback; queue E0.01,E18.05
- SRC087-S009: 6. Docs-lint obligations (CI, blocking) — document-level fallback; queue E0.01,E18.05
- SRC087-S010: 7. Review quorum (normative) — document-level fallback; queue E0.01,E18.05
- SRC087-S011: 8. Tests / acceptance criteria — document-level fallback; queue E0.01,E18.05
- SRC087-S012: 9. Open decisions — document-level fallback; queue E0.01,E18.05
- SRC087-S013: 10. Dependencies — document-level fallback; queue E0.01,E18.05
- SRC087-S014: 11. Review record versus activation evidence — document-level fallback; queue E0.01,E18.05

## docs-external/tenant/09

[Full source guide](../../reference/source-guides/docs-external-tenant-09.md)

- SRC157-S001: Document preamble and metadata — document-level fallback; queue E18.05
- SRC157-S002: Lala Pay — Sales One-Pager — document-level fallback; queue E18.05
- SRC157-S003: Agent-powered deposits & withdrawals for betting operators in Ethiopia — document-level fallback; queue E18.05
- SRC157-S004: The problem — document-level fallback; queue E18.05
- SRC157-S005: The product — document-level fallback; queue E18.05
- SRC157-S006: How it works — document-level fallback; queue E18.05
- SRC157-S007: Why operators choose it — document-level fallback; queue E18.05
- SRC157-S008: What it isn't — document-level fallback; queue E18.05
- SRC157-S009: Numbers that matter to your finance team — document-level fallback; queue E18.05
- SRC157-S010: Commercial — document-level fallback; queue E18.05
- SRC157-S011: Next step — document-level fallback; queue E18.05

## docs-external/tenant/15

[Full source guide](../../reference/source-guides/docs-external-tenant-15.md)

- SRC158-S001: Document preamble and metadata — document-level fallback; queue E18.05
- SRC158-S002: Lala Pay — Product Deck Outline — document-level fallback; queue E18.05
- SRC158-S003: 13 slides for the operator sales conversation; talking points per slide — document-level fallback; queue E18.05

## docs-external/web/11

[Full source guide](../../reference/source-guides/docs-external-web-11.md)

- SRC160-S001: Document preamble and metadata — document-level fallback; queue E18.05
- SRC160-S002: Lala Pay — Website Copy — document-level fallback; queue E18.05
- SRC160-S003: Full copy deck for lalapay.example — placeholders marked [BLOCKED: …] where business inputs are pending — document-level fallback; queue E18.05
- SRC160-S004: HOME — document-level fallback; queue E18.05
- SRC160-S005: The payment rails behind Ethiopia's betting industry. — document-level fallback; queue E18.05
- SRC160-S006: HOW IT WORKS — document-level fallback; queue E18.05
- SRC160-S007: FOR OPERATORS — document-level fallback; queue E18.05
- SRC160-S008: Your brand. Our agent infrastructure. — document-level fallback; queue E18.05
- SRC160-S009: FOR AGENTS — document-level fallback; queue E18.05
- SRC160-S010: Earn by moving money you already know how to move. — document-level fallback; queue E18.05
- SRC160-S011: DEVELOPERS — document-level fallback; queue E18.05
- SRC160-S012: An API that respects your on-call rotation. — document-level fallback; queue E18.05
- SRC160-S013: SECURITY & TRUST — document-level fallback; queue E18.05
- SRC160-S014: Built like the financial system it is. — document-level fallback; queue E18.05
- SRC160-S015: CONTACT — document-level fallback; queue E18.05
- SRC160-S016: Publication gates (internal) — document-level fallback; queue E18.05
