# E3 source list — Exact Money, immutable float ledger and financial safety primitives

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

- SRC139-S004: 2. Product Principles — section-level; queue E0.02,E1.01,E3.02,E5.01,E10.03,E12.03,E14.01
- SRC139-S006: 2.2 Financial truth is immutable — section-level; queue E3.02
- SRC139-S016: 3.5 Authoritative Agent Lifecycle — V4 — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S017: PENDING — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S018: ACTIVE — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S019: SUSPENDED — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S020: BLOCKED — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S021: RISK_FROZEN — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S022: Status transition permissions — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S024: 4. Tenant White-Label Customization — section-level; queue E1.03,E1.04,E3.01,U1.02
- SRC139-S026: 4.2 Currency — section-level; queue E3.01,E1.03
- SRC139-S053: 8. Agent Digital Float — section-level; queue E3.02,E3.04,E3.05,U3.01,U3.03
- SRC139-S054: 8.1 Only one balance type — section-level; queue E3.02,U3.01
- SRC139-S055: 8.2 Balance movement — section-level; queue E3.04,E6.04,E7.06,E8.02
- SRC139-S056: 8.3 Prepayment model — section-level; queue E3.02,E3.05
- SRC139-S057: 8.4 Top-up / deduction — section-level; queue E3.05,E8.05,U3.03
- SRC139-S058: 8.5 Negative balance — section-level; queue E3.04,E3.06
- SRC139-S092: 12.3 Digital-float availability model — section-level; queue E3.04,U3.01
- SRC139-S097: 12.8 Unified external-reference registry — section-level; queue E3.02,E6.03,E13.01
- SRC139-S099: 12.10 Safe financial posting order — section-level; queue E6.04,E3.03,E3.04
- SRC139-S114: 15.2 Tenant and agent control — section-level; queue E8.01,E1.05,E3.08
- SRC139-S172: 20. Transaction Limits — section-level; queue E3.08,E1.03,U1.03
- SRC139-S173: 20.1 Player-side request limits — section-level; queue E3.08,E6.02,E7.02
- SRC139-S183: 24. Commission — section-level; queue E3.05,U3.05
- SRC139-S214: 29. Technology, Laravel, and Laravel Cloud Standards — section-level; queue E0.02,E0.03,E0.04,E0.05,E0.06,E1.01,E3.03,E5.06,U0.03
- SRC139-S216: 29.2 Why Laravel is acceptable for this financial platform — section-level; queue E0.02,E3.03
- SRC139-S218: 29.4 PostgreSQL remains authoritative — section-level; queue E0.04,E3.02,E3.03,E3.04
- SRC139-S226: 29.12 Pure-DB Financial Transaction Rule — section-level; queue E3.03,E0.05,E0.02
- SRC139-S228: 29.14 Canonical Financial Lock Order — section-level; queue E3.03,E3.04,E8.07,E8.08
- SRC139-S230: 30. API Reliability — section-level; queue E0.05,E3.01,E5.02,E5.03,E5.04,E5.05,E5.06,E14.04,U0.04
- SRC139-S239: 30.9 Permanent Finality Dedup vs Expiring Response Cache — section-level; queue E5.02,E3.02,E9.01
- SRC139-S240: Expiring response/idempotency convenience — section-level; queue E5.02,E3.02,E9.01
- SRC139-S241: Permanent financial dedup/finality protection — section-level; queue E5.02,E3.02,E9.01
- SRC139-S242: 30.10 Monetary Wire Format — section-level; queue E3.01,U0.04
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S263: 37.4 Financial concurrency — section-level; queue E3.01,E3.03,E3.04
- SRC139-S269: 37.10 Time authority — section-level; queue E0.03,E1.03,E3.03,E14.02
- SRC139-S297: Finance — section-level; queue E3.02,E3.04,E3.06
- SRC139-S304: 38.2 Agent float ledger — section-level; queue E3.02
- SRC139-S305: 38.3 Closed ledger entry types — section-level; queue E3.02,E8.06
- SRC139-S306: 38.4 PendingReversal — section-level; queue E3.06,E3.07,E13.03,E13.04,E13.05
- SRC139-S307: Evaluation trigger — section-level; queue E3.06,E3.07,E13.03,E13.04,E13.05
- SRC139-S308: Starvation — section-level; queue E3.06,E3.07,E13.03,E13.04,E13.05
- SRC139-S309: 38.5 Closed List of AVAILABLE-Float Checks — section-level; queue E3.04,E3.06,E3.07,E8.07
- SRC139-S321: 39.10 Manual deposit competes with pending deposit exposure — section-level; queue E3.04,E8.02,E16.03
- SRC139-S336: 39.25 Pending reversal larger than current balance — section-level; queue E3.06,E3.07
- SRC139-S341: 40.1 Credit-before-debit value creation — section-level; queue E6.04,E3.04
- SRC139-S345: 40.5 Withdrawal liquidity intentionally unknown — section-level; queue E10.03,E7.04,E3.08
- SRC139-S354: 40.14 External reference reuse — section-level; queue E3.02,E6.03,E7.06,E8.02
- SRC139-S366: 46. Financial Invariants — section-level; queue E3.02,E3.03,E3.04,E3.06,E3.07,E6.08,E7.10,E8.09,E16.03
- SRC139-S367: 46.1 Ledger — section-level; queue E3.01,E3.02,E6.08,E7.10,E8.09
- SRC139-S368: 46.2 Availability — section-level; queue E3.04,E16.03
- SRC139-S369: 46.3 Holds/exposures — section-level; queue E3.04,E15.01
- SRC139-S371: 46.5 V4 Additional Financial / State Invariants — section-level; queue E3.06,E3.07,E4.06,E5.02,E6.08,E7.10,E16.03
- SRC139-S380: 49.1 Only digital float — section-level; queue E3.02,U3.01
- SRC139-S400: 49.21 PostgreSQL financial authority — section-level; queue E3.02,E3.03,E3.04
- SRC139-S407: 49.28 PendingReversal — section-level; queue E3.06,E3.07
- SRC139-S409: 49.30 Laravel Financial Side-Effect Boundary — section-level; queue E0.02,E0.05,E3.03

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S007: 4. The canonical financial transaction pattern — section-level; queue E3.03,E5.03,E14.02
- SRC020-S009: 5. Canonical financial lock order — section-level; queue E3.03,E3.09
- SRC020-S010: 6. AVAILABLE float — formula and closed check list — section-level; queue E3.04
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S015: Flow 4 — Upward customized deposit — section-level; queue E6.05,E6.06,E3.08
- SRC020-S019: Flow 8 — Withdrawal assignment — section-level; queue E7.04,E10.03,E3.08
- SRC020-S020: Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason) — section-level; queue E7.04,E7.08,E3.08
- SRC020-S023: Flow 12 — Withdrawal provider finalization — section-level; queue E7.06,E3.07
- SRC020-S028: Flow 17 — ADMIN_TOPUP — section-level; queue E3.05,E8.05
- SRC020-S029: Flow 18 — ADMIN_DEDUCTION — section-level; queue E3.05,E8.05
- SRC020-S030: Flow 19 — COMMISSION_CREDIT — section-level; queue E3.05
- SRC020-S031: Flow 20 — ADJUSTMENT (credit / debit) — section-level; queue E3.05
- SRC020-S032: Flow 21 — REVERSAL (immediate, balance-sufficient) — section-level; queue E3.06,E6.07,E8.02
- SRC020-S033: Flow 22 — PendingReversal creation — section-level; queue E3.06,E4.06
- SRC020-S034: Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery) — section-level; queue E3.07
- SRC020-S035: 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction — section-level; queue E8.06,E8.07,E8.08,E3.09
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S045: 36. Implementation notes — section-level; queue E3.02,E3.03,E0.05

