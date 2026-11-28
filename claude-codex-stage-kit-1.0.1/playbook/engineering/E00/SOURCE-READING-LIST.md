# E0 source list — Foundation, documentation baseline and delivery pipeline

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

- SRC139-S001: Document preamble and metadata — section-level; queue E0.01
- SRC139-S002: Multi-Tenant Betting Agent Payment Platform — Authoritative V4.4 Specification — section-level; queue E0.01
- SRC139-S003: 1. Executive Summary — section-level; queue E0.01,U0.01
- SRC139-S004: 2. Product Principles — section-level; queue E0.02,E1.01,E3.02,E5.01,E10.03,E12.03,E14.01
- SRC139-S005: 2.1 Single-purpose product — section-level; queue E0.01,U0.01
- SRC139-S214: 29. Technology, Laravel, and Laravel Cloud Standards — section-level; queue E0.02,E0.03,E0.04,E0.05,E0.06,E1.01,E3.03,E5.06,U0.03
- SRC139-S215: 29.1 Locked technology direction — section-level; queue E0.02,E0.03,U0.03,E18.02
- SRC139-S216: 29.2 Why Laravel is acceptable for this financial platform — section-level; queue E0.02,E3.03
- SRC139-S217: 29.3 Mandatory modular-monolith structure — section-level; queue E0.02
- SRC139-S218: 29.4 PostgreSQL remains authoritative — section-level; queue E0.04,E3.02,E3.03,E3.04
- SRC139-S219: 29.5 Redis role — section-level; queue E0.03,E10.02,E16.05
- SRC139-S220: 29.6 Laravel queues / Laravel Cloud queues — section-level; queue E5.06,E0.05
- SRC139-S221: 29.7 Laravel Cloud deployment architecture — section-level; queue E0.03,E0.06
- SRC139-S224: 29.10 API standards — section-level; queue E0.05,E5.01,E5.04,E9.02
- SRC139-S225: 29.11 Dependency/package policy — section-level; queue E0.02,E0.06
- SRC139-S226: 29.12 Pure-DB Financial Transaction Rule — section-level; queue E3.03,E0.05,E0.02
- SRC139-S229: 29.15 Deployment / Migration Safety — section-level; queue E0.04,E0.06,E16.06
- SRC139-S230: 30. API Reliability — section-level; queue E0.05,E3.01,E5.02,E5.03,E5.04,E5.05,E5.06,E14.04,U0.04
- SRC139-S234: 30.4 Transactional outbox/inbox — section-level; queue E0.05,E5.04,E5.06
- SRC139-S237: 30.7 External API errors — section-level; queue E0.05,U0.04
- SRC139-S257: 35. Audit Logging — section-level; queue E0.05,E2.06,U14.11
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S262: 37.3 Secrets — section-level; queue E0.03,E2.06,E5.01
- SRC139-S266: 37.7 PII/account data minimization — section-level; queue E0.05,E2.06,E4.04
- SRC139-S269: 37.10 Time authority — section-level; queue E0.03,E1.03,E3.03,E14.02
- SRC139-S273: 37A.3 Client parameter manipulation — section-level; queue E0.02,E9.01,E16.02
- SRC139-S274: 37A.4 Mass-assignment safety — section-level; queue E0.02,E16.02
- SRC139-S275: 37A.5 SQL injection — section-level; queue E0.02,E0.04,E16.02
- SRC139-S283: 37A.13 Infrastructure exposure — section-level; queue E0.03,E0.06,E16.02
- SRC139-S287: 37A.17 Secure development pipeline — section-level; queue E0.06,E16.01,E18.02
- SRC139-S291: 37A.21 Cross-Tenant Existence Response Uniformity — section-level; queue E1.01,E1.06,E0.05,E16.02
- SRC139-S292: 38. Data Model — Core Entities — section-level; queue E0.04,E16.01
- SRC139-S302: Risk/Audit — section-level; queue E0.05,E13.01,E13.02
- SRC139-S339: 39.28 Foreign tenant ID vs nonexistent ID — section-level; queue E1.01,E1.06,E0.05
- SRC139-S357: 41. Items Explicitly Not in V1 — section-level; queue E0.01,E16.01,U0.01
- SRC139-S358: 42. Recommended Delivery Modules — section-level; queue E0.01,E16.01
- SRC139-S359: Phase 1 — Financial core — section-level; queue E0.01,E16.01
- SRC139-S360: Phase 2 — Routing/operations — section-level; queue E0.01,E16.01
- SRC139-S361: Phase 3 — Integration — section-level; queue E0.01,E16.01
- SRC139-S362: Phase 4 — Intelligence/reporting — section-level; queue E0.01,E16.01
- SRC139-S365: 45. Final Product Definition — section-level; queue E0.01,E18.02,U18.05
- SRC139-S377: 48.4 Observability — section-level; queue E0.05,E15.02,E15.05
- SRC139-S379: 49. Decisions and Rationale — Consolidated — section-level; queue E0.01,E16.01
- SRC139-S399: 49.20 Laravel + Laravel Cloud — section-level; queue E0.02,E0.03
- SRC139-S409: 49.30 Laravel Financial Side-Effect Boundary — section-level; queue E0.02,E0.05,E3.03
- SRC139-S414: 51. Laravel / Laravel Cloud Verification Notes — section-level; queue E0.03,E0.06,E18.02
- SRC139-S416: 53. V4.4 Portal Realtime Addendum and Consistency Corrections — section-level; queue E0.01
- SRC139-S417: 54. V4.3 Correction — section-level; queue E0.01
- SRC139-S418: 55. V4.2 Final Conformance Corrections — section-level; queue E0.01
- SRC139-S419: 56. V4.1 Conformance Audit Resolution — section-level; queue E0.01
- SRC139-S420: 57. V4 Merge History — section-level; queue E0.01

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S008: E0 — Foundation & CI skeleton — section-level; queue E0.01,E0.02,E0.03,E0.04,E0.05,E0.06
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05
- SRC080-S033: Release-2.1 review follow-up (CHG-0008) — section-level; queue E0.01,E14.02,E14.03,E16.03,E16.05,E18.01

