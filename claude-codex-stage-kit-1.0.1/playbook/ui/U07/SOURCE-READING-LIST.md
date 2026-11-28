# U7 source list — Withdrawals, reasons, frozen review and cancellation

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

- SRC139-S119: 16. Withdrawal Flow — section-level; queue E7.01,E7.02,E7.03,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06
- SRC139-S121: 16.2 Player payout destination — section-level; queue E7.01,E9.04,U7.01,U9.05
- SRC139-S122: 16.3 Name/account matching — section-level; queue E7.03,E7.05,U7.03
- SRC139-S124: 16.5 Agent workflow — section-level; queue E7.04,E7.06,U7.01,U7.02
- SRC139-S125: 16.6 PAYOUT_CLAIMED lock — section-level; queue E7.06,E7.09,U7.02,U7.06
- SRC139-S126: 16.7 Tenant-configurable withdrawal cancellation/reassignment reasons — section-level; queue E7.03,U7.03
- SRC139-S127: 16.8 CANCEL-type reason behavior — section-level; queue E7.05,U7.02,U7.04
- SRC139-S128: 16.9 REDIRECT-type reason behavior — section-level; queue E7.04,U7.02
- SRC139-S130: 16.11 Cancellation reason permissions — section-level; queue E7.03,E2.02,U7.03
- SRC139-S131: 16.12 Agent-performance effect of withdrawal reasons — section-level; queue E7.03,E12.01,U7.03
- SRC139-S133: 16.14 Provider confirmation ambiguity after agent has paid — section-level; queue E7.06,E7.09,E5.05,U7.06
- SRC139-S134: 16.15 FROZEN_FOR_REVIEW — Authoritative V4 — section-level; queue E7.07,E7.08,U7.05
- SRC139-S135: Entry — section-level; queue E7.07,E7.08,U7.05
- SRC139-S136: During freeze — section-level; queue E7.07,E7.08,U7.05
- SRC139-S137: Exits — section-level; queue E7.07,E7.08,U7.05
- SRC139-S138: VERIFIED PAID — section-level; queue E7.07,E7.08,U7.05
- SRC139-S139: VERIFIED UNPAID → REDIRECT — section-level; queue E7.07,E7.08,U7.05
- SRC139-S140: VERIFIED UNPAID → CANCEL — section-level; queue E7.07,E7.08,U7.05
- SRC139-S141: Performance — section-level; queue E7.07,E7.08,U7.05
- SRC139-S142: 16.16 PROCESSING Cancel/Redirect Safety Guard — section-level; queue E7.04,E7.05,U7.02
- SRC139-S143: 16.17 Withdrawal Reason Versioning and Permanent Codes — section-level; queue E7.03,U7.03
- SRC139-S144: 16.18 SaaS-Protected Withdrawal Reasons — section-level; queue E7.03,U7.03
- SRC139-S146: 16.20 Redirect Handover Context — section-level; queue E7.04,U7.01,E18.01
- SRC139-S322: 39.11 Wrong withdrawal bank/account number — section-level; queue E7.05,U7.02
- SRC139-S323: 39.12 Withdrawal account-name mismatch with required deposit/account identity — section-level; queue E7.03,E7.05,U7.03
- SRC139-S335: 39.24 Reason configuration changes while agent acts — section-level; queue E7.03,E7.04,E7.05,U7.02
- SRC139-S372: 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement — section-level; queue E7.03,E7.04,E7.05,U7.03
- SRC139-S384: 49.5 Cancellation reason controls behavior — section-level; queue E7.03,U7.03
- SRC139-S385: 49.6 Account-name mismatch — section-level; queue E7.03,U7.03
- SRC139-S388: 49.9 Withdrawal payout transaction ID — section-level; queue E7.06,U7.02
- SRC139-S404: 49.25 FROZEN_FOR_REVIEW — section-level; queue E7.07,E7.08,U7.05
- SRC139-S405: 49.26 Permanent Withdrawal Reason Codes — section-level; queue E7.03,U7.03
- SRC139-S406: 49.27 Protected Safety Reasons — section-level; queue E7.03,U7.03

## frontend/02

[Full source guide](../../reference/source-guides/frontend-02.md)

- SRC071-S001: Document preamble and metadata — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S002: FRONTEND 02 — AGENT PORTAL UX — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S003: Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S004: 1. Purpose — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S006: 3. Screen inventory — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S008: 5. Withdrawal Details (normative contract) — section-level; queue U7.01,U7.02,U7.06
- SRC071-S010: 6A. Funding requests and release-1.5.0 rules (CHG-0005) — section-level; queue U8.03,U1.04,U1.03,U15.03,U7.01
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
- SRC072-S007: 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts) — section-level; queue U7.05,U2.04
- SRC072-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S011: 8. Dependencies — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05

