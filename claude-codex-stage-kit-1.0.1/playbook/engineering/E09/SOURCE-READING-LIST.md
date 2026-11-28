# E9 source list — Secure checkout sessions, iframe APIs and player journeys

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

- SRC139-S048: 6. Protected Iframe Administration — section-level; queue E9.01,E9.02,E9.06,U9.07
- SRC139-S049: 6.1 Who may edit — section-level; queue E9.02,E2.02,U9.07
- SRC139-S050: 6.2 Iframe V1 only — section-level; queue E9.02,U9.07
- SRC139-S051: 6.3 Iframe security design — section-level; queue E9.01,E9.02,E9.06,U9.07
- SRC139-S090: 12.1 Deposit initiation — section-level; queue E6.02,E9.03,U9.01
- SRC139-S094: 12.5 Deposit payment-account snapshot — section-level; queue E6.01,E6.02,E9.03,U9.02
- SRC139-S121: 16.2 Player payout destination — section-level; queue E7.01,E9.04,U7.01,U9.05
- SRC139-S207: 28. Iframe Checkout Flow — section-level; queue E9.01,E9.02,E9.03,E9.04,E9.05,E9.06,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC139-S208: 28.1 Checkout session creation — section-level; queue E9.01,U9.01
- SRC139-S209: 28.2 Deposit iframe — section-level; queue E9.03,U9.02,U9.03,U9.04
- SRC139-S210: 28.3 Withdrawal iframe — section-level; queue E9.04,U9.05,U9.06
- SRC139-S211: 28.4 Iframe security — section-level; queue E9.02,E9.06,U9.07
- SRC139-S212: 28.5 Resume behavior — section-level; queue E9.05,U9.06
- SRC139-S213: 28.6 postMessage events — section-level; queue E9.02,U9.07
- SRC139-S224: 29.10 API standards — section-level; queue E0.05,E5.01,E5.04,E9.02
- SRC139-S239: 30.9 Permanent Finality Dedup vs Expiring Response Cache — section-level; queue E5.02,E3.02,E9.01
- SRC139-S240: Expiring response/idempotency convenience — section-level; queue E5.02,E3.02,E9.01
- SRC139-S241: Permanent financial dedup/finality protection — section-level; queue E5.02,E3.02,E9.01
- SRC139-S259: 37. Security Requirements — section-level; queue E0.03,E0.05,E1.01,E2.01,E2.02,E2.04,E2.06,E2.07,E3.03,E5.04,E9.02,E16.02
- SRC139-S265: 37.6 Rate limiting — section-level; queue E2.01,E5.04,E9.02,E16.02
- SRC139-S267: 37.8 Iframe/browser security — section-level; queue E9.02,E9.06,U9.07
- SRC139-S273: 37A.3 Client parameter manipulation — section-level; queue E0.02,E9.01,E16.02
- SRC139-S301: Iframe — section-level; queue E9.01,E9.02
- SRC139-S338: 39.27 Credential rotated and provider retries same intent — section-level; queue E5.02,E9.01
- SRC139-S355: 40.15 Cross-origin iframe/browser restrictions — section-level; queue E9.02,E9.06,U9.07
- SRC139-S389: 49.10 No player dispute UI — section-level; queue E9.05,U9.04,U14.10
- SRC139-S397: 49.18 Iframe — section-level; queue E9.02,U9.07

## domains/18

[Full source guide](../../reference/source-guides/domains-18.md)

- SRC056-S001: Document preamble and metadata — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S002: DOMAINS 18 — IFRAME — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S003: Checkout-session authority, embedding security, and the parent-frame protocol — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S004: 1. Purpose — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S005: 2. Session lifecycle (normative) — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S006: 3. Authority rules (normative, the anti-tamper core) — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S007: 4. Origin & embedding policy — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S008: 5. Rate limiting & abuse — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S009: 6. Status-view mode — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S010: 7. postMessage protocol (normative) — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S011: 8. Failure modes — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S012: 9. Observability — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S013: 10. Tests / acceptance criteria — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07
- SRC056-S014: 11. Dependencies / implementation notes — document-level fallback; queue E9.01,E9.02,E9.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07

## api/02

[Full source guide](../../reference/source-guides/api-02.md)