## implementation/02

[Full source guide](../../reference/source-guides/implementation-02.md)

- SRC081-S001: Document preamble and metadata — document-level fallback; queue E0.02,E3.09
- SRC081-S002: IMPLEMENTATION 02 — MODULE DEPENDENCY MAP — document-level fallback; queue E0.02,E3.09
- SRC081-S003: Allowed dependency edges between modules, build order, and violation policy — document-level fallback; queue E0.02,E3.09
- SRC081-S004: 1. Purpose — document-level fallback; queue E0.02,E3.09
- SRC081-S005: 2. Layered graph — document-level fallback; queue E0.02,E3.09
- SRC081-S006: 3. NORMATIVE allowed-edge rules — document-level fallback; queue E0.02,E3.09
- SRC081-S007: 4. Enforcement — document-level fallback; queue E0.02,E3.09
- SRC081-S008: 5. Build order derivation — document-level fallback; queue E0.02,E3.09
- SRC081-S009: 6. Failure modes this map prevents — document-level fallback; queue E0.02,E3.09
- SRC081-S010: 7. Tests / acceptance criteria — document-level fallback; queue E0.02,E3.09
- SRC081-S011: 8. Open decisions — document-level fallback; queue E0.02,E3.09
- SRC081-S012: 9. Dependencies / implementation notes — document-level fallback; queue E0.02,E3.09
- SRC081-S013: Addendum (CHG-0005) — placement of the release-1.5.0 modules — document-level fallback; queue E0.02,E3.09
- SRC081-S014: Release-2.0 edges and closure boundary (CHG-0007) — document-level fallback; queue E0.02,E3.09

## implementation/03

[Full source guide](../../reference/source-guides/implementation-03.md)

- SRC082-S001: Document preamble and metadata — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S002: IMPLEMENTATION 03 — DEVELOPMENT STANDARDS — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S003: Binding Laravel/PHP and React/TypeScript coding rules for this platform — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S004: 1. Purpose — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S005: 2. Backend — Laravel/PHP rules (DS-B) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S006: 3. Frontend — React/TypeScript rules (DS-F) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S007: 4. Testing standards (both stacks) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S008: 5. Code review & merge — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S009: 6. Error handling — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S010: 7. Observability standards — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S011: 8. Edge cases / failure modes — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S012: 9. Tests / acceptance criteria — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S013: 9.1 Repeatable documentation regressions — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S014: 10. Open decisions — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S015: 11. Dependencies / implementation notes — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S016: 12. Additional release-2.0 standards (CHG-0007) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04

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

## backend/01

[Full source guide](../../reference/source-guides/backend-01.md)

- SRC017-S001: Document preamble and metadata — document-level fallback; queue E0.02
- SRC017-S002: BACKEND 01 — BACKEND ARCHITECTURE — document-level fallback; queue E0.02
- SRC017-S003: The modular monolith: layering, module inventory, ownership, and dependency rules — document-level fallback; queue E0.02
- SRC017-S004: 1. Purpose — document-level fallback; queue E0.02
- SRC017-S005: 2. Architecture decision — document-level fallback; queue E0.02
- SRC017-S006: 3. Layering (per module) — document-level fallback; queue E0.02
- SRC017-S007: 4. Module inventory & ownership matrix — document-level fallback; queue E0.02
- SRC017-S008: 5. Dependency rules — document-level fallback; queue E0.02
- SRC017-S009: 6. Transaction boundary philosophy — document-level fallback; queue E0.02
- SRC017-S010: 7. Failure-mode overview (per layer) — document-level fallback; queue E0.02
- SRC017-S011: 8. Observability — document-level fallback; queue E0.02
- SRC017-S012: 9. Tests / acceptance criteria — document-level fallback; queue E0.02
- SRC017-S013: 10. Open decisions — document-level fallback; queue E0.02
- SRC017-S014: 11. Dependencies / implementation notes — document-level fallback; queue E0.02

