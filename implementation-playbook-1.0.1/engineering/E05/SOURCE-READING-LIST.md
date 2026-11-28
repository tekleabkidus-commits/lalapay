# E5 source list — Provider abstraction, FakeProvider, idempotency and durable messaging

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
- SRC139-S007: 2.3 Provider independence — section-level; queue E5.01
- SRC139-S087: 11A.8 Implementation architecture — section-level; queue E11.01,E5.06
- SRC139-S120: 16.1 Provider wallet authority and hold — section-level; queue E7.02,E5.01
- SRC139-S133: 16.14 Provider confirmation ambiguity after agent has paid — section-level; queue E7.06,E7.09,E5.05,U7.06
- SRC139-S185: 26. Provider Integration Architecture — section-level; queue E5.01,E5.03,E5.04,E5.05,E17.01,E17.02,E17.03,U5.03
- SRC139-S186: 26.1 Goal — section-level; queue E5.01
- SRC139-S187: 26.2 Integration patterns — section-level; queue E5.01,E17.01
- SRC139-S188: Pattern A — Provider implements our standard contract — section-level; queue E5.01,E17.01
- SRC139-S189: Pattern B — Adapter integration — section-level; queue E5.01,E17.01
- SRC139-S190: Pattern C — PSP callback/orchestrator integration — section-level; queue E5.01,E17.01
- SRC139-S191: 26.3 Canonical provider capabilities — section-level; queue E5.01,E5.03
- SRC139-S192: 26.4 Capability matrix — section-level; queue E5.01,E17.03,U5.03
- SRC139-S193: 26.5 Withdrawal modes — section-level; queue E5.01,E7.02
- SRC139-S194: RESERVE_CONFIRM_RELEASE — section-level; queue E5.01,E7.02
- SRC139-S195: DEBIT_AND_REFUND — section-level; queue E5.01,E7.02
- SRC139-S196: PSP_CALLBACK — section-level; queue E5.01,E7.02
- SRC139-S197: 26.6 Provider degradation policy — section-level; queue E5.05,U5.04
- SRC139-S198: 26.7 Status Lookup Visibility — section-level; queue E5.05,E17.03
- SRC139-S199: 26.8 PSP Callback Acknowledgement Semantics — section-level; queue E5.04,E6.07,E17.03
- SRC139-S200: FINANCIAL_FINALITY — section-level; queue E5.04,E6.07,E17.03
- SRC139-S201: RECEIVED_ONLY — section-level; queue E5.04,E6.07,E17.03
- SRC139-S206: 27.3 Do not build assumptions — section-level; queue E5.01,E17.01
- SRC139-S214: 29. Technology, Laravel, and Laravel Cloud Standards — section-level; queue E0.02,E0.03,E0.04,E0.05,E0.06,E1.01,E3.03,E5.06,U0.03
- SRC139-S220: 29.6 Laravel queues / Laravel Cloud queues — section-level; queue E5.06,E0.05
- SRC139-S224: 29.10 API standards — section-level; queue E0.05,E5.01,E5.04,E9.02
- SRC139-S230: 30. API Reliability — section-level; queue E0.05,E3.01,E5.02,E5.03,E5.04,E5.05,E5.06,E14.04,U0.04
- SRC139-S231: 30.1 Idempotency — section-level; queue E5.02
- SRC139-S232: 30.2 Provider operation journal — section-level; queue E5.03
- SRC139-S233: 30.3 Pending/recovery states — section-level; queue E5.05
- SRC139-S234: 30.4 Transactional outbox/inbox — section-level; queue E0.05,E5.04,E5.06
- SRC139-S235: 30.5 Circuit breaker — section-level; queue E5.05
- SRC139-S236: 30.6 Webhook/callback delivery — section-level; queue E5.04
- SRC139-S238: 30.8 Versioning — section-level; queue E5.04,E14.04,U0.04
- SRC139-S239: 30.9 Permanent Finality Dedup vs Expiring Response Cache — section-level; queue E5.02,E3.02,E9.01
- SRC139-S240: Expiring response/idempotency convenience — section-level; queue E5.02,E3.02,E9.01
- SRC139-S241: Permanent financial dedup/finality protection — section-level; queue E5.02,E3.02,E9.01
- SRC139-S243: 31. API / Developer Portal — section-level; queue E5.07,E17.01,E17.03,E17.04,U17.01,U17.02,U17.03
- SRC139-S244: 31.1 Integration onboarding wizard — section-level; queue E5.01,E17.04,U5.02,U17.02
- SRC139-S245: 31.2 Sandbox scenarios — section-level; queue E5.07,E17.03,U17.01
- SRC139-S246: 32. Provider/Integration Backoffice — section-level; queue E5.01,E5.04,E5.05,E17.04,U5.02,U5.03,U5.04
- SRC139-S255: 34.3 Provider-side reconciliation — section-level; queue E15.01,E5.05
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S262: 37.3 Secrets — section-level; queue E0.03,E2.06,E5.01
- SRC139-S265: 37.6 Rate limiting — section-level; queue E2.01,E5.04,E9.02,E16.02
- SRC139-S268: 37.9 Provider/callback security — section-level; queue E5.04,E17.02
- SRC139-S280: 37A.10 Provider callback/webhook attacks — section-level; queue E5.04,E16.02,E17.03
- SRC139-S281: 37A.11 SSRF — section-level; queue E5.01,E5.04,E16.02
- SRC139-S284: 37A.14 DDoS / resource exhaustion — section-level; queue E16.04,E5.06
- SRC139-S295: Player — section-level; queue E1.02,E2.06,E5.01
- SRC139-S300: Provider Integration — section-level; queue E5.01,E5.02,E5.03,E5.04
- SRC139-S319: 39.8 Provider credit times out — section-level; queue E5.05,E6.04
- SRC139-S328: 39.17 Provider confirm times out after payout — section-level; queue E7.06,E5.05
- SRC139-S337: 39.26 PSP callback 2xx means receipt only — section-level; queue E5.04,E6.07,E17.03
- SRC139-S338: 39.27 Credential rotated and provider retries same intent — section-level; queue E5.02,E9.01
- SRC139-S347: 40.7 Provider timeout ambiguity — section-level; queue E5.02,E5.03,E5.05,E15.01
- SRC139-S356: 40.16 Recovery-state accumulation — section-level; queue E5.05,E15.01,E15.02,E15.04
- SRC139-S364: 44. Definition of Done — Provider Adapter — section-level; queue E5.07,E17.03,U17.01
- SRC139-S371: 46.5 V4 Additional Financial / State Invariants — section-level; queue E3.06,E3.07,E4.06,E5.02,E6.08,E7.10,E16.03
- SRC139-S398: 49.19 Provider independence — section-level; queue E5.01,E17.02
- SRC139-S411: 49.32 PSP Acknowledgement Semantics — section-level; queue E5.04,E6.07,E17.03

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

