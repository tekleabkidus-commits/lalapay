# E12 source list — Ranking, confidence, overrides and routing weight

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
- SRC139-S009: 2.5 Real-time eligibility, scheduled performance — section-level; queue E10.03,E12.03
- SRC139-S112: 15. Manual Agent Deposit — section-level; queue E8.01,E8.02,E8.09,E12.01,E13.01,E14.01,U8.01,U8.02
- SRC139-S117: 15.5 Performance exclusion — section-level; queue E8.09,E12.01,E14.01
- SRC139-S131: 16.12 Agent-performance effect of withdrawal reasons — section-level; queue E7.03,E12.01,U7.03
- SRC139-S147: 16.21 Cherry-Picking Detection Without Historical Reclassification — section-level; queue E13.01,E12.01,E12.05,U12.04
- SRC139-S155: 17.6 Real-time presence vs scheduled ranking — section-level; queue E10.04,E12.04,U10.02
- SRC139-S157: 18. Performance Ranking — section-level; queue E12.01,E12.02,E12.03,E12.04,E12.05,E12.06,U12.01,U12.02,U12.03,U12.04
- SRC139-S158: 18.1 Separate performance domains — section-level; queue E12.01,U12.01
- SRC139-S159: 18.2 Published ranking schedule — section-level; queue E12.03,U12.03
- SRC139-S160: 18.3 Inheritance — section-level; queue E12.02,U12.02
- SRC139-S161: 18.4 Ranking score vs live routing weight — section-level; queue E12.04,U12.01
- SRC139-S162: 18.5 Manual override — section-level; queue E12.05,U12.04
- SRC139-S163: 18.6 Scoring inputs at scale — section-level; queue E12.01
- SRC139-S164: 18.7 Confidence/probation — section-level; queue E12.04,U12.02
- SRC139-S165: 18.8 Anti-gaming — section-level; queue E12.06,E13.01
- SRC139-S166: 18.9 Ranking simulation — section-level; queue E12.05,U12.02
- SRC139-S167: 18.10 `ranking.run_now` and Overrides — section-level; queue E12.03,E12.05,U12.03
- SRC139-S181: 23.1 Main Deposit Report rule — section-level; queue E14.01,E12.01,U14.02
- SRC139-S296: Agent — section-level; queue E4.01,E4.02,E4.03,E4.04,E4.05,E10.01,E11.05,E12.03,E12.05
- SRC139-S350: 40.10 Ranking gaming — section-level; queue E12.04,E12.06,E13.01
- SRC139-S392: 49.13 Ranking — section-level; queue E12.03,E12.05,U12.03,U12.04
- SRC139-S408: 49.29 Historical Fraud Classification — section-level; queue E13.01,E12.01,E12.05
- SRC139-S413: 50.1 V4 Remaining Business Decisions — section-level; queue E18.01,E13.03,E12.05,E7.04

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

## domains/07

[Full source guide](../../reference/source-guides/domains-07.md)

- SRC045-S001: Document preamble and metadata — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S002: DOMAINS 07 — DEPOSITS — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S003: Full engineering design of the player deposit lifecycle — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S004: 1. Purpose — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S005: 2. Scope / Non-goals — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S006: 3. Definitions — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S007: 4. State machine (normative) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S008: 5. Transition catalog — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S009: 5.1 `→ CREATED` — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S010: 5.2 `CREATED → AGENT_ASSIGNED (→ AWAITING_PAYMENT)` — Flow 1 — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S011: 5.3 `AWAITING_PAYMENT → EXPIRED` — expiry worker — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S012: 5.4 `AWAITING_PAYMENT → PAYMENT_SUBMITTED` — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S013: 5.5 `PAYMENT_SUBMITTED → PROVIDER_CREDIT_PENDING → …` — confirmation (Flows 2–4) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S014: 5.6 `PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND` — Flow 6 — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S015: 6. PSP-callback-mode deposits (capability-gated variant) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S016: 7. Resolve-on-behalf (staff) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S017: 8. Cross-cutting rules — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S018: 9. Authorization — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S019: 10. Errors — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S020: 11. Concurrency & idempotency — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S021: 12. Audit & observability — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S022: 13. Edge cases (spec-anchored) — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S023: 14. Failure modes — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S024: 15. Tests — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S025: 16. Acceptance criteria — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S026: 17. Open decisions — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S027: 18. Dependencies — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S028: 19. Implementation notes — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02
- SRC045-S029: Addendum (audit P1-004/DEC-006) — FAILED_PROVIDER reachability and disposition — document-level fallback; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.07,E9.03,E10.05,E12.01,U1.05,U6.01,U6.02,U6.03,U6.04,U6.05,U9.02,U9.03,U14.02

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

## database/05

[Full source guide](../../reference/source-guides/database-05.md)

- SRC032-S001: Document preamble and metadata — document-level fallback; queue E7.01
- SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA — document-level fallback; queue E7.01
- SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths — document-level fallback; queue E7.01
- SRC032-S004: 1. Purpose — document-level fallback; queue E7.01
- SRC032-S005: 2. Scope / Non-goals — document-level fallback; queue E7.01
- SRC032-S010: 6. `withdrawal_reason_snapshots` — section-level; queue E7.03,E12.01
- SRC032-S012: 7. Query paths and their indexes — document-level fallback; queue E7.01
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
- SRC080-S020: E12 — Ranking — section-level; queue E12.01,E12.02,E12.03,E12.04,E12.05,E12.06
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

## domains/29

[Full source guide](../../reference/source-guides/domains-29.md)

- SRC067-S001: Document preamble and metadata — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S002: DOMAINS 29 — AGENT FUNDING REQUESTS — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S003: Features `agent_topup_requests` and `agent_cashout_requests`: letting an agent ask for float in-platform, while the money still moves only by finance's hand — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S004: 1. Purpose — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S005: 2. Scope / Non-goals — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S006: 3. The request (normative) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S007: 4. Lifecycle (normative) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S008: 5. Approval executes the ledger flow (normative — the one money rule) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S009: 6. Proof integrity (normative) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S010: 7. Surfaces — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S011: 8. Reporting — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S012: 9. Toggle semantics (`domains/28 §5`) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S013: 10. Authorization / Errors / Audit — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S014: 11. Adversarial — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S015: 12. Tests / acceptance criteria — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S016: 13. Open decisions — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S017: 14. Dependencies — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03
- SRC067-S018: 15. Approval-state compatibility and optional proof (CHG-0007) — document-level fallback; queue E2.07,E8.03,E8.04,E8.05,E8.09,E12.01,E14.01,U1.05,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U14.03,U18.03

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

## domains/13

[Full source guide](../../reference/source-guides/domains-13.md)

- SRC051-S001: Document preamble and metadata — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S002: DOMAINS 13 — PRESENCE — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S003: Agent availability truth: states, inputs, grace, Redis semantics, synthetic-activity defense, fail-closed routing — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S004: 1. Purpose — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S005: 2. Authority model (normative) — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S006: 3. States (normative) — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S007: 4. Inputs — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S008: 5. Grace policy (normative) — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S009: 6. Routing eligibility mapping — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S010: 7. Synthetic-activity defense — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S011: 8. Durable aggregates — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S012: 9. Failure modes — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S013: 10. Observability — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S014: 11. Tests / acceptance criteria — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03
- SRC051-S015: 12. Dependencies / implementation notes — document-level fallback; queue E10.01,E10.02,E10.06,E12.04,U10.01,U10.02,U10.03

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