## backend/02

[Full source guide](../../reference/source-guides/backend-02.md)

- SRC018-S001: Document preamble and metadata — document-level fallback; queue E0.02,E1.01
- SRC018-S002: BACKEND 02 — LARAVEL MODULE STRUCTURE — document-level fallback; queue E0.02,E1.01
- SRC018-S003: Concrete project layout realizing the modular monolith — document-level fallback; queue E0.02,E1.01
- SRC018-S004: 1. Purpose — document-level fallback; queue E0.02,E1.01
- SRC018-S005: 2. Top-level layout — document-level fallback; queue E0.02,E1.01
- SRC018-S006: 3. Per-module skeleton (worked example: Withdrawals) — document-level fallback; queue E0.02,E1.01
- SRC018-S007: 4. Naming & conventions — document-level fallback; queue E0.02,E1.01
- SRC018-S008: 5. Service provider responsibilities — document-level fallback; queue E0.02,E1.01
- SRC018-S009: 6. Guard/middleware stacks per surface — document-level fallback; queue E0.02,E1.01
- SRC018-S010: 7. Tests / acceptance criteria — document-level fallback; queue E0.02,E1.01
- SRC018-S011: 8. Dependencies / implementation notes — document-level fallback; queue E0.02,E1.01
- SRC018-S012: 11. Release 2.0 module placement — document-level fallback; queue E0.02,E1.01

## database/11

[Full source guide](../../reference/source-guides/database-11.md)

- SRC038-S001: Document preamble and metadata — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S002: DATABASE 11 — MIGRATION STANDARDS — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S003: How the schema evolves without breaking money, rolling deployments, or history — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S004: 1. Purpose — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S005: 2. Scope / Non-goals — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S006: 3. The four-phase rule — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S007: 4. Hard rules (migration lint enforces) — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S008: 5. Status-value evolution protocol — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S009: 6. Rollback compatibility — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S010: 7. Queue payload compatibility — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S011: 8. Migration hygiene — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S012: 9. Edge cases / failure modes — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S013: 10. Tests / acceptance criteria — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S014: 11. Open decisions — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S015: 12. Dependencies / implementation notes — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S016: Addendum (CHG-0005) — notes for release 1.5.0 migrations — document-level fallback; queue E0.04,E3.02,E16.06
- SRC038-S017: 13. Release 2.0 conformance migration sequence — document-level fallback; queue E0.04,E3.02,E16.06

## security/12

[Full source guide](../../reference/source-guides/security-12.md)

- SRC134-S001: Document preamble and metadata — document-level fallback; queue E0.06,E16.02
- SRC134-S002: SECURITY 12 — SECURE SDLC — document-level fallback; queue E0.06,E16.02
- SRC134-S003: Security integrated into the development lifecycle: gates, blocking rules, provenance — document-level fallback; queue E0.06,E16.02
- SRC134-S004: 1. The gated pipeline (security view of `infrastructure/11 §1`) — document-level fallback; queue E0.06,E16.02
- SRC134-S005: 2. Per-stage security content (normative) — document-level fallback; queue E0.06,E16.02
- SRC134-S006: 3. Blocking rules (normative) — document-level fallback; queue E0.06,E16.02
- SRC134-S007: 4. Provenance & change integrity — document-level fallback; queue E0.06,E16.02
- SRC134-S008: 5. Continuous posture — document-level fallback; queue E0.06,E16.02
- SRC134-S009: 6. Acceptance criteria — document-level fallback; queue E0.06,E16.02
- SRC134-S010: 7. Dependencies — document-level fallback; queue E0.06,E16.02

## infrastructure/01

[Full source guide](../../reference/source-guides/infrastructure-01.md)

- SRC088-S001: Document preamble and metadata — document-level fallback; queue E0.03
- SRC088-S002: INFRASTRUCTURE 01 — LARAVEL CLOUD ARCHITECTURE — document-level fallback; queue E0.03
- SRC088-S003: Hosting topology on Laravel Cloud: components, allocation, and the verification register — document-level fallback; queue E0.03
- SRC088-S004: 1. Purpose — document-level fallback; queue E0.03
- SRC088-S005: 2. Topology — document-level fallback; queue E0.03
- SRC088-S006: 3. Verification register (the VERIFY list) — document-level fallback; queue E0.03
- SRC088-S007: 4. Environment/runtime baseline — document-level fallback; queue E0.03
- SRC088-S008: 5. Tests / acceptance criteria — document-level fallback; queue E0.03
- SRC088-S009: 6. Dependencies — document-level fallback; queue E0.03

