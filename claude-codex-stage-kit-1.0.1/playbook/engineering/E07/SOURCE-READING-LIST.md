# E7 source list — Withdrawals, reason engine, payout protection and exceptions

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

- SRC139-S023: 3.6 Agent Status × Transaction Disposition Matrix — section-level; queue E4.02,E4.06,E6.06,E7.07,U4.02
- SRC139-S055: 8.2 Balance movement — section-level; queue E3.04,E6.04,E7.06,E8.02
- SRC139-S119: 16. Withdrawal Flow — section-level; queue E7.01,E7.02,E7.03,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06
- SRC139-S120: 16.1 Provider wallet authority and hold — section-level; queue E7.02,E5.01
- SRC139-S121: 16.2 Player payout destination — section-level; queue E7.01,E9.04,U7.01,U9.05
- SRC139-S122: 16.3 Name/account matching — section-level; queue E7.03,E7.05,U7.03
- SRC139-S123: 16.4 Withdrawal routing — section-level; queue E10.03,E7.04
- SRC139-S124: 16.5 Agent workflow — section-level; queue E7.04,E7.06,U7.01,U7.02
- SRC139-S125: 16.6 PAYOUT_CLAIMED lock — section-level; queue E7.06,E7.09,U7.02,U7.06
- SRC139-S126: 16.7 Tenant-configurable withdrawal cancellation/reassignment reasons — section-level; queue E7.03,U7.03
- SRC139-S127: 16.8 CANCEL-type reason behavior — section-level; queue E7.05,U7.02,U7.04
- SRC139-S128: 16.9 REDIRECT-type reason behavior — section-level; queue E7.04,U7.02
- SRC139-S129: 16.10 Maximum withdrawal reassignments — section-level; queue E7.04,E10.05,U10.02
- SRC139-S130: 16.11 Cancellation reason permissions — section-level; queue E7.03,E2.02,U7.03
- SRC139-S131: 16.12 Agent-performance effect of withdrawal reasons — section-level; queue E7.03,E12.01,U7.03
- SRC139-S132: 16.13 Withdrawal routing exhaustion — section-level; queue E7.05,E10.05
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
- SRC139-S145: 16.19 Redirect Candidate Exclusion — section-level; queue E7.04,E10.05
- SRC139-S146: 16.20 Redirect Handover Context — section-level; queue E7.04,U7.01,E18.01
- SRC139-S152: 17.3 Withdrawal routing — section-level; queue E10.03,E10.05,E7.04
- SRC139-S156: 17.7 Routing concurrency and assignment version — section-level; queue E7.04,E10.05,E10.06
- SRC139-S173: 20.1 Player-side request limits — section-level; queue E3.08,E6.02,E7.02
- SRC139-S193: 26.5 Withdrawal modes — section-level; queue E5.01,E7.02
- SRC139-S194: RESERVE_CONFIRM_RELEASE — section-level; queue E5.01,E7.02
- SRC139-S195: DEBIT_AND_REFUND — section-level; queue E5.01,E7.02
- SRC139-S196: PSP_CALLBACK — section-level; queue E5.01,E7.02
- SRC139-S202: 26.9 DEBIT_AND_REFUND Safe Cancellation Requirement — section-level; queue E7.02,E7.05,E17.03,E18.01
- SRC139-S247: 33. Transaction State Models — section-level; queue E6.01,E7.01,E8.01,E8.02,E16.03
- SRC139-S250: 33.3 Withdrawal — section-level; queue E7.01,E7.09
- SRC139-S251: 33.4 Compare-and-set transition rule — section-level; queue E6.01,E7.01,E8.02,E16.03
- SRC139-S293: Platform/Tenant — section-level; queue E1.02,E1.03,E1.04,E7.03
- SRC139-S299: Withdrawal — section-level; queue E7.01,E7.03,E7.04
- SRC139-S303: 38.1 Snapshot-at-transaction-time rule — section-level; queue E1.03,E4.03,E4.04,E6.01,E7.01,E14.01
- SRC139-S322: 39.11 Wrong withdrawal bank/account number — section-level; queue E7.05,U7.02
- SRC139-S323: 39.12 Withdrawal account-name mismatch with required deposit/account identity — section-level; queue E7.03,E7.05,U7.03
- SRC139-S324: 39.13 Agent cannot process withdrawal — section-level; queue E7.04,E10.05
- SRC139-S325: 39.14 Withdrawal redirect exhaustion — section-level; queue E7.05,E10.05
- SRC139-S326: 39.15 Old withdrawal agent acts after redirect — section-level; queue E7.04,E16.03
- SRC139-S327: 39.16 Agent already paid then attempts cancel — section-level; queue E7.06,E7.09,E16.03
- SRC139-S328: 39.17 Provider confirm times out after payout — section-level; queue E7.06,E5.05
- SRC139-S332: 39.21 Agent blocked while withdrawal is PROCESSING — section-level; queue E4.06,E7.07,E7.08
- SRC139-S333: 39.22 Agent blocked while withdrawal is only AGENT_ASSIGNED — section-level; queue E4.06,E7.04
- SRC139-S335: 39.24 Reason configuration changes while agent acts — section-level; queue E7.03,E7.04,E7.05,U7.02
- SRC139-S342: 40.2 False withdrawal confirmation — section-level; queue E7.06,E13.01
- SRC139-S343: 40.3 Wrong withdrawal destination — section-level; queue E7.01,E7.03,E7.05
- SRC139-S344: 40.4 Cancellation after payout — section-level; queue E7.06,E7.09
- SRC139-S345: 40.5 Withdrawal liquidity intentionally unknown — section-level; queue E10.03,E7.04,E3.08
- SRC139-S354: 40.14 External reference reuse — section-level; queue E3.02,E6.03,E7.06,E8.02
- SRC139-S363: 43. Definition of Done — Financial Transaction — section-level; queue E6.08,E7.10,E8.09,E16.03
- SRC139-S366: 46. Financial Invariants — section-level; queue E3.02,E3.03,E3.04,E3.06,E3.07,E6.08,E7.10,E8.09,E16.03
- SRC139-S367: 46.1 Ledger — section-level; queue E3.01,E3.02,E6.08,E7.10,E8.09
- SRC139-S370: 46.4 Financial finality — section-level; queue E6.08,E7.10,E8.09,E15.01
- SRC139-S371: 46.5 V4 Additional Financial / State Invariants — section-level; queue E3.06,E3.07,E4.06,E5.02,E6.08,E7.10,E16.03
- SRC139-S372: 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement — section-level; queue E7.03,E7.04,E7.05,U7.03
- SRC139-S383: 49.4 Withdrawal can redirect — section-level; queue E7.04
- SRC139-S384: 49.5 Cancellation reason controls behavior — section-level; queue E7.03,U7.03
- SRC139-S385: 49.6 Account-name mismatch — section-level; queue E7.03,U7.03
- SRC139-S386: 49.7 Maximum reassignments — section-level; queue E7.04,U10.02
- SRC139-S388: 49.9 Withdrawal payout transaction ID — section-level; queue E7.06,U7.02
- SRC139-S403: 49.24 PROCESSING Withdrawal Block Rule — section-level; queue E4.06,E7.07
- SRC139-S404: 49.25 FROZEN_FOR_REVIEW — section-level; queue E7.07,E7.08,U7.05
- SRC139-S405: 49.26 Permanent Withdrawal Reason Codes — section-level; queue E7.03,U7.03
- SRC139-S406: 49.27 Protected Safety Reasons — section-level; queue E7.03,U7.03
- SRC139-S413: 50.1 V4 Remaining Business Decisions — section-level; queue E18.01,E13.03,E12.05,E7.04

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

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S018: Flow 7 — Withdrawal request + provider hold — section-level; queue E7.02
- SRC020-S019: Flow 8 — Withdrawal assignment — section-level; queue E7.04,E10.03,E3.08
- SRC020-S020: Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason) — section-level; queue E7.04,E7.08,E3.08
- SRC020-S021: Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED) — section-level; queue E7.05,E7.10,E15.03
- SRC020-S022: Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED) — section-level; queue E7.06
- SRC020-S023: Flow 12 — Withdrawal provider finalization — section-level; queue E7.06,E3.07
- SRC020-S024: Flow 13 — FROZEN_FOR_REVIEW entry — section-level; queue E7.07,E4.06
- SRC020-S025: Flow 14 — VERIFIED PAID exit — section-level; queue E7.08
- SRC020-S026: Flow 15 — VERIFIED UNPAID → REDIRECT exit — section-level; queue E7.08
- SRC020-S027: Flow 16 — VERIFIED UNPAID → CANCEL exit — section-level; queue E7.08
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S046: 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path) — section-level; queue E7.09

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S006: 3. `withdrawal_requests` — column semantics and write timeline — section-level; queue E7.01,E7.02,E7.04,E7.06,E7.07
- SRC032-S007: 3.1 Status × satellite/side-effect map (reconciliation contract) — section-level; queue E7.01,E7.06,E7.07,E15.01
- SRC032-S008: 4. `withdrawal_assignments` — history discipline — section-level; queue E7.04,E4.03
- SRC032-S009: 5. `withdrawal_payout_destination_snapshots` — section-level; queue E7.01,E7.03
- SRC032-S010: 6. `withdrawal_reason_snapshots` — section-level; queue E7.03,E12.01
- SRC032-S011: 6.1 `tenant_withdrawal_reasons` usage discipline — section-level; queue E7.03
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
- SRC032-S013: 8. Authorization — section-level; queue E7.04,E7.08,E2.05
- SRC032-S014: 9. Concurrency — section-level; queue E7.10,E16.03
- SRC032-S015: 10. Audit & events — section-level; queue E0.05,E7.04,E7.07,E7.08,E13.01
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
- SRC032-S017: 12. Edge cases / failure modes — section-level; queue E7.04,E7.06,E7.07,E7.09
- SRC032-S018: 13. Tests / acceptance criteria — section-level; queue E7.10,E16.03
- SRC032-S019: 14. Open decisions — section-level; queue E18.01,E7.09
- SRC032-S020: 15. Dependencies / implementation notes — document-level fallback; queue E7.01
- SRC032-S021: Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0 — section-level; queue E7.01,E7.03,E7.04,E3.08,E14.02
- SRC032-S022: Release 2.0 consumption and projection clarification — section-level; queue E7.04,E7.09,E3.08,E14.03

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
- SRC029-S021: 5.3 `tenant_withdrawal_reasons` — section-level; queue E7.03
- SRC029-S025: 5.7 `withdrawal_requests` — section-level; queue E7.01
- SRC029-S026: 5.8 `withdrawal_assignments` — section-level; queue E7.04,E3.08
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
- SRC029-S050: Addendum (R-005) — typed tenant settings added by the audit corrections — section-level; queue E1.03,E7.10,E10.05

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S015: E7 — Withdrawals — section-level; queue E7.01,E7.02,E7.03,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E7.10
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## domains/19