## backend/11

[Full source guide](../../reference/source-guides/backend-11.md)

- SRC027-S001: Document preamble and metadata — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S002: BACKEND 11 — MONEY: SCALE, ROUNDING, AND THE MONEY VALUE OBJECT — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S003: The one arithmetic contract for every amount in the platform — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S004: 1. Purpose — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S005: 2. Scope / Non-goals — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S006: 3. Currency scale — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S007: 3.1 Catalog (SaaS-owned) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S008: 3.2 Column scale vs currency scale — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S009: 4. `Money` value object (normative contract) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S010: 5. Rounding rules (normative) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S011: 6. Wire exactness (amends `api/01 §2` and the OpenAPI `Money` schema) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S012: 7. Adapter scale fidelity (amends `domains/19 §9` item 8) — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S013: 8. Display — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S014: 9. Errors / Observability — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S015: 10. Tests / acceptance criteria — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S016: 11. Open decisions — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03
- SRC027-S017: 12. Dependencies — document-level fallback; queue E1.02,E3.01,E3.08,E5.07,E6.05,E17.02,U3.01,U3.02,U3.03,U3.04,U3.05,U6.03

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
- SRC029-S024: 5.6 `manual_deposits` — section-level; queue E8.01,E8.02,E3.08
- SRC029-S026: 5.8 `withdrawal_assignments` — section-level; queue E7.04,E3.08
- SRC029-S035: 5.17 Debt resolution (owners: domains/30, database/03) — section-level; queue E13.03,E13.04,E13.05,E3.07
- SRC029-S038: 5.20 Durable player and on-behalf cap consumption (owner domains/24) — section-level; queue E3.08,E6.02,E6.06,E7.01,E7.05
- SRC029-S039: 6. Column-spec summaries for ● tables — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S040: 7. Index strategy summary — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S041: 8. Retention & partitioning register — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S043: 10. Constraint catalog (master prompt §12) — where each rule is enforced — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S044: 10.1 DB-enforced (constraint/unique/check/trigger) — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S045: 10.2 Application-enforced (SQL alone impractical) — with compensating detection — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S046: 11. Edge cases / failure modes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S047: 12. Tests / acceptance criteria — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S048: 13. Open decisions — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S049: 14. Dependencies / implementation notes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01