## database/02

[Full source guide](../../reference/source-guides/database-02.md)

- SRC029-S001: Document preamble and metadata — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S002: DATABASE 02 — FULL DATABASE SCHEMA — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S003: Physical PostgreSQL design for all platform entities — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S004: 1. Purpose — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S005: 2. Scope / Non-goals — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S006: 3. Global conventions — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S007: 4. Entity inventory by domain — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S008: 4.1 Platform / Tenant — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S009: 4.2 Authorization / Identity — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S010: 4.3 Player — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S011: 4.4 Agent — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S012: 4.5 Finance (full detail in `database/03`) — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S013: 4.6 Deposit — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S014: 4.7 Withdrawal — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S015: 4.8 Provider integration — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S016: 4.9 Iframe / checkout — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S017: 4.10 Risk / audit / events — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S018: 5. Full DDL — key tables — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S032: 5.14 `audit_events`, `transaction_state_events`, `outbox_messages` — section-level; queue E0.05,E5.06,E11.01
- SRC029-S039: 6. Column-spec summaries for ● tables — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S040: 7. Index strategy summary — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S041: 8. Retention & partitioning register — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S042: 9. Authorization at the database layer — section-level; queue E0.04
- SRC029-S043: 10. Constraint catalog (master prompt §12) — where each rule is enforced — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S044: 10.1 DB-enforced (constraint/unique/check/trigger) — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S045: 10.2 Application-enforced (SQL alone impractical) — with compensating detection — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S046: 11. Edge cases / failure modes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S047: 12. Tests / acceptance criteria — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S048: 13. Open decisions — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S049: 14. Dependencies / implementation notes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S041: 32. Audit & observability — section-level; queue E0.05,E15.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S045: 36. Implementation notes — section-level; queue E3.02,E3.03,E0.05

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S015: 10. Audit & events — section-level; queue E0.05,E7.04,E7.07,E7.08,E13.01
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01

## 97

[Full source guide](../../reference/source-guides/97.md)

- SRC004-S001: Document preamble and metadata — document-level fallback; queue E0.01,E16.01
- SRC004-S002: 97 — CONSISTENCY MATRIX — document-level fallback; queue E0.01,E16.01
- SRC004-S003: Core-requirement traceability: Spec → frontend → backend → database constraint → API → security control → test → observability — document-level fallback; queue E0.01,E16.01
- SRC004-S004: 1. Reading the matrix — document-level fallback; queue E0.01,E16.01
- SRC004-S005: 2. Financial invariants — document-level fallback; queue E0.01,E16.01
- SRC004-S006: 3. Deposit rules — document-level fallback; queue E0.01,E16.01
- SRC004-S007: 4. Withdrawal rules — document-level fallback; queue E0.01,E16.01
- SRC004-S008: 5. Platform rules — document-level fallback; queue E0.01,E16.01
- SRC004-S009: 5A. Release 1.5.0 rows (CHG-0005 — gap batch A/B, feature toggles, items 10/11) — document-level fallback; queue E0.01,E16.01
- SRC004-S010: 6. Maintenance rules — document-level fallback; queue E0.01,E16.01
- SRC004-S011: 7. Release 2.0 traceability (CHG-0007) — document-level fallback; queue E0.01,E16.01
- SRC004-S012: 8. Independent-review follow-up traceability (CHG-0008) — document-level fallback; queue E0.01,E16.01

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

## CHANGELOG

[Full source guide](../../reference/source-guides/changelog.md)

- SRC001-S001: Document preamble and metadata — document-level fallback; queue E0.01
- SRC001-S002: CHANGELOG — Lala Pay Engineering Documentation Library — document-level fallback; queue E0.01
- SRC001-S003: 2.1.0 — 2026-09-06 — CHG-0008 — Independent-review follow-up — document-level fallback; queue E0.01
- SRC001-S004: RW-003 historical annotation — document-level fallback; queue E0.01
- SRC001-S005: Classification consistency found by the new verifier — document-level fallback; queue E0.01
- SRC001-S006: Changed live files — document-level fallback; queue E0.01
- SRC001-S007: Historical CHG-0000 baseline — document-level fallback; queue E0.01
- SRC001-S008: 2.0.0 — 2026-09-06 — CHG-0007 — Integrated six-item update — document-level fallback; queue E0.01
- SRC001-S009: 1.5.1 — 2026-09-05 — CHG-0006 — Correction release (external contract review RV-001…RV-006) — document-level fallback; queue E0.01
- SRC001-S010: 1.5.0 — 2026-08-26 — CHG-0005 — Gap batch A/B + feature-toggle framework — document-level fallback; queue E0.01
- SRC001-S011: 1.4.0 — 2026-08-26 — CHG-0004 — Converged (recheck-3 tail) — document-level fallback; queue E0.01
- SRC001-S012: 1.3.0 — 2026-08-26 — CHG-0003 — R2 closed — document-level fallback; queue E0.01
- SRC001-S013: 1.2.0 — 2026-08-26 — CHG-0002 — Recheck closed — document-level fallback; queue E0.01
- SRC001-S014: 1.1.0 — 2026-08-26 — CHG-0001 — P0 fixed — document-level fallback; queue E0.01
- SRC001-S015: 1.0.0 — 2026-08-26 — Original library — document-level fallback; queue E0.01