## security/06

[Full source guide](../../reference/source-guides/security-06.md)

- SRC128-S001: Document preamble and metadata — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S002: SECURITY 06 — API / WEBHOOK SECURITY — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S003: The API hardening catalog: OWASP classes mapped to mechanisms, plus throttle-profile ownership — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S004: 1. Purpose — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S005: 2. Hardening catalog (class → mechanism → owner → test hook) — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S006: 3. Throttle-profile value register (normative values; tunable-class config) — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S007: 4. Tests / acceptance criteria — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S008: 5. Dependencies — document-level fallback; queue E5.04,E9.01,E16.02,E17.02
- SRC128-S009: Release 2.0 surfaces — document-level fallback; queue E5.04,E9.01,E16.02,E17.02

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

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S013: E5 — Provider abstraction, FakeProvider, idempotency & journal — section-level; queue E5.01,E5.02,E5.03,E5.04,E5.05,E5.06,E5.07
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
- SRC029-S027: 5.9 `provider_operations` — section-level; queue E5.03,E5.05
- SRC029-S028: 5.10 `inbound_provider_callbacks` (inbox / replay shield) — section-level; queue E5.04
- SRC029-S029: 5.11 `idempotency_records` + `provider_intents` — section-level; queue E5.02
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

## backend/04

[Full source guide](../../reference/source-guides/backend-04.md)

- SRC020-S001: Document preamble and metadata — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S003: Normative money-mutation architecture for all modules — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S004: 1. Purpose — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S005: 2. Scope — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S006: 3. Non-goals — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S007: 4. The canonical financial transaction pattern — section-level; queue E3.03,E5.03,E14.02
- SRC020-S008: 4.1 Recovery machinery (shared by all Phase-B ambiguity) — section-level; queue E5.05
- SRC020-S011: THE 25 FLOWS — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S036: 30. Cross-cutting guard tables — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S037: 30.1 CAS predicates (complete set used above) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S038: 30.2 Which flows touch which uniqueness backstops — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S039: 30.3 Crash-point matrix (generalized) — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S043: 34. Open decisions touching this document — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02
- SRC020-S044: 35. Dependencies — document-level fallback; queue E2.05,E3.03,E3.04,E3.05,E3.06,E3.07,E3.08,E3.09,E4.02,E4.03,E5.02,E5.03,E5.05,E6.01,E6.02,E6.04,E6.05,E6.06,E6.07,E6.08,E7.01,E7.02,E7.04,E7.05,E7.06,E7.07,E7.08,E7.09,E8.02,E8.05,E8.07,E8.08,E10.03,E10.05,E13.04,E13.05,E14.02,E16.03,E17.02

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

