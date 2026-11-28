# U16 source list — UI hardening and full-surface acceptance

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Every source section below belongs to this stage review queue. Full source text is available in the linked guide; classify applicability at substage level before acceptance.

## frontend/01

[Full source guide](../../reference/source-guides/frontend-01.md)

- SRC070-S001: Document preamble and metadata
- SRC070-S002: FRONTEND 01 — FRONTEND ARCHITECTURE
- SRC070-S003: Application boundaries, bundle strategy, shared packages, and cross-cutting frontend rules
- SRC070-S004: 1. Purpose
- SRC070-S005: 2. Applications & boundary decision (normative)
- SRC070-S006: 3. Deployment boundaries
- SRC070-S007: 4. Cross-cutting rules (normative for all four apps)
- SRC070-S008: 5. Component architecture baseline (per app; detail in each UX doc)
- SRC070-S009: 6. Testing strategy (frontend-wide)
- SRC070-S010: 7. Acceptance criteria
- SRC070-S011: 8. Dependencies / implementation notes

## frontend/06

[Full source guide](../../reference/source-guides/frontend-06.md)

- SRC075-S001: Document preamble and metadata
- SRC075-S002: FRONTEND 06 — REALTIME UI AND NOTIFICATIONS
- SRC075-S003: Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX
- SRC075-S004: 1. Purpose
- SRC075-S005: 2. Connection states (normative display)
- SRC075-S006: 3. Event handling (normative client model)
- SRC075-S007: 4. Manual Refresh (normative UX contract)
- SRC075-S008: 5. Multi-tab / multi-device (normative)
- SRC075-S009: 6. Degraded modes
- SRC075-S010: 7. Notification UX
- SRC075-S011: 8. Failure modes
- SRC075-S012: 9. Tests / acceptance criteria
- SRC075-S013: 10. Dependencies / implementation notes
- SRC075-S014: 11. Transfer, debt-case and statement updates (CHG-0007)

## frontend/07

[Full source guide](../../reference/source-guides/frontend-07.md)

- SRC076-S001: Document preamble and metadata
- SRC076-S002: FRONTEND 07 — PWA / MOBILE BEHAVIOR
- SRC076-S003: The agent portal as an installable PWA: caching boundaries, offline posture, app-switching, and platform quirks
- SRC076-S004: 1. Purpose
- SRC076-S005: 2. Scope decision (normative)
- SRC076-S006: 3. Service-worker caching boundary (normative)
- SRC076-S007: 4. Install & manifest
- SRC076-S008: 5. Offline posture (normative)
- SRC076-S009: 6. App/bank-switching behavior
- SRC076-S010: 7. Platform quirks register
- SRC076-S011: 8. Update strategy (normative)
- SRC076-S012: 9. Tests / acceptance criteria
- SRC076-S013: 10. Dependencies

## frontend/08

[Full source guide](../../reference/source-guides/frontend-08.md)

- SRC077-S001: Document preamble and metadata
- SRC077-S002: FRONTEND 08 — FRONTEND STATE MANAGEMENT
- SRC077-S003: State taxonomy, server-state discipline, version plumbing, and the idempotency-key lifecycle
- SRC077-S004: 1. Purpose
- SRC077-S005: 2. State taxonomy (normative)
- SRC077-S006: 3. Server-state cache rules
- SRC077-S007: 4. Version plumbing (normative)
- SRC077-S008: 5. Idempotency-key lifecycle (normative)
- SRC077-S009: 6. Mutation UX states
- SRC077-S010: 7. Persistence & hygiene
- SRC077-S011: 8. Tests / acceptance criteria
- SRC077-S012: 9. Dependencies / implementation notes
- SRC077-S013: 10. Immutable artifact and financial-preview caches (CHG-0007)

## frontend/09

[Full source guide](../../reference/source-guides/frontend-09.md)

- SRC078-S001: Document preamble and metadata
- SRC078-S002: FRONTEND 09 — FRONTEND SECURITY
- SRC078-S003: Client-side security posture: XSS, CSP, tokens, CSRF, clickjacking, storage, dangerous confirmations, supply chain
- SRC078-S004: 1. Purpose
- SRC078-S005: 2. XSS & output handling (normative)
- SRC078-S006: 3. CSP per app (normative split)
- SRC078-S007: 4. Tokens, sessions, CSRF
- SRC078-S008: 5. Clickjacking & UI redressing
- SRC078-S009: 6. Dangerous-action confirmation pattern (normative)
- SRC078-S010: 7. Data-at-rest & leakage hygiene
- SRC078-S011: 8. Supply chain (frontend-specific)
- SRC078-S012: 9. Tests / acceptance criteria
- SRC078-S013: 10. Dependencies

## frontend/10

[Full source guide](../../reference/source-guides/frontend-10.md)

