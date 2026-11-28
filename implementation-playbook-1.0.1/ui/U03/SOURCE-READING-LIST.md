# U3 source list — Float, ledger and obligations

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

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

- SRC139-S053: 8. Agent Digital Float — section-level; queue E3.02,E3.04,E3.05,U3.01,U3.03
- SRC139-S054: 8.1 Only one balance type — section-level; queue E3.02,U3.01
- SRC139-S057: 8.4 Top-up / deduction — section-level; queue E3.05,E8.05,U3.03
- SRC139-S092: 12.3 Digital-float availability model — section-level; queue E3.04,U3.01
- SRC139-S183: 24. Commission — section-level; queue E3.05,U3.05
- SRC139-S380: 49.1 Only digital float — section-level; queue E3.02,U3.01

## frontend/02

[Full source guide](../../reference/source-guides/frontend-02.md)

- SRC071-S001: Document preamble and metadata — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S002: FRONTEND 02 — AGENT PORTAL UX — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S003: Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S004: 1. Purpose — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S006: 3. Screen inventory — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S014: 10. Tests / acceptance criteria — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S015: 11. Dependencies — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05

## frontend/03

[Full source guide](../../reference/source-guides/frontend-03.md)

- SRC072-S001: Document preamble and metadata — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S002: FRONTEND 03 — TENANT BACKOFFICE UX — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S003: The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S004: 1. Purpose — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S006: 3. Page catalog — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S011: 8. Dependencies — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S013: 6B. Debt Write-offs workbench (CHG-0007) — section-level; queue U13.04,U13.05,U13.06,U3.04,U4.02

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

## api/04

[Full source guide](../../reference/source-guides/api-04.md)

- SRC010-S001: Document preamble and metadata — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S002: API 04 — AGENT PORTAL API — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S003: The `agent` surface: everything the portal calls — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S004: 1. Purpose — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S005: 2. Reads — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S006: 3. Mutations (command bindings; all carry mandatory idempotency keys where flagged in `api/08 §3`) — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S008: 5. Cross-cutting — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S009: 6. Tests / acceptance criteria — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S010: 7. Dependencies — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04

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
