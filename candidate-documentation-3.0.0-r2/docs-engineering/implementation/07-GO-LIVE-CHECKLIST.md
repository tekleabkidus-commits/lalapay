---
doc_id: implementation/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# IMPLEMENTATION 07 — GO-LIVE CHECKLIST
## First-production cutover and first-tenant activation

**Classification:** NORMATIVE (gate). Prerequisite: `implementation/06` complete and signed. This checklist is executed per go-live event: first platform launch, and (abbreviated per §8) each subsequent tenant activation.
**Source requirements:** Spec §21, §27.3, §44, §48; master prompt §5 `/implementation/07`.
**Depends on:** `implementation/06`, `/operations` runbooks, `infrastructure/11`.

---

## 1. Purpose

Script the cutover so the first real money moves under controlled, reversible-where-possible, fully observed conditions — and define the hypercare period that follows.

## 2. Roles for the go-live window

Named in the go-live record before starting: cutover lead · financial-core engineer on keys · SRE/on-call · security on-call · tenant operations contact · business owner (authorizes limits raises and, if needed, abort). Communication channel and decision authority (who can call abort) written down first.

## 3. T-minus (days before)

- [ ] Release candidate frozen = the artifact that passed `implementation/06`; any change after the gate re-triggers affected gate sections.
- [ ] Production configuration reviewed four-eyes: tenant record, currency, timezone, branding, payment methods, limits (start conservative — see §5), presence/routing/ranking policies, iframe allowed origins + CSP, provider integration in PRODUCTION environment with production credentials, Telegram production bot.
- [ ] Launch-tenant staff accounts created with least-privilege roles; MFA enrolled for all dangerous-permission holders; dual-approval approver pairs exist for: resolve-on-behalf, FROZEN exits, and any configured adjustment thresholds.
- [ ] Launch agents onboarded: ACTIVE lifecycle, approved payment accounts, Telegram linked, and initial float top-ups posted through the normal admin-top-up flow (never seed ledger rows directly) with bank evidence recorded.
- [ ] Emergency-control drill in production configuration (no traffic): pause deposits / pause withdrawals / pause method / platform pause each toggled and reverted; operators confirm they can reach them in under a minute.
- [ ] Runbook pack printed/pinned for the window: provider outage, DB outage, Redis outage, queue backlog, frozen withdrawal, PendingReversal, security incident (`operations/05–11`).
- [ ] Rollback plan for this specific release written: code rollback path, schema TOLERATE window confirmed, and the financial rule restated — **rollback never reverts financial data; in-flight transactions complete or recover through their state machines, never by restore.**
- [ ] Provider/PSP counterpart notified of the window; escalation contacts exchanged; **no Paydrom-dependent behavior enabled beyond what §8/§27 confirmations cover [BLOCKER]**.

## 4. Cutover (T-0)

- [ ] Deploy per `infrastructure/11`; smoke checks: health endpoints, DB/Redis/queue connectivity, outbox publisher heartbeat, realtime connect, Telegram test message, iframe session creation from provider sandbox-in-production-mode path.
- [ ] Observability live-check: dashboards populated, alert routes armed (send one synthetic alert end-to-end), log redaction spot-checked on real traffic shape.
- [ ] Reconciliation sweeps enabled and one manual run executed clean on the (empty) production data.
- [ ] Enable the launch tenant with **deposits only**, minimum limits (§5). Execute one controlled real deposit end-to-end with a staff-owned player account: routed → account displayed → externally paid → TX ID submitted → agent confirmed → provider credited → ledger debit verified → reports/audit/support-lookup verified.
- [ ] Execute one controlled customized deposit (small delta) and one Payment-Not-Found; verify classifications and fraud signals.
- [ ] Enable withdrawals at minimum limits. Execute one controlled real withdrawal: provider hold → routed → externally paid → PAYOUT_CLAIMED with reference → provider confirm → ledger credit verified. Execute one controlled cancellation via a CANCEL reason pre-payout; verify release.
- [ ] Verify realtime + manual refresh + Telegram notifications behaved for the agent during all controlled transactions; verify closing/reconciliation identities after the controlled set.
- [ ] Go/No-Go checkpoint: cutover lead + financial engineer + business owner sign the controlled-transaction evidence. **No-Go ⇒ pause tenant via emergency controls; in-flight items complete through state machines; regroup.**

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

## 6. Hypercare (first 2 weeks, adjustable)

- [ ] Heightened on-call: financial engineer reachable; daily checks of — reconciliation results, RECOVERY_PENDING/AMBIGUOUS age, FROZEN_FOR_REVIEW queue, PendingReversal count, fraud signal review, provider health, queue depth, realtime connect rates.
- [ ] Daily closing-report verification against ledger for the launch tenant.
- [ ] Support feedback loop with tenant operations; every player complaint traced via Support Lookup and outcome recorded.
- [ ] Exit criteria: N consecutive clean days (no unexplained mismatch, no critical alert, queues nominal) ⇒ hand to standard operations (`operations/01`); hypercare exit signed by cutover lead + business owner.

## 7. Abort/rollback rules during the window

Abort = emergency-pause affected scope first (Spec §21), then decide. Code rollback per `infrastructure/11` within the TOLERATE window. Never: DB restore to revert money, manual ledger/state UPDATEs, or bypassing dual control to "fix it fast" — ambiguous financial states go through their recovery paths and runbooks (`operations/05, 09, 10`), full stop.

## 8. Subsequent tenant activations (abbreviated run)

Per new tenant: §3 configuration review, staff/agents/float onboarding, iframe origins, provider integration certification for that tenant's integration (Spec §44 evidence), controlled-transaction set (§4 steps for that tenant), progressive opening (§5), 1-week hypercare. Platform-level items (§4 infra checks) are skipped unless the release changed.

## 9. Go-live record

Everything above is captured in a per-event go-live record: checklist state, evidence links, signatures, timeline, deviations, and a short retro. Stored with release artifacts; feeds `security/12` evidence trail.

## 10. Open decisions

Hypercare length and clean-day threshold N are operational parameters for the business owner; defaults: 14 days / N=5.

## 11. Dependencies / implementation notes

This checklist assumes the conservative interim defaults for ODR items are in force; if the business resolves an ODR item mid-hypercare, the change follows normal config-change control, not the go-live fast path.

## 12. Release-2.0 activation checks (CHG-0007)

- [ ] Required shared writer/statement changes deployed with recorded enforcement settings and verified closure checkpoint; first completed local day publishes FINAL only with evidence. Hypercare watches Closing age and correction notices.
- [ ] Transfer feature remains OFF until the two new ledger types are tolerated across deployed readers, hierarchy/limits/allowances are set, both-account race evidence is approved, and staff can execute a full correction safely. Controlled transfer records both receipts and separate recipient recovery; cannot be a direct ledger seed.
- [ ] Debt write-off execution remains disabled without approved loss policy/authorized pairs; later external recovery separately disabled without its policy; partial collection disabled. Policy activation is deliberate, audited and not implied by the deployment.
- [ ] Operational dashboard sources and permission grants verified. Commercial cards remain NOT_CONFIGURED without approved pricing and trusted billing/receipt/contract records; a transaction volume cannot be entered as revenue for a demo or launch check.
- [ ] Runtime rollback preserves FINAL revisions, debt cases, posted transfers and both ledger legs. Rollback binaries tolerate new states/types and do not hide old records; disable new entry where required, never reverse financial data by restore.

Record each feature's actual enablement, policy version and evidence separately. These unchecked obligations describe the future cutover; this documentation package is not a completed go-live record.