- SRC079-S001: Document preamble and metadata
- SRC079-S002: FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS
- SRC079-S003: Baseline a11y and responsive rules baked into the design system
- SRC079-S004: 1. Purpose
- SRC079-S005: 2. Keyboard & focus (normative)
- SRC079-S006: 3. Semantics & ARIA
- SRC079-S007: 4. Forms & errors
- SRC079-S008: 5. Contrast, color, motion
- SRC079-S009: 6. Touch & mobile ergonomics
- SRC079-S010: 7. Responsive strategy (normative)
- SRC079-S011: 8. Localization interplay
- SRC079-S012: 9. Tests / acceptance criteria
- SRC079-S013: 10. Dependencies
- SRC079-S014: 11. New financial surfaces (CHG-0007)

## qa/09

[Full source guide](../../reference/source-guides/qa-09.md)

- SRC119-S001: Document preamble and metadata
- SRC119-S002: QA 09 — SECURITY TESTS
- SRC119-S003: The automated security suite: authz matrices, injection/XSS/CSRF/replay, isolation, and leakage
- SRC119-S004: 1. Scope
- SRC119-S005: 2. Suite (by catalog class)
- SRC119-S006: 3. Gating
- SRC119-S007: 4. Acceptance criteria
- SRC119-S008: 5. Dependencies
- SRC119-S009: Addendum (CHG-0005) — release 1.5.0 obligations
- SRC119-S010: Release 2.0 conformance obligations (CHG-0007)

## qa/10

[Full source guide](../../reference/source-guides/qa-10.md)

- SRC120-S001: Document preamble and metadata
- SRC120-S002: QA 10 — FRONTEND E2E TESTS
- SRC120-S003: Golden journeys across the full stack: player → agent → provider, with realtime and resume
- SRC120-S004: 1. Method
- SRC120-S005: 2. Golden journeys (the release-gating set)
- SRC120-S006: 3. Accessibility E2E (keyboard-only)
- SRC120-S007: 4. Standards
- SRC120-S008: 5. Acceptance criteria
- SRC120-S009: 6. Dependencies
- SRC120-S010: Addendum (CHG-0005) — release 1.5.0 journeys
- SRC120-S011: Release 2.0 conformance obligations (CHG-0007)

## qa/11

[Full source guide](../../reference/source-guides/qa-11.md)

- SRC121-S001: Document preamble and metadata
- SRC121-S002: QA 11 — LOAD / PERFORMANCE TESTS
- SRC121-S003: Per-tier load suites — with correctness asserted under load, not just latency
- SRC121-S004: 1. The rule that separates this from a benchmark (normative)
- SRC121-S005: 2. Scenario inventory (per tier target, `infrastructure/10 §2`)
- SRC121-S006: 3. Method & data
- SRC121-S007: 4. Acceptance criteria
- SRC121-S008: 5. Dependencies
- SRC121-S009: Addendum (CHG-0005) — parameterization
- SRC121-S010: Release 2.0 conformance obligations (CHG-0007)
- SRC121-S011: 6. Bounded capture qualification (CHG-0008; RW-001)

## qa/12

[Full source guide](../../reference/source-guides/qa-12.md)

- SRC122-S001: Document preamble and metadata
- SRC122-S002: QA 12 — CHAOS / FAILURE TESTS
- SRC122-S003: Dependency-loss and crash injection with defined safe outcomes
- SRC122-S004: 1. Method
- SRC122-S005: 2. Failure inventory → expected safe outcome (master prompt §42)
- SRC122-S006: 3. DR-scale scenario
- SRC122-S007: 4. Standards & gating
- SRC122-S008: 5. Acceptance criteria
- SRC122-S009: 6. Dependencies
- SRC122-S010: Release 2.0 conformance obligations (CHG-0007)

## security/10

[Full source guide](../../reference/source-guides/security-10.md)

- SRC132-S001: Document preamble and metadata
- SRC132-S002: SECURITY 10 — SECURITY TESTING & PENTEST
- SRC132-S003: The testing program: tool mapping, business-logic focus, and custom financial-race harnesses
- SRC132-S004: 1. Philosophy
- SRC132-S005: 2. Tool → authorized test-case mapping
- SRC132-S006: 3. Custom race/business-logic harness suite (normative — the differentiator)
- SRC132-S007: 4. Program cadence
- SRC132-S008: 5. Finding management
- SRC132-S009: 6. Acceptance criteria
- SRC132-S010: 7. Dependencies

## security/07

[Full source guide](../../reference/source-guides/security-07.md)

