# Source guide — implementation/01

Baseline version: **1.3.0**. Classification: **EXPLANATORY**.

Unmodified source: [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md). SHA-256: `cce927a3886121f00d99c6c9629119ca9d3cb86f2e6abbbd4237009cbcaef6d3`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E12.05](../../engineering/E12/E12.05/README.md), [E0.01](../../engineering/E00/E0.01/README.md), [E0.02](../../engineering/E00/E0.02/README.md), [E0.03](../../engineering/E00/E0.03/README.md), [E0.04](../../engineering/E00/E0.04/README.md), [E0.05](../../engineering/E00/E0.05/README.md), [E0.06](../../engineering/E00/E0.06/README.md), [E1.01](../../engineering/E01/E1.01/README.md), [E1.02](../../engineering/E01/E1.02/README.md), [E1.03](../../engineering/E01/E1.03/README.md), [E1.04](../../engineering/E01/E1.04/README.md), [E1.05](../../engineering/E01/E1.05/README.md), [E1.06](../../engineering/E01/E1.06/README.md), [E2.01](../../engineering/E02/E2.01/README.md), [E2.02](../../engineering/E02/E2.02/README.md), [E2.03](../../engineering/E02/E2.03/README.md), [E2.04](../../engineering/E02/E2.04/README.md), [E2.05](../../engineering/E02/E2.05/README.md), [E2.06](../../engineering/E02/E2.06/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E3.01](../../engineering/E03/E3.01/README.md), [E3.02](../../engineering/E03/E3.02/README.md), [E3.03](../../engineering/E03/E3.03/README.md), [E3.04](../../engineering/E03/E3.04/README.md), [E3.05](../../engineering/E03/E3.05/README.md), [E3.06](../../engineering/E03/E3.06/README.md), [E3.07](../../engineering/E03/E3.07/README.md), [E3.08](../../engineering/E03/E3.08/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E4.01](../../engineering/E04/E4.01/README.md), [E4.02](../../engineering/E04/E4.02/README.md), [E4.03](../../engineering/E04/E4.03/README.md), [E4.04](../../engineering/E04/E4.04/README.md), [E4.05](../../engineering/E04/E4.05/README.md), [E4.06](../../engineering/E04/E4.06/README.md), [E5.01](../../engineering/E05/E5.01/README.md), [E5.02](../../engineering/E05/E5.02/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E5.04](../../engineering/E05/E5.04/README.md), [E5.05](../../engineering/E05/E5.05/README.md), [E5.06](../../engineering/E05/E5.06/README.md), [E5.07](../../engineering/E05/E5.07/README.md), [E6.01](../../engineering/E06/E6.01/README.md), [E6.02](../../engineering/E06/E6.02/README.md), [E6.03](../../engineering/E06/E6.03/README.md), [E6.04](../../engineering/E06/E6.04/README.md), [E6.05](../../engineering/E06/E6.05/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E6.08](../../engineering/E06/E6.08/README.md), [E7.01](../../engineering/E07/E7.01/README.md), [E7.02](../../engineering/E07/E7.02/README.md), [E7.03](../../engineering/E07/E7.03/README.md), [E7.04](../../engineering/E07/E7.04/README.md), [E7.05](../../engineering/E07/E7.05/README.md), [E7.06](../../engineering/E07/E7.06/README.md), [E7.07](../../engineering/E07/E7.07/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E7.09](../../engineering/E07/E7.09/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E8.01](../../engineering/E08/E8.01/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [E8.03](../../engineering/E08/E8.03/README.md), [E8.04](../../engineering/E08/E8.04/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E8.08](../../engineering/E08/E8.08/README.md), [E8.09](../../engineering/E08/E8.09/README.md), [E9.01](../../engineering/E09/E9.01/README.md), [E9.02](../../engineering/E09/E9.02/README.md), [E9.03](../../engineering/E09/E9.03/README.md), [E9.04](../../engineering/E09/E9.04/README.md), [E9.05](../../engineering/E09/E9.05/README.md), [E9.06](../../engineering/E09/E9.06/README.md), [E10.01](../../engineering/E10/E10.01/README.md), [E10.02](../../engineering/E10/E10.02/README.md), [E10.03](../../engineering/E10/E10.03/README.md), [E10.04](../../engineering/E10/E10.04/README.md), [E10.05](../../engineering/E10/E10.05/README.md), [E10.06](../../engineering/E10/E10.06/README.md), [E11.01](../../engineering/E11/E11.01/README.md), [E11.02](../../engineering/E11/E11.02/README.md), [E11.03](../../engineering/E11/E11.03/README.md), [E11.04](../../engineering/E11/E11.04/README.md), [E11.05](../../engineering/E11/E11.05/README.md), [E11.06](../../engineering/E11/E11.06/README.md), [E11.07](../../engineering/E11/E11.07/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E12.02](../../engineering/E12/E12.02/README.md), [E12.03](../../engineering/E12/E12.03/README.md), [E12.04](../../engineering/E12/E12.04/README.md), [E12.06](../../engineering/E12/E12.06/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [E13.02](../../engineering/E13/E13.02/README.md), [E13.03](../../engineering/E13/E13.03/README.md), [E13.04](../../engineering/E13/E13.04/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E14.03](../../engineering/E14/E14.03/README.md), [E14.04](../../engineering/E14/E14.04/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [E14.06](../../engineering/E14/E14.06/README.md), [E14.07](../../engineering/E14/E14.07/README.md), [E15.01](../../engineering/E15/E15.01/README.md), [E15.02](../../engineering/E15/E15.02/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [E15.04](../../engineering/E15/E15.04/README.md), [E15.05](../../engineering/E15/E15.05/README.md), [E16.01](../../engineering/E16/E16.01/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [E16.03](../../engineering/E16/E16.03/README.md), [E16.04](../../engineering/E16/E16.04/README.md), [E16.05](../../engineering/E16/E16.05/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [E17.01](../../engineering/E17/E17.01/README.md), [E17.02](../../engineering/E17/E17.02/README.md), [E17.03](../../engineering/E17/E17.03/README.md), [E17.04](../../engineering/E17/E17.04/README.md), [E18.01](../../engineering/E18/E18.01/README.md), [E18.02](../../engineering/E18/E18.02/README.md), [E18.03](../../engineering/E18/E18.03/README.md), [E18.04](../../engineering/E18/E18.04/README.md), [E18.05](../../engineering/E18/E18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC080-S001: Document preamble and metadata](#src080-s001)
- [SRC080-S002: IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP](#src080-s002)
- [SRC080-S003: Dependency-aware epic sequence from empty repository to production certification](#src080-s003)
- [SRC080-S004: 1. Purpose](#src080-s004)
- [SRC080-S005: 2. Sequencing principles](#src080-s005)
- [SRC080-S006: 3. Epic map (overview)](#src080-s006)
- [SRC080-S007: 4. Epics in detail](#src080-s007)
- [SRC080-S008: E0 — Foundation & CI skeleton](#src080-s008)
- [SRC080-S009: E1 — Tenancy & TenantContext](#src080-s009)
- [SRC080-S010: E2 — Identity, IAM/RBAC, dual approval](#src080-s010)
- [SRC080-S011: E3 — Digital Float Ledger core](#src080-s011)
- [SRC080-S012: E4 — Agents, hierarchy, payment accounts](#src080-s012)
- [SRC080-S013: E5 — Provider abstraction, FakeProvider, idempotency & journal](#src080-s013)
- [SRC080-S014: E6 — Deposits](#src080-s014)
- [SRC080-S015: E7 — Withdrawals](#src080-s015)
- [SRC080-S016: E8 — Manual Deposits](#src080-s016)
- [SRC080-S017: E9 — Iframe checkout](#src080-s017)
- [SRC080-S018: E10 — Routing & Presence](#src080-s018)
- [SRC080-S019: E11 — Realtime, notifications, Manual Refresh, Telegram](#src080-s019)
- [SRC080-S020: E12 — Ranking](#src080-s020)
- [SRC080-S021: E13 — Fraud & Risk Center](#src080-s021)
- [SRC080-S022: E14 — Reporting, Support Lookup, Closing](#src080-s022)
- [SRC080-S023: E15 — Reconciliation, Health Center, Emergency Controls](#src080-s023)
- [SRC080-S024: E16 — Hardening](#src080-s024)
- [SRC080-S025: E17 — Real provider adapters & certification [Paydrom-gated]](#src080-s025)
- [SRC080-S026: E18 — Production readiness & go-live](#src080-s026)
- [SRC080-S027: 5. Cross-epic tracks (continuous)](#src080-s027)
- [SRC080-S028: 6. Suggested team allocation](#src080-s028)
- [SRC080-S029: 7. Open decisions affecting the roadmap](#src080-s029)
- [SRC080-S030: 8. Acceptance criteria for this roadmap](#src080-s030)
- [SRC080-S031: Addendum (CHG-0005) — release 1.5.0 absorption map](#src080-s031)
- [SRC080-S032: Release-2.0 absorption and enablement sequence (CHG-0007)](#src080-s032)
- [SRC080-S033: Release-2.1 review follow-up (CHG-0008)](#src080-s033)

<a id="src080-s001"></a>

## SRC080-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/01
doc_version: 1.3.0
status: EXPLANATORY
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---


---

<a id="src080-s002"></a>

## SRC080-S002 — IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP

Original source lines 10–10. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 01 — IMPLEMENTATION ROADMAP

---

<a id="src080-s003"></a>

## SRC080-S003 — Dependency-aware epic sequence from empty repository to production certification

Original source lines 11–18. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Dependency-aware epic sequence from empty repository to production certification

**Classification:** EXPLANATORY (sequencing guidance). The *content* of each epic is bound by the normative documents it cites; the *order* may be adjusted by engineering leadership provided the dependency edges in `implementation/02-MODULE-DEPENDENCY-MAP.md` are never violated.
**Source requirements:** Spec §42 (delivery phases), §43–§44 (DoD), §46 (invariants), §50.1 (open decisions that gate epics); master prompt §45.
**Depends on:** every normative document; especially `backend/04`, `database/02–03`, `database/11`.

---


---

<a id="src080-s004"></a>

## SRC080-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Break Spec §42's four phases into concrete, dependency-ordered epics. For each epic: what it depends on, the backend/frontend/schema/security work, the QA and observability exit bar, and acceptance criteria. Teams may parallelize anywhere the dependency edges permit.


---

<a id="src080-s005"></a>

## SRC080-S005 — 2. Sequencing principles

Original source lines 23–31. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Sequencing principles

1. **Financial core first** (Spec §42): nothing routes, renders, or notifies until the ledger, invariants, and transaction patterns are provably safe.
2. **Schema before service, service before surface.** Every epic lands its EXPAND migrations (`database/11`) before code that writes the new shapes.
3. **Fakes before adapters.** A deterministic in-repo FakeProvider implementing the full capability matrix (`domains/19`) unblocks Deposits/Withdrawals epics long before any real adapter exists.
4. **Invariant tests ship inside the epic that creates the invariant**, not in a later hardening phase (`qa/05`). A financial epic without its property/concurrency tests is not done (Spec §43).
5. **Open business decisions never block scaffolding.** Where an ODR item gates behavior (e.g., ODR: resolve-on-behalf caps), the epic ships the mechanism with the conservative default and a config point, labelled `OPEN BUSINESS DECISION`.
6. **Paydrom-gated work is fenced.** Anything on the "requires Paydrom confirmation" list (Spec §27.2–27.3) is a separate epic that cannot start implementation, only interface stubs.


---

<a id="src080-s006"></a>

## SRC080-S006 — 3. Epic map (overview)

Original source lines 32–57. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Epic map (overview)

```text
E0  Foundation & CI skeleton
E1  Tenancy & TenantContext
E2  Identity, IAM/RBAC, dual approval
E3  Digital Float Ledger core (+ PendingReversal)
E4  Agents, hierarchy, payment accounts
E5  Provider abstraction + FakeProvider + idempotency/journal
E6  Deposits (normal + customized + expiry + resolve-on-behalf)
E7  Withdrawals (holds, redirect, PAYOUT_CLAIMED, FROZEN_FOR_REVIEW, reason engine)
E8  Manual Deposits
E9  Iframe checkout sessions + iframe API + checkout UX
E10 Routing & Presence
E11 Realtime, in-app notifications, Manual Refresh, Telegram
E12 Ranking
E13 Fraud & Risk Center
E14 Reporting & Support Lookup & Closing
E15 Reconciliation & Health Center & Emergency Controls
E16 Hardening: security testing, chaos, load
E17 Real provider adapter(s) & certification   [partially Paydrom-gated]
E18 Production readiness & go-live             (implementation/06–07)
```

Parallelization guide: E4 can start once E1–E2 land; E5 is independent of E3–E4 except for TenantContext; E9 frontend work can begin against api/06 contracts once E6 stabilizes; E10–E12 are backend-parallel after E6/E7; E13–E14 are read-side and parallel after their sources exist.


---

<a id="src080-s007"></a>

## SRC080-S007 — 4. Epics in detail

Original source lines 58–61. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Epics in detail

Template per epic: **Depends on · Backend · Frontend · Schema · Security · QA exit bar · Observability · Acceptance.** Cited documents are normative for content.


---

<a id="src080-s008"></a>

## SRC080-S008 — E0 — Foundation & CI skeleton

Original source lines 62–71. Mapping: section-level. Review queue: E0.01, E0.02, E0.03, E0.04, E0.05, E0.06. Basis: The actual source epic describes Foundation, documentation baseline and delivery pipeline; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E0 — Foundation & CI skeleton

- **Depends on:** nothing.
- **Backend:** Laravel project per `backend/02` layout; module registration; config discipline (no `env()` outside config); base Form Request/Policy/DTO patterns; error envelope (`api/09` shape); correlation-ID middleware.
- **Schema:** empty baseline + migration pipeline enforcing `database/11` (EXPAND lint: no float money columns, no native ENUM state machines, no destructive ops on financial tables); `app_rw`/`app_migrate`/`app_ro` roles (`database/02 §9`).
- **Security:** secret handling via platform secret store (`security/09`); SAST/dependency/secret scanning wired per `security/12` pipeline.
- **QA exit bar:** CI runs unit+integration lanes green on a hello-module; migration-lint tests reject seeded violations.
- **Observability:** structured JSON logging with tenant/correlation fields; metrics endpoint scaffold (`infrastructure/08`).
- **Acceptance:** a trivial vertical slice (health endpoint) deploys to a non-production Laravel Cloud environment through the full pipeline.


---

<a id="src080-s009"></a>

## SRC080-S009 — E1 — Tenancy & TenantContext

Original source lines 72–80. Mapping: section-level. Review queue: E1.01, E1.02, E1.03, E1.04, E1.05, E1.06. Basis: The actual source epic describes Tenancy, historical settings and feature-gate infrastructure; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E1 — Tenancy & TenantContext

- **Depends on:** E0.
- **Backend:** `Tenancy` module; TenantContext binding for HTTP/queue/scheduler/CLI per `backend/07`; missing-context-throws enforced; SaaSContext escape hatch with audit + code-owner gate.
- **Schema:** `tenants`, branding, settings(+history), payment-method catalog + tenant methods (`database/02 §5.1, §6`).
- **Security:** tenant derivation from credential only (Spec §37.2); cross-tenant uniform-404 behavior (Spec §37A.21) in the base resource layer.
- **QA exit bar:** `qa/07` foundation tests: unscoped-query-throws, cross-tenant composite-FK rejection, foreign-tenant-ID vs nonexistent-ID indistinguishability.
- **Acceptance:** two seeded tenants cannot observe each other through any scaffolded endpoint; settings history rows appear on every change.


---

<a id="src080-s010"></a>

## SRC080-S010 — E2 — Identity, IAM/RBAC, dual approval

Original source lines 81–89. Mapping: section-level. Review queue: E2.01, E2.02, E2.03, E2.04, E2.05, E2.06, E2.07. Basis: The actual source epic describes Identity, permissions, approvals and secure evidence; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E2 — Identity, IAM/RBAC, dual approval

- **Depends on:** E1.
- **Backend:** `Identity` + `Authorization` modules; effective-permission resolver (boundary → role → override, deny wins) with cache + invalidation per `security/03`; MFA enrollment + step-up re-auth events; `dual_approval_requests` mechanism generic from day one (payload-hash approval, EXECUTED marking in the executing transaction, `database/02 §5.13`).
- **Frontend:** login/MFA for all three staff surfaces; permission-gated control primitives in the design system (`frontend/01`).
- **Security:** anti-self-escalation rules (Spec §5.5); dangerous-permission list wired to MFA re-auth (`security/03`).
- **QA exit bar:** authorization matrix tests (`qa/09`) for resolver precedence; dual-approval replay tests (one approval cannot execute twice).
- **Acceptance:** a user with role-Allow + override-Deny is denied; grant outside platform boundary is impossible; dual-approval E2E happy path + distinct-approver constraint proven.


---

<a id="src080-s011"></a>

## SRC080-S011 — E3 — Digital Float Ledger core

Original source lines 90–99. Mapping: section-level. Review queue: E3.01, E3.02, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09. Basis: The actual source epic describes Exact Money, immutable float ledger and financial safety primitives; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E3 — Digital Float Ledger core

- **Depends on:** E1 (tenant), E2 (permissions for adjustments). *The heart of the platform.*
- **Backend:** `FloatLedger` module: `ledgerAppend` under canonical lock order (`backend/04 §5`), AVAILABLE computation (`backend/04 §6`), Flows 17–22 (top-up, deduction, commission, adjustments, reversal) and Flow 23 (PendingReversal evaluation inside credit posting); RISK_FROZEN emission on PendingReversal creation (coordination with Agents lands in E4 via event).
- **Schema:** full `database/03` financial core: float accounts, ledger, exposures, holds, pending_reversals, external_transaction_refs; append-only grants + immutability triggers.
- **Security:** `security/05` financial-security controls for the adjustment paths; adjustment permissions + audit.
- **QA exit bar:** `qa/05` property tests green: balance-chain equality by full replay, AVAILABLE ≥ 0, one-finality-effect, one-PendingReversal-per-entry, monotonic sequence; `qa/06` concurrency: parallel adjustments on one account serialize correctly; PendingReversal + credit race.
- **Observability:** ledger write latency, lock-wait metrics, PendingReversal count/age gauges (feeds `operations/10`).
- **Acceptance:** every Spec §46.1–46.2 invariant has a passing automated test; reversal-insufficiency path creates exactly one PendingReversal and freezes.


---

<a id="src080-s012"></a>

## SRC080-S012 — E4 — Agents, hierarchy, payment accounts

Original source lines 100–109. Mapping: section-level. Review queue: E4.01, E4.02, E4.03, E4.04, E4.05, E4.06. Basis: The actual source epic describes Agents, hierarchy and versioned payment accounts; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E4 — Agents, hierarchy, payment accounts

- **Depends on:** E2, E3 (float account provisioning on activation).
- **Backend:** `Agents` (lifecycle + disposition matrix enforcement, `domains/02`), `AgentHierarchy` (cycle prevention under lock, effective-parent snapshots), `AgentPaymentAccounts` (versions, approvals, ceilings under per-agent lock, one-active-per-method).
- **Frontend:** backoffice agent management + account approval queues (`frontend/03`); agent-portal payment-account screens (`frontend/02`).
- **Schema:** `database/02 §5.2, §5.4, §6` agent group.
- **Security:** lifecycle transition permissions; fraud-workflow restriction (only BLOCKED/RISK_FROZEN) enforced structurally in the fraud-facing API.
- **QA exit bar:** disposition-matrix tests (every status × transaction action), account-switch race test (activation vs assignment snapshot), cycle-prevention test.
- **Acceptance:** blocking an agent produces the exact per-state dispositions of Spec §3.6; identifier edits create versions, never rewrites.


---

<a id="src080-s013"></a>

## SRC080-S013 — E5 — Provider abstraction, FakeProvider, idempotency & journal

Original source lines 110–117. Mapping: section-level. Review queue: E5.01, E5.02, E5.03, E5.04, E5.05, E5.06, E5.07. Basis: The actual source epic describes Provider abstraction, FakeProvider, idempotency and durable messaging; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E5 — Provider abstraction, FakeProvider, idempotency & journal

- **Depends on:** E1. Parallel with E3–E4.
- **Backend:** `ProviderIntegrations` (definitions, integrations, capability matrix incl. `withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics`; ProviderOperation journal with AMBIGUOUS semantics; inbox; circuit breaker) per `domains/19`; `Idempotency` module (expiring cache vs permanent intents, `api/08`); outbox publisher workers (`backend/05`).
- **Schema:** provider group + idempotency + inbox + outbox (`database/02 §5.9–5.11, §5.14`).
- **QA exit bar:** `qa/08` contract-test harness runs against FakeProvider in all three withdrawal modes; duplicate-callback and replay tests; timeout ⇒ AMBIGUOUS tests.
- **Acceptance:** FakeProvider certifies against the full Spec §44 checklist; a lost response leaves a recoverable AMBIGUOUS journal row, never a false failure.


---

<a id="src080-s014"></a>

## SRC080-S014 — E6 — Deposits

Original source lines 118–127. Mapping: section-level. Review queue: E6.01, E6.02, E6.03, E6.04, E6.05, E6.06, E6.07, E6.08. Basis: The actual source epic describes Routed deposits, customization, recovery and staff resolution; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E6 — Deposits

- **Depends on:** E3, E4, E5.
- **Backend:** `Deposits` + `CustomizedDeposits`: Flows 1–4 and 6 (`backend/04`), exposure lifecycle, expiry worker (boundary-safe per Spec §39.5), external-reference registry binding, resolve-on-behalf with dual control (Spec §12.13; caps = `OPEN BUSINESS DECISION` config), SLA timers (Spec §12.11).
- **Frontend:** agent-portal deposit queue/details/actions (`frontend/02`); backoffice deposit views + customized report (`frontend/03`).
- **Schema:** deposit group (`database/02 §5.5, §6`).
- **QA exit bar:** `qa/04` full deposit transition matrix (valid + invalid); `qa/06` races: 100-routes-vs-float, expiry-vs-submit, double-confirm, upward-customization AVAILABLE re-check; `qa/05` deposit finality invariants.
- **Observability:** state-dwell histograms, PAYMENT_SUBMITTED aging, RECOVERY_PENDING gauge.
- **Acceptance:** Spec §43 DoD satisfied; no path reassigns an assigned deposit; customized amounts post exactly the confirmed amount.


---

<a id="src080-s015"></a>

## SRC080-S015 — E7 — Withdrawals

Original source lines 128–136. Mapping: section-level. Review queue: E7.01, E7.02, E7.03, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10. Basis: The actual source epic describes Withdrawals, reason engine, payout protection and exceptions; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E7 — Withdrawals

- **Depends on:** E3, E4, E5; E6 patterns reused.
- **Backend:** `Withdrawals` + `WithdrawalReasons`: Flows 7–16; hold orchestration per capability mode; assignment_version CAS; redirect with prior-assignee exclusion and handover context; PAYOUT_CLAIMED lock + payout-reference registry; PROCESSING cancel safety guard (`agent_confirmed_unpaid`); FROZEN_FOR_REVIEW full regime with three dual-controlled exits; reason engine with version handshake (409), protected reasons, snapshots (`domains/10`, `domains/11`).
- **Frontend:** agent withdrawal flow incl. claim UX and reason picker with version tokens; backoffice frozen-review workbench with evidence capture (`frontend/02–03`).
- **Schema:** withdrawal group (`database/02 §5.7–5.8, §6`).
- **QA exit bar:** `qa/04` withdrawal matrix incl. freeze entries/exits; `qa/06` races: redirect-vs-claim, duplicate claim, stale assignment_version, release-after-payout attempted; reason-version 409 tests.
- **Acceptance:** double-payout is impossible by registry + state guards; every freeze exit requires two distinct approvers over the exact payload hash; ranking reads only reason snapshots.


---

<a id="src080-s016"></a>

## SRC080-S016 — E8 — Manual Deposits

Original source lines 137–144. Mapping: section-level. Review queue: E8.01, E8.02, E8.03, E8.04, E8.05, E8.06, E8.07, E8.08, E8.09. Basis: The actual source epic describes Manual deposits, funding requests and direct-child float transfers; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E8 — Manual Deposits

- **Depends on:** E3, E4, E5, E6 registry.
- **Backend:** `ManualDeposits` Flow 5; allowance chain (tenant toggle → permission → agent override); limits; related-deposit linkage; late-payment handling (Spec §39.x family).
- **Frontend:** agent manual-deposit form with hard confirmations (`frontend/02`); backoffice manual-deposit report.
- **QA exit bar:** KPI-exclusion tests (structural: no query path joins manual into main KPIs); duplicate-external-ref tests; float race vs pending exposure (Spec §39.10).
- **Acceptance:** Spec §15.5 exclusion provable by test; feature fully disabled per tenant when toggled off.


---

<a id="src080-s017"></a>

## SRC080-S017 — E9 — Iframe checkout

Original source lines 145–153. Mapping: section-level. Review queue: E9.01, E9.02, E9.03, E9.04, E9.05, E9.06. Basis: The actual source epic describes Secure checkout sessions, iframe APIs and player journeys; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E9 — Iframe checkout

- **Depends on:** E5 (sessions/intents), E6; E7 for withdrawal UX.
- **Backend:** `Iframe` module: server-to-server session creation, session-as-sole-authority guards, postMessage event emission via outbox (`domains/18`, `api/06`).
- **Frontend:** full checkout UX per `frontend/05` (deposit + withdrawal flows, resume, expiry, support links); CSP frame-ancestors per-tenant.
- **Security:** `security/07` complete: origin validation, replay protection, sandbox/production separation, no secrets in URLs.
- **QA exit bar:** `qa/10` iframe E2E matrix (Safari/iOS, third-party-cookie-blocked, reload/resume, forged postMessage rejected); session-expiry tests.
- **Acceptance:** browser parameters can never alter tenant/player/amount context; a hostile parent page observes nothing sensitive and controls nothing financial.


---

<a id="src080-s018"></a>

## SRC080-S018 — E10 — Routing & Presence

Original source lines 154–161. Mapping: section-level. Review queue: E10.01, E10.02, E10.03, E10.04, E10.05, E10.06. Basis: The actual source epic describes Live routing, presence and operational eligibility; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E10 — Routing & Presence

- **Depends on:** E4, E6, E7.
- **Backend:** `Presence` (Redis truth, states, grace, heartbeat timeout, synthetic detection, fail-closed on Redis loss per Spec §39.20) and `Routing` (two-stage eligibility → weighted selection, workload penalty, exhaustion policy, NO_AGENT handling) per `domains/12–13`.
- **Frontend:** presence indicators + manual availability in agent portal; routing config in backoffice.
- **QA exit bar:** `qa/06` routing races (concurrent selection vs float, account switch vs snapshot); presence-flap tests; fail-closed test (Redis down ⇒ no new routing, in-flight unaffected).
- **Acceptance:** eligibility is never overridden by ranking; Redis outage degrades routing only, never financial state.


---

<a id="src080-s019"></a>

## SRC080-S019 — E11 — Realtime, notifications, Manual Refresh, Telegram

Original source lines 162–169. Mapping: section-level. Review queue: E11.01, E11.02, E11.03, E11.04, E11.05, E11.06, E11.07. Basis: The actual source epic describes Realtime synchronization, notifications and tenant Telegram; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E11 — Realtime, notifications, Manual Refresh, Telegram

- **Depends on:** E6, E7 (events exist), E10 (presence transport shared).
- **Backend:** `Realtime` (outbox → publisher → agent-scoped channels, envelope per `domains/17`), `Notifications` (preference hierarchy, critical assignment notifications non-disableable), `Telegram` (linking tokens, numeric IDs, secondary accounts, outage isolation) per `domains/16`.
- **Frontend:** `frontend/06` invalidate-and-refetch model; connection-state UI; Manual Refresh exactly per Spec §11A.4 (authoritative reconciliation, rate-limited, never re-issues commands); multi-tab convergence.
- **QA exit bar:** duplicate/out-of-order event tests; reconnect reconciliation tests; Telegram-outage tests (financial state unchanged, delivery logged).
- **Acceptance:** Spec §11A.9 agent-facing DoD fully satisfied; no realtime payload is ever treated as financial truth.


---

<a id="src080-s020"></a>

## SRC080-S020 — E12 — Ranking

Original source lines 170–177. Mapping: section-level. Review queue: E12.01, E12.02, E12.03, E12.04, E12.05, E12.06. Basis: The actual source epic describes Ranking, confidence, overrides and routing weight; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E12 — Ranking

- **Depends on:** E6, E7 (source metrics), E10 (routing weight consumption).
- **Backend:** `Ranking` per `domains/14`: separate deposit/withdrawal scores, scheduled publication, INHERIT/CUSTOM inheritance, confidence/probation, overrides expiring at next run, `run_now` semantics (ODR item 4 default: overrides clear), simulation, cherry-picking input without historical reclassification (Spec §16.21).
- **Frontend:** ranking dashboards, override UX with reason capture, simulation view.
- **QA exit bar:** override-expiry tests; concurrent-override versioning tests; snapshot-only reads for reason impact; abandoned-deposit exclusion tests.
- **Acceptance:** manual override cannot survive a scheduled run; player-abandoned requests provably never reduce any score.


---

<a id="src080-s021"></a>

## SRC080-S021 — E13 — Fraud & Risk Center

Original source lines 178–185. Mapping: section-level. Review queue: E13.01, E13.02, E13.03, E13.04, E13.05. Basis: The actual source epic describes Fraud, risk and governed debt resolution; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E13 — Fraud & Risk Center

- **Depends on:** E6–E8, E12 signals.
- **Backend:** `Fraud` per `domains/15`: rules/thresholds config, signal computation jobs, flags workflow; structural restriction to BLOCKED/RISK_FROZEN outcomes; cross-tenant analytics via audited SaaSContext only.
- **Frontend:** full Fraud & Risk menu per Spec §22 navigation.
- **QA exit bar:** signal-calculation tests with seeded scenarios; false-positive guard tests; permission tests for fraud visibility.
- **Acceptance:** every Spec §22.1–22.3 signal family has a computed, thresholded, reportable implementation or an explicit deferral note.


---

<a id="src080-s022"></a>

## SRC080-S022 — E14 — Reporting, Support Lookup, Closing

Original source lines 186–192. Mapping: section-level. Review queue: E14.01, E14.02, E14.03, E14.04, E14.05, E14.06, E14.07. Basis: The actual source epic describes Reports, statements, closing and support; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E14 — Reporting, Support Lookup, Closing

- **Depends on:** all transaction epics.
- **Backend:** `Reporting` per `domains/20`: report catalog with per-report view/export permissions, snapshot-sourced columns (never joins to mutable config), amount-basis labeling, closing computation (Spec §23.2); `Support Lookup` per `domains/22` over `transaction_state_events`.
- **QA exit bar:** report-source audits (each column traced to immutable source); manual-deposit exclusion re-verified at report layer; export permission tests.
- **Acceptance:** closing identity reproduces ledger for seeded histories to the cent; support lookup finds any transaction by every Spec §25 key.


---

<a id="src080-s023"></a>

## SRC080-S023 — E15 — Reconciliation, Health Center, Emergency Controls

Original source lines 193–199. Mapping: section-level. Review queue: E15.01, E15.02, E15.03, E15.04, E15.05. Basis: The actual source epic describes Reconciliation, health and operational control; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E15 — Reconciliation, Health Center, Emergency Controls

- **Depends on:** E3–E8 (things to reconcile), E13.
- **Backend:** `Reconciliation` per `operations/03` (mismatch classes, severities, never-silent-repair), sweep jobs (ledger replay, hold/exposure hygiene, provider finality cross-check, external-ref audit); `SystemHealth` per `operations/02`; `EmergencyControls` per `domains/23` (pause scopes, frozen-exemption allowlist).
- **QA exit bar:** seeded-mismatch detection tests for every mismatch class; emergency-pause tests (new operations stop, in-flight follow defined policy).
- **Acceptance:** every invariant in Spec §46 is either DB-enforced or covered by a detection sweep with an alert route (matrix recorded in `97-CONSISTENCY-MATRIX.md`).


---

<a id="src080-s024"></a>

## SRC080-S024 — E16 — Hardening

Original source lines 200–205. Mapping: section-level. Review queue: E16.01, E16.02, E16.03, E16.04, E16.05, E16.06. Basis: The actual source epic describes Security, concurrency, resilience and capacity qualification; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E16 — Hardening

- **Depends on:** feature-complete E1–E15.
- **Work:** full `qa/09` security suite + `security/10` pentest program execution; `qa/11` load targets at Spec §48.5 scale points; `qa/12` chaos matrix (crash-between-provider-success-and-commit, duplicate jobs, out-of-order callbacks, rolling deploys); performance tuning within locking rules (never relaxing financial locks for throughput).
- **Acceptance:** zero open critical/high security findings; chaos matrix green; load targets met with financial invariants continuously asserted during load.


---

<a id="src080-s025"></a>

## SRC080-S025 — E17 — Real provider adapters & certification [Paydrom-gated]

Original source lines 206–211. Mapping: section-level. Review queue: E17.01, E17.02, E17.03, E17.04. Basis: The actual source epic describes Evidence-based provider integration and certification; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E17 — Real provider adapters & certification [Paydrom-gated]

- **Depends on:** E5 harness; **external:** Paydrom/partner documentation (Spec §27.2).
- **Work:** first real adapter(s) built against confirmed documentation only; sandbox certification per Spec §31.2 scenario list; Spec §44 adapter DoD; capability matrix rows filled from evidence, not assumption. Until confirmation: interface stubs + certification harness readiness only.
- **Acceptance:** adapter passes every Spec §44 item in sandbox; `callback_ack_semantics`/`status_lookup_visibility` declared from documented behavior; RECEIVED_ONLY-without-status-endpoint correctly disables PSP deposits.


---

<a id="src080-s026"></a>

## SRC080-S026 — E18 — Production readiness & go-live

Original source lines 212–215. Mapping: section-level. Review queue: E18.01, E18.02, E18.03, E18.04, E18.05. Basis: The actual source epic describes Production readiness, cutover and operating handover; reviewed navigation to its current engineering decomposition. Paired UI remains in the epic acceptance obligations.

### E18 — Production readiness & go-live

Execute `implementation/06-PRE-PRODUCTION-CHECKLIST.md` then `implementation/07-GO-LIVE-CHECKLIST.md`. Not an engineering epic; a gate.


---

<a id="src080-s027"></a>

## SRC080-S027 — 5. Cross-epic tracks (continuous)

Original source lines 216–222. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Cross-epic tracks (continuous)

- **Audit:** every epic wires its audit events as it lands (Spec §35); audit is not a phase.
- **Documentation conformance:** each epic ends with a delta check against its normative documents; divergences fix code or (via change control) the document — never silently.
- **Migrations:** every epic's schema follows `database/11` EXPAND discipline; CONTRACT steps batch at stable points.
- **Observability:** metrics/alerts defined in the epic that creates the behavior (`infrastructure/08` catalog grows per epic).


---

<a id="src080-s028"></a>

## SRC080-S028 — 6. Suggested team allocation

Original source lines 223–226. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Suggested team allocation

Two backend squads (financial core E3/E6/E7/E8 · platform E1/E2/E5/E10/E11), one frontend squad (design system → agent portal → backoffice → iframe), database engineer embedded with financial squad, security engineer embedded across E2/E7/E9/E16, QA embedded per squad with ownership of `qa/04–08` suites. Adjust freely; the dependency edges are the only hard constraint.


---

<a id="src080-s029"></a>

## SRC080-S029 — 7. Open decisions affecting the roadmap

Original source lines 227–230. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Open decisions affecting the roadmap

Open business decisions gate the affected production behavior, not safe scaffolding: apply `98-OPEN-DECISION-REGISTER.md` defaults. Write-off/later recovery cannot execute without separately approved policies; partial recovery remains disabled. Transfer entry stays OFF until required policy/limits and validation are ready. Commercial dashboard metrics stay NOT_CONFIGURED until trusted sources and pricing exist. Paydrom confirmation (Spec §27) continues to gate E17 implementation.


---

<a id="src080-s030"></a>

## SRC080-S030 — 8. Acceptance criteria for this roadmap

Original source lines 231–235. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Acceptance criteria for this roadmap

Every module in `backend/01 §4` appears in exactly one epic; every `/domains` document is the content authority of some epic; no epic depends on an artifact produced by a later epic; the Paydrom fence is respected.



---

<a id="src080-s031"></a>

## SRC080-S031 — Addendum (CHG-0005) — release 1.5.0 absorption map

Original source lines 236–239. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — release 1.5.0 absorption map

No new epic. The 1.5.0 documents land inside existing epics: **E2** absorbs `security/13` (template seeding, SoD events, activation gate); **E3** absorbs `backend/11` (`Money` VO, `currencies`) and the `domains/26` projection skeleton; **E6/E7** absorb `domains/24` (caps, `cap_day`), `domains/25` (reversal/revocation handling — capability-gated), `domains/27` (player cancel); **E8** absorbs `domains/29` (funding requests, after E3 Flows 17/18 and the E4 agent lifecycle); **E9/E14** absorb `domains/28` (toggle framework: gate in E9 with the iframe entry points, backoffice UI in E14) and the reconciliation feed (`api/02 §7–§8`, on the E14 finality/read-model work); **E15** lands `domains/23` 1.2.0 (agent/threshold/rail scopes) with the Health Center; **E16** absorbs `infrastructure/12` (load-test parameterization). Each epic's DoD record pins the 1.5.0 versions (`implementation/05`).


---

<a id="src080-s032"></a>

## SRC080-S032 — Release-2.0 absorption and enablement sequence (CHG-0007)

Original source lines 240–255. Mapping: document-level fallback. Review queue: E12.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release-2.0 absorption and enablement sequence (CHG-0007)

This library release specifies six changes; it contains no application implementation or runtime test evidence. Preserve the original epic spine; add the following bounded work packages and dependencies before E16/E18 can claim coverage of the new scope.

| Package | Placement and prerequisites | Work and evidence required |
|---|---|---|
| Correct daily-limit bases | E6/E7/E8, after Limits and historical settings | `domains/24` per-key basis table, assignment buckets, confirmation-delta day, on-behalf execution, rejection atomicity; tests around midnight/reassignment/timezone change and 2,000→2,500 refused increase. |
| Stable statements and shared totals | E14, with financial writer changes in E3/E6/E7/E8 and database owner review | Writer admission/drain and checkpoint contract, closing checkpoint/drain, immutable historical day windows, canonical content artifact/revisions/notices, shared totals fixture and zero-day definition. No FINAL publication until completeness proven; tests with multi-statement transaction >G, failover, late finality and revision pagination. |
| Debt resolution | E3/E13/E14 after E2 dual approval and original PendingReversal recovery | `domains/30` case lifecycle and policy gates, no-ledger resolution, full amount only, recovery race, no auto-unblock, separately governed later external recovery, UI/runbook/report separation. Loss/authority policy approval is a production gate; partial collection not implemented. |
| Parent float transfers | E3/E4 after hierarchy, E2 auth, Limits and FeatureToggles are available | `domains/31`, Flow25, two-account lock ordering, twelve ledger types, transfer table/refs, recipient Flow23, full correction, UI/approval/receipt. Expand schema + tolerant consumers before enabling `parent_subagent_transfers`; prove concurrent conservation and correction safety. |
| SaaS business view | E14/E15 operational branch after tenant/activity/health sources | Extend existing SaaS page, use canonical definitions and separate permissions. Commercial source contracts/config states are specified; source integration is gated by approved billing/pricing, not guessed from transaction data. |

E14 statement mechanics depend on writer changes landing first; transfer E3 extension depends on hierarchy and toggle/limit infrastructure even though the original E3 core preceded those modules. Mark that extension as a later dependent package, not a cycle in the original epic. E16 must include new concurrency/security/chaos scenarios; E18 enablement is per feature, allowing operational metrics independently of commercial policy.

Each package produces owner/consumer documentation, permissions/errors/contracts, migration tolerance, detector/runbook links and evidence of tests actually run. Existing baseline PASS or a generated documentation manifest does not satisfy any software exit bar. A documentary checklist remains unchecked until cited build/configuration/test evidence exists.


---

<a id="src080-s033"></a>

## SRC080-S033 — Release-2.1 review follow-up (CHG-0008)

Original source lines 256–262. Mapping: section-level. Review queue: E0.01, E14.02, E14.03, E16.03, E16.05, E18.01. Basis: The actual addendum names E0 documentary regressions, bounded E14 capture, E16 R54–R58/load qualification and E18 gates.

## Release-2.1 review follow-up (CHG-0008)

E0 adds the root-manifest/docs verifier and its negative tests. RW-002 is resolved by an explicit canonical location in the owner; historical manifests remain unchanged. The original CHG-0007 metadata-only infrastructure bumps are transparently annotated in the new change record, not silently rewritten or represented as functional changes.

Before financial writer/reporting implementation is treated as conformant, consume the bounded complete-scope capture contract in `domains/20 §2.9.4`, its database/backend consumers and `infrastructure/12 §11`. E14 implements scoped full captures, historical correction preservation and graceful refusal; E16 runs R54–R58 and the load/watchdog qualification; E18 retains all original enablement gates. This is an additive engineering-acceptance clarification, not an API version or new payment feature.

Repository setup, tenancy and authentication may proceed independently. No timestamp-only delta optimization, outside-gate live backfill or production readiness is implied by this documentation update.