## backend/03

[Full source guide](../../reference/source-guides/backend-03.md)

- SRC019-S001: Document preamble and metadata — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S002: BACKEND 03 — DOMAIN SERVICES AND COMMANDS — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S003: Use-case patterns: commands, queries, handlers, validation, policies, DTOs, events — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S004: 1. Purpose — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S005: 2. The mutation pipeline (normative) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S006: 3. Validation split (who checks what) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S007: 4. Financial command inventory (complete; command → flow binding) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S008: 5. Non-financial command families (representative) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S009: 6. Policies — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S010: 7. Domain events (outbox `event_type` registry excerpt) — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S011: 8. Error handling — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S012: 9. Concurrency & idempotency hooks — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S013: 10. Audit & observability — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S014: 11. Tests / acceptance criteria — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S015: 12. Dependencies / implementation notes — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01
- SRC019-S016: 13. Release 2.0 command bindings — document-level fallback; queue E0.02,E0.05,E2.02,E5.02,E11.01

## infrastructure/02

[Full source guide](../../reference/source-guides/infrastructure-02.md)

- SRC089-S001: Document preamble and metadata — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S002: INFRASTRUCTURE 02 — ENVIRONMENTS — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S003: The environment set, separation guarantees, promotion path, and configuration discipline — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S004: 1. Environment inventory (normative) — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S005: 2. Separation guarantees (normative) — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S006: 3. Configuration discipline — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S007: 4. Promotion path — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S008: 5. Tests / acceptance criteria — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S009: 6. Dependencies — document-level fallback; queue E0.03,E2.07,E17.04,U0.03

## infrastructure/03

[Full source guide](../../reference/source-guides/infrastructure-03.md)

- SRC090-S001: Document preamble and metadata — document-level fallback; queue E0.03
- SRC090-S002: INFRASTRUCTURE 03 — NETWORK AND EDGE — document-level fallback; queue E0.03
- SRC090-S003: Domains, TLS, surface exposure, IP controls, security headers at the edge, rate-limit placement, and static-asset delivery — document-level fallback; queue E0.03
- SRC090-S004: 1. Surface exposure model (normative) — document-level fallback; queue E0.03
- SRC090-S005: 2. TLS and domains — document-level fallback; queue E0.03
- SRC090-S006: 3. Edge vs application responsibilities (normative) — document-level fallback; queue E0.03
- SRC090-S007: 4. Static assets and the PWA — document-level fallback; queue E0.03
- SRC090-S008: 5. Egress — document-level fallback; queue E0.03
- SRC090-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.03
- SRC090-S010: 7. Dependencies — document-level fallback; queue E0.03

## infrastructure/04

[Full source guide](../../reference/source-guides/infrastructure-04.md)

- SRC091-S001: Document preamble and metadata — document-level fallback; queue E0.03,E16.04
- SRC091-S002: INFRASTRUCTURE 04 — POSTGRESQL INFRASTRUCTURE — document-level fallback; queue E0.03,E16.04
- SRC091-S003: The financial database: session settings, pooling, replicas, maintenance, health — document-level fallback; queue E0.03,E16.04
- SRC091-S004: 1. Session settings (normative values — the `backend/04 §4.6` contract) — document-level fallback; queue E0.03,E16.04
- SRC091-S005: 2. Pooling — document-level fallback; queue E0.03,E16.04
- SRC091-S006: 3. Replicas — document-level fallback; queue E0.03,E16.04
- SRC091-S007: 4. Maintenance & hygiene — document-level fallback; queue E0.03,E16.04
- SRC091-S008: 5. Health & alerts — document-level fallback; queue E0.03,E16.04
- SRC091-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.03,E16.04
- SRC091-S010: 7. Dependencies — document-level fallback; queue E0.03,E16.04
- SRC091-S011: 9. Statement admission deployment gate (CHG-0007) — document-level fallback; queue E0.03,E16.04

## infrastructure/05

[Full source guide](../../reference/source-guides/infrastructure-05.md)

