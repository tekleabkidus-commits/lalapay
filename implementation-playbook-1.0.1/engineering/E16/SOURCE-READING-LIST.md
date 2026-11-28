# E16 source list — Security, concurrency, resilience and capacity qualification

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

- SRC139-S219: 29.5 Redis role — section-level; queue E0.03,E10.02,E16.05
- SRC139-S222: 29.8 Laravel Cloud scaling — section-level; queue E16.04
- SRC139-S223: 29.9 Laravel Octane / long-lived runtimes — section-level; queue E1.01,E16.02,E16.04
- SRC139-S229: 29.15 Deployment / Migration Safety — section-level; queue E0.04,E0.06,E16.06
- SRC139-S247: 33. Transaction State Models — section-level; queue E6.01,E7.01,E8.01,E8.02,E16.03
- SRC139-S251: 33.4 Compare-and-set transition rule — section-level; queue E6.01,E7.01,E8.02,E16.03
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S265: 37.6 Rate limiting — section-level; queue E2.01,E5.04,E9.02,E16.02
- SRC139-S270: 37A. Application Security and Penetration-Testing Program — section-level; queue E16.01,E16.02,E16.03,E16.04,E16.06,U16.03
- SRC139-S271: 37A.1 Highest-risk attack classes for this platform — section-level; queue E16.01,E16.02,E16.03
- SRC139-S272: 37A.2 BOLA / IDOR / tenant isolation — section-level; queue E1.01,E1.06,E16.02
- SRC139-S273: 37A.3 Client parameter manipulation — section-level; queue E0.02,E9.01,E16.02
- SRC139-S274: 37A.4 Mass-assignment safety — section-level; queue E0.02,E16.02
- SRC139-S275: 37A.5 SQL injection — section-level; queue E0.02,E0.04,E16.02
- SRC139-S278: 37A.8 Authentication attacks — section-level; queue E2.01,E2.04,E16.02
- SRC139-S279: 37A.9 Permission escalation — section-level; queue E2.02,E2.03,E2.04,E16.02
- SRC139-S280: 37A.10 Provider callback/webhook attacks — section-level; queue E5.04,E16.02,E17.03
- SRC139-S281: 37A.11 SSRF — section-level; queue E5.01,E5.04,E16.02
- SRC139-S282: 37A.12 File/proof security — section-level; queue E2.07,E16.02,U16.03
- SRC139-S283: 37A.13 Infrastructure exposure — section-level; queue E0.03,E0.06,E16.02
- SRC139-S284: 37A.14 DDoS / resource exhaustion — section-level; queue E16.04,E5.06
- SRC139-S285: 37A.15 Financial concurrency attacks — section-level; queue E16.03
- SRC139-S286: 37A.16 Security tools used defensively — section-level; queue E16.02
- SRC139-S287: 37A.17 Secure development pipeline — section-level; queue E0.06,E16.01,E18.02
- SRC139-S288: 37A.18 Production penetration testing — section-level; queue E16.02,E18.02
- SRC139-S290: 37A.20 Security evidence — section-level; queue E16.01,E18.02
- SRC139-S291: 37A.21 Cross-Tenant Existence Response Uniformity — section-level; queue E1.01,E1.06,E0.05,E16.02
- SRC139-S292: 38. Data Model — Core Entities — section-level; queue E0.04,E16.01
- SRC139-S311: 39. Important Edge Cases — section-level; queue E16.01,E16.03
- SRC139-S316: 39.5 Player pays at the exact expiry boundary — section-level; queue E6.03,E8.01,E16.03
- SRC139-S321: 39.10 Manual deposit competes with pending deposit exposure — section-level; queue E3.04,E8.02,E16.03
- SRC139-S326: 39.15 Old withdrawal agent acts after redirect — section-level; queue E7.04,E16.03
- SRC139-S327: 39.16 Agent already paid then attempts cancel — section-level; queue E7.06,E7.09,E16.03
- SRC139-S331: 39.20 Redis/presence outage — section-level; queue E10.02,E16.05
- SRC139-S340: 40. Critical Design Risks and Required Controls — section-level; queue E16.01,E16.02,E16.03
- SRC139-S353: 40.13 Payment-account switching race — section-level; queue E4.05,E6.02,E16.03
- SRC139-S357: 41. Items Explicitly Not in V1 — section-level; queue E0.01,E16.01,U0.01
- SRC139-S358: 42. Recommended Delivery Modules — section-level; queue E0.01,E16.01
- SRC139-S359: Phase 1 — Financial core — section-level; queue E0.01,E16.01
- SRC139-S360: Phase 2 — Routing/operations — section-level; queue E0.01,E16.01
- SRC139-S361: Phase 3 — Integration — section-level; queue E0.01,E16.01
- SRC139-S362: Phase 4 — Intelligence/reporting — section-level; queue E0.01,E16.01
- SRC139-S363: 43. Definition of Done — Financial Transaction — section-level; queue E6.08,E7.10,E8.09,E16.03
- SRC139-S366: 46. Financial Invariants — section-level; queue E3.02,E3.03,E3.04,E3.06,E3.07,E6.08,E7.10,E8.09,E16.03
- SRC139-S368: 46.2 Availability — section-level; queue E3.04,E16.03
- SRC139-S371: 46.5 V4 Additional Financial / State Invariants — section-level; queue E3.06,E3.07,E4.06,E5.02,E6.08,E7.10,E16.03
- SRC139-S373: 48. Non-Functional Requirements — section-level; queue E16.04,E16.05,E1.06,E15.05,E18.01,U18.02
- SRC139-S374: 48.1 Reliability / disaster recovery — section-level; queue E16.05,E18.02
- SRC139-S378: 48.5 Performance and scale — section-level; queue E16.04
- SRC139-S379: 49. Decisions and Rationale — Consolidated — section-level; queue E0.01,E16.01
- SRC139-S401: 49.22 Security testing is mandatory — section-level; queue E16.01,E16.02,E16.03
- SRC139-S415: 52. Laravel-Specific Definition of Done — section-level; queue E16.01,E16.02,E16.03,E18.02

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

