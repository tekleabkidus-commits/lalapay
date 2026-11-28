# Source guide — docs-external/integration/03

Baseline version: **2.1.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/03-CERTIFICATION-GUIDE.md](../baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md). SHA-256: `135e795c281790a0adf69e5b866c99c519e7e82f8205b1c051c6c85c752f538a`.

Primary planning allocation: [E17](../../engineering/E17/README.md). Consuming work packages: [E5.07](../../engineering/E05/E5.07/README.md), [E17.03](../../engineering/E17/E17.03/README.md), [U17.01](../../ui/U17/U17.01/README.md), [U17.02](../../ui/U17/U17.02/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC145-S001: Document preamble and metadata](#src145-s001)
- [SRC145-S002: Lala Pay — Certification Guide](#src145-s002)
- [SRC145-S003: The sandbox test suite every integration passes before production credentials issue](#src145-s003)
- [SRC145-S004: 1. How certification works](#src145-s004)
- [SRC145-S005: 2. Scenario suite](#src145-s005)
- [SRC145-S006: A. Foundations](#src145-s006)
- [SRC145-S007: B. Player & session](#src145-s007)
- [SRC145-S008: C. Deposits](#src145-s008)
- [SRC145-S009: D. Withdrawals](#src145-s009)
- [SRC145-S010: E. Events](#src145-s010)
- [SRC145-S011: E6. Reconciliation v2 (all integrations)](#src145-s011)
- [SRC145-S012: E6A. Capture-limit and historical-correction behavior (CHG-0008)](#src145-s012)
- [SRC145-S013: E7. Reversal / revocation events (only if you declared them)](#src145-s013)
- [SRC145-S014: F. Recovery & status](#src145-s014)
- [SRC145-S015: G. Non-functional](#src145-s015)
- [SRC145-S016: 3. Applicability](#src145-s016)
- [SRC145-S017: 4. Go-live checklist](#src145-s017)
- [SRC145-S018: 5. Recertification triggers](#src145-s018)

<a id="src145-s001"></a>

## SRC145-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/integration/03
doc_version: 2.1.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src145-s002"></a>

## SRC145-S002 — Lala Pay — Certification Guide

Original source lines 10–10. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Certification Guide

---

<a id="src145-s003"></a>

## SRC145-S003 — The sandbox test suite every integration passes before production credentials issue

Original source lines 11–16. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The sandbox test suite every integration passes before production credentials issue

**Audience:** partner engineering teams. **Prerequisite:** working sandbox integration per `02-INTEGRATION-GUIDE.md` and a completed `04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md`.

---


---

<a id="src145-s004"></a>

## SRC145-S004 — 1. How certification works

Original source lines 17–20. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. How certification works

Certification runs in the sandbox against your integration in both directions: **(a)** your use of the Lala Pay API, and **(b)** Lala Pay's adapter against your wallet API (built from your questionnaire + documentation). The sandbox includes scripted scenario players and controllable fault injection so every case below is reproducible on demand. Certification is jointly executed with a Lala Pay integration engineer; evidence (request/response logs by `correlation_id`) is archived on both sides. A change to either side's contract after certification re-triggers the affected sections.


---

<a id="src145-s005"></a>

## SRC145-S005 — 2. Scenario suite

Original source lines 21–24. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scenario suite

Every integration passes all applicable scenarios. "Expected" states the observable outcome; anything else fails the scenario.


---

<a id="src145-s006"></a>

## SRC145-S006 — A. Foundations

Original source lines 25–32. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A. Foundations
| # | Scenario | Expected |
|---|---|---|
| A1 | Authentication: valid signature | 2xx |
| A2 | Tampered body / wrong secret / stale timestamp | 401 / 401 / 400; no side effects |
| A3 | Secret rotation overlap | both secrets verify during the window; zero downtime |
| A4 | Credential entitlement | your credential cannot read another integration's sessions/transactions (404) |


---

<a id="src145-s007"></a>

## SRC145-S007 — B. Player & session

Original source lines 33–42. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### B. Player & session
| # | Scenario | Expected |
|---|---|---|
| B1 | Player found | session creates; player lookup succeeds on your API |
| B2 | Player not found | clean validation failure; no session dangles |
| B3 | Idempotent duplicate session request (same key+payload) | original 201 replayed; one session exists |
| B4 | Same key, different payload | rejected (`IDEMPOTENCY_PAYLOAD_MISMATCH`) |
| B5 | Duplicate `provider_intent_reference` | second intent impossible; matching replay returns existing session |
| B6 | Session expiry / revoke | unpaid session expires clean; revoke idempotent; bound transaction unaffected |


---

<a id="src145-s008"></a>

## SRC145-S008 — C. Deposits

Original source lines 43–53. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### C. Deposits
| # | Scenario | Expected |
|---|---|---|
| C1 | Normal deposit end-to-end | exactly one credit on your wallet API; `deposit.confirmed` webhook; status CONFIRMED |
| C2 | Customized deposit (confirmed ≠ requested) | credit equals the **confirmed** amount; status shows both amounts |
| C3 | Payment not found | no credit; terminal PAYMENT_NOT_FOUND |
| C4 | Duplicate external transaction ID submitted by player | second submission rejected; one credit maximum |
| C5 | Abandoned deposit (never paid) | expires; zero wallet effect |
| C6 | Credit call timeout (fault-injected) | Lala Pay retries with the **same** reference / uses status lookup; exactly one credit results |
| C7 | Your API returns 5xx then recovers | same as C6 — eventual single credit; no duplicate |


---

<a id="src145-s009"></a>

## SRC145-S009 — D. Withdrawals

Original source lines 54–62. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### D. Withdrawals
| # | Scenario | Expected |
|---|---|---|
| D1 | Successful withdrawal end-to-end | hold → finalize called once; held funds unspendable in between; CONFIRMED |
| D2 | Cancellation before payout | release called once; player balance restored; CANCELLED |
| D3 | Finalize timeout after payout (fault-injected) | recovery via same-reference retry/status; exactly one finalize; never a release after finalize |
| D4 | Hold failure | clean terminal failure; no orphaned hold on your side |
| D5 | Withdrawal-mode conformance | behavior matches your declared mode (reserve/confirm/release, debit+refund, or callback model) in every branch above |


---

<a id="src145-s010"></a>

## SRC145-S010 — E. Events

Original source lines 63–71. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### E. Events
| # | Scenario | Expected |
|---|---|---|
| E1 | Duplicate webhook delivery to you | you 2xx both; visibly single-effect on your side (dedup on `event_id`) |
| E2 | Out-of-order webhooks | stale update discarded via `resource_version` |
| E3 | Your callback replayed to us (same `provider_event_ref`) | acknowledged; provably not reprocessed |
| E4 | Callback signature failure | 401; the event has no effect |
| E5 | Ack semantics conformance | your integration's declared 2xx meaning (finality vs receipt) verified in a crash-recovery drill |


---

<a id="src145-s011"></a>

## SRC145-S011 — E6. Reconciliation v2 (all integrations)

Original source lines 72–81. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### E6. Reconciliation v2 (all integrations)
- **E6.1 Exact fixtures and digest:** validate the three integration/fixtures JSON examples against OpenAPI. Recompute every count/amount and canonical whole-artifact SHA-256. Five2,000 withdrawals give10,000 requested/8,000 provider-finalized/2,000 cancelled; creation dates intentionally differ from the finality day. Empty proven day is FINAL with zeros and a valid digest.
- **E6.2 Closure:** the sandbox holds a financial writer across midnight while the client fetches the day. The endpoint must stay CLOSING (closed:false) until a complete capture is published; a timeout/failed capture must not produce FINAL. After the held writer commits or aborts, reconcile the definitive result. Keep the logs; elapsed time alone is not proof.
- **E6.3 Snapshot paging:** page a feed snapshot while new finalizations occur; its pages/digest membership do not change. Expired snapshot gives validation guidance and clean restart. Another tenant/credential cannot use the cursor; rotated credentials retain their lineage.
- **E6.4 Replacement:** publish revision1 containing provider_finality NONE, then prove a later reconfirmation and publish revision2 with FINALIZED. Finish an in-progress revision1 download unchanged; fetch revision2 through its notice and replace classification without another wallet credit. Replay the notice and verify no duplicate contribution. Poll from a previous empty-page cursor and receive the later notice.
- **E6.5 Historical day:** changing the tenant timezone does not alter an existing window/revision. A transaction first finalizing on a later day appears there; a correction to a prior row remains a versioned correction to that original day.
- **E6.6 Full day:** after sandbox completion, reconcile the latest FINAL revisions to your wallet; zero unexplained differences. Provider exception amounts must remain distinguishable from wallet-finalized amounts. A subsequent source mutation cannot change the saved canonical row bytes.

These are required certification scenarios. PASS requires recorded execution against a working implementation; inclusion in this guide is not evidence of execution.


---

<a id="src145-s012"></a>

## SRC145-S012 — E6A. Capture-limit and historical-correction behavior (CHG-0008)

Original source lines 82–85. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### E6A. Capture-limit and historical-correction behavior (CHG-0008)

Verify that an oversized investigative range gives `VALIDATION_FAILED` with safe range-narrowing guidance, and transient capture failure gives `SERVICE_UNAVAILABLE` with `Retry-After`. Verify CLOSING during incomplete daily capture, continued access to an existing FINAL revision during corrective capture failure, and a later replacement notice for old-day finality evidence. Across lineage/date queries, an already advanced tenant horizon never yields falsely empty older results. No silent truncation or mixed snapshot/revision is accepted. Server-side gate performance, cancellation and source-coverage proofs are internal pre-production prerequisites, not claims that partner tests alone certify them.


---

<a id="src145-s013"></a>

## SRC145-S013 — E7. Reversal / revocation events (only if you declared them)

Original source lines 86–88. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### E7. Reversal / revocation events (only if you declared them)
- **E7.1** Well-formed `player_credit.reversed` on a confirmed deposit ⇒ acknowledged, `deposit.provider_reversal_reported` observed, no balance effect visible on the transaction status. **E7.2** Mismatched amount ⇒ acknowledged, quarantined (no event). **E7.3** `withdrawal_hold.revoked` before an agent started ⇒ `withdrawal.cancelled` with `cancel_origin: SYSTEM`; after payout claim ⇒ transaction stays `PROCESSING` then resolves via our exception handling.


---

<a id="src145-s014"></a>

## SRC145-S014 — F. Recovery & status

Original source lines 89–94. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### F. Recovery & status
| # | Scenario | Expected |
|---|---|---|
| F1 | Transaction status recovery | after any injected fault, `GET /v1/transactions/{ref}` converges to the true terminal state |
| F2 | Status projection | your credential sees only its own transactions; internal states surface as PROCESSING |


---

<a id="src145-s015"></a>

## SRC145-S015 — G. Non-functional

Original source lines 95–101. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### G. Non-functional
| # | Scenario | Expected |
|---|---|---|
| G1 | Rate-limit behavior | 429 + `Retry-After` honored by your client; no retry storm |
| G2 | Load sanity | agreed sandbox throughput sustained without contract violations |
| G3 | Log hygiene | joint review confirms neither side logs secrets/signatures/full account numbers |


---

<a id="src145-s016"></a>

## SRC145-S016 — 3. Applicability

Original source lines 102–105. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Applicability

Sections apply per your questionnaire: e.g., D-series branches follow your declared withdrawal mode; E3–E5 apply only to callback-model integrations; C-series manual-deposit variants apply only if your API supports the manual credit operation. The certification record lists each scenario as PASS / N/A-with-reason — no silent skips.


---

<a id="src145-s017"></a>

## SRC145-S017 — 4. Go-live checklist

Original source lines 106–115. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Go-live checklist

- [ ] All applicable scenarios PASS; record signed by both parties
- [ ] Questionnaire finalized and matching observed sandbox behavior
- [ ] Production callback URL(s) + webhook endpoints registered; production secrets exchanged
- [ ] Iframe parent origins registered for production
- [ ] Joint controlled transactions executed in production at minimum limits (one deposit, one customized deposit, one withdrawal, one cancellation)
- [ ] One production day reconciled against `GET /v2/statements/{day}` (digest matched) before the controlled-go-live window ends
- [ ] Support escalation contacts exchanged both directions


---

<a id="src145-s018"></a>

## SRC145-S018 — 5. Recertification triggers

Original source lines 116–118. Mapping: document-level fallback. Review queue: E5.07, E17.03, U17.01, U17.02, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Recertification triggers

Your API version change affecting any certified operation; a change of withdrawal mode or ack semantics; credential-scheme changes; a Lala Pay API version bump (we notify with migration notes and lead time).
