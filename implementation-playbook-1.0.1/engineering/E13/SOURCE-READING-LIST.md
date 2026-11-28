# E13 source list — Fraud, risk and governed debt resolution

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

- SRC139-S097: 12.8 Unified external-reference registry — section-level; queue E3.02,E6.03,E13.01
- SRC139-S105: 13. Customized Deposits — section-level; queue E6.05,E13.01,E14.01,U6.03,U14.02
- SRC139-S110: 13.3 Fraud monitoring — section-level; queue E13.01,U13.01
- SRC139-S111: 14. Payment Not Found — section-level; queue E6.03,E6.04,E6.06,E13.01,E14.01,U6.02,U9.04
- SRC139-S112: 15. Manual Agent Deposit — section-level; queue E8.01,E8.02,E8.09,E12.01,E13.01,E14.01,U8.01,U8.02
- SRC139-S118: 15.6 Manual Deposit Report — section-level; queue E14.01,E13.01,U8.02,U14.03
- SRC139-S147: 16.21 Cherry-Picking Detection Without Historical Reclassification — section-level; queue E13.01,E12.01,E12.05,U12.04
- SRC139-S165: 18.8 Anti-gaming — section-level; queue E12.06,E13.01
- SRC139-S175: 22. Fraud & Risk Center — section-level; queue E13.01,E13.02,U13.01,U13.02,U13.03
- SRC139-S176: 22.1 Core agent fraud signals — section-level; queue E13.01,U13.01
- SRC139-S177: 22.2 Core player fraud/abuse signals — section-level; queue E13.01,U13.01
- SRC139-S178: 22.3 Staff/admin risk signals — section-level; queue E13.01,E13.02,U13.01
- SRC139-S179: 22.4 Cross-tenant analytics — section-level; queue E13.02,U13.03
- SRC139-S302: Risk/Audit — section-level; queue E0.05,E13.01,E13.02
- SRC139-S306: 38.4 PendingReversal — section-level; queue E3.06,E3.07,E13.03,E13.04,E13.05
- SRC139-S307: Evaluation trigger — section-level; queue E3.06,E3.07,E13.03,E13.04,E13.05
- SRC139-S308: Starvation — section-level; queue E3.06,E3.07,E13.03,E13.04,E13.05
- SRC139-S314: 39.3 Player requests 1,000 but agent says 500 dishonestly — section-level; queue E13.01,E14.07,E8.01,U14.10
- SRC139-S342: 40.2 False withdrawal confirmation — section-level; queue E7.06,E13.01
- SRC139-S348: 40.8 Manual Deposit abuse — section-level; queue E8.01,E8.02,E8.09,E13.01
- SRC139-S349: 40.9 Customized Deposit abuse — section-level; queue E6.05,E13.01,E14.01
- SRC139-S350: 40.10 Ranking gaming — section-level; queue E12.04,E12.06,E13.01
- SRC139-S351: 40.11 Presence gaming — section-level; queue E10.01,E13.01
- SRC139-S408: 49.29 Historical Fraud Classification — section-level; queue E13.01,E12.01,E12.05
- SRC139-S413: 50.1 V4 Remaining Business Decisions — section-level; queue E18.01,E13.03,E12.05,E7.04

## domains/15

[Full source guide](../../reference/source-guides/domains-15.md)

- SRC053-S001: Document preamble and metadata — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S002: DOMAINS 15 — FRAUD & RISK — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S003: Signal architecture, the signal catalog, case workflow, and the automatic-action boundary — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S004: 1. Purpose — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S005: 2. Pipeline architecture — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S006: 3. Signal catalog — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S007: 4. Automatic-action policy (normative) — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S008: 5. Case workflow — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S009: 6. Authorization / Observability / Tests — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03
- SRC053-S010: 7. Dependencies — document-level fallback; queue E12.06,E13.01,E13.02,U6.05,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.03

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

## operations/10

[Full source guide](../../reference/source-guides/operations-10.md)

- SRC109-S001: Document preamble and metadata — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S002: OPERATIONS 10 — PENDING REVERSAL RUNBOOK — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S003: Creating, monitoring, and releasing PendingReversal obligations — document-level fallback; queue E3.07,E15.04,U15.05
- SRC109-S004: Debt write-off and later recovery procedure (CHG-0007) — document-level fallback; queue E3.07,E15.04,U15.05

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
- SRC032-S015: 10. Audit & events — section-level; queue E0.05,E7.04,E7.07,E7.08,E13.01
- SRC032-S016: 11. Retention & partitioning — document-level fallback; queue E7.01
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
- SRC080-S021: E13 — Fraud & Risk Center — section-level; queue E13.01,E13.02,E13.03,E13.04,E13.05
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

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
- SRC029-S035: 5.17 Debt resolution (owners: domains/30, database/03) — section-level; queue E13.03,E13.04,E13.05,E3.07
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