## database/03

[Full source guide](../../reference/source-guides/database-03.md)

- SRC030-S001: Document preamble and metadata — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S002: DATABASE 03 — FINANCIAL LEDGER SCHEMA — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S003: Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S004: 1. Purpose — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S005: 2. Scope / Non-goals — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S006: 3. `agent_float_accounts` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S007: 4. `agent_float_ledger_entries` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S008: 4.1 Immutability enforcement — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S009: 5. `routing_exposures` and `float_holds` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S010: 6. `pending_reversals` — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S011: 7. `external_transaction_refs` (unified registry) — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S012: 8. Concurrency posture summary — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S013: 9. Observability — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S014: 10. Tests / acceptance criteria — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S015: 11. Open decisions — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S016: 12. Dependencies / implementation notes — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S017: 12A. External-reference registry outcome transitions (MR-017) — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S018: Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0 — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05
- SRC030-S019: 12B. Transfer and debt integrity extensions (CHG-0007) — document-level fallback; queue E3.02,E3.04,E3.05,E3.06,E3.07,E3.09,E5.03,E6.01,E6.02,E6.03,E6.04,E7.06,E8.02,E8.05,E8.06,E8.07,E13.03,E14.05

## domains/05

[Full source guide](../../reference/source-guides/domains-05.md)

- SRC043-S001: Document preamble and metadata — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S002: DOMAINS 05 — DIGITAL FLOAT / LEDGER — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S003: Business semantics of the agent float ledger and the four balance concepts — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S004: 1. Purpose — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S005: 2. Scope / Non-goals — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S006: 3. Definitions — the four numbers (normative) — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S007: 4. Prepaid model boundaries (locked decisions, restated for implementers) — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S008: 5. Top-up operational flow (business wrapper around Flow 17) — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S009: 6. Entry-type catalog (normative) — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S010: 6.1 `DEPOSIT_DEBIT` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S011: 6.2 `WITHDRAWAL_CREDIT` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S012: 6.3 `MANUAL_DEPOSIT_DEBIT` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S013: 6.4 `ADMIN_TOPUP` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S014: 6.5 `ADMIN_DEDUCTION` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S015: 6.6 `COMMISSION_CREDIT` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S016: 6.7 `ADJUSTMENT_CREDIT` / `ADJUSTMENT_DEBIT` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S017: 6.8 `REVERSAL` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S018: 6.9 `WITHDRAWAL_EXCEPTION_CREDIT` — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S019: 6.10 `TRANSFER_OUT` / `TRANSFER_IN` (CHG-0007) — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S020: 7. Ledger reading rules (normative for all consumers) — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S021: 8. Authorization summary — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S022: 9. Errors — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S023: 10. Concurrency & idempotency — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S024: 11. Audit & observability — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S025: 12. Edge cases — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S026: 13. Failure modes — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S027: 14. Tests — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S028: 15. Acceptance criteria — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S029: 16. Open decisions — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07
- SRC043-S030: 17. Dependencies / implementation notes — document-level fallback; queue E3.02,E3.04,E3.05,E4.01,E8.06,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U8.06,U14.07