## domains/10

[Full source guide](../../reference/source-guides/domains-10.md)

- SRC048-S001: Document preamble and metadata — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S002: DOMAINS 10 — WITHDRAWALS — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S003: Full engineering design of the withdrawal lifecycle, including FROZEN_FOR_REVIEW — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S004: 1. Purpose — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S005: 2. Scope / Non-goals — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S006: 3. Definitions — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S007: 4. Architecture — the three money truths — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S008: 5. State machine (normative) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S009: 6. Transition catalog — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S010: 6.1 `CREATED → HOLD_PENDING → PLAYER_BALANCE_HELD | HOLD_FAILED` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S011: 6.2 `PLAYER_BALANCE_HELD → AGENT_ASSIGNED` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S012: 6.3 `AGENT_ASSIGNED → PROCESSING` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S013: 6.4 Redirect from `AGENT_ASSIGNED` / `PROCESSING` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S014: 6.5 Cancel from `AGENT_ASSIGNED` / `PROCESSING` (CANCEL-type reason) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S015: 6.6 `PROCESSING → PAYOUT_CLAIMED` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S016: 6.7 `PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → CONFIRMED | RECOVERY_PENDING` — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S017: 6.8 Freeze and staff exits — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S018: 7. The §16.16 unpaid-confirmation guard (PROCESSING cancel/redirect) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S019: 8. FROZEN_FOR_REVIEW — normative regime — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S020: 8.1 Entry — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S021: 8.2 During freeze (all normative) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S022: 8.3 Exit 1 — VERIFIED PAID — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S023: 8.4 Exit 2 — VERIFIED UNPAID → REDIRECT — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S024: 8.5 Exit 3 — VERIFIED UNPAID → CANCEL — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S025: 8.6 No fourth exit — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S026: 8.7 Wrong-verdict risk — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S027: 9. Cross-cutting rules — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S028: 9.1 Payout destination immutability — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S029: 9.2 Name/account matching — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S030: 9.3 Double-payout prevention (defense stack) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S031: 9.4 Float relationship — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S032: 9.5 Performance attribution anchors — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S033: 10. Authorization — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S034: 11. Errors (catalog refs → `api/09`) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S035: 12. Concurrency & idempotency — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S036: 13. Audit & observability — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S037: 14. Edge cases (spec-anchored) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S038: 15. Failure modes — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S039: 16. Tests (binding) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S040: 17. Acceptance criteria — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S041: 18. Open decisions — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S042: 19. Dependencies — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S043: 20. Implementation notes — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02
- SRC048-S044: 12A. Hold horizon & post-payout exception (external audit P0-004 — accepted corrections) — document-level fallback; queue E4.06,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,E9.04,E10.05,E12.01,E15.03,U1.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.05,U14.02

## domains/11

[Full source guide](../../reference/source-guides/domains-11.md)

- SRC049-S001: Document preamble and metadata — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S002: DOMAINS 11 — WITHDRAWAL REASON ENGINE — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S003: Tenant-configurable cancellation/redirect reasons: model, versioning, protection, handshake, analytics — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S004: 1. Purpose — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S005: 2. Scope / Non-goals — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S006: 3. Definitions — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S007: 4. Lifecycle rules (normative) — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S008: 5. Provisioning — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S009: 6. The submission handshake (normative) — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S010: 7. SaaS-protected reasons (normative set) — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S011: 8. Snapshots and consumption — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S012: 9. Cherry-picking detection without historical reclassification — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S013: 10. Authorization — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S014: 11. Errors — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S015: 12. Concurrency & idempotency — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S016: 13. Audit & observability — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S017: 14. Edge cases — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S018: 15. Failure modes — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S019: 16. Tests — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S020: 17. Acceptance criteria — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S021: 18. Open decisions — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S022: 19. Dependencies — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S023: 20. Implementation notes — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S024: Addendum (R-005) — protected system reason `HOLD_HORIZON_SYSTEM` — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01
- SRC049-S025: Addendum (CHG-0005) — protected system reasons `PLAYER_CANCELLED_SYSTEM` and `PROVIDER_HOLD_REVOKED_SYSTEM` — document-level fallback; queue E1.02,E7.03,E12.01,E12.06,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U12.01,U12.02,U12.03,U12.04,U13.01

## domains/27

[Full source guide](../../reference/source-guides/domains-27.md)

