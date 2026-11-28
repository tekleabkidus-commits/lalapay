# Source guide — frontend/01

Baseline version: **1.0.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md](../baseline-2.1.0/docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md). SHA-256: `dc1fcec44f9d36a6fd2d7b7fb1b8625e9aa0d82af2203996edac001fef1b0489`.

Primary planning allocation: [U0](../../ui/U00/README.md). Consuming work packages: [E2.06](../../engineering/E02/E2.06/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U16.01](../../ui/U16/U16.01/README.md), [U16.02](../../ui/U16/U16.02/README.md), [U16.03](../../ui/U16/U16.03/README.md), [U16.04](../../ui/U16/U16.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC070-S001: Document preamble and metadata](#src070-s001)
- [SRC070-S002: FRONTEND 01 — FRONTEND ARCHITECTURE](#src070-s002)
- [SRC070-S003: Application boundaries, bundle strategy, shared packages, and cross-cutting frontend rules](#src070-s003)
- [SRC070-S004: 1. Purpose](#src070-s004)
- [SRC070-S005: 2. Applications & boundary decision (normative)](#src070-s005)
- [SRC070-S006: 3. Deployment boundaries](#src070-s006)
- [SRC070-S007: 4. Cross-cutting rules (normative for all four apps)](#src070-s007)
- [SRC070-S008: 5. Component architecture baseline (per app; detail in each UX doc)](#src070-s008)
- [SRC070-S009: 6. Testing strategy (frontend-wide)](#src070-s009)
- [SRC070-S010: 7. Acceptance criteria](#src070-s010)
- [SRC070-S011: 8. Dependencies / implementation notes](#src070-s011)

<a id="src070-s001"></a>

## SRC070-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/01
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.0.0
---


---

<a id="src070-s002"></a>

## SRC070-S002 — FRONTEND 01 — FRONTEND ARCHITECTURE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 01 — FRONTEND ARCHITECTURE

---

<a id="src070-s003"></a>

## SRC070-S003 — Application boundaries, bundle strategy, shared packages, and cross-cutting frontend rules

Original source lines 11–17. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Application boundaries, bundle strategy, shared packages, and cross-cutting frontend rules

**Classification:** NORMATIVE for boundaries, bundle/auth/deployment decisions, and cross-cutting rules. Per-app UX: `frontend/02–05`. Realtime client: `frontend/06`. State: `frontend/08`. Security: `frontend/09`.
**Source requirements:** Spec §11A, §28 (iframe), §37A.6–7; master prompt §7.1–7.2; `backend/02 §6` surfaces.

---


---

<a id="src070-s004"></a>

## SRC070-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Fix how many frontend applications exist, how they share code, where their auth/deployment boundaries sit, and the rules every app obeys — so four very different audiences (SaaS staff, tenant staff, agents, players-in-iframes) never leak into each other's bundles or trust models.


---

<a id="src070-s005"></a>

## SRC070-S005 — 2. Applications & boundary decision (normative)

Original source lines 22–39. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Applications & boundary decision (normative)

```text
apps/
  agent-portal/     React+TS, responsive PWA          — auth:agent surface
  backoffice/       React+TS desktop-first responsive — auth:tenant_user surface
  saas-admin/       React+TS                          — auth:saas_user surface
  iframe-checkout/  React+TS, ultra-light bundle      — session-token surface
packages/
  design-system/    tokens, primitives, composite components, a11y baked in
  api-client/       typed client generated from API contracts (api/03–06),
                    error-catalog types (api/09), money/decimal types
  realtime-client/  connection mgr, envelope types, sync protocol (frontend/06)
  shared-utils/     formatting (money/date/masking), i18n runtime
```

**Decision: four separate applications (separate bundles, separate deployments) in one monorepo with shared packages** — not one app with route boundaries. Rationale: (a) hard auth-model separation — a bundle can only mishandle credentials it contains; the iframe bundle contains no staff/agent auth code at all; (b) blast-radius: a backoffice deploy cannot break player checkout; (c) payload: iframe-checkout must stay small on hostile mobile networks and must not ship dashboard dependencies; (d) CSP/embedding: iframe ships frame-ancestors-driven policy, the other three ship deny-framing (`frontend/09`) — irreconcilable in one app. Shared *packages* (not shared *runtime*) give consistency without coupling.


---

<a id="src070-s006"></a>

## SRC070-S006 — 3. Deployment boundaries

Original source lines 40–43. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Deployment boundaries

Separate build artifacts and hostnames per app (`app.{platform}`, `office.{tenant-domain}`, `admin.{platform}`, `checkout.{platform}` + tenant path/branding); versioned static assets; iframe-checkout versioning is backward-tolerant within a session's lifetime (a session started on vN must complete if vN+1 deploys — asset retention window). Env/config injection at build+runtime per `infrastructure/02`; no secrets in any bundle ever.


---

<a id="src070-s007"></a>

## SRC070-S007 — 4. Cross-cutting rules (normative for all four apps)

Original source lines 44–53. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Cross-cutting rules (normative for all four apps)

1. **No financial truth client-side** (Spec §29.4): amounts, states, eligibility all render server data; client computes nothing money-relevant except display formatting via shared decimal utils (no float math — parity with §30.10).
2. **Versions on every action:** components carry `resource_version`/`assignment_version`/`reason_version` from the last fetch into every mutation (`frontend/08 §5`); 409s auto-refetch (error-envelope `resource_version`, `api/09 §1`).
3. **Idempotency keys** minted per user intent at the interaction layer (`frontend/08 §6`).
4. **Error handling** switches on catalog `code` only; localized copy per code; correlation_id surfaced in support-facing error details.
5. **Masking by default:** unmasked sensitive renders only behind explicit permissioned reveal components (audited server-side).
6. **A11y + responsiveness** per `frontend/10` are design-system-level defaults, not per-app afterthoughts.
7. **i18n** runtime in shared-utils; all copy keyed; tenant language packs.


---

<a id="src070-s008"></a>

## SRC070-S008 — 5. Component architecture baseline (per app; detail in each UX doc)

Original source lines 54–57. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Component architecture baseline (per app; detail in each UX doc)

Design-system primitives (buttons, inputs, badges, dialogs incl. dangerous-action confirm pattern, drawers, toasts) → composite components (data tables with server pagination/filter/sort, entity cards, status badges bound to the state-machine constant maps, timeline, notification center, filter bars, empty/loading/error/skeleton states, permission-gated wrappers) → app pages. Tables virtualize beyond threshold; permission-gated wrappers hide-or-disable per UX policy with server as truth regardless.


---

<a id="src070-s009"></a>

## SRC070-S009 — 6. Testing strategy (frontend-wide)

Original source lines 58–61. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Testing strategy (frontend-wide)

Design-system: visual regression + a11y automation. Apps: component tests for state-machine renders (every status → correct badge/actions from the constants map), contract-mock integration tests against api-client types, E2E per `qa/10` critical journeys, error-code handling matrix (every catalog code has a rendering).


---

<a id="src070-s010"></a>

## SRC070-S010 — 7. Acceptance criteria

Original source lines 62–65. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Acceptance criteria

Four bundles build/deploy independently; iframe bundle size budget enforced in CI; no cross-app imports (lint); error-code and event-type maps generated from backend constants (drift fails CI); a11y automation green at design-system level.


---

<a id="src070-s011"></a>

## SRC070-S011 — 8. Dependencies / implementation notes

Original source lines 66–68. Mapping: document-level fallback. Review queue: E2.06, U0.01, U0.02, U0.03, U0.04, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies / implementation notes

`api/03–06/09`, `domains/17`, `frontend/06/08/09/10`, `infrastructure/02/11`. Monorepo tooling: workspace-based (pnpm workspaces or equivalent); generated api-client is the single API access path (raw fetch outside it is lint-banned).