[Full source guide](../../reference/source-guides/domains-19.md)

- SRC057-S001: Document preamble and metadata — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S002: DOMAINS 19 — PROVIDER INTEGRATIONS — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S003: The provider abstraction: adapter contract, capability matrix, operation journal, ambiguity handling, certification — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S004: 1. Purpose — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S005: 2. Scope / Non-goals — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S006: 3. Adapter contract (normative interface) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S007: 4. ProviderOperation journal lifecycle — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S008: 5. Capability matrix (normative gating) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S009: 6. Ambiguity recovery & conflict policy (normative) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S010: 7. Environments & configuration — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S011: 8. Observability — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S012: 9. Adapter certification (normative checklist) — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S013: 10. Errors — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S014: 11. Tests / acceptance criteria — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S015: 12. Open decisions — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03
- SRC057-S016: 13. Dependencies / implementation notes — document-level fallback; queue E5.01,E5.03,E5.04,E5.05,E5.07,E6.04,E6.07,E7.02,E7.09,E7.10,E8.01,E15.02,E17.01,E17.02,E17.03,E17.04,U5.01,U5.02,U5.03,U5.04,U17.01,U17.02,U17.03

## database/08

[Full source guide](../../reference/source-guides/database-08.md)

- SRC035-S001: Document preamble and metadata — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S002: DATABASE 08 — PROVIDER INTEGRATION SCHEMA — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S003: Provider + integration + iframe/checkout table group: definitions, capabilities, operation journal, inbox, idempotency, webhooks, API logs, checkout sessions — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S004: 1. Purpose — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S005: 2. Scope / Non-goals — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S006: 3. Catalog & binding tables — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S007: 4. `provider_operations` — the outbound journal — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S008: 5. `inbound_provider_callbacks` — the inbox — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S009: 6. Idempotency stores — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S010: 7. Webhooks & API logs — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S011: 8. Iframe / checkout group — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S012: 9. Query paths and indexes — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S013: 10. Authorization — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S014: 11. Concurrency — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S015: 12. Audit & observability — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S016: 13. Edge cases / failure modes — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S017: 14. Tests / acceptance criteria — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S018: 15. Open decisions — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S019: 16. Dependencies / implementation notes — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02
- SRC035-S020: 17. Reconciliation v2 lineage and evidence — document-level fallback; queue E5.01,E5.03,E5.04,E7.02,E17.02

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