## qa/04

[Full source guide](../../reference/source-guides/qa-04.md)

- SRC114-S001: Document preamble and metadata — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S002: QA 04 — STATE MACHINE TESTS — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S003: Exhaustive transition coverage: every legal path proven, every illegal path rejected — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S004: 1. Method (normative) — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S005: 2. Per-machine additions — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S006: 3. Cross-machine coupling tests — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S007: 4. Acceptance criteria — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S008: 5. Dependencies — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01
- SRC114-S009: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E4.02,E6.08,E7.03,E7.07,E7.10,E16.01

## qa/05

[Full source guide](../../reference/source-guides/qa-05.md)

- SRC115-S001: Document preamble and metadata — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S002: QA 05 — FINANCIAL INVARIANT TESTS — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S003: Property-based proof of the Spec §46 invariant set — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S004: 1. Method — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S005: 2. Invariant battery (Spec §46 → executable property) — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S006: 3. Standards — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S007: 4. Acceptance criteria — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S008: 5. Dependencies — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03
- SRC115-S009: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E3.01,E3.04,E3.06,E3.07,E6.04,E6.05,E6.08,E7.06,E7.09,E8.02,E8.05,E8.07,E8.08,E8.09,E13.04,E15.01,E16.01,E16.03

## qa/06

[Full source guide](../../reference/source-guides/qa-06.md)

