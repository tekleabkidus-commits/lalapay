# U11 source list — Realtime, Manual Refresh, notifications and Telegram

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
- SRC139-S088: 11A.9 Agent-Facing Definition of Done — Realtime and Refresh — section-level; queue E11.07,U11.05
- SRC139-S394: 49.15 Telegram — section-level; queue E11.05,E11.06,U11.03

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

## frontend/02

[Full source guide](../../reference/source-guides/frontend-02.md)

- SRC071-S001: Document preamble and metadata — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S002: FRONTEND 02 — AGENT PORTAL UX — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S003: Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S004: 1. Purpose — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S005: 2. Global chrome — section-level; queue U0.03,U1.01,U4.02,U10.01,U11.01,U11.02
- SRC071-S006: 3. Screen inventory — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S012: 8. Empty/loading/error states — section-level; queue U0.04,U11.01
- SRC071-S014: 10. Tests / acceptance criteria — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC071-S015: 11. Dependencies — document-level fallback; queue E4.05,E11.05,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U18.01,U18.02,U18.03,U18.04,U18.05

## frontend/03

[Full source guide](../../reference/source-guides/frontend-03.md)

- SRC072-S001: Document preamble and metadata — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S002: FRONTEND 03 — TENANT BACKOFFICE UX — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S003: The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S004: 1. Purpose — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S005: 2. Global chrome — section-level; queue U0.03,U1.01,U11.01,U11.02,U14.10
- SRC072-S006: 3. Page catalog — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S011: 8. Dependencies — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05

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