## operations/04

[Full source guide](../../reference/source-guides/operations-04.md)

- SRC103-S001: Document preamble and metadata — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S002: OPERATIONS 04 — RUNBOOKS — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S003: Index, shared template, and the general runbooks — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S004: RB-A — Ledger drift / value-integrity mismatch (M1) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S005: RB-B — Deposit credit ambiguity (persistent AMBIGUOUS / RECOVERY_PENDING) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S006: RB-C — High RECOVERY_PENDING count (either direction) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S007: RB-D — Webhook delivery failure (outbound) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S008: RB-E — Realtime outage — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S009: RB-F — Telegram failure — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S010: RB-G — Suspicious staff activity (S14–S17 signals / anomaly alerts) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S011: RB-H — Compromised API credential — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S012: RB-I — Cross-tenant security alert (TenantMismatch / isolation probe hits) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S013: RB-J — Bad deployment — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S014: RB-K — Database high latency (non-outage) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S015: RB-L — Provider-initiated reversal / hold revocation case (CHG-0005) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S016: RB-M — Funding-request queue breach or execution mismatch (CHG-0005) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S017: RB-N — Statement remains Closing or needs correction (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S018: RB-O — Float transfer uncertainty, mismatch or correction (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04
- SRC103-S019: RB-P — Business dashboard data missing or stale (CHG-0007) — document-level fallback; queue E5.05,E15.04,E16.05,U5.04,U15.05,U18.04

## operations/05

[Full source guide](../../reference/source-guides/operations-05.md)

- SRC104-S001: Document preamble and metadata — document-level fallback; queue E5.05,E7.09,E15.04,U15.05
- SRC104-S002: OPERATIONS 05 — PROVIDER OUTAGE RUNBOOK — document-level fallback; queue E5.05,E7.09,E15.04,U15.05
- SRC104-S003: A betting provider / PSP is down, degraded, or answering ambiguously — document-level fallback; queue E5.05,E7.09,E15.04,U15.05

## infrastructure/06

[Full source guide](../../reference/source-guides/infrastructure-06.md)

- SRC093-S001: Document preamble and metadata — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S002: INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S003: Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S004: 1. Pool topology (normative) — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S005: 2. Timeout pairing (normative) — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S006: 3. Daemon set — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S007: 4. Deploy behavior — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S008: 5. Scaling — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S009: 6. Failure isolation — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S010: 7. Tests / acceptance criteria — document-level fallback; queue E0.03,E5.05,E5.06,E16.04
- SRC093-S011: 8. Dependencies — document-level fallback; queue E0.03,E5.05,E5.06,E16.04

## operations/08

[Full source guide](../../reference/source-guides/operations-08.md)

- SRC107-S001: Document preamble and metadata — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S002: OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S003: Workers, the outbox publisher, and DEAD letters — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05
- SRC107-S004: Statement publisher and new-case recovery (CHG-0007) — document-level fallback; queue E5.06,E11.06,E15.04,E16.05,U15.05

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

## docs-external/integration/03

[Full source guide](../../reference/source-guides/docs-external-integration-03.md)

- SRC145-S001: Document preamble and metadata — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S002: Lala Pay — Certification Guide — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S003: The sandbox test suite every integration passes before production credentials issue — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S004: 1. How certification works — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S005: 2. Scenario suite — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S006: A. Foundations — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S007: B. Player & session — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S008: C. Deposits — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S009: D. Withdrawals — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S010: E. Events — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S011: E6. Reconciliation v2 (all integrations) — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S012: E6A. Capture-limit and historical-correction behavior (CHG-0008) — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S013: E7. Reversal / revocation events (only if you declared them) — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S014: F. Recovery & status — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S015: G. Non-functional — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S016: 3. Applicability — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S017: 4. Go-live checklist — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03
- SRC145-S018: 5. Recertification triggers — document-level fallback; queue E5.07,E17.03,U17.01,U17.02,U17.03

## docs-external/integration/04

[Full source guide](../../reference/source-guides/docs-external-integration-04.md)

- SRC146-S001: Document preamble and metadata — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S002: Lala Pay — Provider Capability Questionnaire — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S003: Tell us what your wallet/PAM API supports; we build the adapter from your answers — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S004: Part 1 — Identity & environments — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S005: Part 2 — Player operations — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S006: Part 3 — Deposits (crediting the player) — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S007: Part 4 — Withdrawals (the critical section) — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S008: Part 5 — Asynchronous events (if applicable) — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S009: Part 6 — Status & reconciliation — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S010: Part 7 — Errors, limits, operations — document-level fallback; queue E5.07,E17.01,U17.01
- SRC146-S011: Part 8 — Declaration — document-level fallback; queue E5.07,E17.01,U17.01
