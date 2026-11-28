# Source guide — domains/06

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/06-PENDING-REVERSALS.md](../baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md). SHA-256: `95b4d92331ecb0a07f552d9089ae689c946f5574715fb5d71757242d6294cd97`.

Primary planning allocation: [E3](../../engineering/E03/README.md). Consuming work packages: [E1.06](../../engineering/E01/E1.06/README.md), [E3.02](../../engineering/E03/E3.02/README.md), [E3.06](../../engineering/E03/E3.06/README.md), [E3.07](../../engineering/E03/E3.07/README.md), [E4.02](../../engineering/E04/E4.02/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E13.03](../../engineering/E13/E13.03/README.md), [E13.04](../../engineering/E13/E13.04/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [U3.01](../../ui/U03/U3.01/README.md), [U3.02](../../ui/U03/U3.02/README.md), [U3.03](../../ui/U03/U3.03/README.md), [U3.04](../../ui/U03/U3.04/README.md), [U3.05](../../ui/U03/U3.05/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U18.02](../../ui/U18/U18.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC044-S001: Document preamble and metadata](#src044-s001)
- [SRC044-S002: DOMAINS 06 — PENDING REVERSALS](#src044-s002)
- [SRC044-S003: Deferred full-amount reversal obligations under the no-negative-float invariant](#src044-s003)
- [SRC044-S004: 1. Purpose](#src044-s004)
- [SRC044-S005: 2. Scope / Non-goals](#src044-s005)
- [SRC044-S006: 3. Definitions](#src044-s006)
- [SRC044-S007: 4. Why this design (decision record)](#src044-s007)
- [SRC044-S008: 5. Creation](#src044-s008)
- [SRC044-S009: 6. Evaluation (auto-posting)](#src044-s009)
- [SRC044-S010: 7. Starvation, aging, recourse](#src044-s010)
- [SRC044-S011: 8. Staff surfaces](#src044-s011)
- [SRC044-S012: 9. Authorization](#src044-s012)
- [SRC044-S013: 10. Errors](#src044-s013)
- [SRC044-S014: 11. Concurrency & idempotency](#src044-s014)
- [SRC044-S015: 12. Audit & observability](#src044-s015)
- [SRC044-S016: 13. Edge cases](#src044-s016)
- [SRC044-S017: 14. Failure modes](#src044-s017)
- [SRC044-S018: 15. Tests](#src044-s018)
- [SRC044-S019: 16. Acceptance criteria](#src044-s019)
- [SRC044-S020: 17. Open decisions](#src044-s020)
- [SRC044-S021: 18. Dependencies](#src044-s021)
- [SRC044-S022: 19. Implementation notes](#src044-s022)

<a id="src044-s001"></a>

## SRC044-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/06
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.0
---


---

<a id="src044-s002"></a>

## SRC044-S002 — DOMAINS 06 — PENDING REVERSALS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 06 — PENDING REVERSALS

---

<a id="src044-s003"></a>

## SRC044-S003 — Deferred full-amount reversal obligations under the no-negative-float invariant

Original source lines 11–18. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Deferred full-amount reversal obligations under the no-negative-float invariant

**Classification:** NORMATIVE. Normative owner of PendingReversal business lifecycle, evaluation policy, starvation handling, and staff/reporting surfaces. Posting mechanics: `backend/04` Flows 21–23. Physical table: `database/03 §6`. RISK_FROZEN lifecycle consequences: `domains/02` (agent lifecycle) — cited here.
**Source requirements:** Spec §3.5 (RISK_FROZEN), §38.4, §39.25, §46.5.1–3, §49.28, §50.1.1.
**Operations companion:** `operations/10-PENDING-REVERSAL-RUNBOOK.md`.

---


---

<a id="src044-s004"></a>

## SRC044-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Reconcile two absolute rules that collide: (a) some already-posted ledger entries must be reversed (fraud, verified error), and (b) the ledger balance may never go negative and no entry is ever edited (Spec §46.1–46.2). When the required reversal exceeds current balance, the obligation is **recorded, frozen around, and satisfied later in full or resolved by an approved obligation-only write-off (`domains/30`)** — never partially, never by rewriting history, never by negative balance (Spec §49.28).


---

<a id="src044-s005"></a>

## SRC044-S005 — 2. Scope / Non-goals

Original source lines 23–26. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: when obligations are created, what they freeze, how they auto-satisfy, how they age, what staff and reports see. Not in scope: what constitutes sufficient evidence to demand a reversal (risk policy, `domains/15` + tenant procedure), the reversal ledger mechanics themselves (`backend/04` Flow 21), actual collection/legal terms and loss ownership (tenant approval remains required under D-50.1.1); the controlled write-off mechanism is `domains/30`.


---

<a id="src044-s006"></a>

## SRC044-S006 — 3. Definitions

Original source lines 27–32. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions

- **Obligation**: one `pending_reversals` row: exactly one per original ledger entry (`ux_pending_per_original`), full original-relevant amount, `OUTSTANDING → POSTED` for full ledger recovery, or `OUTSTANDING → WRITTEN_OFF` through `domains/30`. WRITTEN_OFF has no REVERSAL entry and must never be reported as recovered.
- **Evaluation**: the oldest-first posting attempt executed inside every credit-posting transaction for a RISK_FROZEN agent's account (Flow 23).
- **Starvation**: an obligation that remains OUTSTANDING because credits never accumulate enough balance.


---

<a id="src044-s007"></a>

## SRC044-S007 — 4. Why this design (decision record)

Original source lines 33–41. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Why this design (decision record)

Alternatives rejected by the specification, recorded so engineering does not "improve" them back in (Spec §49.28, master-prompt guardrails):

- **Negative balance** — violates §46.2; converts a bookkeeping obligation into implicit credit.
- **Partial reversals** — fragments the audit trail; one ledger-recovered obligation must map to exactly one full REVERSAL entry (§46.5.2); approved write-off resolves the separate record with no ledger entry; the schema makes partial posting unrepresentable (`database/03 §6.3`).
- **Editing/voiding the original entry** — violates append-only (§46.1).
- **Blocking all agent activity including in-flight provider work** — impossible: the player may already be credited; started provider operations must complete (§3.6 system override), which is precisely why obligations can outlive balance.


---

<a id="src044-s008"></a>

## SRC044-S008 — 5. Creation

Original source lines 42–53. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Creation

*Mechanics: Flow 22. Triggered when a required debit-direction reversal fails the full-amount **AVAILABLE** guard of Flow 21 (audit P0-001/INV-013 basis), initiated by permissioned risk staff (`agents.risk_freeze` context) or an approved automated fraud workflow.*

Effects in one transaction: obligation row (amount, reason, evidence_refs, created_by) + agent → `RISK_FROZEN` + P1 risk alert + audit + outbox. Fan-out consequences (via outbox, each individually guarded):

- Any PROCESSING withdrawals of the agent freeze (`domains/10 §8.1`).
- While OUTSTANDING (invariant §46.5.3): **no** new assignments, routing exposures, hard holds, manual deposits, or PAYOUT_CLAIMED transitions for the agent. Enforced at each creation point's lifecycle guard (`domains/02` disposition matrix), not by a single global switch — every flow re-checks under its own lock.
- Already-started provider operations complete normally; in-flight deposit hard holds **still convert to their required debits** (the player may already be credited) — this is the sanctioned path by which balance can *decrease* while frozen (Spec §38.4 starvation note).

Multiple obligations per agent are permitted (distinct originals); evaluation orders them oldest-first.


---

<a id="src044-s009"></a>

## SRC044-S009 — 6. Evaluation (auto-posting)

Original source lines 54–76. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Evaluation (auto-posting)

*Mechanics: Flow 23 — runs inside the same agent-float-account-locked transaction as **every credit posting** to a RISK_FROZEN agent: withdrawal credits (Flow 12), admin top-ups (17), commission credits (19), credit adjustments (20), credit reversals (21), exception credits (24), and transfer/correction recipient credits (25).*

Policy points this document fixes:

1. **The independently-due credit always posts first.** Obligations never block or reduce a credit the agent is owed; they consume the resulting balance immediately after, in the same commit.
2. **Oldest-first, full-or-skip-stop:** obligations are scanned by `(created_at,id)` among only OUTSTANDING rows; each posts in full if **AVAILABLE** suffices (P0-001 basis); scanning **stops at the first unfit obligation** (no skipping ahead to smaller newer ones — deterministic, gaming-proof ordering per Spec §38.4.7; a "best-fit" strategy is explicitly rejected).
3. **No background poster.** The sweeper only alerts on age; it never posts (it would race the serialized in-credit evaluation — Spec §38.4 final rule). All posting happens under the account lock. CHG-0007 additionally permits the explicit staff recovery-evaluation command below; no scheduler/background poster is added.
4. **RISK_FROZEN exit is never automatic.** Zero outstanding obligations is necessary but not sufficient: exit requires explicit release by staff holding `agents.release_risk_freeze` (dangerous permission) — Spec §3.5. The release action validates the zero-outstanding precondition inside its transaction.

**Explicit staff evaluation (CHG-0007):** when existing AVAILABLE becomes sufficient without a new credit (for example, a hold is released), staff with `ledger.reverse` and MFA may run `EvaluateOutstandingObligations` for the account through `POST /backoffice/v1/pending-reversals/evaluate` with `agent_ref`, permanent `operation_reference`, and reason. It acquires the normal report-admission/account locks, evaluates all OUTSTANDING rows oldest-first/full-or-stop, and posts no fabricated top-up. The actor cannot select a newer/smaller obligation to bypass FIFO. Reason and existing obligation evidence are audited. This is an additional trigger of Flow 23, not a different recovery algorithm or permission to unfreeze. Duplicate/no-op runs are safe and visible. The command persists an immutable `obligation_evaluation_runs` receipt in the same commit, unique on `(tenant_id, operation_reference)`, binding actor/account/payload and recording posted obligation/entry IDs and the no-op result when applicable. A retry after response-cache expiry returns that original receipt and must not rescan newly created obligations. A fresh staff intent supplies a new operation_reference.

Worked example (Spec §39.25 pattern):

```text
Obligations: O1 = 4,000 (day 1), O2 = 1,500 (day 3). Balance: 500. Frozen.
Day 5: withdrawal credit +3,000 → balance 3,500 → O1 (4,000) unfit → stop.
Day 6: top-up +2,000 → balance 5,500 → O1 posts (−4,000) → balance 1,500
        → O2 (1,500) fits → posts (−1,500) → balance 0. Both POSTED.
Staff verifies zero outstanding → explicit release → agent leaves RISK_FROZEN.
```


---

<a id="src044-s010"></a>

## SRC044-S010 — 7. Starvation, aging, recourse

Original source lines 77–84. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Starvation, aging, recourse

Because in-flight deposit debits still post (§5) and no new revenue-generating work is assigned, an obligation can remain OUTSTANDING indefinitely. Required handling:

- **Aging alerts:** OUTSTANDING age thresholds → escalating alerts (P2 at tenant-configured age, P1 beyond; `operations/02` thresholds), surfaced per tenant and per agent.
- **Reporting:** obligations appear in reconciliation and closing contexts as a **separate outstanding-obligations section — they are not ledger entries until posted** (Spec §38.4.10) and never netted into balances.
- **Recourse:** `domains/30` defines mandatory dual-approved, full-remaining-amount write-off with policy/evidence validation. It changes OUTSTANDING to WRITTEN_OFF, records a resolution case, and creates no ledger entry/float. D-50.1.1 actual collection terms and consented loss owner remain required; until an effective policy enables execution, the obligation persists, freeze and alerts continue. Partial collection/write-off is disabled. Later external recovery is separately evidenced under an explicit approved policy; it never reopens or automatically debits the written-off obligation.


---

<a id="src044-s011"></a>

## SRC044-S011 — 8. Staff surfaces

Original source lines 85–94. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Staff surfaces

*(UI detail: `frontend/03`; this section fixes required capabilities.)*

- **Obligation list** (tenant backoffice, risk permission): agent, original entry (type/amount/date, link), obligation amount, age, reason, evidence, status, posted entry link when POSTED; write-off case/policy/approvers and write-off date when WRITTEN_OFF, plus later external receipt/dispute history if any.
- **Agent detail banner** for RISK_FROZEN agents: outstanding total, oldest age, blocking effects summary.
- **Creation screen** (risk staff): original-entry picker (only entries without existing reversal/obligation — mirrors the DB exclusivity), amount (prefilled, full), mandatory reason + evidence refs; MFA re-auth; confirmation shows the freeze consequences.
- **Release screen** (`agents.release_risk_freeze`): shows zero-outstanding verification result; blocked while any obligation is OUTSTANDING.
- No edit/delete/partial posting exists. The controlled write-off action opens the linked case in `domains/30`, where unexecuted proposals have reject/withdraw exits; it never edits the original debt amount.


---

<a id="src044-s012"></a>

## SRC044-S012 — 9. Authorization

Original source lines 95–98. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Authorization

Creation: permissioned risk staff (dangerous-class context; MFA). Release of RISK_FROZEN: `agents.release_risk_freeze` (dangerous, Spec §3.5). Viewing: risk/finance permissions per `security/03`. Dual-control threshold question for large financial staff actions (ODR §50.9) applies to creation if the owner opts in — the `dual_approval_requests` mechanism is available.


---

<a id="src044-s013"></a>

## SRC044-S013 — 10. Errors

Original source lines 99–102. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Errors

Attempted second obligation on the same original ⇒ conflict (`ux_pending_per_original`). Direct REVERSAL attempt while an obligation in any status exists for that original ⇒ app guard rejection (cross-table rule, `database/03 §4` note). Release attempt with outstanding obligations ⇒ validation error naming the count.


---

<a id="src044-s014"></a>

## SRC044-S014 — 11. Concurrency & idempotency

Original source lines 103–106. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Concurrency & idempotency

All posting is serialized under the account lock in credit transactions or explicit staff evaluations (Flow 23); the obligation rows themselves are `FOR UPDATE`-locked during evaluation. Duplicate credit deliveries are already idempotent upstream (ledger finality uniqueness), so evaluation cannot run twice for one credit. Two staff creating obligations for the same original ⇒ unique constraint arbitration. Property: each Flow 23 run posts a prefix of the remaining OUTSTANDING sequence ordered by `(created_at,id)`. WRITTEN_OFF rows are excluded, not misclassified as POSTED. Write-off locks account → obligation → case → approval; creation/recovery/write-off races have one serialized winner (`domains/30 §5`). Transfer legs are ineligible as obligation originals; full paired correction belongs to Flow 25.


---

<a id="src044-s015"></a>

## SRC044-S015 — 12. Audit & observability

Original source lines 107–110. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Audit & observability

Creation, each posting, write-off case/resolution, and release are distinct audit events with evidence refs and correlation IDs; posting audit links obligation ↔ REVERSAL entry (both directions also in schema). Metrics: outstanding count/total/oldest-age per tenant and global; postings per day; time-to-recovery distribution separate from time-to-write-off; written-off gross amount and later verified external recovery separately; starvation flag count (age > threshold). P1 on creation (Spec §38.4.3) and on projection drift involving obligated accounts.


---

<a id="src044-s016"></a>

## SRC044-S016 — 13. Edge cases

Original source lines 111–117. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Edge cases

- Obligation created while a credit is mid-flight ⇒ the credit's Phase-C evaluation sees the committed obligation (account lock orders them) — either order is safe.
- Agent also BLOCKED for unrelated reasons ⇒ lifecycle precedence handled in `domains/02`; obligations attach to the account regardless of concurrent statuses.
- Original entry itself later disputed ⇒ history immutable; corrections are new typed entries; the obligation's evidence trail records the dispute.
- Tenant offboarding with outstanding obligations ⇒ offboarding checklist (`infrastructure`/`operations/01`) requires explicit disposition per an approved recourse policy through `domains/30`, or retains unresolved obligations when no policy exists; records are preserved (Spec §48.3).


---

<a id="src044-s017"></a>

## SRC044-S017 — 14. Failure modes

Original source lines 118–121. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Failure modes

Missed evaluation due to crash mid-credit ⇒ impossible to half-apply: evaluation shares the credit's transaction; either both committed or neither. Alert-sweeper outage ⇒ posting unaffected (sweeper never posts); alerting gap covered by Health Center metric absence detection.


---

<a id="src044-s018"></a>

## SRC044-S018 — 15. Tests

Original source lines 122–125. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Tests

`qa/05` properties: one-obligation-per-original; full-or-nothing posting; oldest-first-prefix property (§11); posting only via shared credit or explicit authorized staff-evaluation triggers (static + runtime assertion); credit-always-posts-first. `qa/06` races: obligation creation vs concurrent withdrawal credit; two credits racing over one obligation (exactly one posts it); creation vs Flow 21 direct reversal (exactly one path succeeds). Scenario: the §6 worked example end-to-end incl. staff release gating. Freeze-effect matrix: each of the five blocked creations (assignment/exposure/hold/manual/payout-claim) rejected while OUTSTANDING, and each in-flight completion still permitted.


---

<a id="src044-s019"></a>

## SRC044-S019 — 16. Acceptance criteria

Original source lines 126–129. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Acceptance criteria

Spec §38.4 rules 1–10 and invariants §46.5.1–3 each trace to an implemented mechanism + test (consistency matrix rows); staff surfaces expose no partial/edit paths; release is impossible with outstanding obligations; aging alerts fire at configured thresholds in staging simulation.


---

<a id="src044-s020"></a>

## SRC044-S020 — 17. Open decisions

Original source lines 130–133. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Open decisions

D-50.1.1: actual tenant loss allocation, contractual collection and optional full external-recovery terms require approved policy. Partial collection is intentionally disabled. The technical write-off lifecycle is defined in `domains/30`, not an undecided implementation placeholder.


---

<a id="src044-s021"></a>

## SRC044-S021 — 18. Dependencies

Original source lines 134–137. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Dependencies

`backend/04` Flows 12, 17, 19–25; `domains/30/31`; `database/03 §6`; `domains/02` (RISK_FROZEN semantics + disposition matrix); `domains/10 §8` (freeze fan-out); `domains/15` (evidence/case sources); `operations/10`.


---

<a id="src044-s022"></a>

## SRC044-S022 — 19. Implementation notes

Original source lines 138–140. Mapping: document-level fallback. Review queue: E1.06, E3.02, E3.06, E3.07, E4.02, E8.05, E8.07, E13.03, E13.04, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U13.04, U14.07, U18.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 19. Implementation notes

`evaluatePendingReversals()` has exactly two authorized entry points: the shared `ledgerAppend()` credit branch for RISK_FROZEN accounts, and the explicit `EvaluateOutstandingObligations` staff command. Both enforce account serialization and the identical FIFO/full-or-stop algorithm; code review rejects other call sites and all sweeper-side posting. The RISK_FROZEN flag is read from the locked agent row within the same transaction (never cached).