## domains/06

[Full source guide](../../reference/source-guides/domains-06.md)

- SRC044-S001: Document preamble and metadata — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S002: DOMAINS 06 — PENDING REVERSALS — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S003: Deferred full-amount reversal obligations under the no-negative-float invariant — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S004: 1. Purpose — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S005: 2. Scope / Non-goals — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S006: 3. Definitions — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S007: 4. Why this design (decision record) — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S008: 5. Creation — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S009: 6. Evaluation (auto-posting) — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S010: 7. Starvation, aging, recourse — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S011: 8. Staff surfaces — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S012: 9. Authorization — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S013: 10. Errors — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S014: 11. Concurrency & idempotency — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S015: 12. Audit & observability — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S016: 13. Edge cases — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S017: 14. Failure modes — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S018: 15. Tests — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S019: 16. Acceptance criteria — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S020: 17. Open decisions — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S021: 18. Dependencies — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02
- SRC044-S022: 19. Implementation notes — document-level fallback; queue E1.06,E3.02,E3.06,E3.07,E4.02,E8.05,E8.07,E13.03,E13.04,E14.05,U3.01,U3.02,U3.03,U3.04,U3.05,U13.04,U14.07,U18.02

## domains/24

[Full source guide](../../reference/source-guides/domains-24.md)

- SRC062-S001: Document preamble and metadata — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S002: DOMAINS 24 — LIMITS, CAPS, AND TIME WINDOWS — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S003: One owner for every limit: resolution order, window boundaries, what counts and when, and how caps are serialized — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S004: 1. Purpose — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S005: 2. Scope / Non-goals — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S006: 3. Limit catalog and resolution (Spec §20) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S007: 4. Window boundary rule (normative — `DEC-017`, interim default in force) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S008: 4.1 The rule — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S009: 4.2 DST and timezone edits — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S010: 4.3 `cap_day` is snapshotted **on the consumption row** (schema addition; corrected by RV-004) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S011: 5. What counts, and when (normative consumption/release table) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S012: 5.1 Per-key decision and date basis (normative) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S013: 5.2 Confirmation examples and refused changes — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S014: 6. Serialization (normative) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S015: 7. Player-side caps (Spec §20.1) — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S016: 8. Limit changes — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S017: 9. Errors — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S018: 10. Observability — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S019: 11. Edge cases — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S020: 12. Tests / acceptance criteria — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S021: 13. Open decisions — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03
- SRC062-S022: 14. Dependencies — document-level fallback; queue E1.03,E3.08,E6.02,E6.05,E6.06,E7.04,E7.05,E8.02,E8.06,E8.07,E9.04,E10.03,U1.01,U1.02,U1.03,U1.04,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U8.05,U9.01,U10.02,U15.03

## domains/26

[Full source guide](../../reference/source-guides/domains-26.md)

- SRC064-S001: Document preamble and metadata — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S002: DOMAINS 26 — TENANT FLOAT CONTROL TOTALS AND CLOSING — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S003: The identity that ties every agent ledger to the tenant's own books — as a projection, not a second ledger — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S004: 1. Purpose — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S005: 2. Scope / Non-goals — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S006: 3. The control identity (normative) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S007: 4. Closing statement (Spec §34.4, §23.2) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S008: 5. Projection (read model — `domains/20 §4` discipline) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S009: 6. Reconciliation (`operations/03 §2` — new row "Tenant control totals", nightly + on demand) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S010: 7. Surfaces — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S011: 8. Errors / Observability — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S012: 9. Edge cases — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S013: 10. Tests / acceptance criteria — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S014: 11. Open decisions — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S015: 12. Dependencies — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13
- SRC064-S016: 13. Bounded daily capture and period assembly (CHG-0008; RW-001) — document-level fallback; queue E3.09,E8.09,E13.05,E14.05,E15.01,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13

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

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S011: E3 — Digital Float Ledger core — section-level; queue E3.01,E3.02,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## api/05

[Full source guide](../../reference/source-guides/api-05.md)