- SRC129-S001: Document preamble and metadata
- SRC129-S002: SECURITY 07 — IFRAME / BROWSER SECURITY
- SRC129-S003: The embedded-checkout threat deep-dive: hostile parents, hostile networks, hostile browsers
- SRC129-S004: 1. Threat frame
- SRC129-S005: 2. Threat → containment analysis
- SRC129-S006: 3. Hardening inventory (this surface's specific set)
- SRC129-S007: 4. Tests / acceptance criteria
- SRC129-S008: 5. Dependencies

## security/08

[Full source guide](../../reference/source-guides/security-08.md)

- SRC130-S001: Document preamble and metadata
- SRC130-S002: SECURITY 08 — FILE AND PII SECURITY
- SRC130-S003: Data classification, the PII vault, crypto-erasure, and file-handling security
- SRC130-S004: 1. Classification scheme (normative)
- SRC130-S005: 2. C3 handling rules (normative)
- SRC130-S006: 3. Retention interplay
- SRC130-S007: 4. Exposure-minimization review (standing rule)
- SRC130-S008: 5. Tests / acceptance criteria
- SRC130-S009: 6. Dependencies

## security/09

[Full source guide](../../reference/source-guides/security-09.md)

- SRC131-S001: Document preamble and metadata
- SRC131-S002: SECURITY 09 — SECRETS & KEY MANAGEMENT
- SRC131-S003: The C4 tier: secret inventory, KMS model, rotation, and access
- SRC131-S004: 1. The refs-only axiom (normative)
- SRC131-S005: 2. Secret inventory (normative registry)
- SRC131-S006: 3. Access model
- SRC131-S007: 4. Rotation discipline
- SRC131-S008: 5. Tests / acceptance criteria
- SRC131-S009: 6. Dependencies

## backend/09

[Full source guide](../../reference/source-guides/backend-09.md)

- SRC025-S001: Document preamble and metadata
- SRC025-S002: BACKEND 09 — FILE STORAGE
- SRC025-S003: Private object storage: proof uploads, branding assets, exports — key layout, upload/read flows, scanning, signed access, retention, crypto-erasure interplay
- SRC025-S004: 1. Purpose
- SRC025-S005: 2. Scope / Non-goals
- SRC025-S006: 3. File classes
- SRC025-S007: 4. Key layout (normative)
- SRC025-S008: 5. Upload flow
- SRC025-S009: 6. Read flow
- SRC025-S010: 7. Retention, lifecycle, and erasure
- SRC025-S011: 8. Hygiene & failure modes
- SRC025-S012: 9. Authorization summary
- SRC025-S013: 10. Observability
- SRC025-S014: 11. Tests / acceptance criteria
- SRC025-S015: 12. Open decisions
- SRC025-S016: 13. Dependencies / implementation notes
- SRC025-S017: 14. Retained artifacts and evidence bindings

## infrastructure/12

[Full source guide](../../reference/source-guides/infrastructure-12.md)

- SRC099-S001: Document preamble and metadata
- SRC099-S002: INFRASTRUCTURE 12 — SCALE TARGETS
- SRC099-S003: The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against
- SRC099-S004: 1. Purpose
- SRC099-S005: 2. Derivation model
- SRC099-S006: 3. Launch envelope (interim)
- SRC099-S007: 4. M12 envelope (interim)
- SRC099-S008: 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`)
- SRC099-S009: 6. Hot-path implications this envelope settles
- SRC099-S010: 7. Tests / acceptance criteria
- SRC099-S011: 8. Open decisions
- SRC099-S012: 9. Dependencies
- SRC099-S013: 10. New-workload qualification
- SRC099-S014: 11. Bounded statement-capture budgets (CHG-0008; RW-001)

## implementation/05

[Full source guide](../../reference/source-guides/implementation-05.md)

- SRC084-S001: Document preamble and metadata
- SRC084-S002: IMPLEMENTATION 05 — DEFINITION OF DONE
- SRC084-S003: Per-artifact-type completion bars; nothing ships on "works on my machine"
- SRC084-S004: 1. Purpose
- SRC084-S005: 2. Universal baseline (applies to every type below)
- SRC084-S006: 3. Backend feature DoD
- SRC084-S007: 4. Financial feature DoD (superset of §3)
- SRC084-S008: 5. Database migration DoD
- SRC084-S009: 6. API endpoint DoD
- SRC084-S010: 7. Provider adapter DoD
- SRC084-S011: 8. Queue job / worker DoD
- SRC084-S012: 9. Realtime event DoD
- SRC084-S013: 10. Report DoD
- SRC084-S014: 11. Fraud rule DoD
- SRC084-S015: 12. Security feature DoD
- SRC084-S016: 13. Frontend feature DoD
- SRC084-S017: 14. Acceptance criteria for this document
- SRC084-S018: 15. Open decisions
- SRC084-S019: 16. Dependencies / implementation notes
- SRC084-S020: 17. Release-2.0 feature completion bars (CHG-0007)
- SRC084-S021: 18. Review-follow-up evidence (CHG-0008)

## implementation/06

[Full source guide](../../reference/source-guides/implementation-06.md)

- SRC085-S001: Document preamble and metadata
- SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST
- SRC085-S003: The gate between feature-complete and go-live preparation
- SRC085-S004: 1. Purpose
- SRC085-S005: 2. Financial integrity **[all BLOCKER]**
- SRC085-S006: 3. State machines & business rules
- SRC085-S007: 4. Security **[items 1–5 BLOCKER]**
- SRC085-S008: 5. Infrastructure & operations
- SRC085-S009: 6. Performance & capacity
- SRC085-S010: 7. Data & configuration readiness
- SRC085-S011: 8. Provider & integration readiness
- SRC085-S012: 9. Documentation & decision hygiene
- SRC085-S013: 10. Exit
- SRC085-S014: 11. Open decisions
- SRC085-S015: 12. Dependencies / implementation notes
- SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]**
- SRC085-S017: Capture and documentation follow-up gates (CHG-0008)
