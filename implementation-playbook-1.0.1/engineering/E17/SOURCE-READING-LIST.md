# E17 source list — Evidence-based provider integration and certification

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

- SRC139-S185: 26. Provider Integration Architecture — section-level; queue E5.01,E5.03,E5.04,E5.05,E17.01,E17.02,E17.03,U5.03
- SRC139-S187: 26.2 Integration patterns — section-level; queue E5.01,E17.01
- SRC139-S188: Pattern A — Provider implements our standard contract — section-level; queue E5.01,E17.01
- SRC139-S189: Pattern B — Adapter integration — section-level; queue E5.01,E17.01
- SRC139-S190: Pattern C — PSP callback/orchestrator integration — section-level; queue E5.01,E17.01
- SRC139-S192: 26.4 Capability matrix — section-level; queue E5.01,E17.03,U5.03
- SRC139-S198: 26.7 Status Lookup Visibility — section-level; queue E5.05,E17.03
- SRC139-S199: 26.8 PSP Callback Acknowledgement Semantics — section-level; queue E5.04,E6.07,E17.03
- SRC139-S200: FINANCIAL_FINALITY — section-level; queue E5.04,E6.07,E17.03
- SRC139-S201: RECEIVED_ONLY — section-level; queue E5.04,E6.07,E17.03
- SRC139-S202: 26.9 DEBIT_AND_REFUND Safe Cancellation Requirement — section-level; queue E7.02,E7.05,E17.03,E18.01
- SRC139-S203: 27. Paydrom / PSP Integration Strategy — section-level; queue E17.01,E17.02,E17.03,U17.01
- SRC139-S204: 27.1 Desired V1 model — section-level; queue E17.01,U17.02
- SRC139-S205: 27.2 Questions requiring Paydrom confirmation — section-level; queue E17.01
- SRC139-S206: 27.3 Do not build assumptions — section-level; queue E5.01,E17.01
- SRC139-S243: 31. API / Developer Portal — section-level; queue E5.07,E17.01,E17.03,E17.04,U17.01,U17.02,U17.03
- SRC139-S244: 31.1 Integration onboarding wizard — section-level; queue E5.01,E17.04,U5.02,U17.02
- SRC139-S245: 31.2 Sandbox scenarios — section-level; queue E5.07,E17.03,U17.01
- SRC139-S246: 32. Provider/Integration Backoffice — section-level; queue E5.01,E5.04,E5.05,E17.04,U5.02,U5.03,U5.04
- SRC139-S268: 37.9 Provider/callback security — section-level; queue E5.04,E17.02
- SRC139-S280: 37A.10 Provider callback/webhook attacks — section-level; queue E5.04,E16.02,E17.03
- SRC139-S337: 39.26 PSP callback 2xx means receipt only — section-level; queue E5.04,E6.07,E17.03
- SRC139-S364: 44. Definition of Done — Provider Adapter — section-level; queue E5.07,E17.03,U17.01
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

## docs-external/integration/02

[Full source guide](../../reference/source-guides/docs-external-integration-02.md)

- SRC144-S001: Document preamble and metadata — document-level fallback; queue E14.04
- SRC144-S002: Lala Pay — Integration Guide — document-level fallback; queue E14.04
- SRC144-S003: For betting providers, PAMs, and payment orchestrators — document-level fallback; queue E14.04
- SRC144-S004: 1. What Lala Pay is — document-level fallback; queue E14.04
- SRC144-S005: 2. Environments & credentials — document-level fallback; queue E14.04
- SRC144-S006: 3. Authenticating requests — document-level fallback; queue E14.04
- SRC144-S007: 4. The deposit flow — document-level fallback; queue E14.04
- SRC144-S008: 5. The withdrawal flow — document-level fallback; queue E14.04
- SRC144-S009: 6. Webhooks to you (optional, recommended) — document-level fallback; queue E14.04
- SRC144-S010: 6A. Reconciliation v2 — snapshots and statement revisions — document-level fallback; queue E14.04
- SRC144-S011: 6A.1 Capture limits and retry behavior (CHG-0008) — document-level fallback; queue E14.04
- SRC144-S012: 7. Callbacks from you (if your model pushes events) — document-level fallback; queue E14.04
- SRC144-S013: 8. Idempotency — the rules that keep money safe — document-level fallback; queue E14.04
- SRC144-S014: 9. Errors — document-level fallback; queue E14.04
- SRC144-S015: 10. Going live — document-level fallback; queue E14.04
- SRC144-S016: 11. Support — document-level fallback; queue E14.04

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

## docs-external/partners/05

[Full source guide](../../reference/source-guides/docs-external-partners-05.md)

- SRC153-S001: Document preamble and metadata — document-level fallback; queue E17.01,U17.01
- SRC153-S002: Lala Pay — Partner Brief for Paydrom / Digitain — document-level fallback; queue E17.01,U17.01
- SRC153-S003: One PSP integration. Every Ethiopian payment rail underneath it. — document-level fallback; queue E17.01,U17.01
- SRC153-S004: 1. Who we are — document-level fallback; queue E17.01,U17.01
- SRC153-S005: 2. What we propose — document-level fallback; queue E17.01,U17.01
- SRC153-S006: 3. What the integration looks like technically — document-level fallback; queue E17.01,U17.01
- SRC153-S007: 4. What we need from Paydrom — document-level fallback; queue E17.01,U17.01
- SRC153-S008: 5. Why this is worth Paydrom's time — document-level fallback; queue E17.01,U17.01
- SRC153-S009: 6. Proposed next steps — document-level fallback; queue E17.01,U17.01

## docs-external/partners/06

[Full source guide](../../reference/source-guides/docs-external-partners-06.md)

