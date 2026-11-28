# Source guide — backend/03

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md](../baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md). SHA-256: `d6dcff1334628f9a86d44073a7f60a39d147d3144debe6fa835280373c9ef628`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.02](../../engineering/E00/E0.02/README.md), [E0.05](../../engineering/E00/E0.05/README.md), [E2.02](../../engineering/E02/E2.02/README.md), [E5.02](../../engineering/E05/E5.02/README.md), [E11.01](../../engineering/E11/E11.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC019-S001: Document preamble and metadata](#src019-s001)
- [SRC019-S002: BACKEND 03 — DOMAIN SERVICES AND COMMANDS](#src019-s002)
- [SRC019-S003: Use-case patterns: commands, queries, handlers, validation, policies, DTOs, events](#src019-s003)
- [SRC019-S004: 1. Purpose](#src019-s004)
- [SRC019-S005: 2. The mutation pipeline (normative)](#src019-s005)
- [SRC019-S006: 3. Validation split (who checks what)](#src019-s006)
- [SRC019-S007: 4. Financial command inventory (complete; command → flow binding)](#src019-s007)
- [SRC019-S008: 5. Non-financial command families (representative)](#src019-s008)
- [SRC019-S009: 6. Policies](#src019-s009)
- [SRC019-S010: 7. Domain events (outbox `event_type` registry excerpt)](#src019-s010)
- [SRC019-S011: 8. Error handling](#src019-s011)
- [SRC019-S012: 9. Concurrency & idempotency hooks](#src019-s012)
- [SRC019-S013: 10. Audit & observability](#src019-s013)
- [SRC019-S014: 11. Tests / acceptance criteria](#src019-s014)
- [SRC019-S015: 12. Dependencies / implementation notes](#src019-s015)
- [SRC019-S016: 13. Release 2.0 command bindings](#src019-s016)

<a id="src019-s001"></a>

## SRC019-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src019-s002"></a>

## SRC019-S002 — BACKEND 03 — DOMAIN SERVICES AND COMMANDS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 03 — DOMAIN SERVICES AND COMMANDS

---

<a id="src019-s003"></a>

## SRC019-S003 — Use-case patterns: commands, queries, handlers, validation, policies, DTOs, events

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Use-case patterns: commands, queries, handlers, validation, policies, DTOs, events

**Classification:** NORMATIVE for the patterns and the command↔flow bindings; per-module command inventories list every state-changing use case (queries listed representatively — read shapes belong to `api/03–06`).
**Source requirements:** Spec §29.12–29.13, §30.1, §31; `backend/01 §3, §6`; `backend/04`.

---


---

<a id="src019-s004"></a>

## SRC019-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Fix how a request becomes a guarded state change: the pipeline every mutating use case follows, and the complete inventory of financial commands so nothing mutates money outside a named, reviewed handler.


---

<a id="src019-s005"></a>

## SRC019-S005 — 2. The mutation pipeline (normative)

Original source lines 22–48. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. The mutation pipeline (normative)

```text
Route (surface guard stack, backend/02 §6)
→ FormRequest        syntax/shape validation; version fields REQUIRED present
                     (assignment_version, reason_version, resource_version where
                     the endpoint's contract lists them); idempotency key where
                     mandated (api/08)
→ Policy             authorization: effective permissions (security/03), assignee
                     binding, lifecycle matrix pre-check (advisory; re-checked
                     in-transaction)
→ MFA step-up gate   dangerous actions only (security/03 catalog)
→ Command (DTO)      immutable, scalar/VO fields; NEVER an Eloquent model
→ Handler            orchestrates: dual-approval guard where required →
                     Kernel\Financial phase execution (backend/04) or plain
                     repository work → outbox rows in-commit
→ Resource/DTO out   status + versions + error-catalog problem codes (api/09)
```

Rules:

1. **Handlers are the only mutation sites.** Controllers map transport; Policies decide access; FormRequests validate shape; business guards (CAS, AVAILABLE, registry) live in the transaction closure — never trust the pre-checks (Spec §30.1 double-validation rule: request-level checks are UX, transaction-level checks are truth).
2. **Commands carry versions.** Any command touching an assignable/configurable resource carries the version(s) the actor saw; handlers pass them into the CAS predicates verbatim.
3. **DTOs everywhere across boundaries** — explicit fields, no arrays-of-mystery; financial DTOs use the Money VO (amount string + currency), never floats (Spec §4.2, §30.10).
4. **Domain events are facts, not commands**: emitted post-commit via outbox only; consumers must tolerate duplicates (`backend/05 §6`).
5. **Queries are side-effect-free** and tenant-scoped by construction (`backend/07`); read models for lists/dashboards may denormalize but never feed guards.


---

<a id="src019-s006"></a>

## SRC019-S006 — 3. Validation split (who checks what)

Original source lines 49–59. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Validation split (who checks what)

| Layer | Checks | Example |
|---|---|---|
| FormRequest | shape, ranges, required fields, syntax | payout ref regex, amount format |
| Policy | actor identity/permission/binding | is current assignee; has `agents.topup_balance` |
| Handler pre-guards | cheap advisory state reads for UX | reason list freshness |
| Transaction closure | ALL binding guards | CAS, versions, AVAILABLE, registry, dual-approval, lifecycle matrix |

A guard appearing only above the closure line is a review-blocking defect for financial endpoints (`implementation/04` Financial PR checklist).


---

<a id="src019-s007"></a>

## SRC019-S007 — 4. Financial command inventory (complete; command → flow binding)

Original source lines 60–96. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Financial command inventory (complete; command → flow binding)

| Module | Command | Flow | Surface |
|---|---|---|---|
| Deposits | `RouteDeposit` (system) | 1 | worker |
| Deposits | `SubmitDepositPayment` | §5.4 transition | iframe |
| Deposits | `ConfirmDepositExact` | 2 | agent |
| CustomizedDeposits | `ConfirmDepositCustomized` | 3/4 | agent |
| Deposits | `MarkPaymentNotFound` | 6 | agent |
| Deposits | `ExpireDeposit` (system) | §5.3 | worker |
| Deposits | `ResolveDepositOnBehalf` (confirm/customized: dual; PNF: single) | 2/3/4/6 | backoffice |
| ManualDeposits | `CreateManualDepositDraft` / `SubmitManualDeposit` | 5 | agent |
| Withdrawals | `CreateWithdrawal` (session) | 7 | iframe |
| Withdrawals | `AssignWithdrawal` (system) | 8 | worker |
| Withdrawals | `StartProcessingWithdrawal` | §6.3 | agent |
| Withdrawals | `RedirectWithdrawalWithReason` | 9 | agent |
| Withdrawals | `CancelWithdrawalWithReason` | 10 | agent/backoffice |
| Withdrawals | `ClaimPayout` | 11 | agent |
| Withdrawals | `FinalizeWithdrawal` (system) | 12 | worker/callback |
| Withdrawals | `FreezeWithdrawalForReview` (system fan-out or staff) | 13 | worker/backoffice |
| Withdrawals | `ExitFrozenVerifiedPaid` (dual) | 14 | backoffice |
| Withdrawals | `ExitFrozenVerifiedUnpaidRedirect` (dual) | 15 | backoffice |
| Withdrawals | `ExitFrozenVerifiedUnpaidCancel` (dual) | 16 | backoffice |
| FloatLedger | `PostAdminTopup` | 17 | backoffice |
| FloatLedger | `PostAdminDeduction` | 18 | backoffice |
| FloatLedger | `PostCommissionCredit` (+batch) | 19 | backoffice/worker |
| FloatLedger | `PostAdjustment` | 20 | backoffice |
| FloatLedger | `PostReversal` | 21 | backoffice |
| FloatLedger | `CreatePendingReversal` | 22 | backoffice |
| FloatLedger | (internal) `EvaluatePendingReversals` | 23 | shared credit branch or explicit staff command below only |
| FloatLedger | `EvaluateOutstandingObligations(agent_ref, operation_reference, reason)` | 23 | backoffice; ledger.reverse + MFA, permanent evaluation receipt |
| ProviderIntegrations | `ExecuteProviderOperation` / `RecoverAmbiguousOperation` | Phase B / §4.1 | worker |
| Agents | `ChangeAgentLifecycleStatus` | matrix + fan-out | backoffice |
| Agents | `ReleaseRiskFreeze` | §3.5 gate | backoffice |

Adding a financial command not in this table requires amending this inventory + `backend/04` in the same PR (consistency-matrix rule).


---

<a id="src019-s008"></a>

## SRC019-S008 — 5. Non-financial command families (representative)

Original source lines 97–100. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Non-financial command families (representative)

Tenancy (settings with history write), Authorization (role/override edits + dual-approval lifecycle), AgentPaymentAccounts (create/edit-as-new-version/approve/activate under ceilings), WithdrawalReasons (lifecycle per `domains/11 §4`), Routing (policy edits), Ranking (`RunRankingNow`, `OverrideAgentRank` versioned), Fraud (rule edits, flag workflow), Notifications (preference edits), EmergencyControls (scope activations — permissioned, audited, frozen-exempt allowlist), Files (upload intents, scan callbacks). Each follows §2 minus the financial machinery; dangerous ones (Spec §5.6 list) carry the MFA gate and, where configured, dual approval.


---

<a id="src019-s009"></a>

## SRC019-S009 — 6. Policies

Original source lines 101–104. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Policies

One Policy class per aggregate; methods named after commands. Policies read the effective-permission resolver (cached, invalidated on grant changes — `security/03 §8`) + contextual bindings (assignee, tenant). Policies never read financial state to *decide* permission (state guards belong to closures); they may read lifecycle for UX-level denial with the closure as truth.


---

<a id="src019-s010"></a>

## SRC019-S010 — 7. Domain events (outbox `event_type` registry excerpt)

Original source lines 105–108. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Domain events (outbox `event_type` registry excerpt)

`deposit.assigned|payment_submitted|confirmed|payment_not_found|expired`, `withdrawal.assigned|redirected|processing|frozen_for_review|payout_claimed|confirmed|cancelled`, `agent.status_changed|float_changed|available_float_changed`, `payment_account.changed`, `reason.config_changed`, `emergency_control.changed`, `notification.created`, `pending_reversal.created|posted`. Envelope + versioning: `domains/17`; producers write minimal payload + resource_version (Spec §11A.4). The registry constant lives in Kernel/Events; frontend consumes the same list (`frontend/06`).


---

<a id="src019-s011"></a>

## SRC019-S011 — 8. Error handling

Original source lines 109–112. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Error handling

Handlers throw the Kernel/Errors hierarchy; a single exception renderer maps to `api/09` (HTTP status, problem code, safe detail, correlation_id). Guard exceptions from closures are never caught-and-retried by handlers (retry belongs to clients/jobs per idempotency rules); infrastructure exceptions (deadlock/lock timeout) are retried only by the pure-DB `DB::transaction` mechanism (`backend/04 §4.2`).


---

<a id="src019-s012"></a>

## SRC019-S012 — 9. Concurrency & idempotency hooks

Original source lines 113–116. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Concurrency & idempotency hooks

Idempotency middleware (mutating endpoints listed in `api/08`) resolves/stores response cache around the pipeline; handlers additionally rely on the closure guards — both layers mandatory for financial endpoints (Spec §30.9 both-kinds rule).


---

<a id="src019-s013"></a>

## SRC019-S013 — 10. Audit & observability

Original source lines 117–120. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Audit & observability

Handler middleware records command name, actor, tenant, correlation, outcome class, duration; audit rows are written *inside* closures by the flows (not by pipeline middleware — in-commit requirement, `backend/04 §32`). Metrics: command rate/latency/outcome per command name.


---

<a id="src019-s014"></a>

## SRC019-S014 — 11. Tests / acceptance criteria

Original source lines 121–124. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Tests / acceptance criteria

Per command: FormRequest matrix, Policy matrix, handler happy-path + every closure-guard rejection (delegating to flow tests where bound), idempotency behavior. Architecture tests: every mutation reachable only via a §4/§5 command (route→handler map audit); no handler bypasses Kernel/Financial for ledger writes. Acceptance: §4 table ↔ route table ↔ `backend/04` flows tri-consistent (matrix row).


---

<a id="src019-s015"></a>

## SRC019-S015 — 12. Dependencies / implementation notes

Original source lines 125–128. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies / implementation notes

Sits on `backend/01–02`, `backend/04`, `backend/07`, `api/08–09`, `security/03`. Command bus: Laravel's synchronous dispatcher is sufficient (no async command bus — async work is jobs from outbox, never fire-and-forget commands).


---

<a id="src019-s016"></a>

## SRC019-S016 — 13. Release 2.0 command bindings

Original source lines 129–139. Mapping: document-level fallback. Review queue: E0.02, E0.05, E2.02, E5.02, E11.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Release 2.0 command bindings

Extend §4: `ConfirmParentSubagentTransfer` and `ExecuteTransferCorrection` → Flow25 (normal agent / dual tenant-staff variant). Existing Flow23 evaluates the recipient credit inside that same account-locked commit. `CreateTransferDraft`, `SubmitTransferCorrection`, `WithdrawTransfer` are workflow commands with zero ledger effect.

`EvaluateOutstandingObligations` explicitly reruns Flow23 against existing AVAILABLE after commitments are released, without a fabricated top-up. It takes report admission then the account lock, binds actor/account/reason to a permanent operation_reference, and atomically appends any full FIFO recoveries plus `obligation_evaluation_runs` including NO_OP. Replay validates the binding and returns the original receipt; it never scans subsequently created obligations under an old intent. No worker/sweeper may call this staff-only command. Release-risk-freeze remains a separate authorized action after zero outstanding debt (`domains/06`, `api/05`, `api/08`).

Extend §5: `ProposeDebtWriteOff`, `SubmitDebtWriteOff`, `ExecuteDebtWriteOff`, `WithdrawDebtWriteOff`, `AppendDebtCaseNote`, `ProposeDebtPolicy`, `ApproveDebtPolicy`, `RetireDebtPolicy`, `ProposeExternalDebtRecovery`, `SubmitExternalDebtRecovery`, `RecordExternalDebtRecovery`, `WithdrawExternalDebtRecovery`. They mutate obligation/case/policy/evidence facts only; no ledger entry is authorized. They still use the report admission/financial serialization protocol when report-affecting or racing Flow23. Ownership → `domains/30`; physical constraints → `database/02 §5.17`.

`RecordDebtRecoveryDispute` appends immutable evidence/audit/outbox to an existing RECORDED external receipt and changes only its live verification projection to DISPUTED. It requires `debt_writeoffs.record_recovery`, fresh MFA, Idempotency-Key and projection-version CAS under normal report/account/receipt locks. The permanent audit fact is the replay backstop; no receipt-field mutation, second recovery, ledger entry, float movement or automatic restoration is allowed. Receipt replacement and restoring verified status remain disabled pending explicit policy (`domains/30`, `api/05`).

The financial command table also includes existing Flow24's `ResolvePostPayoutException` (dual backoffice) and system exception entry/recovery, previously described in `backend/04` but omitted from the compact table. All writer wrappers—including callbacks, schedulers, policy retirement and support commands that affect statement content—participate in `domains/20` admission/capture protocol before acquiring row locks. Queries never synthesize historical finality from request time. Production route/handler audits must cover all25 financial flows and the obligation-only workflows without asserting write-off moves money.