## domains/12

[Full source guide](../../reference/source-guides/domains-12.md)

- SRC050-S001: Document preamble and metadata — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S002: DOMAINS 12 — ROUTING — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S003: Candidate eligibility and weighted selection for deposits and withdrawals — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S004: 1. Purpose — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S005: 2. Architecture (normative separation) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S006: 3. Deposit eligibility (hard gates; all must hold at Stage 2) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S007: 4. Withdrawal eligibility (hard gates) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S008: 5. Weighted selection (policy layer) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S009: 6. Race handling (normative) — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S010: 7. Exhaustion & no-candidate outcomes — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S011: 8. Authorization / Errors — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S012: 9. Observability — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S013: 10. Edge cases — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S014: 11. Tests / acceptance criteria — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC050-S015: 12. Dependencies / implementation notes — document-level fallback; queue E4.06,E6.02,E7.04,E10.03,E10.04,E10.05,E10.06,E12.04,U10.01,U10.02,U10.03

## domains/28

[Full source guide](../../reference/source-guides/domains-28.md)

- SRC066-S001: Document preamble and metadata — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S002: DOMAINS 28 — TENANT FEATURE TOGGLES — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S003: The feature catalog, the boundary→default→tenant→allowance model, and entry-gating semantics — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S004: 1. Purpose — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S005: 2. Scope / Non-goals — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S006: 3. Feature catalog (closed list — `TEXT + CHECK`, never native ENUM) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S007: 4. Resolution model (normative — mirrors `security/03 §2`) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S008: 5. Gating semantics (normative) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S009: 6. Governance — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S010: 7. Schema (`database/02 §5.15`, EXPAND) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S011: 8. Errors / Observability — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S013: 10. Open decisions — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S014: 11. Dependencies — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03
- SRC066-S015: 12. Transfer gating and debt-policy separation (CHG-0007) — document-level fallback; queue E1.05,E5.01,E6.03,E7.05,E7.06,E8.01,E8.03,E8.06,E9.03,E9.04,E11.04,E11.05,U1.01,U1.02,U1.03,U1.04,U1.05,U5.03,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U11.03,U15.03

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