- SRC116-S001: Document preamble and metadata — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S002: QA 06 — CONCURRENCY / RACE TESTS — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S003: The named-race inventory, the harness, and crash-window recovery proof — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S004: 1. Harness design — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S005: 2. Named-race inventory (complete — every race the library names) — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S006: 3. Crash-window recovery testing — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S007: 4. Standards & gating — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S008: 5. Acceptance criteria — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S009: 6. Dependencies — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S010: 7. New release races (CHG-0007) — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03
- SRC116-S011: 8. Capture-scope and availability regression cases (CHG-0008; RW-001) — document-level fallback; queue E3.03,E3.04,E3.06,E3.08,E4.02,E4.03,E4.05,E4.06,E5.02,E5.06,E6.02,E6.03,E6.05,E6.06,E6.08,E7.03,E7.04,E7.05,E7.06,E7.08,E7.10,E8.02,E8.03,E8.04,E8.05,E8.07,E8.08,E8.09,E10.02,E10.03,E10.04,E10.05,E10.06,E12.03,E12.04,E12.05,E12.06,E13.04,E14.02,E16.01,E16.03

## qa/07

[Full source guide](../../reference/source-guides/qa-07.md)

- SRC117-S001: Document preamble and metadata — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S002: QA 07 — TENANT ISOLATION TESTS — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S003: The 17-surface isolation suite, generated from the inventory — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S004: 1. Method — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S005: 2. Suite (per inventory row) — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S006: 3. Compensating-detection tests — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S007: 4. Acceptance criteria — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S008: 5. Dependencies — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S009: Addendum (CHG-0005) — release 1.5.0 rows — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02
- SRC117-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E1.01,E1.06,E2.06,E2.07,E11.02,E11.07,E16.02

## qa/08

[Full source guide](../../reference/source-guides/qa-08.md)

- SRC118-S001: Document preamble and metadata — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S002: QA 08 — PROVIDER CONTRACT TESTS — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S003: The adapter certification suite: proving declared capabilities against real sandbox behavior — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S004: 1. Method — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S005: 2. Certification battery (`domains/19 §9` executable) — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S006: 3. Conflict & recovery scenarios — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S007: 4. Paydrom rule (normative) — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S008: 5. Acceptance criteria — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S009: 6. Dependencies — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S010: 7. Reconciliation v2 contract fixtures (CHG-0007) — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S011: 8. Closure, mutation and consumer scenarios — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03
- SRC118-S012: 9. Required evidence and acceptance — document-level fallback; queue E5.03,E5.05,E5.07,E6.04,E6.07,E6.08,E7.02,E7.10,E17.03,U17.01,U17.02,U17.03

## qa/09

[Full source guide](../../reference/source-guides/qa-09.md)

- SRC119-S001: Document preamble and metadata — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S002: QA 09 — SECURITY TESTS — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S003: The automated security suite: authz matrices, injection/XSS/CSRF/replay, isolation, and leakage — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S004: 1. Scope — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S005: 2. Suite (by catalog class) — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S006: 3. Gating — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S007: 4. Acceptance criteria — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S008: 5. Dependencies — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S009: Addendum (CHG-0005) — release 1.5.0 obligations — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC119-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E2.02,E2.06,E2.07,E5.04,E8.09,E9.02,E9.06,E11.02,E11.05,E16.02,U16.01,U16.02,U16.03,U16.04,U16.05

## qa/10

[Full source guide](../../reference/source-guides/qa-10.md)

- SRC120-S001: Document preamble and metadata — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S002: QA 10 — FRONTEND E2E TESTS — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S003: Golden journeys across the full stack: player → agent → provider, with realtime and resume — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S004: 1. Method — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S005: 2. Golden journeys (the release-gating set) — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S006: 3. Accessibility E2E (keyboard-only) — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S007: 4. Standards — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S008: 5. Acceptance criteria — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S009: 6. Dependencies — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S010: Addendum (CHG-0005) — release 1.5.0 journeys — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC120-S011: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E6.08,E9.05,E9.06,E11.03,E11.04,E11.07,E16.06,U16.01,U16.02,U16.03,U16.04,U16.05

## qa/11

[Full source guide](../../reference/source-guides/qa-11.md)

