---
doc_id: implementation/02
doc_version: 1.2.0
status: EXPLANATORY
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# IMPLEMENTATION 02 — MODULE DEPENDENCY MAP
## Allowed dependency edges between modules, build order, and violation policy

**Classification:** EXPLANATORY overall; §3 (allowed-edge rules) is **NORMATIVE** and enforced in CI.
**Source requirements:** Spec §29.3 (modular monolith), §29.12–29.14; `backend/01 §4–5` (module inventory + dependency rules, normative owner of the module list).
**Depends on:** `backend/01`, `backend/02`.

---

## 1. Purpose

Make module coupling visible and enforceable. `backend/01` owns *what each module is*; this document owns the *graph*: which module may depend on which, in what direction, and what the CI dependency-lint rejects.

## 2. Layered graph

Arrows read "may depend on." Dependencies flow downward only.

```text
LAYER 4 — Surfaces & read-side
  Reporting   SupportLookup   SystemHealth   Fraud   Ranking(read-side)
        │            │              │           │
LAYER 3 — Orchestration & operations
  Deposits  CustomizedDeposits  ManualDeposits  Withdrawals
  Routing   EmergencyControls   Reconciliation  Iframe
        │
LAYER 2 — Financial & integration primitives
  FloatLedger   WithdrawalReasons   ProviderIntegrations   Idempotency
  AgentPaymentAccounts   AgentHierarchy   Presence   Files
        │
LAYER 1 — Platform substrate
  Agents   Identity   Authorization   Audit   Notifications
  Telegram   Realtime
        │
LAYER 0 — Kernel
  Tenancy (TenantContext)   Shared Support (money VO, DTO, error envelope, correlation)
```

Notes on deliberate placements:
- **Agents** sits below the transaction modules because deposits/withdrawals consult lifecycle + disposition; Agents never calls upward into them (blocking an agent emits events; Withdrawals reacts, e.g. FROZEN_FOR_REVIEW entry, in its own layer).
- **Ranking** is split: score computation consumes Layer-3 outcomes read-only (Layer 4); its published-rank *output* is read by Routing as data (table/cache read), which is not a code dependency on Ranking.
- **Realtime/Notifications/Telegram** are Layer 1 because everything publishes to them via outbox events, never via direct calls from financial closures (Spec §29.12).
- **Audit** is callable from every layer (write-only API); it depends on nothing above Kernel.

## 3. NORMATIVE allowed-edge rules

1. A module may depend only on modules in **strictly lower layers**, plus same-layer *contracts* explicitly whitelisted below. No upward edges, ever.
2. **Same-layer whitelist (Layer 3):** Deposits→Routing and Withdrawals→Routing (selection calls); Withdrawals→WithdrawalReasons is cross-layer (allowed); CustomizedDeposits→Deposits (thin extension). No other same-layer edges.
3. **Financial closures** (`backend/04` flows) may invoke only: FloatLedger, Idempotency, Audit write API, outbox write, and their own module's tables. Never ProviderIntegrations HTTP execution, never Realtime/Telegram/Notifications directly, never Redis (Spec §29.12).
4. **Routing** performs no financial writes: it returns a selection; the commanding flow (Deposits/Withdrawals) commits exposure/assignment (`backend/01 §4`).
5. **Fraud** may read everything (Layer 4) but mutates only its own tables; lifecycle consequences go through Agents' permissioned API and may target only BLOCKED/RISK_FROZEN (Spec §3.5).
6. **Reporting/SupportLookup/SystemHealth** are read-only consumers of financial authority; a write from these modules to any financial/obligation table is a CI failure. Reporting/ReconciliationFeed may write their own artifact, publication and notice records under their dedicated roles; they cannot repair transaction/ledger records.
7. **Cross-module data access is via the owning module's service API, not foreign Eloquent models/tables.** Exception: Reporting/SupportLookup read replicas may query owned read models/views published by owners.
8. **TenantContext** is the only ambient state modules may assume; everything else is explicit parameters/DTOs.
9. **Kernel/Shared Support** contains no business rules — value objects, envelopes, IDs only. Anything with a tenant-variable behavior belongs in a module.

## 4. Enforcement

- **Dependency lint in CI:** static analysis (namespace-boundary rules, e.g. Deptrac-class tooling — exact tool per `implementation/03`) encoding §2's layers and §3's whitelist; violations fail the PR.
- **Grant-level backstop:** read-only modules run under `app_ro`-style connection configuration where practical.
- **Review backstop:** the Financial PR checklist (`implementation/04 §2`) re-checks closure-purity by hand.