- SRC092-S001: Document preamble and metadata — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S002: INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S003: The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S004: 1. The rule above all — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S005: 2. Usage inventory (normative — closed list; additions amend this table) — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S006: 3. Persistence & eviction posture — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S007: 4. Topology — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S008: 5. Health & alerts — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.03,E10.01,E10.02,E16.04
- SRC092-S010: 7. Dependencies — document-level fallback; queue E0.03,E10.01,E10.02,E16.04

## infrastructure/06

[Full source guide](../../reference/source-guides/infrastructure-06.md)

- SRC093-S001: Document preamble and metadata — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S002: INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S003: Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S004: 1. Pool topology (normative) — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S005: 2. Timeout pairing (normative) — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S006: 3. Daemon set — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S007: 4. Deploy behavior — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S008: 5. Scaling — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S009: 6. Failure isolation — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S010: 7. Tests / acceptance criteria — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S011: 8. Dependencies — document-level fallback; queue E0.03,E5.05,E5.06,E16.04

## security/09

[Full source guide](../../reference/source-guides/security-09.md)

- SRC131-S001: Document preamble and metadata — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S002: SECURITY 09 — SECRETS & KEY MANAGEMENT — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S003: The C4 tier: secret inventory, KMS model, rotation, and access — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S004: 1. The refs-only axiom (normative) — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S005: 2. Secret inventory (normative registry) — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S006: 3. Access model — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S007: 4. Rotation discipline — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S008: 5. Tests / acceptance criteria — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03
- SRC131-S009: 6. Dependencies — document-level fallback; queue E0.03,E2.01,E2.04,E2.07,E4.04,E5.01,E5.04,E11.05,E16.02,E17.04,U5.01,U5.02,U5.03,U5.04,U11.04,U16.03

## database/01

[Full source guide](../../reference/source-guides/database-01.md)

- SRC028-S001: Document preamble and metadata — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S002: DATABASE 01 — POSTGRESQL ARCHITECTURE — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S003: The database platform posture: roles, isolation, timeouts, extensions, connections, and why PostgreSQL is the only financial authority — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S004: 1. Purpose — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S005: 2. Scope / Non-goals — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S006: 3. PostgreSQL as sole financial authority — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S007: 4. Database roles — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S008: 5. Transaction isolation — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S009: 6. Timeout classes — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S010: 7. Extensions — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S011: 8. Connections and pooling — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S012: 9. Logical layout — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S013: 10. Time authority and closure admission — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S014: 11. Concurrency — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S015: 12. Security — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S016: 13. Observability — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S017: 14. Edge cases / failure modes — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S018: 15. Tests / acceptance criteria — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S019: 16. Open decisions — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03
- SRC028-S020: 17. Dependencies / implementation notes — document-level fallback; queue E0.04,E1.03,E3.03,E4.03,E14.02,E16.03

## database/10

[Full source guide](../../reference/source-guides/database-10.md)

- SRC037-S001: Document preamble and metadata — document-level fallback; queue E0.04,E3.08
- SRC037-S002: DATABASE 10 — INDEXING, PARTITIONING & PERFORMANCE — document-level fallback; queue E0.04,E3.08
- SRC037-S003: The consolidated index register, partition thresholds and procedure, hot-row strategy, vacuum posture, and replica offloading — document-level fallback; queue E0.04,E3.08
- SRC037-S004: 1. Purpose — document-level fallback; queue E0.04,E3.08
- SRC037-S005: 2. Prime directive — document-level fallback; queue E0.04,E3.08
- SRC037-S006: 3. Indexing conventions — document-level fallback; queue E0.04,E3.08
- SRC037-S007: 4. Consolidated secondary-index register — document-level fallback; queue E0.04,E3.08
- SRC037-S008: 5. Hot-row strategy — `agent_float_accounts` and friends — document-level fallback; queue E0.04,E3.08
- SRC037-S009: 6. Partitioning — document-level fallback; queue E0.04,E3.08
- SRC037-S010: 7. Vacuum, bloat, and churn — document-level fallback; queue E0.04,E3.08
- SRC037-S011: 8. Read offloading & optional defenses — document-level fallback; queue E0.04,E3.08
- SRC037-S012: 9. Query budgets — document-level fallback; queue E0.04,E3.08
- SRC037-S013: 10. Observability — document-level fallback; queue E0.04,E3.08
- SRC037-S014: 11. Edge cases / failure modes — document-level fallback; queue E0.04,E3.08
- SRC037-S015: 12. Tests / acceptance criteria — document-level fallback; queue E0.04,E3.08
- SRC037-S016: 13. Open decisions — document-level fallback; queue E0.04,E3.08
- SRC037-S017: 14. Dependencies / implementation notes — document-level fallback; queue E0.04,E3.08
- SRC037-S018: 15. Release 2.0 secondary index register — document-level fallback; queue E0.04,E3.08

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