- SRC121-S001: Document preamble and metadata — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S002: QA 11 — LOAD / PERFORMANCE TESTS — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S003: Per-tier load suites — with correctness asserted under load, not just latency — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S004: 1. The rule that separates this from a benchmark (normative) — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S005: 2. Scenario inventory (per tier target, `infrastructure/10 §2`) — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S006: 3. Method & data — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S007: 4. Acceptance criteria — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S008: 5. Dependencies — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S009: Addendum (CHG-0005) — parameterization — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC121-S011: 6. Bounded capture qualification (CHG-0008; RW-001) — document-level fallback; queue E10.04,E10.06,E16.04,U16.01,U16.02,U16.03,U16.04,U16.05

## qa/12

[Full source guide](../../reference/source-guides/qa-12.md)

- SRC122-S001: Document preamble and metadata — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S002: QA 12 — CHAOS / FAILURE TESTS — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S003: Dependency-loss and crash injection with defined safe outcomes — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S004: 1. Method — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S005: 2. Failure inventory → expected safe outcome (master prompt §42) — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S006: 3. DR-scale scenario — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S007: 4. Standards & gating — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S008: 5. Acceptance criteria — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S009: 6. Dependencies — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC122-S010: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E2.07,E5.06,E5.07,E6.04,E6.08,E7.09,E10.06,E11.06,E11.07,E16.05,U16.01,U16.02,U16.03,U16.04,U16.05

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
- SRC020-S042: 33. Tests (binding acceptance criteria) — section-level; queue E16.01,E16.03
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S024: E16 — Hardening — section-level; queue E16.01,E16.02,E16.03,E16.04,E16.05,E16.06
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05
- SRC080-S033: Release-2.1 review follow-up (CHG-0008) — section-level; queue E0.01,E14.02,E14.03,E16.03,E16.05,E18.01

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S014: 9. Concurrency — section-level; queue E7.10,E16.03
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S018: 13. Tests / acceptance criteria — section-level; queue E7.10,E16.03
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01

## qa/02

[Full source guide](../../reference/source-guides/qa-02.md)

- SRC112-S001: Document preamble and metadata — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S002: QA 02 — UNIT TESTS — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S003: Pure-logic coverage: value objects, guards, gates, derivations — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S004: 1. Scope — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S005: 2. Inventory (representative-complete) — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S006: 3. Standards — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S007: 4. Acceptance criteria — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S008: 5. Dependencies — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01
- SRC112-S009: Release 2.0 conformance obligations (CHG-0007) — document-level fallback; queue E3.01,E12.02,E12.04,E12.06,E16.01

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

## security/01

[Full source guide](../../reference/source-guides/security-01.md)

- SRC123-S001: Document preamble and metadata — document-level fallback; queue E2.01,E16.02
- SRC123-S002: SECURITY 01 — SECURITY ARCHITECTURE — document-level fallback; queue E2.01,E16.02
- SRC123-S003: The defense-in-depth model, trust boundaries, and the control-ownership map — document-level fallback; queue E2.01,E16.02
- SRC123-S004: 1. Purpose — document-level fallback; queue E2.01,E16.02
- SRC123-S005: 2. Trust boundaries — document-level fallback; queue E2.01,E16.02
- SRC123-S006: 3. Layered model (per request/actor) — document-level fallback; queue E2.01,E16.02
- SRC123-S007: 4. Control-ownership map (normative) — document-level fallback; queue E2.01,E16.02
- SRC123-S008: 5. Residual-risk register (standing) — document-level fallback; queue E2.01,E16.02
- SRC123-S009: 6. Acceptance criteria — document-level fallback; queue E2.01,E16.02

## security/02

[Full source guide](../../reference/source-guides/security-02.md)