## 5. Build order derivation

Topological order of the graph yields the roadmap spine (E0→E18 in `implementation/01`): Kernel → Layer 1 (Tenancy first, then Identity/Authorization/Audit) → Layer 2 (FloatLedger before anything that spends float; ProviderIntegrations+Idempotency parallel) → Layer 3 (Deposits before Withdrawals for pattern reuse; Routing after both have interfaces; Iframe after sessions/intents) → Layer 4. Any resequencing must re-verify no upward edge is introduced temporarily "just to unblock" — stub the lower module instead.

## 6. Failure modes this map prevents

- Ledger logic leaking into Deposits/Withdrawals (duplicate AVAILABLE math drifting from `backend/04 §6`).
- Provider HTTP calls inside retriable DB closures (double external execution on deadlock retry).
- Notification/Realtime coupling making Telegram outage a financial outage (violates Spec §10.4/§11A).
- Fraud auto-suspending agents (structurally impossible: no edge and no API surface).
- Reports quietly joining mutable config instead of snapshots (read-model discipline, Spec §38.1).

## 7. Tests / acceptance criteria

Dependency-lint config committed and green; one intentional-violation test per rule class proving the lint catches it; module-API-only access verified by grep/lint for foreign model imports; `qa/07` confirms read-only modules cannot write financial tables.

## 8. Open decisions

None. Tooling choice for the dependency lint is a technical decision recorded in `implementation/03`.

## 9. Dependencies / implementation notes

Update this map in the same PR as any module addition/split; `backend/01 §4` and this graph must never disagree — `backend/01` wins and this file is corrected.


## Addendum (CHG-0005) — placement of the release-1.5.0 modules

**Layer 4:** `FloatControl` (read-side projection over FloatLedger; writes only owned projections/artifacts, never financial source records), `ReconciliationFeed` (reads authoritative finality data at a verified snapshot; writes only owned immutable statement artifacts/publications/notices, never financial sources). **Layer 3:** `FundingRequests` (depends on FloatLedger — it *invokes* Flows 17/18 — Agents, Files, Authorization/dual approval; nothing depends on it except surfaces), `ProviderReversals` (depends on ProviderIntegrations inbox, Deposits/Withdrawals for the state dispositions, FloatLedger for Flow 21/24 invocation, Fraud cases). **Layer 2:** `Limits` (window/resolution arithmetic consumed by Deposits/Withdrawals/ManualDeposits/Routing closures), `FeatureToggles` (the `FeatureGate`; consumed by every Layer-3 entry point and the surfaces; depends only on Kernel + Authorization for the permission-inert rule). **Layer 0:** `Money` VO in Shared Support (`backend/11`). Allowed-edge rules of §3 are unchanged; the architecture test adds: no module other than FloatLedger may append a ledger row (FundingRequests/ProviderReversals invoke, never write — `domains/29 §12`, `domains/25 §8`); no feature check outside `FeatureToggles` (`domains/28 §9`).

## Release-2.0 edges and closure boundary (CHG-0007)

The canonical module names remain owned by `backend/01`. `AgentDebtWriteOffs` and `FloatTransfers` are Layer-3 orchestration: they depend on FloatLedger's account/obligation mutation API, Agents, Authorization/dual approval, Idempotency, Files/evidence and Audit; transfers also use AgentHierarchy, Limits and FeatureToggles. No lifecycle-releasing upward callback is added: write-off never unfreezes the agent. FloatLedger owns the atomic obligation-resolution primitive and every transfer ledger append; orchestration does not update foreign tables directly.

The two-account extension in `backend/04` governs every transfer/correction and concurrent existing single-account flow. An operation needing both accounts must acquire both in the canonical order before lower-order hold/obligation rows; no same-layer back-edge or helper may acquire the second account later. Full correction invokes the same governed transfer primitive, not two independent existing money flows.

Statement closing uses the database/writer contract without making Reporting a financial writer. Admission/drain checkpoints and a verified primary snapshot establish capture; the read-side persists canonical content and publishes it under its own role. Source owners continue to own runtime transactions and mutable finality observations. Business dashboard consumes published tenant/activity/health and explicitly configured commercial source contracts; it has no billing mutation or operational tenant mutation edge.

Dependency-lint and role-grant tests must verify these edges and the separation of artifact writes from financial writes. This is specification coverage, not a claim that those checks have run on an application repository.
