# Source guide — database/05

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md). SHA-256: `85da89bcc248906661bef637262ff03f3878b1822f372694f583bb1f9ddf175d`.

Primary planning allocation: [E7](../../engineering/E07/README.md). Consuming work packages: [E7.01](../../engineering/E07/E7.01/README.md), [E7.02](../../engineering/E07/E7.02/README.md), [E7.04](../../engineering/E07/E7.04/README.md), [E7.06](../../engineering/E07/E7.06/README.md), [E7.07](../../engineering/E07/E7.07/README.md), [E15.01](../../engineering/E15/E15.01/README.md), [E4.03](../../engineering/E04/E4.03/README.md), [E7.03](../../engineering/E07/E7.03/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E2.05](../../engineering/E02/E2.05/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E16.03](../../engineering/E16/E16.03/README.md), [E0.05](../../engineering/E00/E0.05/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [E7.09](../../engineering/E07/E7.09/README.md), [E18.01](../../engineering/E18/E18.01/README.md), [E3.08](../../engineering/E03/E3.08/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E14.03](../../engineering/E14/E14.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC032-S001: Document preamble and metadata](#src032-s001)
- [SRC032-S002: DATABASE 05 — WITHDRAWAL SCHEMA](#src032-s002)
- [SRC032-S003: Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths](#src032-s003)
- [SRC032-S004: 1. Purpose](#src032-s004)
- [SRC032-S005: 2. Scope / Non-goals](#src032-s005)
- [SRC032-S006: 3. `withdrawal_requests` — column semantics and write timeline](#src032-s006)
- [SRC032-S007: 3.1 Status × satellite/side-effect map (reconciliation contract)](#src032-s007)
- [SRC032-S008: 4. `withdrawal_assignments` — history discipline](#src032-s008)
- [SRC032-S009: 5. `withdrawal_payout_destination_snapshots`](#src032-s009)
- [SRC032-S010: 6. `withdrawal_reason_snapshots`](#src032-s010)
- [SRC032-S011: 6.1 `tenant_withdrawal_reasons` usage discipline](#src032-s011)
- [SRC032-S012: 7. Query paths and their indexes](#src032-s012)
- [SRC032-S013: 8. Authorization](#src032-s013)
- [SRC032-S014: 9. Concurrency](#src032-s014)
- [SRC032-S015: 10. Audit & events](#src032-s015)
- [SRC032-S016: 11. Retention & partitioning](#src032-s016)
- [SRC032-S017: 12. Edge cases / failure modes](#src032-s017)
- [SRC032-S018: 13. Tests / acceptance criteria](#src032-s018)
- [SRC032-S019: 14. Open decisions](#src032-s019)
- [SRC032-S020: 15. Dependencies / implementation notes](#src032-s020)
- [SRC032-S021: Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0](#src032-s021)
- [SRC032-S022: Release 2.0 consumption and projection clarification](#src032-s022)

<a id="src032-s001"></a>

## SRC032-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.1
---


---

<a id="src032-s002"></a>

## SRC032-S002 — DATABASE 05 — WITHDRAWAL SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 05 — WITHDRAWAL SCHEMA

---

<a id="src032-s003"></a>

## SRC032-S003 — Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths

Original source lines 11–17. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Withdrawal table group: column semantics, assignment history, reason snapshots, freeze fields, and query paths

**Classification:** NORMATIVE sub-owner (under `database/02`) for the withdrawal table group's column semantics and query paths. Shapes fixed by `database/02 §5.7–5.8, §6` and `database/02 §5.3` (reasons). State machine + freeze regime: `domains/10`; reason engine semantics: `domains/11`; flows: `backend/04` Flows 7–16.
**Source requirements:** Spec §16 (all), §17.7, §33.3, §38, §39.11–39.17, §46.5, §47.

---


---

<a id="src032-s004"></a>

## SRC032-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Bind every withdrawal column and satellite to its writer, phase, and consumer, so the most dangerous state machine in the platform (money leaves the agent's real-world account before our ledger moves) is implemented against an unambiguous physical contract.


---

<a id="src032-s005"></a>

## SRC032-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Tables: `withdrawal_requests`, `withdrawal_assignments`, `withdrawal_payout_destination_snapshots`, `withdrawal_reason_snapshots`, plus usage discipline of `tenant_withdrawal_reasons`. Holds/ledger/registry: `database/03`. No new shapes.


---

<a id="src032-s006"></a>

## SRC032-S006 — 3. `withdrawal_requests` — column semantics and write timeline

Original source lines 26–43. Mapping: section-level. Review queue: E7.01, E7.02, E7.04, E7.06, E7.07. Basis: Column write timeline covers creation, provider hold, assignment, payout claim and frozen entry.

## 3. `withdrawal_requests` — column semantics and write timeline

DDL: `database/02 §5.7`.

| Column | Written by | When | Mutability |
|---|---|---|---|
| `reference`, `player_ref_id`, `integration_id`, `payment_method_id`, `amount`, `currency` | creation | CREATED insert | immutable — the amount never changes; partial payout does not exist |
| `status` | flows | CAS per `domains/10` | controlled |
| `assignment_version` | routing/redirect | incremented in the same commit that writes the new `withdrawal_assignments` row (Spec §17.7) | monotonic; CAS-carried by every agent action |
| `redirect_count` | redirect flow | incremented per REDIRECT execution | monotonic; CHECK ≤ `max_reassignments` |
| `max_reassignments` | creation | snapshotted from tenant config (Spec §16.10) — later config changes never affect in-flight requests | immutable |
| `provider_hold_ref` | hold flow | PLAYER_BALANCE_HELD entry (Phase C of Flow 7) | write-once |
| `payout_external_ref_id` | claim flow | PAYOUT_CLAIMED commit, after registry insert (Flow 11) | write-once; CHECK couples it to claimed+ statuses |
| `provider_finality_ref` | finalize flow | CONFIRMED path finality | write-once |
| `agent_confirmed_unpaid` | cancel/redirect guard | snapshot of the agent's §16.16 attestation at reason submission | write-once per assignment action; nullable = never asked |
| `frozen_at` | freeze entry | FROZEN_FOR_REVIEW entry commit | cleared only by freeze exit (write pattern: set/null under CAS) |
| `resolved_by_staff` | freeze exits / staff exception | dual-approved execution | write-once FALSE→TRUE |


---

<a id="src032-s007"></a>

## SRC032-S007 — 3.1 Status × satellite/side-effect map (reconciliation contract)

Original source lines 44–62. Mapping: section-level. Review queue: E7.01, E7.06, E7.07, E15.01. Basis: Status-to-side-effect reconciliation includes finality, holds, assignment and frozen posture.

### 3.1 Status × satellite/side-effect map (reconciliation contract)

```text
PLAYER_BALANCE_HELD+   ⇒ provider_hold_ref set; ProviderOperation(holdWithdrawal)=SUCCESS
AGENT_ASSIGNED+        ⇒ exactly one unrevoked withdrawal_assignments row;
                          withdrawal_payout_destination_snapshots row exists
PROCESSING             ⇒ same; agent action window open (no financial rows yet)
FROZEN_FOR_REVIEW      ⇒ frozen_at set; assignment retained (not revoked) —
                          the frozen assignee is still "the" assignee pending verdict
PAYOUT_CLAIMED+        ⇒ payout_external_ref_id set (registry row exists)
CONFIRMED (normal path) ⇒ ledger WITHDRAWAL_CREDIT posted (one, ux_ledger_finality);
                          ProviderOperation(confirmWithdrawal)=SUCCESS;
                          PendingReversal evaluation ran inside the credit commit (Flow 23)
CANCELLED              ⇒ current assignment revoked with reason snapshot;
                          ProviderOperation(release|refund)=SUCCESS; no ledger entry
```

A status implying an absent side-effect (or vice versa) is a named mismatch class in `operations/03`.


---

<a id="src032-s008"></a>

## SRC032-S008 — 4. `withdrawal_assignments` — history discipline

Original source lines 63–72. Mapping: section-level. Review queue: E7.04, E4.03. Basis: Assignment uniqueness, redirect history and immutable effective-parent snapshots.

## 4. `withdrawal_assignments` — history discipline

DDL: `database/02 §5.8`. The two uniques are the concurrency backbone: `ux_one_unrevoked_assignment` (one active assignee ever, Spec §46.5.5) and `ux_assignee_once` (pairwise-distinct assignees — DB-enforces prior-assignee exclusion on redirect, Spec §16.19). Column notes:

- `assignment_version` mirrors the parent counter; `ux_assignment_version` makes version reuse impossible even under a buggy redirect retry.
- `revoke_cause` stores the machine cause (`REDIRECT_REASON:<snapshot id>`, `CANCELLED:<snapshot id>`, `FROZEN_EXIT_REDIRECT`, `EXHAUSTED`); human-facing text lives in the reason snapshot.
- Revocation is `revoked_at` + cause in the same commit as the successor insert (redirect) or terminal transition (cancel) — never a separate step, so no observable moment has zero or two active assignees.
- `effective_parent_agent_id` hierarchy snapshot per assignment row (Spec §38.1), as for deposits.
- Redirect handover context (Spec §16.20): what the *next* agent may see is an API-layer projection over the prior rows, gated by the ODR §50.1.5 visibility decision; the schema stores full history regardless.


---

<a id="src032-s009"></a>

## SRC032-S009 — 5. `withdrawal_payout_destination_snapshots`

Original source lines 73–76. Mapping: section-level. Review queue: E7.01, E7.03. Basis: Immutable payout destination plus cancellation for mismatch; redirects never change destination.

## 5. `withdrawal_payout_destination_snapshots`

`withdrawal_id` UNIQUE; method, `destination_masked`, `holder_name`, `pii_vault_id`, `snapshotted_at`. Immutable: a wrong destination is never edited — the request is cancelled (name-mismatch protected reason where applicable, Spec §16.3/§39.11) and a new request created. One snapshot per withdrawal (not per assignment): the destination is the *player's*, fixed at creation; redirects change the agent, never the payout target.


---

<a id="src032-s010"></a>

## SRC032-S010 — 6. `withdrawal_reason_snapshots`

Original source lines 77–80. Mapping: section-level. Review queue: E7.03, E12.01. Basis: Append-only reason facts feed snapshot-based ranking; no historical reclassification.

## 6. `withdrawal_reason_snapshots`

`(withdrawal_id, assignment_version)` UNIQUE — one reason event per acted-on assignment. Columns copy the reason row *as used*: `reason_id`, `code`, `version`, `label`, `category`, `action`, `performance_impact`, plus `agent_confirmed_unpaid` (the attestation bound to this action) and `actor_type/actor_id` (agent vs staff exception, Spec §16.11). Append-only. **Ranking reads only this table** (Spec §16.17.11, §16.21): later reason edits/deactivations can never reclassify history, and cherry-picking analysis (Spec §16.21) is computed over snapshots without rewriting them.


---

<a id="src032-s011"></a>

## SRC032-S011 — 6.1 `tenant_withdrawal_reasons` usage discipline

Original source lines 81–88. Mapping: section-level. Review queue: E7.03. Basis: Version handshake, permanent codes and protected reason administration.

### 6.1 `tenant_withdrawal_reasons` usage discipline

Shape + permanent `(tenant_id, code)` uniqueness: `database/02 §5.3`. Usage rules this group enforces:

- Agent action requests carry `reason_id + version`; the handler re-reads the reason row in the acting transaction and compares versions — mismatch ⇒ `409 REASON_CONFIGURATION_CHANGED` (no snapshot written, no transition).
- `active=FALSE` reasons are invisible to new actions but their snapshots stand; re-adding the concept reactivates the code (reactivation-not-recreation — the unconditional unique makes recreation impossible by construction).
- Protected reasons (`protected_by_saas`): trigger-assisted action-immutability per `database/02 §5.3`; full semantics app-enforced; seeded set per Spec §16.18 ships as a SaaS migration/seeder with stable codes.


---

<a id="src032-s012"></a>

## SRC032-S012 — 7. Query paths and their indexes

Original source lines 89–99. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Query paths and their indexes

| Consumer | Query shape | Index |
|---|---|---|
| Agent queue | tenant+agent actionable withdrawals via unrevoked assignment | `ux_one_unrevoked_assignment` join + `(tenant_id, agent_id)` secondary on assignments (`database/10 §4`) |
| Frozen-review workbench + Health Center | FROZEN set with age | `ix_withdrawal_frozen (frozen_at) WHERE status='FROZEN_FOR_REVIEW'` |
| Recovery worker | RECOVERY_PENDING / PROVIDER_*_PENDING aging | `ix_withdrawal_tenant_status` + ProviderOperation recovery scan (`database/02 §5.9`) |
| Redirect routing | exclusion set = prior assignees | `ux_assignee_once` component index on `(withdrawal_id, agent_id)` — the candidate filter reads prior rows by withdrawal |
| Cancellation analysis / fraud | reason snapshots by tenant/agent/category/date | snapshot-table indexes `(tenant_id, actor-agent via assignment join, created_at)` registered in `database/10 §4` |
| Support lookup | reference / payout ref / player / agent | `ux (tenant_id, reference)`; registry lookup; assignment/agent indexes |


---

<a id="src032-s013"></a>

## SRC032-S013 — 8. Authorization

Original source lines 100–103. Mapping: section-level. Review queue: E7.04, E7.08, E2.05. Basis: Current assignment authority and distinct-person staff approvals.

## 8. Authorization

Agent actions authorize against the *current unrevoked assignment* + `assignment_version` match — a revoked agent's stale action fails CAS with `STALE_ASSIGNMENT_VERSION` (Spec §39.15). Freeze exits and staff exceptions require the dual-approval record in the executing transaction (`database/02 §5.13`); reason administration is a dangerous permission (`security/03`).


---

<a id="src032-s014"></a>

## SRC032-S014 — 9. Concurrency

Original source lines 104–107. Mapping: section-level. Review queue: E7.10, E16.03. Basis: Named withdrawal races require actual CAS/unique/registry verification.

## 9. Concurrency

Owned by Flows 7–16. Schema backbone recap: parent CAS on `(status, assignment_version)`; the two assignment uniques; payout-reference registry insert before `payout_external_ref_id` write; freeze entry CAS from PROCESSING only. Redirect-vs-claim races resolve to exactly one winner at the parent CAS; the loser observes 409/refresh (`frontend/06`).


---

<a id="src032-s015"></a>

## SRC032-S015 — 10. Audit & events

Original source lines 108–111. Mapping: section-level. Review queue: E0.05, E7.04, E7.07, E7.08, E13.01. Basis: State/audit/outbox coupling and unpaid-attestation fraud linkage.

## 10. Audit & events

Every transition: state event + outbox; freeze entry/exits, redirects, cancellations, staff exceptions: audit events with actor, reason snapshot linkage, correlation ID (Spec §35). `agent_confirmed_unpaid` attestations are audit-significant (false attestation is the §16.16 fraud case — signal wired in `domains/15`).


---

<a id="src032-s016"></a>

## SRC032-S016 — 11. Retention & partitioning

Original source lines 112–115. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Retention & partitioning

Permanent financial class; RANGE (created_at) prepared. Reason snapshots and assignment history follow the parent's class — they are the evidence trail for disputes and ranking fairness.


---

<a id="src032-s017"></a>

## SRC032-S017 — 12. Edge cases / failure modes

Original source lines 116–119. Mapping: section-level. Review queue: E7.04, E7.06, E7.07, E7.09. Basis: Blocked-agent dispositions, post-payout ambiguity, exception credit and redirect exhaustion.

## 12. Edge cases / failure modes

Agent blocked while PROCESSING ⇒ freeze entry (Spec §39.21) — assignment retained per §3.1. Blocked while only AGENT_ASSIGNED ⇒ normal system redirect (Spec §39.22) — revoke+insert, no freeze. Provider confirm timeout after payout (Spec §39.17) ⇒ PROVIDER_CONFIRM_PENDING/RECOVERY_PENDING with hold-free ledger-pending posture — the normal credit posts only on finality; named Flow 24 exception-credit dispositions use their own evidence guards. The claim + registry row already pin the payout facts. Exhaustion (Spec §39.14): redirect would exceed `max_reassignments` ⇒ exhaustion policy path, never a constraint violation surprise (the CHECK is the backstop, the flow checks first).


---

<a id="src032-s018"></a>

## SRC032-S018 — 13. Tests / acceptance criteria

Original source lines 120–123. Mapping: section-level. Review queue: E7.10, E16.03. Basis: Withdrawal matrix, deterministic races, reason handshake, snapshot-only ranking and reconciliation.

## 13. Tests / acceptance criteria

`qa/04` full matrix incl. every freeze entry/exit; `qa/06`: redirect-vs-claim, duplicate claim (registry + CAS), stale-version rejection, freeze-entry vs agent-action race; constraint tests for both assignment uniques and the payout CHECK; reason-handshake tests (409 path, snapshot-on-success only); snapshot-only ranking test (edit a reason after use; scores unchanged). Acceptance: every §3.1 row has a reconciliation query; every Spec §46.5 withdrawal invariant traces to a constraint or test.


---

<a id="src032-s019"></a>

## SRC032-S019 — 14. Open decisions

Original source lines 124–127. Mapping: section-level. Review queue: E18.01, E7.09. Basis: Commercial default, handover visibility and exception-governance decisions remain unresolved.

## 14. Open decisions

ODR §50.1.2 (blocked-agent PAYOUT_CLAIMED commercial default), §50.1.5 (handover visibility), §50.1.6 (DEBIT_AND_REFUND exception governance) — schema complete under any outcome.


---

<a id="src032-s020"></a>

## SRC032-S020 — 15. Dependencies / implementation notes

Original source lines 128–132. Mapping: document-level fallback. Review queue: E7.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Dependencies / implementation notes

Deploys with E7. The §3.1 map exports from the Withdrawals module as the shared constant used by reconciliation and tests, mirroring the deposit pattern (`database/04 §14`).



---

<a id="src032-s021"></a>

## SRC032-S021 — Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0

Original source lines 133–136. Mapping: section-level. Review queue: E7.01, E7.03, E7.04, E3.08, E14.02. Basis: Finality, immutable assignment cap day, player cancellation and provider hold-revocation vocabulary.

## Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0

`withdrawal_requests` gains `finalized_at` (terminal CAS; `domains/20 §2.9`; R21); the cap-consumption day lives on **each** `withdrawal_assignments` row as its own immutable `cap_day` (a redirect's new assignment consumes on its own day while the previous row keeps its day — `domains/24 §4.3` RV-004; index R18). `withdrawal_assignments.revoke_cause` gains the values `PLAYER_CANCELLED` (`domains/27 §4`) and `PROVIDER_HOLD_REVOKED` (`domains/25 §5`) beside the existing reason-snapshot/system causes. `withdrawal_reason_snapshots.actor_type` gains `PLAYER` (`domains/11` addendum). Freeze-cause values stored on the freeze state event are the `domains/10 §8.1` registry. DDL: `database/02 §5.7/§5.8/§6`.


---

<a id="src032-s022"></a>

## SRC032-S022 — Release 2.0 consumption and projection clarification

Original source lines 137–140. Mapping: section-level. Review queue: E7.04, E7.09, E3.08, E14.03. Basis: Historical assignment windows and late-finality replacement without duplicate exception credit.

## Release 2.0 consumption and projection clarification

Each assignment carries its own event_at, settings_history_id and immutable UTC decision window (`database/02`, `domains/24`); redirect never rewrites the previous assignment's cap evidence. Player creation/cancellation caps have their separate durable event records. A Flow24 CREDIT_AGENT resolution may already have WITHDRAWAL_EXCEPTION_CREDIT when a later re-confirm sets provider_finality FINALIZED; never append a second credit or require the normal-path row above in that case. The original finality timestamp stays fixed, and changed public content queues a statement replacement (`domains/20 §2.9`).
