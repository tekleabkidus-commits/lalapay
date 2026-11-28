---
doc_id: backend/01
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# BACKEND 01 — BACKEND ARCHITECTURE
## The modular monolith: layering, module inventory, ownership, and dependency rules

**Classification:** NORMATIVE. Normative owner of: the module inventory and ownership boundaries, inter-module dependency rules, and the layering model. Directory realization: `backend/02`. Service/command patterns: `backend/03`. Money mechanics: `backend/04`. Async: `backend/05`. Tenancy: `backend/07`.
**Source requirements:** Spec §29.1–29.12, §31, §32; master prompt §3, §8.

---

## 1. Purpose

Define the backend's shape so that 30 modules can be built by parallel teams without dissolving into either a distributed monolith or a big ball of mud — and so that every financial rule has exactly one home.

## 2. Architecture decision

**Modular monolith on Laravel** (latest stable major officially supported by Laravel Cloud at deployment time; verified baseline Laravel 13.x — do not hardcode versions in code comments/docs beyond config), PHP latest production-stable supported by both. One deployable, strict in-process module boundaries, PostgreSQL as sole financial authority. Microservices are explicitly rejected for V1: the financial core's correctness depends on cross-entity ACID transactions (exposure+assignment+snapshot in one commit; credit+PendingReversal evaluation in one closure) that service boundaries would convert into distributed sagas — pure risk, no V1 benefit. A future extraction, if ever, requires an explicit migration rationale (master prompt §2) and would begin at read-side/analytics edges, never inside the ledger transaction envelope.

## 3. Layering (per module)

```text
Http/          Controllers (thin), Form Requests, Resources — transport only
Application/   Commands, Queries, Handlers, DTOs — use-case orchestration
Domain/        Entities/Aggregates, Value Objects, Domain events, Policies'
               domain rules — business truth, framework-light
Infrastructure/ Eloquent models+repositories, provider adapters, outbox,
               external clients — the replaceable edge
```

Rules: Http never touches Infrastructure directly; Application orchestrates Domain + Infrastructure behind interfaces; Domain imports nothing from Http/Infrastructure. Financial mutation lives only in Application handlers that delegate to the shared `FinancialTransaction` machinery (`backend/04 §36`) — never in controllers, model observers, or queued listeners (Spec §29.12; `implementation/03` standards).

## 4. Module inventory & ownership matrix

*Master prompt §8 list, normative. "Owns" = tables + invariants + events; "Never owns" = the tempting-but-wrong grabs.*

| Module | Owns | Never owns |
|---|---|---|
| **Tenancy** | tenants, branding, settings(+history), TenantContext binding | any transaction data |
| **Identity** | saas_users, tenant_users, sessions/MFA enrollment | permissions (→Authorization) |
| **Authorization** | permissions, roles, overrides, grant boundaries, dual_approval_requests, effective-permission resolution + cache | per-domain policy *decisions* (domains consume the resolver) |
| **Agents** | agents, lifecycle transitions + disposition-matrix enforcement, telegram connections, presence aggregates (durable) | float (→FloatLedger), accounts (→AgentPaymentAccounts) |
| **AgentHierarchy** | hierarchy current+history, cycle prevention, effective-parent snapshots | reporting rollups (→Reporting reads snapshots) |
| **AgentPaymentAccounts** | accounts, versions, approvals, ceilings | deposit snapshots (→Deposits copies at assignment) |
| **FloatLedger** | float accounts, ledger, exposures*, holds*, pending_reversals, `ledgerAppend`, AVAILABLE computation, Flows 17–23 | *creation triggers of exposures/holds — Deposits/ManualDeposits command them via FloatLedger's API; FloatLedger owns the rows + math |
| **Deposits** | deposit_requests + satellites, Flows 1–4, 6 bindings, expiry worker, resolve-on-behalf | ledger writes (calls FloatLedger), routing choice (→Routing) |
| **CustomizedDeposits** | customization metadata + rules (thin over Deposits) | its own state machine (none exists) |
| **ManualDeposits** | manual_deposits, Flow 5 binding, allowance chain | KPI inclusion anywhere |
| **Withdrawals** | withdrawal_requests + satellites, Flows 7–16 bindings, freeze regime | reason config (→WithdrawalReasons), candidate choice (→Routing) |
| **WithdrawalReasons** | tenant_withdrawal_reasons, snapshots, handshake validation, protected set | transition execution (→Withdrawals) |
| **Routing** | eligibility+weighted selection for both directions, exhaustion policy, NO_AGENT decision | any financial write (selection only; commits happen in Deposits/Withdrawals flows) |
| **Presence** | Redis presence truth, states, grace, synthetic detection, fail-closed signal | routing decisions (provides input) |
| **Ranking** | scores, published ranks, overrides, schedules, confidence/probation | reason snapshots (reads only) |
| **Fraud** | rules, signals, flags, case workflow | lifecycle changes (recommends; Agents executes under permission) |
| **Reporting** | report catalog, revisioned canonical captures/artifacts, publication and notices, business metrics, projections/exports | source financial mutations; published artifacts are retained evidence, not disposable caches |
| **AgentDebtWriteOffs** | policy/case/recovery-evidence workflow; orchestrates obligation resolution through FloatLedger | ledger postings or agent reactivation |
| **FloatTransfers** | transfer policy/drafts/correction approval; delegates paired posting to FloatLedger Flow25 | direct ledger appends outside FloatLedger or permission inheritance |
| **Audit** | audit_events, transaction_state_events write API, retention | interpreting events |
| **Notifications** | in-app notifications, preference hierarchy, delivery logs | financial state (Spec §11A.7) |
| **Telegram** | bot config, linking, delivery adapter | any transaction authority (Spec §10.4) |
| **Realtime** | channel auth, event envelopes, publisher from outbox | payload authority (invalidation signals only, §11A.3) |
| **Iframe** | checkout_sessions, session guards, iframe API surface | provider intents (→Idempotency/ProviderIntegrations) |
| **ProviderIntegrations** | definitions, integrations, capabilities, adapters, ProviderOperation journal, inbox, circuit breakers | flow state machines (executes calls the flows command) |
| **Idempotency** | idempotency_records, provider_intents, key policies | permanent finality uniqueness in domain tables (those live with their owners) |
| **Reconciliation** | mismatch classes, sweep jobs, repair-policy gates | silent repair (prohibited — Spec §34.4) |
| **EmergencyControls** | pause switches, scope evaluation, frozen-exemption allowlist | bypassing state guards (controls gate *entry*, never mutate in-flight beyond defined policies, Spec §21) |
| **SystemHealth** | Health Center aggregation, thresholds, escalation | producing the underlying metrics (consumes) |
| **Files** | private object storage, scanning, signed access | rendering decisions |

