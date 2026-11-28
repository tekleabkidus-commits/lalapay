# Source guide — domains/30

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md). SHA-256: `9eed765cc5c21bb1e0770cf4bec8b4b734d04d5bbb65d9b00a7b03218651dbf9`.

Primary planning allocation: [E13](../../engineering/E13/README.md). Consuming work packages: [E1.06](../../engineering/E01/E1.06/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E3.07](../../engineering/E03/E3.07/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E13.03](../../engineering/E13/E13.03/README.md), [E13.04](../../engineering/E13/E13.04/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [E16.03](../../engineering/E16/E16.03/README.md), [U3.04](../../ui/U03/U3.04/README.md), [U11.05](../../ui/U11/U11.05/README.md), [U13.01](../../ui/U13/U13.01/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U18.02](../../ui/U18/U18.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC068-S001: Document preamble and metadata](#src068-s001)
- [SRC068-S002: DOMAINS 30 — AGENT DEBT WRITE-OFF](#src068-s002)
- [SRC068-S003: Resolve an unrecoverable obligation without changing float or erasing history](#src068-s003)
- [SRC068-S004: 1. Purpose and example](#src068-s004)
- [SRC068-S005: 2. Enablement and unresolved commercial policy](#src068-s005)
- [SRC068-S006: 3. Case model and lifecycle](#src068-s006)
- [SRC068-S007: 4. Permissions and approvals](#src068-s007)
- [SRC068-S008: 5. Atomic execution and recovery race](#src068-s008)
- [SRC068-S009: 6. Restrictions and reporting](#src068-s009)
- [SRC068-S010: 7. Money arrives after write-off](#src068-s010)
- [SRC068-S011: 8. API, audit, errors, and acceptance](#src068-s011)

<a id="src068-s001"></a>

## SRC068-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/30
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
---


---

<a id="src068-s002"></a>

## SRC068-S002 — DOMAINS 30 — AGENT DEBT WRITE-OFF

Original source lines 9–9. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 30 — AGENT DEBT WRITE-OFF

---

<a id="src068-s003"></a>

## SRC068-S003 — Resolve an unrecoverable obligation without changing float or erasing history

Original source lines 10–13. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Resolve an unrecoverable obligation without changing float or erasing history

**Classification:** NORMATIVE. Owner of obligation-resolution cases, policy gates, approvals, write-off outcomes, and evidence of later external recovery. PendingReversal posting remains owned by `domains/06` and `backend/04` Flows 21–23; physical tables by `database/02 §5.17` and obligation linkage by `database/03`; permissions by `security/03/13`. This is the deliberate CHG-0007 extension to Spec §38.4/§50.1.1 recorded in `spec/ERRATA-V4.4.md` and DEC-025. It does not assume that either the tenant or LalaPay bears a loss.


---

<a id="src068-s004"></a>

## SRC068-S004 — 1. Purpose and example

Original source lines 14–19. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose and example

An agent owes 10,000 birr after a reversal but has stopped operating. The original entry remains visible, the unpaid obligation ages, and staff record recovery attempts. After an approved contractual decision, the business may stop treating this obligation as collectible.

An executed write-off changes the obligation from `OUTSTANDING` to `WRITTEN_OFF`. It posts **no ledger entry**, changes none of the four float numbers, and does not mark the debt `POSTED`, paid, or recovered. The original 10,000-birr entry and its complete evidence remain intact. The case records who approved the loss and which approved policy assigns responsibility for it.


---

<a id="src068-s005"></a>

## SRC068-S005 — 2. Enablement and unresolved commercial policy

Original source lines 20–29. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Enablement and unresolved commercial policy

The workflow is specified but execution is disabled until an effective, independently approved `debt_resolution_policies` version explicitly permits write-off for the tenant. This is a policy gate, not another key in the eleven-key feature catalog.

Each version identifies the loss-bearing party (`TENANT`, `LALAPAY`, or `OTHER` plus a resolvable party reference), contractual/policy evidence, who authorized that allocation, effective time, and whether later full external recovery may be recorded. `writeoff_enabled` and `allow_full_external_recovery` default false. A tenant selecting LalaPay or another party is not consent: the evidence must include that party's approval by an authorized representative. SaaS review of LalaPay liability is required; tenant staff cannot create it by configuration alone.

`debt_writeoffs.policy.manage` is dangerous and always dual-controlled; the maker/checker cannot approve their own request. Retired versions remain immutable and linked to executed cases. A policy changed or retired before execution invalidates a pending proposal's policy hash; staff must withdraw/reject it and make a new proposal against the effective version. No financial effect occurs on policy failure.

**Still open:** D-50.1.1's actual loss allocation and collection terms for each tenant; partial collection/write-off support. The document supplies the mechanism, not an invented agreement. `partial_collections_enabled` is false and constrained false in this release.


---

<a id="src068-s006"></a>

## SRC068-S006 — 3. Case model and lifecycle

Original source lines 30–47. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Case model and lifecycle

`debt_write_off_cases` reference one PendingReversal, its account and original ledger entry, tenant, currency, and full amount. Case reference: permanent `DWO-` plus ULID. The amount equals the obligation's immutable amount; because partial recovery is not supported, this is also the full unresolved amount. Zero, partial, excessive, cross-tenant, wrong-currency, already-posted, or already-written-off proposals cannot execute.

| State | Meaning | Permitted next states |
|---|---|---|
| `OPEN` | Staff gathering evidence; no approval and no money effect | `APPROVAL_PENDING`, `WITHDRAWN`, `SUPERSEDED` |
| `APPROVAL_PENDING` | Exact payload sealed; maker has requested dual approval | `APPROVED`, `REJECTED`, `WITHDRAWN`, `SUPERSEDED` |
| `APPROVED` | Distinct checker approved exact payload; execution still rechecks all guards | `EXECUTED`, `REJECTED`, `WITHDRAWN`, `SUPERSEDED` |
| `EXECUTED` | Obligation `WRITTEN_OFF`; permanent resolution | terminal |
| `REJECTED` | Staff refused; reason retained; obligation unchanged | terminal |
| `WITHDRAWN` | Proposer withdrew before execution; obligation unchanged | terminal |
| `SUPERSEDED` | Obligation already recovered/resolved or proposal no longer applicable | terminal |

Only one active case (`OPEN`, `APPROVAL_PENDING`, `APPROVED`) may exist per obligation. Historical rejected/withdrawn/superseded cases remain visible; a new proposal may be created if the obligation remains eligible. One obligation admits at most one executed case for all time.

Submitting seals amount, obligation/account/original-entry identifiers, currency, reason, evidence object hashes, policy version and loss allocation into `payload_hash`. No in-place edit of that payload after submission. New notes and recovery observations append to the audit timeline without changing the approved payload. A material change requires withdrawal/rejection and a new case. Expired approvals require a fresh dual-approval request over the unchanged eligible case; they never confer execution authority.


---

<a id="src068-s007"></a>

## SRC068-S007 — 4. Permissions and approvals

Original source lines 48–57. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Permissions and approvals

- `debt_writeoffs.view`: tenant-scoped case and resolution history; sensitive evidence follows existing proof permissions.
- `debt_writeoffs.propose`: create a case, append recovery-attempt evidence, and withdraw an unexecuted case within role scope.
- `debt_writeoffs.approve`: dangerous, MFA, mandatory dual control for every amount. Maker and checker both hold this permission; the proposer may be the maker. The two approvers must be different people. This does not require a third approver.
- `debt_writeoffs.policy.manage`: dangerous, dual control over policy versions.
- `debt_writeoffs.record_recovery`: dangerous, dual control over a later full external-recovery record (§7).

No agent-facing approval or mutation exists. The ordinary `agents.release_risk_freeze` permission remains separate. Approval never implies it. PostgreSQL-resolved permissions, tenant boundary, actor status, MFA and payload hash are revalidated at execution; a revoked permission makes an existing approval unusable.


---

<a id="src068-s008"></a>

## SRC068-S008 — 5. Atomic execution and recovery race

Original source lines 58–81. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Atomic execution and recovery race

Every case execution runs under the shared tenant report-admission gate and account serialization of `backend/04 §5`. Lock the account first, then the target obligation, the case, and its approval row; never lock a case/approval and wait for its account. Case-only edits may lock only their case but may not acquire financial locks afterward. Case creation and eligibility changes also use account → obligation → case ordering.

In one pure-DB commit:

1. Validate `APPROVED`, matching sealed payload, effective approved loss policy, two valid distinct approvers, and unexpired authority.
2. Validate obligation `OUTSTANDING`, full amount/currency/original linkage, no posted reversal and no executed write-off.
3. If AVAILABLE now suffices for full recovery, refuse write-off with `INVALID_STATE_TRANSITION` and leave it actionable for explicit staff recovery evaluation (`POST /backoffice/v1/pending-reversals/evaluate`, `ledger.reverse` + MFA, Flow 23). The command processes existing AVAILABLE oldest-first without a new credit; do not forgive presently recoverable debt or fabricate a top-up.
4. Set obligation `WRITTEN_OFF`, `written_off_case_id`, `written_off_at`; leave `posted_reversal_entry_id` and `posted_at` null.
5. Set case `EXECUTED`, execution time, and approval `EXECUTED`; append audit/state evidence and outbox `debt_write_off.case_changed` (transition EXECUTE) plus `pending_reversal.written_off`.

The write-off's report time follows the admitted financial-event timestamp in `backend/04 §4`, not the time the proposal was created. No ledger append, balance projection update, provider operation, tenant-loss ledger, or transfer occurs.

**Race outcomes:**

- A credit and Flow 23 win first: obligation becomes `POSTED`; write-off execution does nothing financially, marks the active case `SUPERSEDED`, records the winner, and invalidates its unused approval.
- Write-off wins first: subsequent Flow 23 selects only `OUTSTANDING`; it does not recover this debt again. Independently due credits still post normally and other obligations remain eligible.
- Duplicate execution/approval: immutable case reference, one-executed-case constraint, obligation CAS and approval CAS return the existing outcome without a second resolution.
- Crash or timeout: resolution, case outcome, approval consumption, and audit/outbox commit together or all roll back. Retry reacquires gates/locks and reads the committed state.
- No credit arrives: no background worker posts a reversal. Cases may remain open with ageing alerts; staff may execute write-off only after satisfying this document's policy and approval gates.

When one oldest obligation is written off, later credit evaluation continues oldest-first over the remaining `OUTSTANDING` set. It does not reinterpret a written-off obligation as a posted prefix member.


---

<a id="src068-s009"></a>

## SRC068-S009 — 6. Restrictions and reporting

Original source lines 82–87. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Restrictions and reporting

Write-off does not activate/unblock/release the agent, revoke unrelated risk restrictions, or alter in-flight provider work. Zero outstanding obligations permits staff to consider a separate risk-release decision, subject to the agent lifecycle and any other blocking reason. A write-off is not proof that the agent is safe to reactivate.

Reports must show distinct values: outstanding debt, debt recovered by posted reversals, gross written-off amount, later externally recovered written-off amount, and net unrecovered write-off. Do not mix these with funding, spendable float, transaction volume, LalaPay revenue, or cash received. Write-off changes the obligation memo section but leaves tenant float-control liability unchanged. Written-off history remains accessible through the obligation, case, agent detail, original entry, and audit screens. Final daily artifacts follow `domains/20` revision rules; a subsequent write-off appears on its admitted event day, without rewriting the original entry or a published statement.


---

<a id="src068-s010"></a>

## SRC068-S010 — 7. Money arrives after write-off

Original source lines 88–101. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Money arrives after write-off

A later agent float credit is **not** external recovery of written-off debt; it remains the agent's float and only currently `OUTSTANDING` obligations may consume it through Flow 23. Do not reopen the old obligation or run Flow 21 against its original entry: the preserved obligation prevents a second reversal path even in `WRITTEN_OFF`.

If the agent later pays the designated loss-bearing party outside LalaPay, staff may record the fact only when the effective approved policy explicitly permits **full external recovery**. Otherwise append the observation/evidence to the case, raise a finance action, and leave recovery recording disabled until policy approval. Receipt of money must not be fabricated from a promise or an unverified bank slip.

`debt_write_off_recoveries` use permanent `DWR-` references and `OPEN → APPROVAL_PENDING → APPROVED → RECORDED`, with pre-record `REJECTED`/`WITHDRAWN` exits. Submission seals written-off case, full amount/currency, policy version, actual receipt date, `recipient_party_type`/`recipient_party_reference`, normalized external reference token/scope, reason and clean evidence hashes. `debt_writeoffs.record_recovery` requires two distinct approvers and MFA. Under report admission then account → obligation → case → recovery → approval locks, verify the original case remains EXECUTED, no other RECORDED recovery exists, received amount equals the full write-off amount, and evidence proves payment to the authorized recipient. Record the receipt and `debt_write_off.recovery_recorded` atomically. This is an evidence record of an external receipt: **no agent ledger entry, no float credit/debit, no reversal, no obligation reopening**.

One RECORDED recovery per write-off and permanent `(tenant_id, external_scope, external_reference_token)` dedup prevent duplicate recognition. A 10,000-birr write-off followed by verified 10,000-birr external payment shows gross write-off 10,000, recovery after write-off 10,000, net unrecovered 0; the obligation remains historically `WRITTEN_OFF`. A later 3,000-birr payment is a partial collection: record an observation and escalate, but the structured recovery operation is disabled in this release. Do not mislabel it as full recovery or grant float.

A disputed or mistaken RECORDED receipt cannot be edited/deleted or silently offset. Staff with `debt_writeoffs.record_recovery`, fresh MFA and the current version may call `POST /backoffice/v1/debt-recoveries/{ref}/disputes` with reason/evidence and Idempotency-Key. `RecordDebtRecoveryDispute` locks the existing receipt under report admission and the normal account/obligation/case order, verifies RECORDED, and appends immutable audit evidence plus `debt_write_off.recovery_disputed` in one commit. Its live verification projection becomes DISPUTED while the original receipt remains RECORDED; it no longer contributes to verified-recovery totals. Duplicate retries do not create another dispute outcome or recovery. The append-only recovery-entity audit event stores prior/current projection version and canonical payload hash; version CAS and existing dispute fact are the durable replay backstop.

Preserve original receipt, review notes and published artifacts; an incorrect published report uses the separately authorized statement-revision workflow. Dispute resolution that would replace a receipt or restore verified status is disabled pending an explicit policy decision; staff may append review notes/evidence only. No amount, external reference, beneficiary or original receipt edits, second recovery record, ledger entry or float change are permitted. Actual return/refund of external cash remains the authorized recipient's documented off-platform process; this workflow cannot move it.


---

<a id="src068-s011"></a>

## SRC068-S011 — 8. API, audit, errors, and acceptance

Original source lines 102–108. Mapping: document-level fallback. Review queue: E1.06, E2.07, E3.07, E3.09, E13.03, E13.04, E13.05, E14.01, E14.05, E16.03, U3.04, U11.05, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. API, audit, errors, and acceptance

API contracts live in `api/05`; each mutation requires Kind-1 idempotency plus permanent case/obligation/receipt identity (`api/08`). Tenant ownership is checked before exposing whether a case exists. Use exactly `domains/17 §12` event names: `debt_write_off.case_changed` for case lifecycle actions, `pending_reversal.written_off` for obligation resolution, `debt_write_off.recovery_recorded` and `debt_write_off.recovery_disputed` for receipt facts, and `debt_policy.changed` for policy actions. `case_changed` carries typed transition (`CREATE`, `SUBMIT`, `APPROVE`, `REJECT`, `WITHDRAW`, `SUPERSEDE`, `EXECUTE`), prior/current state and resource version; policy change likewise carries its typed action. Audit carries actor IDs, immutable payload/policy/evidence hashes, old/new states, reason, correlation ID, and event time. Notifications contain references and permitted summaries, never raw payment evidence. Generic case events never imply that a balance changed.

Errors use existing codes: `FORBIDDEN`, `MFA_REAUTH_REQUIRED`, `DUAL_APPROVAL_REQUIRED`, `INVALID_STATE_TRANSITION`, `STALE_RESOURCE_VERSION`, `IDEMPOTENCY_PAYLOAD_MISMATCH`, `VALIDATION_FAILED` with a safe policy/evidence explanation. Ageing follows `operations/10`: write-off review is not a reason to suppress outstanding-debt alerts.

Binding scenarios for `qa/04–06/09`: 10,000 full write-off leaves every float number unchanged; missing/retired/unconsented loss policy blocks; same-user checker denied; partial/excess rejected; recovery vs write-off in both orders; duplicate approval after cache expiry; crash at each state change; written-off debt excluded from Flow 23 and direct reversal; smaller newer obligation recoverable after older write-off; agent remains frozen; no unrelated block removed; later full external receipt recorded once; partial receipt observation produces no false recovery; duplicate receipt/evidence mismatch/dispute remain auditable. These are required tests, not evidence of software execution in this documentation release.
