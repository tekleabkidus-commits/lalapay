# Source guide — operations/10

Baseline version: **1.1.0**. Classification: **OPERATIONAL**.

Unmodified source: [docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md](../baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md). SHA-256: `bdb620f7511db8c7d17bb7a69789f72f6a256c1f20f1f4a31402a070e44b3d79`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E3.07](../../engineering/E03/E3.07/README.md), [E15.04](../../engineering/E15/E15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC109-S001: Document preamble and metadata](#src109-s001)
- [SRC109-S002: OPERATIONS 10 — PENDING REVERSAL RUNBOOK](#src109-s002)
- [SRC109-S003: Creating, monitoring, and releasing PendingReversal obligations](#src109-s003)
- [SRC109-S004: Debt write-off and later recovery procedure (CHG-0007)](#src109-s004)

<a id="src109-s001"></a>

## SRC109-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.07, E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/10
doc_version: 1.1.0
status: OPERATIONAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src109-s002"></a>

## SRC109-S002 — OPERATIONS 10 — PENDING REVERSAL RUNBOOK

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.07, E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 10 — PENDING REVERSAL RUNBOOK

---

<a id="src109-s003"></a>

## SRC109-S003 — Creating, monitoring, and releasing PendingReversal obligations

Original source lines 11–42. Mapping: document-level fallback. Review queue: E3.07, E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Creating, monitoring, and releasing PendingReversal obligations

**Classification:** Operational (binding on risk staff). Companion to `domains/06`.
**Source:** `domains/06` (all), `backend/04` Flows 21–23, `security/03 §3` (risk permissions), Spec §38.4, §50.1.1.

---

**When this applies:** a posted ledger entry must be reversed (confirmed fraud, verified error), but the required full-amount debit-reversal exceeds current balance — so it becomes a recorded obligation and the agent enters RISK_FROZEN until all outstanding obligations are resolved and staff separately authorize release.

**Creating an obligation (`ledger.create_pending_reversal`, MFA, evidence mandatory):**
1. Establish the facts first (fraud case CONFIRMED or verified-error documentation) — creation is a *consequence* of established facts, not an investigation tool.
2. Select the original entry (the picker shows only entries without an existing reversal/obligation — the exclusivity is enforced).
3. Amount is the full original-relevant amount (prefilled; no partial — partials are unrepresentable).
4. Attach evidence + reason. Confirm — the screen shows the freeze consequences (no new work for the agent; PROCESSING withdrawals freeze).
5. Outcome: obligation OUTSTANDING, agent RISK_FROZEN, P1 risk alert, in-flight provider work still completes (expected — the player may already be credited).

**Monitoring (Health Center obligations panel):** watch outstanding total/count/oldest-age per tenant; aging escalates (P2→P1). Understand the starvation reality (`domains/06 §7`): credits auto-consume obligations oldest-first inside the credit transactions; authorized staff can also explicitly evaluate existing obligations using the same Flow-23 rule (`ledger.reverse` + MFA), while the background sweeper only alerts; in-flight deposit debits can *reduce* balance while frozen, so an obligation can persist a long time legitimately.

**Releasing RISK_FROZEN (`agents.release_risk_freeze`, dangerous):**
1. The release screen shows the zero-outstanding verification — release is **blocked** while any obligation is OUTSTANDING (the gate is in the transaction, not just the UI).
2. Zero outstanding + facts warrant restoration ⇒ release; agent returns to prior status; audited.

**Forbidden:** partial obligations or partial posting; manually posting a reversal to "clear" an obligation (the governed Flow-23 evaluator, either credit-triggered or explicitly staff-invoked, is the only obligation poster — a manual REVERSAL while an obligation is OUTSTANDING for that original is app-guarded against anyway); releasing with outstanding obligations (blocked); editing/deleting obligation history outside the governed lifecycle; manual ledger edits. The new governed OUTSTANDING→WRITTEN_OFF resolution is specified below; it is not partial posting or a ledger edit.

**Aging / recourse:** `domains/30` now specifies the controlled write-off mechanism below. Execution remains disabled until the tenant has an explicitly approved loss/authority policy. While policy is absent, the obligation persists, the agent remains restricted and staff record recovery attempts; policy uncertainty never permits an improvised ledger adjustment.

**Verification:** obligations suite clean (`operations/03`) — one-per-original, POSTED recovery ordering over eligible OUTSTANDING obligations (WRITTEN_OFF skipped), write-off case linkage, RISK_FROZEN coupling coherent; released agents have zero outstanding.

**Escalation:** aged obligations to tenant risk leadership; the recourse decision to product/legal (it's a commercial policy, not an engineering call).

**PIR:** not per-obligation, but per pattern — clusters of unsatisfiable obligations inform the recourse policy and possibly agent-onboarding/limit controls.


---

<a id="src109-s004"></a>

## SRC109-S004 — Debt write-off and later recovery procedure (CHG-0007)

Original source lines 43–59. Mapping: document-level fallback. Review queue: E3.07, E15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Debt write-off and later recovery procedure (CHG-0007)

**Symptoms/alerts:** aged debt appears unrecoverable; debt-case review/approval overdue; recovery collides with write-off. **Impact:** tenant must decide whether to accept a loss; the existence of this workflow does not decide who bears it. **Containment:** preserve agent restrictions and original records. No automatic write-off by age.

**Diagnostics/evidence:** establish original entry/obligation, full remaining amount, agent/account, prior recovery attempts, contact/evidence dates, policy version and agreed loss bearer. Check whether an in-flight credit can still recover the obligation. A write-off changes an obligation's resolution, not the original ledger.

**Safe workflow:** (1) authorized proposer creates/updates OPEN case (`debt_writeoffs.propose`); (2) submit full-remaining-amount proposal and immutable evidence under approved policy; (3) distinct authorized checker (`debt_writeoffs.approve`, MFA) reads the same sealed amount/obligation/policy; (4) guarded execution marks obligation WRITTEN_OFF and case EXECUTED atomically, with no ledger entry, float delta, new spendable balance, or automatic unblock. Until execution, reject/withdraw/review or retry allowed states per `domains/30`; obsolete obligation version or already recovered debt becomes SUPERSEDED and requires fresh review. Duplicate approval cannot execute twice.

Example: original obligation 10,000 birr, no recoveries, approved write-off ⇒ outstanding falls by 10,000, written-off report rises by 10,000, recovered stays zero, float unchanged, agent still restricted. The financial history and reason remain visible. Writing off the first of several obligations does not release the others; Flow 23 skips the resolved obligation and evaluates remaining eligible debt.

**Recoverable before write-off:** if current AVAILABLE can cover the obligation, write-off refuses. Use **Evaluate outstanding obligations** (`POST /backoffice/v1/pending-reversals/evaluate`, body `agent_ref`/`operation_reference`/`reason`, Idempotency-Key, `ledger.reverse` + MFA) to run the existing full oldest-first Flow-23 recovery under its normal guards. Do not create a fake credit to trigger it. Refresh the case and totals afterward; lifecycle release remains separate.

**Races:** recovery wins first ⇒ write-off cannot execute against the old OUTSTANDING version. Write-off wins first ⇒ later credits skip it and evaluate other outstanding obligations; do not post the original reversal afterward. A later external collection is a separate governed recovery record, full amount only, `debt_writeoffs.record_recovery`, mandatory dual approval and separately approved recovery policy. Without that policy, record evidence and escalate while the recovery action remains disabled. A permitted later recovery records real external receipt; it does not add float, reopen the old obligation or rewrite the original loss record. Partial collections remain an explicit disabled decision.

**Mistaken recovery receipt:** use **Mark receipt disputed** (`POST /backoffice/v1/debt-recoveries/{ref}/disputes`, `debt_writeoffs.record_recovery`, fresh MFA, current version, reason/evidence and Idempotency-Key). This appends immutable dispute evidence, retains the RECORDED receipt and changes its live verification projection to DISPUTED, excluding it from verified-recovery totals. It creates no ledger entry or float change. Preserve published artifacts; use the separately authorized statement correction workflow if a published report is affected. Receipt replacement or restoring verified status remains disabled pending explicit policy; append review notes and escalate without editing the receipt or inventing a refund.

**Forbidden:** partial write-off/collection, write-off to manufacture float, self-approval, erasing recovery attempts, unilateral policy activation, automatic unfreeze, generic ledger adjustment to represent loss acceptance, duplicate post-write-off recovery. **Recovery/verification:** write-off integrity suite checks full amount, case/obligation atomicity, policy/approval identities, zero ledger delta, no auto-release and durable report separation. Independently authorize lifecycle release only if zero outstanding and facts permit it. **Escalation:** tenant risk/finance for case facts; business/legal for loss and collection policy; engineering and SEV1 for actual value/race corruption. **PIR:** confirmed control failures and unsatisfiable-debt patterns feed tests, training and policy review.
