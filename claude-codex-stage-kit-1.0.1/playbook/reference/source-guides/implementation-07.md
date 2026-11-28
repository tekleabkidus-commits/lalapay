# Source guide — implementation/07

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md](../baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md). SHA-256: `a8be6bea3d5f16cf387e6f0dc5604e60e2b46d860819e0d84534e07d07acd503`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E18.03](../../engineering/E18/E18.03/README.md), [E18.04](../../engineering/E18/E18.04/README.md), [E18.05](../../engineering/E18/E18.05/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md), [U18.03](../../ui/U18/U18.03/README.md), [U18.04](../../ui/U18/U18.04/README.md), [U18.05](../../ui/U18/U18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC086-S001: Document preamble and metadata](#src086-s001)
- [SRC086-S002: IMPLEMENTATION 07 — GO-LIVE CHECKLIST](#src086-s002)
- [SRC086-S003: First-production cutover and first-tenant activation](#src086-s003)
- [SRC086-S004: 1. Purpose](#src086-s004)
- [SRC086-S005: 2. Roles for the go-live window](#src086-s005)
- [SRC086-S006: 3. T-minus (days before)](#src086-s006)
- [SRC086-S007: 4. Cutover (T-0)](#src086-s007)
- [SRC086-S008: 5. Progressive opening](#src086-s008)
- [SRC086-S009: 6. Hypercare (first 2 weeks, adjustable)](#src086-s009)
- [SRC086-S010: 7. Abort/rollback rules during the window](#src086-s010)
- [SRC086-S011: 8. Subsequent tenant activations (abbreviated run)](#src086-s011)
- [SRC086-S012: 9. Go-live record](#src086-s012)
- [SRC086-S013: 10. Open decisions](#src086-s013)
- [SRC086-S014: 11. Dependencies / implementation notes](#src086-s014)
- [SRC086-S015: 12. Release-2.0 activation checks (CHG-0007)](#src086-s015)

<a id="src086-s001"></a>

## SRC086-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src086-s002"></a>

## SRC086-S002 — IMPLEMENTATION 07 — GO-LIVE CHECKLIST

Original source lines 10–10. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 07 — GO-LIVE CHECKLIST

---

<a id="src086-s003"></a>

## SRC086-S003 — First-production cutover and first-tenant activation

Original source lines 11–18. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## First-production cutover and first-tenant activation

**Classification:** NORMATIVE (gate). Prerequisite: `implementation/06` complete and signed. This checklist is executed per go-live event: first platform launch, and (abbreviated per §8) each subsequent tenant activation.
**Source requirements:** Spec §21, §27.3, §44, §48; master prompt §5 `/implementation/07`.
**Depends on:** `implementation/06`, `/operations` runbooks, `infrastructure/11`.

---


---

<a id="src086-s004"></a>

## SRC086-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Script the cutover so the first real money moves under controlled, reversible-where-possible, fully observed conditions — and define the hypercare period that follows.


---

<a id="src086-s005"></a>

## SRC086-S005 — 2. Roles for the go-live window

Original source lines 23–26. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Roles for the go-live window

Named in the go-live record before starting: cutover lead · financial-core engineer on keys · SRE/on-call · security on-call · tenant operations contact · business owner (authorizes limits raises and, if needed, abort). Communication channel and decision authority (who can call abort) written down first.


---

<a id="src086-s006"></a>

## SRC086-S006 — 3. T-minus (days before)

Original source lines 27–37. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. T-minus (days before)

- [ ] Release candidate frozen = the artifact that passed `implementation/06`; any change after the gate re-triggers affected gate sections.
- [ ] Production configuration reviewed four-eyes: tenant record, currency, timezone, branding, payment methods, limits (start conservative — see §5), presence/routing/ranking policies, iframe allowed origins + CSP, provider integration in PRODUCTION environment with production credentials, Telegram production bot.
- [ ] Launch-tenant staff accounts created with least-privilege roles; MFA enrolled for all dangerous-permission holders; dual-approval approver pairs exist for: resolve-on-behalf, FROZEN exits, and any configured adjustment thresholds.
- [ ] Launch agents onboarded: ACTIVE lifecycle, approved payment accounts, Telegram linked, and initial float top-ups posted through the normal admin-top-up flow (never seed ledger rows directly) with bank evidence recorded.
- [ ] Emergency-control drill in production configuration (no traffic): pause deposits / pause withdrawals / pause method / platform pause each toggled and reverted; operators confirm they can reach them in under a minute.
- [ ] Runbook pack printed/pinned for the window: provider outage, DB outage, Redis outage, queue backlog, frozen withdrawal, PendingReversal, security incident (`operations/05–11`).
- [ ] Rollback plan for this specific release written: code rollback path, schema TOLERATE window confirmed, and the financial rule restated — **rollback never reverts financial data; in-flight transactions complete or recover through their state machines, never by restore.**
- [ ] Provider/PSP counterpart notified of the window; escalation contacts exchanged; **no Paydrom-dependent behavior enabled beyond what §8/§27 confirmations cover [BLOCKER]**.


---

<a id="src086-s007"></a>

## SRC086-S007 — 4. Cutover (T-0)

Original source lines 38–48. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Cutover (T-0)

- [ ] Deploy per `infrastructure/11`; smoke checks: health endpoints, DB/Redis/queue connectivity, outbox publisher heartbeat, realtime connect, Telegram test message, iframe session creation from provider sandbox-in-production-mode path.
- [ ] Observability live-check: dashboards populated, alert routes armed (send one synthetic alert end-to-end), log redaction spot-checked on real traffic shape.
- [ ] Reconciliation sweeps enabled and one manual run executed clean on the (empty) production data.
- [ ] Enable the launch tenant with **deposits only**, minimum limits (§5). Execute one controlled real deposit end-to-end with a staff-owned player account: routed → account displayed → externally paid → TX ID submitted → agent confirmed → provider credited → ledger debit verified → reports/audit/support-lookup verified.
- [ ] Execute one controlled customized deposit (small delta) and one Payment-Not-Found; verify classifications and fraud signals.
- [ ] Enable withdrawals at minimum limits. Execute one controlled real withdrawal: provider hold → routed → externally paid → PAYOUT_CLAIMED with reference → provider confirm → ledger credit verified. Execute one controlled cancellation via a CANCEL reason pre-payout; verify release.
- [ ] Verify realtime + manual refresh + Telegram notifications behaved for the agent during all controlled transactions; verify closing/reconciliation identities after the controlled set.
- [ ] Go/No-Go checkpoint: cutover lead + financial engineer + business owner sign the controlled-transaction evidence. **No-Go ⇒ pause tenant via emergency controls; in-flight items complete through state machines; regroup.**


---

<a id="src086-s008"></a>

## SRC086-S008 — 5. Progressive opening

Original source lines 49–62. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Progressive opening

Open traffic in steps, each gated on the previous step's health (error rates, RECOVERY_PENDING/AMBIGUOUS counts, reconciliation clean, support silence):

```text
Step 1  Controlled transactions only (staff)            §4
Step 2  Limited: low per-transaction + daily limits,
        small agent cohort, deposits + withdrawals
Step 3  Standard tenant limits, full agent cohort
Step 4  Additional payment methods enabled one by one
```

Limit raises are configuration changes: audited, four-eyes, and only at step boundaries during hypercare.


---

<a id="src086-s009"></a>

## SRC086-S009 — 6. Hypercare (first 2 weeks, adjustable)

Original source lines 63–69. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Hypercare (first 2 weeks, adjustable)

- [ ] Heightened on-call: financial engineer reachable; daily checks of — reconciliation results, RECOVERY_PENDING/AMBIGUOUS age, FROZEN_FOR_REVIEW queue, PendingReversal count, fraud signal review, provider health, queue depth, realtime connect rates.
- [ ] Daily closing-report verification against ledger for the launch tenant.
- [ ] Support feedback loop with tenant operations; every player complaint traced via Support Lookup and outcome recorded.
- [ ] Exit criteria: N consecutive clean days (no unexplained mismatch, no critical alert, queues nominal) ⇒ hand to standard operations (`operations/01`); hypercare exit signed by cutover lead + business owner.


---

<a id="src086-s010"></a>

## SRC086-S010 — 7. Abort/rollback rules during the window

Original source lines 70–73. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Abort/rollback rules during the window

Abort = emergency-pause affected scope first (Spec §21), then decide. Code rollback per `infrastructure/11` within the TOLERATE window. Never: DB restore to revert money, manual ledger/state UPDATEs, or bypassing dual control to "fix it fast" — ambiguous financial states go through their recovery paths and runbooks (`operations/05, 09, 10`), full stop.


---

<a id="src086-s011"></a>

## SRC086-S011 — 8. Subsequent tenant activations (abbreviated run)

Original source lines 74–77. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Subsequent tenant activations (abbreviated run)

Per new tenant: §3 configuration review, staff/agents/float onboarding, iframe origins, provider integration certification for that tenant's integration (Spec §44 evidence), controlled-transaction set (§4 steps for that tenant), progressive opening (§5), 1-week hypercare. Platform-level items (§4 infra checks) are skipped unless the release changed.


---

<a id="src086-s012"></a>

## SRC086-S012 — 9. Go-live record

Original source lines 78–81. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Go-live record

Everything above is captured in a per-event go-live record: checklist state, evidence links, signatures, timeline, deviations, and a short retro. Stored with release artifacts; feeds `security/12` evidence trail.


---

<a id="src086-s013"></a>

## SRC086-S013 — 10. Open decisions

Original source lines 82–85. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Open decisions

Hypercare length and clean-day threshold N are operational parameters for the business owner; defaults: 14 days / N=5.


---

<a id="src086-s014"></a>

## SRC086-S014 — 11. Dependencies / implementation notes

Original source lines 86–89. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Dependencies / implementation notes

This checklist assumes the conservative interim defaults for ODR items are in force; if the business resolves an ODR item mid-hypercare, the change follows normal config-change control, not the go-live fast path.


---

<a id="src086-s015"></a>

## SRC086-S015 — 12. Release-2.0 activation checks (CHG-0007)

Original source lines 90–98. Mapping: document-level fallback. Review queue: E18.03, E18.04, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Release-2.0 activation checks (CHG-0007)

- [ ] Required shared writer/statement changes deployed with recorded enforcement settings and verified closure checkpoint; first completed local day publishes FINAL only with evidence. Hypercare watches Closing age and correction notices.
- [ ] Transfer feature remains OFF until the two new ledger types are tolerated across deployed readers, hierarchy/limits/allowances are set, both-account race evidence is approved, and staff can execute a full correction safely. Controlled transfer records both receipts and separate recipient recovery; cannot be a direct ledger seed.
- [ ] Debt write-off execution remains disabled without approved loss policy/authorized pairs; later external recovery separately disabled without its policy; partial collection disabled. Policy activation is deliberate, audited and not implied by the deployment.
- [ ] Operational dashboard sources and permission grants verified. Commercial cards remain NOT_CONFIGURED without approved pricing and trusted billing/receipt/contract records; a transaction volume cannot be entered as revenue for a demo or launch check.
- [ ] Runtime rollback preserves FINAL revisions, debt cases, posted transfers and both ledger legs. Rollback binaries tolerate new states/types and do not hide old records; disable new entry where required, never reverse financial data by restore.

Record each feature's actual enablement, policy version and evidence separately. These unchecked obligations describe the future cutover; this documentation package is not a completed go-live record.