## 5. Dependency rules

1. Directed acyclic: modules depend downward on **FloatLedger, Authorization, Tenancy, Idempotency, Audit, ProviderIntegrations** (the platform core); core modules never import feature modules.
2. Cross-feature communication prefers domain events via outbox fan-out (e.g., Agents lifecycle change → Withdrawals freeze worker) over direct calls; direct synchronous calls are allowed only along declared edges in the module dependency map (`implementation/02` renders the full graph; CI enforces via architecture tests — deptrac-style layer rules).
3. No module reaches another module's tables directly (repositories are module-internal); cross-module reads go through query services or read models. The single sanctioned exception: Reporting/Reconciliation read-only access via explicit read-model bindings.
4. Shared kernel is minimal and frozen-by-review: Money VO, TenantContext, correlation, error catalog types, event envelope.

## 6. Transaction boundary philosophy

One use case = at most one Phase-A and one Phase-C DB transaction (`backend/04 §4`); module boundaries never split a financial commit (that is *the* reason for the monolith, §2). Non-financial multi-module effects ride the outbox. Any handler needing two sequential financial transactions is a design smell escalated to architecture review.

## 7. Failure-mode overview (per layer)

Http: validation/authz rejects, idempotent retries safe. Application: typed domain exceptions → error catalog. Domain: guard violations are exceptions, never silent clamps. Infrastructure: provider ambiguity → ProviderOperation machinery; queue duplication → consumer dedup; Redis loss → fail-closed inputs (Presence) with financial paths unaffected (Spec §29.5). Whole-process crash windows: `backend/04 §30.3`.

## 8. Observability

Correlation ID minted at edge (HTTP middleware / job middleware / callback ingest), propagated through context (never global mutable static); every module logs structured JSON with tenant_id, module, correlation_id; metric namespaces per module (`infrastructure/08` naming).

## 9. Tests / acceptance criteria

Architecture tests: layer rules, dependency edges, forbidden-import list (model observers with writes, `env()` outside config, provider clients inside closures). Each module ships the `implementation/05` DoD. Acceptance: dependency graph in `implementation/02` matches CI-enforced rules; ownership matrix drift is a review blocker.

## 10. Open decisions

None — module boundaries are engineering-owned. (Future extraction rationale requirement noted in §2.)

## 11. Dependencies / implementation notes

Realized concretely in `backend/02`; command inventories in `backend/03`. Bootstrapping order for the Foundation epic: shared kernel → Tenancy → Authorization → Audit → Idempotency → FloatLedger → ProviderIntegrations skeleton, then feature modules per roadmap (`implementation/01`).