- SRC008-S001: Document preamble and metadata — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S002: API 02 — PROVIDER PUBLIC API — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S003: The machine surface for betting providers/tenant backends: sessions, status, and callback ingress — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S004: 1. Purpose — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S005: 2. Authentication — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S006: 3. Endpoint catalog — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S007: 4. Worked example — `POST /v1/checkout-sessions` — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S008: 5. Status projection rules — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S009: 6. Tests / acceptance criteria — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S010: 7. Reconciliation feed — `GET /v2/transactions` (CHG-0007) — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S011: 7.1 Basis and version boundary — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S012: 7.2 Request, snapshot and row contract — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S013: 7.3 Consumer loop — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S014: 8. Daily statement — `GET /v2/statements/{YYYY-MM-DD}` — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S015: 8.1 Exact response and totals — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S016: 8.2 Closure, canonical contents and retention — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S017: 8.3 Corrections and durable notices — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S018: 8.4 Feature, scope and relationship to float control — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S019: 9. Required acceptance evidence — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S020: 10. Adversarial requirements — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S021: 11. Open decisions — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03
- SRC008-S022: 12. Dependencies — document-level fallback; queue E9.01,E14.03,E14.04,E17.03,U5.02,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U17.03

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

## frontend/05

[Full source guide](../../reference/source-guides/frontend-05.md)

- SRC074-S001: Document preamble and metadata — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S002: FRONTEND 05 — IFRAME CHECKOUT UX — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S003: The player-facing embedded checkout: every screen of both flows, resume behavior, and terminal-state contracts — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S004: 1. Purpose — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S005: 2. Global behavior — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S006: 3. Deposit flow screens — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S007: 4. Withdrawal flow screens — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S008: 5. Resume & lifecycle resilience (normative) — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S009: 6. Responsive/embedding notes — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S010: 7. Tests / acceptance criteria — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03
- SRC074-S011: 8. Dependencies — document-level fallback; queue E9.03,E9.04,E9.05,U0.01,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U17.01,U17.02,U17.03

## frontend/09

[Full source guide](../../reference/source-guides/frontend-09.md)

- SRC078-S001: Document preamble and metadata — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S002: FRONTEND 09 — FRONTEND SECURITY — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S003: Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S004: 1. Purpose — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S005: 2. XSS & output handling (normative) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S006: 3. CSP per app (normative split) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S007: 4. Tokens, sessions, CSRF — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S008: 5. Clickjacking & UI redressing — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S009: 6. Dangerous-action confirmation pattern (normative) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S010: 7. Data-at-rest & leakage hygiene — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S011: 8. Supply chain (frontend-specific) — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S012: 9. Tests / acceptance criteria — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC078-S013: 10. Dependencies — document-level fallback; queue E1.04,E2.01,E2.06,E9.02,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U2.01,U2.02,U2.04,U5.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05

## security/07

[Full source guide](../../reference/source-guides/security-07.md)

- SRC129-S001: Document preamble and metadata — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S002: SECURITY 07 — IFRAME / BROWSER SECURITY — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S003: The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S004: 1. Threat frame — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S005: 2. Threat → containment analysis — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S006: 3. Hardening inventory (this surface's specific set) — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S007: 4. Tests / acceptance criteria — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03
- SRC129-S008: 5. Dependencies — document-level fallback; queue E9.02,E9.06,E16.02,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.03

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
- SRC029-S030: 5.12 `checkout_sessions` — section-level; queue E9.01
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
- SRC080-S017: E9 — Iframe checkout — section-level; queue E9.01,E9.02,E9.03,E9.04,E9.05,E9.06
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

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

## frontend/10

[Full source guide](../../reference/source-guides/frontend-10.md)

- SRC079-S001: Document preamble and metadata — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S002: FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S003: Baseline a11y and responsive rules baked into the design system — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S004: 1. Purpose — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S005: 2. Keyboard & focus (normative) — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S006: 3. Semantics & ARIA — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S007: 4. Forms & errors — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S008: 5. Contrast, color, motion — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S009: 6. Touch & mobile ergonomics — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S010: 7. Responsive strategy (normative) — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S011: 8. Localization interplay — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S012: 9. Tests / acceptance criteria — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S013: 10. Dependencies — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC079-S014: 11. New financial surfaces (CHG-0007) — document-level fallback; queue E9.06,E16.06,U0.01,U0.02,U0.03,U0.04,U1.02,U8.05,U9.01,U9.02,U9.03,U9.04,U9.05,U9.06,U9.07,U16.01,U16.02,U16.03,U16.04,U16.05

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

## docs-external/integration/01

[Full source guide](../../reference/source-guides/docs-external-integration-01.md)

- SRC143-S001: Complete schema or fixture — document-level fallback; queue E9.06,E14.03,E14.04
