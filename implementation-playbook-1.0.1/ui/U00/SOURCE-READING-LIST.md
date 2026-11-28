# U0 source list — UI foundations and four application architecture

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

- SRC139-S003: 1. Executive Summary — section-level; queue E0.01,U0.01
- SRC139-S005: 2.1 Single-purpose product — section-level; queue E0.01,U0.01
- SRC139-S214: 29. Technology, Laravel, and Laravel Cloud Standards — section-level; queue E0.02,E0.03,E0.04,E0.05,E0.06,E1.01,E3.03,E5.06,U0.03
- SRC139-S215: 29.1 Locked technology direction — section-level; queue E0.02,E0.03,U0.03,E18.02
- SRC139-S230: 30. API Reliability — section-level; queue E0.05,E3.01,E5.02,E5.03,E5.04,E5.05,E5.06,E14.04,U0.04
- SRC139-S237: 30.7 External API errors — section-level; queue E0.05,U0.04
- SRC139-S238: 30.8 Versioning — section-level; queue E5.04,E14.04,U0.04
- SRC139-S242: 30.10 Monetary Wire Format — section-level; queue E3.01,U0.04
- SRC139-S276: 37A.6 XSS — section-level; queue E1.04,U0.02,U16.03
- SRC139-S357: 41. Items Explicitly Not in V1 — section-level; queue E0.01,E16.01,U0.01

## frontend/01

[Full source guide](../../reference/source-guides/frontend-01.md)

- SRC070-S001: Document preamble and metadata — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S002: FRONTEND 01 — FRONTEND ARCHITECTURE — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S003: Application boundaries, bundle strategy, shared packages, and cross-cutting frontend rules — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S004: 1. Purpose — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S005: 2. Applications & boundary decision (normative) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S006: 3. Deployment boundaries — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S007: 4. Cross-cutting rules (normative for all four apps) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S008: 5. Component architecture baseline (per app; detail in each UX doc) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S009: 6. Testing strategy (frontend-wide) — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S010: 7. Acceptance criteria — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05
- SRC070-S011: 8. Dependencies / implementation notes — document-level fallback; queue E2.06,U0.01,U0.02,U0.03,U0.04,U16.01,U16.02,U16.03,U16.04,U16.05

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

## implementation/03

[Full source guide](../../reference/source-guides/implementation-03.md)

- SRC082-S001: Document preamble and metadata — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S002: IMPLEMENTATION 03 — DEVELOPMENT STANDARDS — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S003: Binding Laravel/PHP and React/TypeScript coding rules for this platform — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S004: 1. Purpose — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S005: 2. Backend — Laravel/PHP rules (DS-B) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S006: 3. Frontend — React/TypeScript rules (DS-F) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S007: 4. Testing standards (both stacks) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S008: 5. Code review & merge — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S009: 6. Error handling — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S010: 7. Observability standards — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S011: 8. Edge cases / failure modes — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S012: 9. Tests / acceptance criteria — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S013: 9.1 Repeatable documentation regressions — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S014: 10. Open decisions — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S015: 11. Dependencies / implementation notes — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04
- SRC082-S016: 12. Additional release-2.0 standards (CHG-0007) — document-level fallback; queue E0.01,E0.02,E0.03,E0.06,E2.05,E3.01,U0.01,U0.02,U0.03,U0.04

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

## frontend/03

[Full source guide](../../reference/source-guides/frontend-03.md)

- SRC072-S001: Document preamble and metadata — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S002: FRONTEND 03 — TENANT BACKOFFICE UX — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S003: The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S004: 1. Purpose — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S005: 2. Global chrome — section-level; queue U0.03,U1.01,U11.01,U11.02,U14.10
- SRC072-S006: 3. Page catalog — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S009: 6. Cross-cutting staff UX rules — section-level; queue U0.02,U0.04,U2.04,U16.03
- SRC072-S010: 7. Tests / acceptance criteria — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC072-S011: 8. Dependencies — document-level fallback; queue E4.05,E14.01,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U3.01,U3.02,U3.03,U3.04,U3.05,U4.01,U4.02,U4.03,U4.04,U4.05,U5.01,U5.02,U5.03,U5.04,U6.01,U6.02,U6.03,U6.04,U6.05,U7.01,U7.02,U7.03,U7.04,U7.05,U7.06,U8.01,U8.02,U8.03,U8.04,U8.05,U8.06,U8.07,U10.01,U10.02,U10.03,U12.01,U12.02,U12.03,U12.04,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U18.01,U18.02,U18.03,U18.04,U18.05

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

## frontend/04

[Full source guide](../../reference/source-guides/frontend-04.md)

- SRC073-S001: Document preamble and metadata — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S002: FRONTEND 04 — SAAS ADMIN UX — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S003: The platform operator application: tenant lifecycle, platform catalogs, cross-tenant risk, and platform health — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S004: 1. Purpose — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S005: 2. Page catalog — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC073-S006: 3. Separation rules (normative) — section-level; queue U0.03,U2.05,U16.03
- SRC073-S008: 5. Dependencies — document-level fallback; queue E1.04,E14.06,U0.01,U1.01,U1.02,U1.03,U1.04,U1.05,U2.01,U2.02,U2.03,U2.04,U2.05,U4.05,U5.01,U5.02,U5.03,U5.04,U7.03,U9.07,U13.01,U13.02,U13.03,U13.04,U13.05,U13.06,U14.01,U14.02,U14.03,U14.04,U14.05,U14.06,U14.07,U14.08,U14.09,U14.10,U14.11,U14.12,U14.13,U15.01,U15.02,U15.03,U15.04,U15.05,U17.01,U17.02,U17.03,U18.01,U18.02,U18.03,U18.04,U18.05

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

## infrastructure/02

[Full source guide](../../reference/source-guides/infrastructure-02.md)

- SRC089-S001: Document preamble and metadata — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S002: INFRASTRUCTURE 02 — ENVIRONMENTS — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S003: The environment set, separation guarantees, promotion path, and configuration discipline — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S004: 1. Environment inventory (normative) — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S005: 2. Separation guarantees (normative) — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S006: 3. Configuration discipline — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S007: 4. Promotion path — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S008: 5. Tests / acceptance criteria — document-level fallback; queue E0.03,E2.07,E17.04,U0.03
- SRC089-S009: 6. Dependencies — document-level fallback; queue E0.03,E2.07,E17.04,U0.03

## infrastructure/11

[Full source guide](../../reference/source-guides/infrastructure-11.md)

- SRC098-S001: Document preamble and metadata — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S002: INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S003: The release pipeline, sequencing rules, and the rollback contract — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S004: 1. Pipeline (normative stages) — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S005: 2. Production sequencing (normative) — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S006: 3. Post-deploy verification — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S007: 4. Rollback contract (normative) — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S008: 5. Emergency ("hotfix") path — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S009: 6. Tests / acceptance criteria — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S010: 7. Dependencies — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05
- SRC098-S011: 8. Release 2.0 compatibility floor — document-level fallback; queue E0.04,E0.06,E16.06,E18.03,U0.03,U18.05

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