## operations/09

[Full source guide](../../reference/source-guides/operations-09.md)

- SRC108-S001: Document preamble and metadata — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S002: OPERATIONS 09 — FROZEN WITHDRAWAL RUNBOOK — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S003: Handling FROZEN_FOR_REVIEW cases: evidence, the three exits, and the wrong-verdict guardrails — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S004: Addendum (R3-004) — live hold left after a failed re-confirm (Flow 24 Exit A) — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05
- SRC108-S005: Addendum (CHG-0005) — freeze cause `PROVIDER_HOLD_REVOKED` — document-level fallback; queue E7.07,E7.08,E15.04,U7.06,U15.05

## database/07

[Full source guide](../../reference/source-guides/database-07.md)

- SRC034-S001: Document preamble and metadata — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S002: DATABASE 07 — AUTHORIZATION SCHEMA — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S003: Identity + IAM table group: users, permissions, roles, overrides, grant boundaries, dual approval, MFA re-auth, API credentials, sessions — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S004: 1. Purpose — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S005: 2. Scope / Non-goals — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S006: 3. Identity tables — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S007: 4. Permission structure tables — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S008: 4.1 Resolver support contract — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S009: 5. `dual_approval_requests` usage — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S010: 6. `mfa_reauth_events` — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S011: 7. `api_credentials` — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S012: 8. Query paths and indexes — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S013: 9. Authorization (about these tables themselves) — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S014: 10. Concurrency — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S015: 11. Audit & observability — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S016: 12. Edge cases / failure modes — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S017: 13. Tests / acceptance criteria — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S018: 14. Open decisions — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S019: 15. Dependencies / implementation notes — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S020: 16. New approval bindings (CHG-0007) — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S021: 17. Stable credential lineage for revisioned reconciliation — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08
- SRC034-S022: 17.1 Additional approval action types — document-level fallback; queue E2.01,E2.02,E2.03,E2.05,E6.06,E7.08,E8.04,E8.08