- SRC065-S001: Document preamble and metadata — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S002: DOMAINS 27 — PLAYER-INITIATED WITHDRAWAL CANCEL — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S003: Feature `player_withdrawal_cancel`: letting a player release their own held balance before any payout can have begun — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S004: 1. Purpose — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S005: 2. Scope / Non-goals — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S006: 3. Legality window (normative) — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S007: 4. Mechanics (Flow 10, verbatim) — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S008: 5. Races (normative single-winner outcomes; `qa/06` rows) — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S009: 6. Abuse controls (Spec §20.1) — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S010: 7. Surfaces — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S011: 8. Toggle semantics (`domains/28 §5`) — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S012: 9. Authorization / Errors / Audit — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S013: 10. Adversarial — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S014: 11. Tests / acceptance criteria — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S015: 12. Open decisions — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06
- SRC065-S016: 13. Dependencies — document-level fallback; queue E7.05,E9.04,U5.03,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U9.06

## api/04

[Full source guide](../../reference/source-guides/api-04.md)

- SRC010-S001: Document preamble and metadata — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S002: API 04 — AGENT PORTAL API — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S003: The `agent` surface: everything the portal calls — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S004: 1. Purpose — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S005: 2. Reads — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S006: 3. Mutations (command bindings; all carry mandatory idempotency keys where flagged in `api/08 §3`) — document-level fallback; queue E4.04,E6.01,E7.01,E7.03,E7.04,E7.06,E8.01,E8.03,E8.06,E10.01,E11.03,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U12.01,U12.02,U12.03,U12.04
- SRC010-S007: 4. Worked example — `POST /withdrawals/{ref}/claim-payout` — section-level; queue E7.06,U7.02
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
- SRC011-S008: 5. Worked example — `POST /withdrawals/{ref}/frozen/resolve` (verdict PAID) — section-level; queue E7.08,U7.05
- SRC011-S009: 6. Cross-cutting — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05
- SRC011-S011: 8. Dependencies — document-level fallback; queue E4.01,E4.04,E6.06,E6.07,E7.01,E7.03,E7.08,E7.09,E8.04,E8.05,E8.06,E8.08,E10.04,E11.03,E12.02,E12.03,E12.05,E13.02,E13.03,E13.04,E13.05,E14.01,E14.03,E14.07,E15.03,U1.04,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U11.04,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05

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

## frontend/04

[Full source guide](../../reference/source-guides/frontend-04.md)

- SRC073-S001: Document preamble and metadata — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S002: FRONTEND 04 — SAAS ADMIN UX — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S003: The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S004: 1. Purpose — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S005: 2. Page catalog — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S008: 5. Dependencies — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05

## api/03

[Full source guide](../../reference/source-guides/api-03.md)

- SRC009-S001: Document preamble and metadata — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S002: API 03 — INTERNAL API — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S003: The SaaS-admin surface and the ops/internal surface — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S004: 1. Purpose — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S005: 2. SaaS surface catalog (`/saas/v1/…`, auth:saas_user + permission per row) — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S006: 3. Internal surface catalog (`/internal/…`, network-restricted + ops auth) — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S007: 4. Errors / rate limits — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S008: 5. Tests / acceptance criteria — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S009: 6. Dependencies — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03
- SRC009-S010: 7. SaaS business metrics (CHG-0007) — document-level fallback; queue E1.02,E1.03,E1.04,E5.01,E14.06,E15.02,E15.03,U1.04,U2.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.03,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03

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

## domains/25

[Full source guide](../../reference/source-guides/domains-25.md)

- SRC063-S001: Document preamble and metadata — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S002: DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S003: When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S004: 1. Purpose — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S005: 2. Scope / Non-goals — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S006: 3. Capabilities and inbox event classes — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S007: 4. Deposits (routed and manual) — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S008: 4.1 The deposit stays terminal — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S009: 4.2 On event — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S010: 4.3 Resolution (staff, dual-controlled) — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S011: 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)` — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S012: 4.5 Reporting and fraud — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S013: 5. Withdrawals — hold revoked by the provider — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S014: 6. Concurrency & idempotency — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S015: 7. Adversarial — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S016: 8. Tests / acceptance criteria — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S017: 9. Open decisions — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04
- SRC063-S018: 10. Dependencies — document-level fallback; queue E5.04,E6.07,E7.10,E8.02,U5.03,U6.05,U7.06,U9.06,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.04

## operations/09

[Full source guide](../../reference/source-guides/operations-09.md)

- SRC108-S001: Document preamble and metadata — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S002: OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S003: Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S004: Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A) — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S005: Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED` — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05

## api/06

[Full source guide](../../reference/source-guides/api-06.md)

- SRC012-S001: Document preamble and metadata — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S002: API 06 — IFRAME API — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S003: The session-token surface: everything the checkout iframe calls — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S004: 1. Purpose — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S005: 2. Authentication — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S006: 3. Endpoint catalog — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S007: 4. Projection rules (restated binding) — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S008: 5. Errors — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S009: 6. Tests / acceptance criteria — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC012-S010: 7. Dependencies — document-level fallback; queue E6.01,E6.03,E7.02,E7.05,E9.02,E9.03,E9.04,E9.05,U7.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