- SRC011-S001: Document preamble and metadata — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S002: API 05 — BACKOFFICE API — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S003: The `backoffice` surface: tenant staff operations, configuration, and the dual-control endpoints — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S004: 1. Purpose — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S005: 2. Operational reads (compact) — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S006: 3. Mutation catalog (permission → command) — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S009: 6. Cross-cutting — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S011: 8. Dependencies — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S012: 9. Debt resolution and transfer corrections (CHG-0007) — section-level; queue E3.07,E13.03,E13.04,E13.05,E8.08,U3.04,U13.04,U13.05,U13.06,U8.07

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01
- SRC032-S021: Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0 — section-level; queue E7.01,E7.03,E7.04,E3.08,E14.02
- SRC032-S022: Release 2.0 consumption and projection clarification — section-level; queue E7.04,E7.09,E3.08,E14.03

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

## database/06

[Full source guide](../../reference/source-guides/database-06.md)

- SRC033-S001: Document preamble and metadata — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S002: DATABASE 06 — AGENT SCHEMA — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S003: Agent table group: lifecycle, hierarchy, payment accounts/versions, Telegram, presence aggregates, ranking rows — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S004: 1. Purpose — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S005: 2. Scope / Non-goals — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S006: 3. `agents` — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S007: 4. Hierarchy tables — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S008: 5. `agent_limit_overrides` — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S009: 6. `agent_presence_aggregates` — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S010: 7. Payment accounts — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S011: 8. Telegram connections — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S012: 9. Ranking rows — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S013: 10. Query paths and indexes — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S014: 11. Authorization — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S015: 12. Concurrency — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S016: 13. Audit & observability — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S017: 14. Edge cases / failure modes — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S018: 15. Tests / acceptance criteria — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S019: 16. Open decisions — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S020: 17. Dependencies / implementation notes — document-level fallback; queue E3.02,E3.08,E4.01
- SRC033-S021: 18. Transfer relationship and policy snapshot contract — document-level fallback; queue E3.02,E3.08,E4.01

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

## api/08

[Full source guide](../../reference/source-guides/api-08.md)

- SRC014-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S002: API 08 — IDEMPOTENCY STANDARD — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S003: The two kinds of idempotency and where each is mandatory — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S004: 1. Purpose — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S005: 2. The two kinds (normative — never conflate) — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S006: 3. Key requirements per surface/endpoint family — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S007: 4. Semantics (normative behavior table) — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S008: 5. Interaction with CAS guards — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S009: 6. Provider-side (outbound) key policy — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S010: 7. Credential rotation semantics — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S011: 8. Retention & purge — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S012: 9. Errors — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S013: 10. Observability — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S014: 11. Tests / acceptance criteria — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S015: 12. Dependencies / implementation notes — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S016: 12.1 Transfer, write-off and later-recovery contracts (CHG-0007) — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04
- SRC014-S017: Addendum (audit P0-003/R-003) — staff/batch Kind-2 — document-level fallback; queue E2.05,E3.05,E5.02,E5.07,E6.04,E8.07,E9.01,E14.04,E17.02,U0.04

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

## domains/02

[Full source guide](../../reference/source-guides/domains-02.md)

- SRC040-S001: Document preamble and metadata — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S002: DOMAINS 02 — AGENTS — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S003: Agent lifecycle, transition governance, and the status × transaction disposition matrix — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S004: 1. Purpose — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S005: 2. Lifecycle (normative) — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S006: 3. Status × transaction disposition matrix (normative) — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S007: 4. Onboarding & identity — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S008: 5. Authorization / Errors / Concurrency — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S009: 6. Audit & observability — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S010: 7. Edge cases — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S011: 8. Tests / acceptance criteria — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02
- SRC040-S012: 9. Dependencies / implementation notes — document-level fallback; queue E3.06,E4.01,E4.02,E4.06,E7.07,E10.03,E13.02,E15.03,U4.01,U4.02,U4.03,U4.04,U4.05,U13.02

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

## operations/10

[Full source guide](../../reference/source-guides/operations-10.md)

- SRC109-S001: Document preamble and metadata — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S002: OPERATIONS 10 — PENDING REVERSAL RUNBOOK — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S003: Creating, monitoring, and releasing PendingReversal obligations — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S004: Debt write-off and later recovery procedure (CHG-0007) — document-level fallback; queue E3.07,E15.04,U15.05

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