## api/01

[Full source guide](../../reference/source-guides/api-01.md)

- SRC007-S001: Document preamble and metadata — document-level fallback; queue E0.05,E3.01
- SRC007-S002: API 01 — API ARCHITECTURE — document-level fallback; queue E0.05,E3.01
- SRC007-S003: Shared contract conventions for all six surfaces — document-level fallback; queue E0.05,E3.01
- SRC007-S004: 1. Purpose — document-level fallback; queue E0.05,E3.01
- SRC007-S005: 2. Money (normative — restated because everything depends on it) — document-level fallback; queue E0.05,E3.01
- SRC007-S006: 3. Identifiers & references — document-level fallback; queue E0.05,E3.01
- SRC007-S007: 4. Timestamps, versions, envelopes — document-level fallback; queue E0.05,E3.01
- SRC007-S008: 5. Lists: pagination, filtering, sorting — document-level fallback; queue E0.05,E3.01
- SRC007-S009: 6. Mutations — document-level fallback; queue E0.05,E3.01
- SRC007-S010: 7. Rate limiting — document-level fallback; queue E0.05,E3.01
- SRC007-S011: 8. Content & transport — document-level fallback; queue E0.05,E3.01
- SRC007-S012: 9. Documentation & generation (normative toolchain rule) — document-level fallback; queue E0.05,E3.01
- SRC007-S013: 10. Tests / acceptance criteria — document-level fallback; queue E0.05,E3.01
- SRC007-S014: 11. Dependencies — document-level fallback; queue E0.05,E3.01

## api/09

[Full source guide](../../reference/source-guides/api-09.md)

- SRC015-S001: Document preamble and metadata — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S002: API 09 — ERROR CATALOG — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S003: Stable problem codes: status, meaning, retryability, UX, audit — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S004: 1. Envelope (normative) — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S005: 2. Uniform-404 rule — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S006: 3. Catalog — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S007: 3.1 State & concurrency — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S008: 3.2 Financial guards — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S009: 3.3 AuthN/AuthZ — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S010: 3.4 Resources & validation — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S011: 3.5 Routing & availability — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S012: 3.6 Internal (alarm-class; bodies still safe) — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S013: 4. Mapping rules — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S014: 5. Tests / acceptance criteria — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S015: 6. Dependencies / implementation notes — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02
- SRC015-S016: Addendum (DEC-014) — public projection of EXCEPTION states — document-level fallback; queue E0.05,E1.05,E2.03,E2.04,U0.04,U1.03,U7.02

## backend/05

[Full source guide](../../reference/source-guides/backend-05.md)

- SRC021-S001: Document preamble and metadata — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S002: BACKEND 05 — QUEUE JOBS AND OUTBOX — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S003: Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S004: 1. Purpose — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S005: 2. Scope / Non-goals — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S006: 3. The outbox pipeline (normative) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S007: 4. Queue topology — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S008: 5. Job coding standards (normative) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S009: 6. Consumer dedup & fan-out examples — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S010: 7. Scheduler inventory (consolidated) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S011: 8. Laravel hazard register (normative mitigations) — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S012: 9. Failure modes — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S013: 10. Observability — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S014: 11. Tests / acceptance criteria — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S015: 12. Open decisions — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S016: 13. Dependencies / implementation notes — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S017: Addendum (audit corrections) — new scheduled-task inventory rows — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02
- SRC021-S018: 14. Release 2.0 worker contracts — document-level fallback; queue E0.05,E2.07,E4.06,E5.03,E5.05,E5.06,E8.04,E10.02,E11.01,E11.04,E11.05,E11.06,E12.02,E12.03,E15.02

## backend/10

[Full source guide](../../reference/source-guides/backend-10.md)

- SRC026-S001: Document preamble and metadata — document-level fallback; queue E0.05
- SRC026-S002: BACKEND 10 — ERROR HANDLING — document-level fallback; queue E0.05
- SRC026-S003: Exception taxonomy, propagation rules, retry classification, surface boundaries, and the anti-patterns that are merge-blockers — document-level fallback; queue E0.05
- SRC026-S004: 1. Purpose — document-level fallback; queue E0.05
- SRC026-S005: 2. Scope / Non-goals — document-level fallback; queue E0.05
- SRC026-S006: 3. Exception taxonomy (normative) — document-level fallback; queue E0.05
- SRC026-S007: 4. Propagation rules — document-level fallback; queue E0.05
- SRC026-S008: 5. Retry classification — document-level fallback; queue E0.05
- SRC026-S009: 6. Surface boundaries — document-level fallback; queue E0.05
- SRC026-S010: 7. Observability of errors — document-level fallback; queue E0.05
- SRC026-S011: 8. Edge cases / failure modes — document-level fallback; queue E0.05
- SRC026-S012: 9. Prohibited patterns (merge-blockers) — document-level fallback; queue E0.05
- SRC026-S013: 10. Tests / acceptance criteria — document-level fallback; queue E0.05
- SRC026-S014: 11. Open decisions — document-level fallback; queue E0.05
- SRC026-S015: 12. Dependencies / implementation notes — document-level fallback; queue E0.05

