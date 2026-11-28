# E10 source list — Live routing, presence and operational eligibility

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
- SRC139-S071: 11. Agent Presence, Activity, and Availability — section-level; queue E10.01,E10.02,U10.01,U10.03
- SRC139-S072: 11.1 Presence signals — section-level; queue E10.01,U10.01
- SRC139-S073: 11.2 Presence states — section-level; queue E10.01,U10.01
- SRC139-S074: Presence/Lifecycle naming — section-level; queue E10.01,U10.01
- SRC139-S075: 11.3 SaaS default timing — section-level; queue E10.01,E10.02,U10.03
- SRC139-S076: 11.4 Browser/session loss — section-level; queue E10.02,U10.03
- SRC139-S077: 11.5 Mobile processing grace — section-level; queue E10.02,U16.02
- SRC139-S078: 11.6 Screen-time reporting — section-level; queue E10.02,E14.01,U10.01,U14.03
- SRC139-S089: 12. Deposit Flow — section-level; queue E6.01,E6.02,E6.03,E6.04,E6.06,E6.08,E10.03,U6.01,U6.02,U6.04
- SRC139-S091: 12.2 Agent eligibility — section-level; queue E10.03,E6.02
- SRC139-S093: 12.4 Routing exposure and assignment — section-level; queue E6.02,E10.05
- SRC139-S101: 12.12 Deposit no-agent behavior — section-level; queue E6.02,E10.05,U9.04
- SRC139-S123: 16.4 Withdrawal routing — section-level; queue E10.03,E7.04
- SRC139-S129: 16.10 Maximum withdrawal reassignments — section-level; queue E7.04,E10.05,U10.02
- SRC139-S132: 16.13 Withdrawal routing exhaustion — section-level; queue E7.05,E10.05
- SRC139-S145: 16.19 Redirect Candidate Exclusion — section-level; queue E7.04,E10.05
- SRC139-S148: 17. Routing Engine — section-level; queue E10.03,E10.04,E10.05,E10.06,U10.02
- SRC139-S149: 17.1 Two-stage model — section-level; queue E10.03,E10.04
- SRC139-S150: 17.2 Deposit routing — section-level; queue E10.03,E10.05,E6.02
- SRC139-S151: Deposit reassignment rule — section-level; queue E10.03,E10.05,E6.02
- SRC139-S152: 17.3 Withdrawal routing — section-level; queue E10.03,E10.05,E7.04
- SRC139-S153: 17.4 Weighted routing — section-level; queue E10.04,U10.02
- SRC139-S154: 17.5 Workload — section-level; queue E10.03,E10.04
- SRC139-S155: 17.6 Real-time presence vs scheduled ranking — section-level; queue E10.04,E12.04,U10.02
- SRC139-S156: 17.7 Routing concurrency and assignment version — section-level; queue E7.04,E10.05,E10.06
- SRC139-S219: 29.5 Redis role — section-level; queue E0.03,E10.02,E16.05
- SRC139-S296: Agent — section-level; queue E4.01,E4.02,E4.03,E4.04,E4.05,E10.01,E11.05,E12.03,E12.05
- SRC139-S312: 39.1 Agent float 500, deposit request 1,000 — section-level; queue E10.03,E6.02
- SRC139-S318: 39.7 Deposit agent goes offline — section-level; queue E6.03,E6.06,E10.02
- SRC139-S324: 39.13 Agent cannot process withdrawal — section-level; queue E7.04,E10.05
- SRC139-S325: 39.14 Withdrawal redirect exhaustion — section-level; queue E7.05,E10.05
- SRC139-S331: 39.20 Redis/presence outage — section-level; queue E10.02,E16.05
- SRC139-S345: 40.5 Withdrawal liquidity intentionally unknown — section-level; queue E10.03,E7.04,E3.08
- SRC139-S351: 40.11 Presence gaming — section-level; queue E10.01,E13.01
- SRC139-S393: 49.14 Presence — section-level; queue E10.01,E10.02,U10.03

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

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S012: Flow 1 — Deposit routing (assignment + routing exposure) — section-level; queue E6.02,E10.03
- SRC020-S019: Flow 8 — Withdrawal assignment — section-level; queue E7.04,E10.03,E3.08
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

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

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S018: E10 — Routing & Presence — section-level; queue E10.01,E10.02,E10.03,E10.04,E10.05,E10.06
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

## backend/07

[Full source guide](../../reference/source-guides/backend-07.md)

- SRC023-S001: Document preamble and metadata — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S002: BACKEND 07 — TENANT CONTEXT — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S003: Explicit tenant scoping everywhere: HTTP, jobs, schedulers, cache, storage, notifications, audit — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S004: 1. Purpose — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S005: 2. Scope / Non-goals — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S006: 3. The context object — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S007: 4. Enforcement (normative) — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S008: 5. Derivation per surface (normative table) — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S009: 6. Propagation into async modes — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S010: 7. Scoping of adjacent systems — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S011: 8. SaaSContext — the cross-tenant escape hatch (normative) — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S012: 9. Errors — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S013: 10. Concurrency — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S014: 11. Audit & observability — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S015: 12. Edge cases — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S016: 13. Failure modes — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S017: 14. Tests / acceptance criteria — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S018: 15. Dependencies / implementation notes — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03
- SRC023-S019: 16. Release 2.0 scope boundaries — document-level fallback; queue E1.01,E1.04,E1.06,E2.01,E9.01,E10.01,E11.02,U1.01,U2.05,U13.03

## frontend/06

[Full source guide](../../reference/source-guides/frontend-06.md)

- SRC075-S001: Document preamble and metadata — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S002: FRONTEND 06 — REALTIME UI AND NOTIFICATIONS — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S003: Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S004: 1. Purpose — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S005: 2. Connection states (normative display) — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S006: 3. Event handling (normative client model) — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S007: 4. Manual Refresh (normative UX contract) — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S008: 5. Multi-tab / multi-device (normative) — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S009: 6. Degraded modes — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S010: 7. Notification UX — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S011: 8. Failure modes — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S012: 9. Tests / acceptance criteria — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S013: 10. Dependencies / implementation notes — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC075-S014: 11. Transfer, debt-case and statement updates (CHG-0007) — document-level fallback; queue E10.01,E11.03,E11.04,E11.07,U10.03,U11.01,U11.02,U11.03,U11.04,U11.05,U16.01,U16.02,U16.03,U16.04,U16.05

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

## operations/07

[Full source guide](../../reference/source-guides/operations-07.md)

- SRC106-S001: Document preamble and metadata — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05
- SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05
- SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal — document-level fallback; queue E10.02,E15.04,E16.05,U10.03,U15.05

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