- SRC124-S001: Document preamble and metadata — document-level fallback; queue E16.02
- SRC124-S002: SECURITY 02 — THREAT MODEL — document-level fallback; queue E16.02
- SRC124-S003: Actors × assets × controls: the platform's adversary catalog — document-level fallback; queue E16.02
- SRC124-S004: 1. Assets — document-level fallback; queue E16.02
- SRC124-S005: 2. Actor catalog (goal → primary paths → control stack) — document-level fallback; queue E16.02
- SRC124-S006: 3. Cross-cutting observations (normative emphases) — document-level fallback; queue E16.02
- SRC124-S007: 4. Maintenance & acceptance — document-level fallback; queue E16.02

## security/03

[Full source guide](../../reference/source-guides/security-03.md)

- SRC125-S001: Document preamble and metadata — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S002: SECURITY 03 — IAM / RBAC SECURITY — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S003: Permission model, catalog, dangerous actions, dual control, MFA step-up, caches — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S004: 1. Purpose — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S005: 2. The model (normative) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S006: 3. Permission catalog — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S007: 4. Self-escalation protections (normative) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S008: 5. Dangerous-permission regime — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S009: 6. Dual control (maker/checker) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S010: 7. Agent-side authorization — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S011: 8. Permission caches & invalidation — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S012: 9. Authorization testing matrix (binding) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S013: 10. Observability — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S014: 11. Edge cases / failure modes — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S015: 12. Tests / acceptance criteria — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S016: 13. Dependencies / implementation notes — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S017: 14. Canonical 2.0 permission extensions (CHG-0007) — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11
- SRC125-S018: 14.1 Statement correction and transfer-policy approval — document-level fallback; queue E1.05,E2.02,E2.03,E2.04,E2.05,E2.06,E3.05,E6.06,E7.03,E11.02,E12.02,E12.05,E14.03,E16.02,U0.02,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.05,U4.02,U6.04,U7.05,U8.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.06,U14.11

## security/04

[Full source guide](../../reference/source-guides/security-04.md)

- SRC126-S001: Document preamble and metadata — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S002: SECURITY 04 — MULTI-TENANT ISOLATION — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S003: Threat-driven verification of tenant boundaries across every subsystem — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S004: 1. Purpose — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S005: 2. Threat actors & goals — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S006: 3. Isolation surface inventory (threat → defense → test) — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S007: 4. The completeness rule (normative) — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S008: 5. Residual risks & compensating detection — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S009: 6. Tests / acceptance criteria — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S010: 7. Dependencies — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09
- SRC126-S011: 12. Release 2.0 isolation surfaces — document-level fallback; queue E1.01,E1.04,E11.02,E16.02,U1.01,U1.02,U1.03,U1.04,U1.05,U14.01,U14.09

## security/05

[Full source guide](../../reference/source-guides/security-05.md)