## domains/21

[Full source guide](../../reference/source-guides/domains-21.md)

- SRC059-S001: Document preamble and metadata — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S002: DOMAINS 21 — AUDIT — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S003: The audit event model: what must be recorded, immutability, security events, retention, and access — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S004: 1. Purpose — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S005: 2. Event model — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S006: 3. Mandatory-audit inventory (normative) — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S007: 4. Immutability & self-protection — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S008: 5. Retention & access — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S009: 6. Correlation & forensics — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S010: 7. Observability / Tests — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11
- SRC059-S011: 8. Dependencies — document-level fallback; queue E0.05,E2.06,E13.02,U14.10,U14.11

## database/09

[Full source guide](../../reference/source-guides/database-09.md)

- SRC036-S001: Document preamble and metadata — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S002: DATABASE 09 — AUDIT, FRAUD & REPORTING SCHEMA — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S003: Audit events, transaction state events, outbox, fraud rules/signals/flags, player refs + PII vault, and reporting read-model discipline — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S004: 1. Purpose — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S005: 2. Scope / Non-goals — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S006: 3. `audit_events` — usage discipline — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S007: 4. `transaction_state_events` — the timeline — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S008: 5. `outbox_messages` — usage discipline — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S009: 6. Fraud tables — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S010: 7. Player refs & PII vault — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S011: 8. `notification_deliveries` — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S012: 9. Reporting read-model discipline (schema-level rules) — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S013: 10. Query paths and indexes — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S014: 11. Authorization — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S015: 12. Concurrency — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S016: 13. Observability — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S017: 14. Edge cases / failure modes — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S018: 15. Tests / acceptance criteria — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S019: 16. Open decisions — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S020: 17. Dependencies / implementation notes — document-level fallback; queue E0.05,E13.01,E14.01
- SRC036-S021: 18. Reporting captures, revision notices and debt evidence (CHG-0007) — document-level fallback; queue E0.05,E13.01,E14.01

## infrastructure/08

[Full source guide](../../reference/source-guides/infrastructure-08.md)

- SRC095-S001: Document preamble and metadata — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S002: INFRASTRUCTURE 08 — OBSERVABILITY — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S003: Logs, metrics, traces, security events: correlation, the metric catalog, alert philosophy, dashboards — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S004: 1. Signals model — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S005: 2. Correlation (normative) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S006: 3. Metric catalog (index — definitions in owners) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S007: 4. Alert philosophy (normative) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S008: 5. Dashboards — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S010: 7. Dependencies — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S011: 8. Release 2.0 metric index — document-level fallback; queue E0.05,E0.06,E15.02,E15.05
- SRC095-S012: 9. Admission and capture alerts (CHG-0008; RW-001) — document-level fallback; queue E0.05,E0.06,E15.02,E15.05

## qa/01

[Full source guide](../../reference/source-guides/qa-01.md)

- SRC111-S001: Document preamble and metadata — document-level fallback; queue E0.06,E16.01
- SRC111-S002: QA 01 — QA STRATEGY — document-level fallback; queue E0.06,E16.01
- SRC111-S003: Test taxonomy, coverage philosophy, and the map from every "binding test" to its suite — document-level fallback; queue E0.06,E16.01
- SRC111-S004: 1. Philosophy (normative) — document-level fallback; queue E0.06,E16.01
- SRC111-S005: 2. Taxonomy → suite → what it proves — document-level fallback; queue E0.06,E16.01
- SRC111-S006: 3. Coverage philosophy — document-level fallback; queue E0.06,E16.01
- SRC111-S007: 4. Shared infrastructure — document-level fallback; queue E0.06,E16.01
- SRC111-S008: 5. Gate mapping — document-level fallback; queue E0.06,E16.01
- SRC111-S009: 6. Acceptance criteria — document-level fallback; queue E0.06,E16.01
- SRC111-S010: 7. Dependencies — document-level fallback; queue E0.06,E16.01

## qa/03

[Full source guide](../../reference/source-guides/qa-03.md)

- SRC113-S001: Document preamble and metadata — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S002: QA 03 — INTEGRATION TESTS — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S003: Framework + PostgreSQL + Redis: wiring, validation, policy, constraints, migrations — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S004: 1. Scope — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S005: 2. Inventory — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S006: 3. Standards — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S007: 4. Acceptance criteria — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S008: 5. Dependencies — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
- SRC113-S009: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E0.06,E8.09,E12.06,E16.01