- SRC154-S001: Document preamble and metadata — document-level fallback; queue E17.01,U17.01
- SRC154-S002: Lala Pay — Formal Capability Questions to Paydrom — document-level fallback; queue E17.01,U17.01
- SRC154-S003: The written answers that unblock our integration build — document-level fallback; queue E17.01,U17.01
- SRC154-S004: A. PSP onboarding model — document-level fallback; queue E17.01,U17.01
- SRC154-S005: B. Methods under one PSP — document-level fallback; queue E17.01,U17.01
- SRC154-S006: C. Checkout experience — document-level fallback; queue E17.01,U17.01
- SRC154-S007: D. Deposit flow contract — document-level fallback; queue E17.01,U17.01
- SRC154-S008: E. Withdrawal flow contract — document-level fallback; queue E17.01,U17.01
- SRC154-S009: F. Security & operations — document-level fallback; queue E17.01,U17.01
- SRC154-S010: G. Commercial & process — document-level fallback; queue E17.01,U17.01

## implementation/01

[Full source guide](../../reference/source-guides/implementation-01.md)

- SRC080-S001: Document preamble and metadata — document-level fallback; queue E12.05
- SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP — document-level fallback; queue E12.05
- SRC080-S003: Dependency-aware epic sequence from empty repository to production certification — document-level fallback; queue E12.05
- SRC080-S004: 1. Purpose — document-level fallback; queue E12.05
- SRC080-S005: 2. Sequencing principles — document-level fallback; queue E12.05
- SRC080-S006: 3. Epic map (overview) — document-level fallback; queue E12.05
- SRC080-S007: 4. Epics in detail — document-level fallback; queue E12.05
- SRC080-S025: E17 — Real provider adapters & certification [Paydrom-gated] — section-level; queue E17.01,E17.02,E17.03,E17.04
- SRC080-S027: 5. Cross-epic tracks (continuous) — document-level fallback; queue E12.05
- SRC080-S028: 6. Suggested team allocation — document-level fallback; queue E12.05
- SRC080-S029: 7. Open decisions affecting the roadmap — document-level fallback; queue E12.05
- SRC080-S030: 8. Acceptance criteria for this roadmap — document-level fallback; queue E12.05
- SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map — document-level fallback; queue E12.05
- SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007) — document-level fallback; queue E12.05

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

## docs-external/integration/12

[Full source guide](../../reference/source-guides/docs-external-integration-12.md)

- SRC147-S001: Document preamble and metadata — document-level fallback; queue E17.03,U17.02
- SRC147-S002: Lala Pay — Sandbox Guide — document-level fallback; queue E17.03,U17.02
- SRC147-S003: Test data, fault triggers, and how to drive every certification scenario yourself — document-level fallback; queue E17.03,U17.02
- SRC147-S004: 1. Sandbox basics — document-level fallback; queue E17.03,U17.02
- SRC147-S005: 2. Test players — document-level fallback; queue E17.03,U17.02
- SRC147-S006: 3. Fault triggers — the amount convention — document-level fallback; queue E17.03,U17.02
- SRC147-S007: 4. Driving the scripted player and agent — document-level fallback; queue E17.03,U17.02
- SRC147-S008: 5. Testing your callback ingress (callback-model integrations) — document-level fallback; queue E17.03,U17.02
- SRC147-S009: 6. Webhook testing toward you — document-level fallback; queue E17.03,U17.02
- SRC147-S010: 7. Secret rotation drill (A3) — document-level fallback; queue E17.03,U17.02
- SRC147-S011: 8. Rate-limit sandbox (G1) — document-level fallback; queue E17.03,U17.02
- SRC147-S012: 9. Mapping to certification — document-level fallback; queue E17.03,U17.02
- SRC147-S013: 10. Reconciliation v2 scenario controls (required sandbox build) — document-level fallback; queue E17.03,U17.02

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

## docs-external/tenant/07

[Full source guide](../../reference/source-guides/docs-external-tenant-07.md)

- SRC155-S001: Document preamble and metadata — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S002: Lala Pay — Tenant Onboarding Guide — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S003: From signed agreement to first live transaction, step by step — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S004: 1. What you get as a tenant — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S005: 2. Onboarding stages — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S006: Stage 1 — Commercial & compliance (before any configuration) — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S007: Stage 2 — Tenant configuration (Lala Pay + you, ~1 session) — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S008: Stage 3 — Staff onboarding — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S009: Stage 4 — Agent onboarding — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S010: Stage 5 — Integration — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S011: Stage 6 — Controlled go-live — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S012: 3. The rules that surprise new tenants (read twice) — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S013: 4. Ongoing operations rhythm — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S014: 5. Support — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC155-S015: 6. Release-2.0 onboarding checks — document-level fallback; queue E17.04,E18.01,E18.03,U18.01,U18.02,U18.03,U18.04,U18.05

## implementation/06

[Full source guide](../../reference/source-guides/implementation-06.md)

- SRC085-S001: Document preamble and metadata — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S003: The gate between feature-complete and go-live preparation — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S004: 1. Purpose — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S005: 2. Financial integrity **[all BLOCKER]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S006: 3. State machines & business rules — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S007: 4. Security **[items 1–5 BLOCKER]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S008: 5. Infrastructure & operations — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S009: 6. Performance & capacity — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S010: 7. Data & configuration readiness — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S011: 8. Provider & integration readiness — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S012: 9. Documentation & decision hygiene — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S013: 10. Exit — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S014: 11. Open decisions — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S015: 12. Dependencies / implementation notes — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]** — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
- SRC085-S017: Capture and documentation follow-up gates (CHG-0008) — document-level fallback; queue E15.05,E17.04,E18.01,E18.02,U16.05,U18.01,U18.02,U18.03,U18.04,U18.05