## domains/08

[Full source guide](../../reference/source-guides/domains-08.md)

- SRC046-S001: Document preamble and metadata — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S002: DOMAINS 08 — CUSTOMIZED DEPOSITS — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S003: Confirming a different amount than requested: downward and upward semantics — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S004: 1. Purpose — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S005: 2. Scope / Non-goals — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S006: 3. Definitions — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S007: 4. Rules (normative) — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S008: 5. Player experience — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S009: 6. Limits & eligibility interactions — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S010: 7. Fraud surface (signal set owned here; computation in `domains/15`) — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S011: 8. Reporting & KPI treatment (normative) — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S012: 9. Authorization / Errors / Concurrency — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S013: 10. Audit & observability — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S014: 11. Edge cases — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S015: 12. Tests — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S016: 13. Acceptance criteria — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S017: 14. Open decisions — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03
- SRC046-S018: 15. Dependencies / implementation notes — document-level fallback; queue E6.05,E9.03,E13.01,U6.01,U6.02,U6.03,U6.04,U6.05,U9.04,U14.02,U18.03

## domains/09

[Full source guide](../../reference/source-guides/domains-09.md)

- SRC047-S001: Document preamble and metadata — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S002: DOMAINS 09 — MANUAL DEPOSITS — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S003: Agent-initiated player credits for verified corrections, outside the routed flow — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S004: 1. Purpose — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S005: 2. Scope / Non-goals — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S006: 3. Definitions — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S007: 4. Lifecycle (normative) — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S008: 5. Creation inputs & validation — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S009: 6. Financial semantics — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S010: 7. Late-payment recovery pattern (primary use case) — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S011: 8. Structural performance exclusion (normative) — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S012: 9. Fraud posture (signal set) — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S013: 10. Authorization — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S014: 11. Errors — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S015: 12. Concurrency & idempotency — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S016: 13. Audit & observability — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S017: 14. Edge cases — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S018: 15. Failure modes — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S019: 16. Tests — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S020: 17. Acceptance criteria — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S021: 18. Open decisions — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03
- SRC047-S022: 19. Dependencies / implementation notes — document-level fallback; queue E8.01,E8.02,E12.01,E13.01,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U9.04,U14.03

## domains/14

[Full source guide](../../reference/source-guides/domains-14.md)

- SRC052-S001: Document preamble and metadata — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S002: DOMAINS 14 — RANKING — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S003: Agent performance scoring: published ranks, live routing weight, confidence, overrides, and input integrity — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S004: 1. Purpose — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S005: 2. The two outputs (normative distinction) — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S006: 3. Input rules (normative — the integrity core) — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S007: 4. Score structure (configurable architecture) — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S008: 5. Confidence & probation — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S009: 6. Live weight composition — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S010: 7. Runs: schedule, timezone, run_now — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S011: 8. Overrides (governance) — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S012: 9. Authorization / Errors — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S013: 10. Observability — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S014: 11. Edge cases — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S015: 12. Tests / acceptance criteria — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S016: 13. Open decisions — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03
- SRC052-S017: 14. Dependencies / implementation notes — document-level fallback; queue E10.04,E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,E13.01,U12.01,U12.02,U12.03,U12.04,U13.02,U14.03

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
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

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

## domains/17

[Full source guide](../../reference/source-guides/domains-17.md)

- SRC055-S001: Document preamble and metadata — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S002: DOMAINS 17 — REALTIME + NOTIFICATIONS — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S003: Server-side realtime synchronization and the notification pipeline — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S004: 1. Purpose — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S005: 2. Authority & flow (normative) — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S006: 3. Event envelope (normative) — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S007: 4. Channels & authorization (normative) — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S008: 5. Delivery semantics contract (what clients must assume) — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S009: 6. Reconnect / reconciliation protocol (normative contract) — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S010: 7. Notification pipeline — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S011: 8. Failure modes — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S012: 9. Observability — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S013: 10. Tests / acceptance criteria — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S014: 11. Dependencies / implementation notes — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC055-S015: 12. Release 2.0 event registry and audience rules — document-level fallback; queue E8.09,E9.05,E11.01,E11.02,E11.03,E11.04,E11.06,E11.07,E13.05,U11.01,U11.02,U11.03,U11.04,U11.05
