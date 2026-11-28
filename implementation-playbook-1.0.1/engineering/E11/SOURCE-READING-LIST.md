# E11 source list — Realtime synchronization, notifications and tenant Telegram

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

- SRC139-S066: 10. Agent Telegram Notification Linking — section-level; queue E11.05,E11.06,U11.03,U11.04
- SRC139-S067: 10.1 Secure linking — section-level; queue E11.05,U11.03
- SRC139-S068: 10.2 Secondary Telegram accounts — section-level; queue E11.05,U11.03
- SRC139-S069: 10.3 Personal notifications — section-level; queue E11.06,U11.04
- SRC139-S070: 10.4 Telegram is not transaction authority — section-level; queue E11.06,U11.04
- SRC139-S079: 11A. Agent Portal Real-Time Updates and Manual Refresh — section-level; queue E11.01,E11.02,E11.03,E11.04,E11.07,U11.01,U11.02,U11.05
- SRC139-S080: 11A.1 Automatic realtime updates — section-level; queue E11.01,E11.07,U11.05
- SRC139-S081: 11A.2 Multi-tab/device synchronization — section-level; queue E11.07,U11.05
- SRC139-S082: 11A.3 Realtime is never financial authority — section-level; queue E11.03,E11.07,U11.01
- SRC139-S083: 11A.4 Manual Refresh — section-level; queue E11.03,U11.01
- SRC139-S084: 11A.5 Realtime disconnection behavior — section-level; queue E11.03,E11.07,U11.01
- SRC139-S085: 11A.6 Notification channels — section-level; queue E11.04,E11.06,U11.02,U11.04
- SRC139-S086: 11A.7 Critical assignment notifications — section-level; queue E11.04,U11.02,U11.04
- SRC139-S087: 11A.8 Implementation architecture — section-level; queue E11.01,E5.06
- SRC139-S088: 11A.9 Agent-Facing Definition of Done — Realtime and Refresh — section-level; queue E11.07,U11.05
- SRC139-S098: 12.9 Agent actionable request — section-level; queue E6.04,E6.05,E11.04,U6.01,U6.02,U6.03
- SRC139-S100: 12.11 Agent-action SLA after payment submission — section-level; queue E6.06,E11.04,E15.02,U6.04
- SRC139-S296: Agent — section-level; queue E4.01,E4.02,E4.03,E4.04,E4.05,E10.01,E11.05,E12.03,E12.05
- SRC139-S394: 49.15 Telegram — section-level; queue E11.05,E11.06,U11.03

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

## domains/16

[Full source guide](../../reference/source-guides/domains-16.md)

- SRC054-S001: Document preamble and metadata — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S002: DOMAINS 16 — TELEGRAM — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S003: Tenant-bot notification channel: linking, delivery, outage tolerance, and the notification-only boundary — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S004: 1. Purpose — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S005: 2. The boundary (normative, absolute) — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S006: 3. Tenant bot model — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S007: 4. Linking (normative flow) — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S008: 5. Message content (minimal-PII rule) — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S009: 6. Delivery & outage tolerance — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S010: 7. Security — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S011: 8. Observability / Tests — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05
- SRC054-S012: 9. Dependencies / implementation notes — document-level fallback; queue E11.05,E11.06,E11.07,U11.01,U11.02,U11.03,U11.04,U11.05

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
- SRC029-S043: 10. Constraint catalog (master prompt §12) — where each rule is enforced — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S044: 10.1 DB-enforced (constraint/unique/check/trigger) — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S045: 10.2 Application-enforced (SQL alone impractical) — with compensating detection — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S046: 11. Edge cases / failure modes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S047: 12. Tests / acceptance criteria — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S048: 13. Open decisions — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01
- SRC029-S049: 14. Dependencies / implementation notes — document-level fallback; queue E0.04,E1.01,E1.02,E1.03,E1.05,E2.05,E2.07,E3.01,E3.02,E3.03,E3.07,E3.08,E3.09,E4.01,E4.03,E4.04,E4.05,E5.01,E5.02,E5.06,E6.01,E7.01,E7.03,E8.01,E8.03,E9.01,E11.01,E12.02,E12.03,E12.05,E13.03,E14.02,E15.01

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S019: E11 — Realtime, notifications, Manual Refresh, Telegram — section-level; queue E11.01,E11.02,E11.03,E11.04,E11.05,E11.06,E11.07
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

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

## frontend/08

[Full source guide](../../reference/source-guides/frontend-08.md)

- SRC077-S001: Document preamble and metadata — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S002: FRONTEND 08 — FRONTEND STATE MANAGEMENT — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S003: State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S004: 1. Purpose — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S005: 2. State taxonomy (normative) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S006: 3. Server-state cache rules — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S007: 4. Version plumbing (normative) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S008: 5. Idempotency-key lifecycle (normative) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S009: 6. Mutation UX states — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S010: 7. Persistence & hygiene — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S011: 8. Tests / acceptance criteria — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S012: 9. Dependencies / implementation notes — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC077-S013: 10. Immutable artifact and financial-preview caches (CHG-0007) — document-level fallback; queue E2.04,E9.05,E11.03,U0.01,U0.02,U0.03,U0.04,U1.01,U1.04,U2.02,U8.06,U11.01,U11.02,U11.03,U11.04,U11.05,U13.05,U14.05,U16.01,U16.02,U16.03,U16.04,U16.05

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

## frontend/02

[Full source guide](../../reference/source-guides/frontend-02.md)

- SRC071-S001: Document preamble and metadata — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S002: FRONTEND 02 — AGENT PORTAL UX — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S003: Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S004: 1. Purpose — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S006: 3. Screen inventory — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S014: 10. Tests / acceptance criteria — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S015: 11. Dependencies — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S003: Workers, the outbox publisher, and DEAD letters — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007) — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05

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