## operations/05

[Full source guide](../../reference/source-guides/operations-05.md)

- SRC104-S001: Document preamble and metadata — document-level fallback; queue E5.05,E7.09,E15.04,U15.05
- SRC104-S002: OPERATIONS 05 — PROVIDER OUTAGE RUNBOOK — document-level fallback; queue E5.05,E7.09,E15.04,U15.05
- SRC104-S003: A betting provider / PSP is down, degraded, or answering ambiguously — document-level fallback; queue E5.05,E7.09,E15.04,U15.05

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

## backend/06

[Full source guide](../../reference/source-guides/backend-06.md)

- SRC022-S001: Document preamble and metadata — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S002: BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S003: Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S004: 1. Purpose — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S005: 2. Scope / Non-goals — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S006: 3. Runtime model — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S007: 4. Singleton and overlap guarantees — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S008: 5. Tenant iteration pattern — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S009: 6. Timezone-aware schedules — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S010: 7. Missed-run and catch-up semantics — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S011: 8. Heartbeats and watchdogs — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S012: 9. Per-task design template (normative) — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S013: 10. Interaction rules with financial state — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S014: 11. Tests / acceptance criteria — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S015: 12. Open decisions — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03
- SRC022-S016: 13. Dependencies / implementation notes — document-level fallback; queue E5.06,E6.03,E7.10,E10.05,E12.03,E13.01,E15.03

## api/07

[Full source guide](../../reference/source-guides/api-07.md)

- SRC013-S001: Document preamble and metadata — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S002: API 07 — WEBHOOKS & CALLBACKS — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S003: Inbound provider/PSP callbacks and outbound tenant webhooks: security, dedup, ack semantics, delivery — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S004: 1. Purpose — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S005: 2. Inbound callbacks — pipeline (normative) — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S006: 3. Ordering & out-of-order events — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S007: 4. Idempotent effect chain — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S008: 5. Ack semantics policy (normative) — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S009: 6. Duplicate/replay handling summary — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S010: 7. Outbound tenant webhooks — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S011: 8. Errors & observability — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S012: 9. Tests / acceptance criteria — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S013: 10. Dependencies / implementation notes — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S014: Addendum (audit P1-005/INV-020/DEC-012) — callback content validation — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
- SRC013-S015: 12. Versioned statement notices (CHG-0007) — document-level fallback; queue E5.04,E5.07,E6.07,E7.10,E11.01,E17.02
