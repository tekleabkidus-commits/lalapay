# U4 source list — Agents, hierarchy and payment accounts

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

- SRC139-S011: 3. Multi-Tenant Hierarchy — section-level; queue E1.02,E2.02,E2.03,E4.01,E4.02,E4.06,U4.01,U4.02
- SRC139-S015: 3.4 Agent and sub-agent — section-level; queue E4.01,E4.02,U4.01
- SRC139-S016: 3.5 Authoritative Agent Lifecycle — V4 — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S017: PENDING — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S018: ACTIVE — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S019: SUSPENDED — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S020: BLOCKED — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S021: RISK_FROZEN — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S022: Status transition permissions — section-level; queue E4.02,E3.06,E3.07,U4.02
- SRC139-S023: 3.6 Agent Status × Transaction Disposition Matrix — section-level; queue E4.02,E4.06,E6.06,E7.07,U4.02
- SRC139-S052: 7. Payment Methods — section-level; queue E1.04,E4.05,U5.01,U4.05
- SRC139-S059: 9. Agent Payment Accounts — section-level; queue E4.04,E4.05,U4.04,U4.05
- SRC139-S060: 9.1 Stored vs active — section-level; queue E4.05,U4.04,U4.05
- SRC139-S061: 9.2 Agent capabilities — section-level; queue E4.04,E4.05,U4.04
- SRC139-S062: 9.3 Approval mode — section-level; queue E4.05,U4.05
- SRC139-S063: 9.4 Historical account snapshot — section-level; queue E4.04,E6.02,U4.04
- SRC139-S064: 9.5 Editing account identifiers — section-level; queue E4.04,U4.04
- SRC139-S065: 9.6 Soft removal — section-level; queue E4.04,U4.04
- SRC139-S168: 19. Agent and Sub-Agent Hierarchy — section-level; queue E4.03,U4.03
- SRC139-S169: 19.1 Structure — section-level; queue E4.03,U4.03
- SRC139-S170: 19.2 Reparenting — section-level; queue E4.03,U4.03
- SRC139-S171: 19.3 Cycle prevention — section-level; queue E4.03,U4.03
- SRC139-S395: 49.16 Payment accounts — section-level; queue E4.04,E4.05,U4.04

## frontend/02

[Full source guide](../../reference/source-guides/frontend-02.md)

- SRC071-S001: Document preamble and metadata — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S002: FRONTEND 02 — AGENT PORTAL UX — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S003: Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S004: 1. Purpose — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S005: 2. Global chrome — section-level; queue U0.03,U1.01,U4.02,U10.01,U11.01,U11.02
- SRC071-S006: 3. Screen inventory — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S013: 9. Security notes — section-level; queue U16.03,U7.01,U4.04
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

## domains/03

[Full source guide](../../reference/source-guides/domains-03.md)

- SRC041-S001: Document preamble and metadata — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S002: DOMAINS 03 — AGENT HIERARCHY — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S003: Parent/sub-agent structure: reporting lineage without permission or money inheritance — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S004: 1. Purpose — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S005: 2. Semantics (normative) — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S006: 3. Structure rules — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S007: 4. Historical fidelity (normative) — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S008: 5. Authorization / Errors — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S009: 6. Concurrency — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S010: 7. Observability / Tests — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S011: 8. Open decisions — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05
- SRC041-S012: 9. Dependencies / implementation notes — document-level fallback; queue E4.03,U4.01,U4.02,U4.03,U4.04,U4.05

## domains/04

[Full source guide](../../reference/source-guides/domains-04.md)

- SRC042-S001: Document preamble and metadata — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S002: DOMAINS 04 — AGENT PAYMENT ACCOUNTS — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S003: Stored real-world accounts: versioning, approval, ceilings, activation, and snapshot consumption — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S004: 1. Purpose — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S005: 2. Lifecycle — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S006: 3. Ceilings (normative defaults; tenant-configurable per Spec §9.1) — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S007: 4. Routing coupling — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S008: 5. Security & PII — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S009: 6. Authorization / Errors / Concurrency — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S010: 7. Observability / Tests — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S011: 8. Open decisions — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01
- SRC042-S012: 9. Dependencies / implementation notes — document-level fallback; queue E4.04,E4.05,E10.03,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01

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

## backend/09

[Full source guide](../../reference/source-guides/backend-09.md)

- SRC025-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S002: BACKEND 09 — FILE STORAGE — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S003: Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S004: 1. Purpose — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S005: 2. Scope / Non-goals — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S006: 3. File classes — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S007: 4. Key layout (normative) — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S008: 5. Upload flow — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S009: 6. Read flow — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S010: 7. Retention, lifecycle, and erasure — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S011: 8. Hygiene & failure modes — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S012: 9. Authorization summary — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S013: 10. Observability — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S014: 11. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S015: 12. Open decisions — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S016: 13. Dependencies / implementation notes — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03
- SRC025-S017: 14. Retained artifacts and evidence bindings — document-level fallback; queue E1.04,E2.07,E4.04,E6.03,E8.01,E8.03,E9.03,E14.07,U1.02,U4.04,U8.03,U9.03,U14.09,U16.03

## frontend/04

[Full source guide](../../reference/source-guides/frontend-04.md)

- SRC073-S001: Document preamble and metadata — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S002: FRONTEND 04 — SAAS ADMIN UX — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S003: The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S004: 1. Purpose — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S005: 2. Page catalog — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S008: 5. Dependencies — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