- SRC127-S001: Document preamble and metadata — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S002: SECURITY 05 — FINANCIAL SECURITY — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S003: Attack catalog → controls → required tests for every money-threatening scenario — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S004: 1. Purpose — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S005: 2. Attack catalog — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S006: A1 — Double deposit credit — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S007: A2 — Over-reserved / phantom float — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S008: A3 — Duplicate manual deposit / same-money-twice — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S009: A4 — Fake withdrawal payout claim — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S010: A5 — Duplicate withdrawal payout (two agents pay one player) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S011: A6 — Release-after-payout (player refunded though paid) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S012: A7 — Callback forgery / replay — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S013: A8 — Provider timeout exploitation — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S014: A9 — Queue/duplication artifacts — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S015: A10 — Staff abuse: balance manipulation — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S016: A11 — Staff abuse: resolve-on-behalf & frozen exits — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S017: A12 — Permission escalation to financial capability — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S018: A13 — Ledger tampering / history rewrite — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S019: A14 — PendingReversal gaming — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S020: A15 — Iframe/client-side money manipulation — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S021: A16 — Cross-tenant financial access — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S022: A17 — Reconciliation blind spots — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S023: A18 — Player cancel storms / cancel-vs-payout races (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S024: A19 — Forged / replayed provider reversal or hold revocation (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S025: A20 — Emergency agent-stop bypass (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S026: A21 — Cap boundary gaming (CHG-0005) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S027: A22 — Funding-request abuse (CHG-0005, `domains/29`) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S028: A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S029: 3. Control-depth principle (normative) — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S030: 4. Fraud-analytics coupling — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S031: 5. Tests / acceptance criteria — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S032: 6. Dependencies — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03
- SRC127-S033: Release 2.0 adversarial extensions — document-level fallback; queue E3.06,E13.02,E15.03,E16.02,U3.03

## security/06

[Full source guide](../../reference/source-guides/security-06.md)

- SRC128-S001: Document preamble and metadata — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S002: SECURITY 06 — API / WEBHOOK SECURITY — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S003: The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S004: 1. Purpose — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S005: 2. Hardening catalog (class → mechanism → owner → test hook) — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S006: 3. Throttle-profile value register (normative values; tunable-class config) — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S007: 4. Tests / acceptance criteria — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S008: 5. Dependencies — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S009: Release 2.0 surfaces — document-level fallback; queue E5.04,E9.01,E16.02,E17.02

## security/07

[Full source guide](../../reference/source-guides/security-07.md)

- SRC129-S001: Document preamble and metadata — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S002: SECURITY 07 — IFRAME / BROWSER SECURITY — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S003: The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S004: 1. Threat frame — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S005: 2. Threat → containment analysis — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S006: 3. Hardening inventory (this surface's specific set) — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S007: 4. Tests / acceptance criteria — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S008: 5. Dependencies — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03

## security/08

[Full source guide](../../reference/source-guides/security-08.md)

- SRC130-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S002: SECURITY 08 — FILE AND PII SECURITY — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S003: Data classification, the PII vault, crypto-erasure, and file-handling security — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S004: 1. Classification scheme (normative) — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S005: 2. C3 handling rules (normative) — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S006: 3. Retention interplay — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S007: 4. Exposure-minimization review (standing rule) — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S008: 5. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03
- SRC130-S009: 6. Dependencies — document-level fallback; queue E1.04,E2.06,E2.07,E4.04,E11.06,E14.07,E16.02,U1.02,U7.01,U11.02,U14.09,U16.03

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

## domains/30

[Full source guide](../../reference/source-guides/domains-30.md)

- SRC068-S001: Document preamble and metadata — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S002: DOMAINS 30 — AGENT DEBT WRITE-OFF — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S003: Resolve an unrecoverable obligation without changing float or erasing history — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S004: 1. Purpose and example — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S005: 2. Enablement and unresolved commercial policy — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S006: 3. Case model and lifecycle — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S007: 4. Permissions and approvals — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S008: 5. Atomic execution and recovery race — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S009: 6. Restrictions and reporting — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S010: 7. Money arrives after write-off — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02
- SRC068-S011: 8. API, audit, errors, and acceptance — document-level fallback; queue E1.06,E2.07,E3.07,E3.09,E13.03,E13.04,E13.05,E14.01,E14.05,E16.03,U3.04,U11.05,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04,U18.02

## domains/31

[Full source guide](../../reference/source-guides/domains-31.md)

- SRC069-S001: Document preamble and metadata — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S002: DOMAINS 31 — PARENT-TO-SUB-AGENT FLOAT TRANSFERS — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S003: Atomic movement of existing float between two eligible accounts — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S004: 1. Purpose and ordinary example — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S005: 2. Enablement, permission, and eligibility — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S006: 3. Preview, confirmation, and limits — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S007: 4. Transfer record and lifecycle — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S008: 5. Posting and recipient obligations — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S009: 6. Mistakes and full staff correction — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S010: 7. Reports, audit, and operations — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S011: 8. Binding acceptance scenarios — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03
- SRC069-S012: 9. Dependencies and decisions — document-level fallback; queue E3.02,E3.09,E4.03,E8.06,E8.07,E8.08,E8.09,E12.01,E14.01,E14.05,E16.03,U4.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.05,U14.04,U15.04,U18.03

## domains/20

[Full source guide](../../reference/source-guides/domains-20.md)

- SRC058-S001: Document preamble and metadata — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S002: DOMAINS 20 — REPORTING — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S003: Report catalog structure, basis labeling, source separation, projections, and exports — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S004: 1. Purpose — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S005: 2. Integrity rules (normative — every report obeys all) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S006: 2.9 Time basis, admission barrier, and publication (CHG-0007) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S007: 2.9.1 Writer contract and proven visibility — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S008: 2.9.2 Historical day windows and state — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S009: 2.9.3 Immutable contents and corrections — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S010: 2.9.4 Bounded complete capture and admission policy (CHG-0008; RW-001) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S011: 3. Catalog structure — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S012: 4. Projections / read models — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S013: 5. Export pipeline — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S014: 6. Errors / Observability / Tests — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S015: 7. Dependencies — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S016: 8. SaaS business performance catalog (CHG-0007) — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S017: 9. New financial report dimensions — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02
- SRC058-S018: 8.1 Production population and source completeness — document-level fallback; queue E1.03,E2.07,E3.03,E3.09,E6.08,E8.09,E12.06,E13.05,E14.01,E14.02,E14.03,E14.05,E14.06,E14.07,E15.01,E16.03,E16.04,U8.02,U11.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U17.02,U18.01,U18.02

## infrastructure/10

[Full source guide](../../reference/source-guides/infrastructure-10.md)

- SRC097-S001: Document preamble and metadata — document-level fallback; queue E16.04
- SRC097-S002: INFRASTRUCTURE 10 — SCALING & CAPACITY — document-level fallback; queue E16.04
- SRC097-S003: Growth tiers, hot-spot strategy, and the line that never moves — document-level fallback; queue E16.04
- SRC097-S004: 1. The line that never moves (normative) — document-level fallback; queue E16.04
- SRC097-S005: 2. Tier model (master prompt §43) — document-level fallback; queue E16.04
- SRC097-S006: 3. Hot-spot register & mitigations (all lock-preserving) — document-level fallback; queue E16.04
- SRC097-S007: 4. Load forecasting — document-level fallback; queue E16.04
- SRC097-S008: 5. Tests / acceptance criteria — document-level fallback; queue E16.04
- SRC097-S009: 6. Dependencies — document-level fallback; queue E16.04
- SRC097-S010: 7. Statement capture and transfer capacity — document-level fallback; queue E16.04
- SRC097-S011: 7.1 Scope qualification worksheet (CHG-0008; RW-001) — document-level fallback; queue E16.04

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

## operations/04

[Full source guide](../../reference/source-guides/operations-04.md)

- SRC103-S001: Document preamble and metadata — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S002: OPERATIONS 04 — RUNBOOKS — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S003: Index, shared template, and the general runbooks — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S004: RB-A — Ledger drift / value-integrity mismatch (M1) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S005: RB-B — Deposit credit ambiguity (persistent AMBIGUOUS / RECOVERY_PENDING) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S006: RB-C — High RECOVERY_PENDING count (either direction) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S007: RB-D — Webhook delivery failure (outbound) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S008: RB-E — Realtime outage — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S009: RB-F — Telegram failure — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S010: RB-G — Suspicious staff activity (S14–S17 signals / anomaly alerts) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S011: RB-H — Compromised API credential — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S012: RB-I — Cross-tenant security alert (TenantMismatch / isolation probe hits) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S013: RB-J — Bad deployment — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S014: RB-K — Database high latency (non-outage) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S015: RB-L — Provider-initiated reversal / hold revocation case (CHG-0005) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S016: RB-M — Funding-request queue breach or execution mismatch (CHG-0005) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S017: RB-N — Statement remains Closing or needs correction (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S018: RB-O — Float transfer uncertainty, mismatch or correction (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S019: RB-P — Business dashboard data missing or stale (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04

## operations/06

[Full source guide](../../reference/source-guides/operations-06.md)

- SRC105-S001: Document preamble and metadata — document-level fallback; queue E15.04,E16.05,U15.05
- SRC105-S002: OPERATIONS 06 — DATABASE OUTAGE RUNBOOK — document-level fallback; queue E15.04,E16.05,U15.05
- SRC105-S003: PostgreSQL (the financial authority) is unavailable or degraded toward it — document-level fallback; queue E15.04,E16.05,U15.05
- SRC105-S004: Statement and new financial-flow recovery (CHG-0007) — document-level fallback; queue E15.04,E16.05,U15.05

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S003: Workers, the outbox publisher, and DEAD letters — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007) — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05

## security/11

[Full source guide](../../reference/source-guides/security-11.md)

- SRC133-S001: Document preamble and metadata — document-level fallback; queue E15.04,E16.05
- SRC133-S002: SECURITY 11 — INCIDENT RESPONSE — document-level fallback; queue E15.04,E16.05
- SRC133-S003: Severity model, response phases, financial-incident specifics, and forensics — document-level fallback; queue E15.04,E16.05
- SRC133-S004: 1. Severity model — document-level fallback; queue E15.04,E16.05
- SRC133-S005: 2. Phases (normative) — document-level fallback; queue E15.04,E16.05
- SRC133-S006: 3. Financial-incident specifics (normative) — document-level fallback; queue E15.04,E16.05
- SRC133-S007: 4. Communications — document-level fallback; queue E15.04,E16.05
- SRC133-S008: 5. Forensics — document-level fallback; queue E15.04,E16.05
- SRC133-S009: 6. Preparedness — document-level fallback; queue E15.04,E16.05
- SRC133-S010: 7. Acceptance criteria — document-level fallback; queue E15.04,E16.05
- SRC133-S011: 8. Dependencies — document-level fallback; queue E15.04,E16.05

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

## frontend/07

[Full source guide](../../reference/source-guides/frontend-07.md)

- SRC076-S001: Document preamble and metadata — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S002: FRONTEND 07 — PWA / MOBILE BEHAVIOR — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S003: The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S004: 1. Purpose — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S005: 2. Scope decision (normative) — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S006: 3. Service-worker caching boundary (normative) — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S007: 4. Install & manifest — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S008: 5. Offline posture (normative) — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S009: 6. App/bank-switching behavior — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S010: 7. Platform quirks register — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S011: 8. Update strategy (normative) — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S012: 9. Tests / acceptance criteria — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC076-S013: 10. Dependencies — document-level fallback; queue E9.06,E10.02,E11.04,E16.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U10.01,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05

## frontend/09

[Full source guide](../../reference/source-guides/frontend-09.md)

- SRC078-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S002: FRONTEND 09 — FRONTEND SECURITY — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S003: Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S004: 1. Purpose — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S005: 2. XSS & output handling (normative) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S006: 3. CSP per app (normative split) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S007: 4. Tokens, sessions, CSRF — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S008: 5. Clickjacking & UI redressing — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S009: 6. Dangerous-action confirmation pattern (normative) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S010: 7. Data-at-rest & leakage hygiene — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S011: 8. Supply chain (frontend-specific) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S013: 10. Dependencies — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05

## frontend/10

[Full source guide](../../reference/source-guides/frontend-10.md)

- SRC079-S001: Document preamble and metadata — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S002: FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S003: Baseline a11y and responsive rules baked into the design system — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S004: 1. Purpose — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S005: 2. Keyboard & focus (normative) — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S006: 3. Semantics & ARIA — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S007: 4. Forms & errors — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S008: 5. Contrast, color, motion — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S009: 6. Touch & mobile ergonomics — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S010: 7. Responsive strategy (normative) — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S011: 8. Localization interplay — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S012: 9. Tests / acceptance criteria — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S013: 10. Dependencies — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S014: 11. New financial surfaces (CHG-0007) — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05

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
