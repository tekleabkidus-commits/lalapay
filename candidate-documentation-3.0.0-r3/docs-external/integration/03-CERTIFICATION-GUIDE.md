---
doc_id: docs-external/integration/03
doc_version: 2.1.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---

# Lala Pay — Certification Guide
## The sandbox test suite every integration passes before production credentials issue

**Audience:** partner engineering teams. **Prerequisite:** working sandbox integration per `02-INTEGRATION-GUIDE.md` and a completed `04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md`.

---

## 1. How certification works

Certification runs in the sandbox against your integration in both directions: **(a)** your use of the Lala Pay API, and **(b)** Lala Pay's adapter against your wallet API (built from your questionnaire + documentation). The sandbox includes scripted scenario players and controllable fault injection so every case below is reproducible on demand. Certification is jointly executed with a Lala Pay integration engineer; evidence (request/response logs by `correlation_id`) is archived on both sides. A change to either side's contract after certification re-triggers the affected sections.

## 2. Scenario suite

Every integration passes all applicable scenarios. "Expected" states the observable outcome; anything else fails the scenario.

### A. Foundations
| # | Scenario | Expected |
|---|---|---|
| A1 | Authentication: valid signature | 2xx |
| A2 | Tampered body / wrong secret / stale timestamp | 401 / 401 / 400; no side effects |
| A3 | Secret rotation overlap | both secrets verify during the window; zero downtime |
| A4 | Credential entitlement | your credential cannot read another integration's sessions/transactions (404) |

### B. Player & session
| # | Scenario | Expected |
|---|---|---|
| B1 | Player found | session creates; player lookup succeeds on your API |
| B2 | Player not found | clean validation failure; no session dangles |
| B3 | Idempotent duplicate session request (same key+payload) | original 201 replayed; one session exists |
| B4 | Same key, different payload | rejected (`IDEMPOTENCY_PAYLOAD_MISMATCH`) |
| B5 | Duplicate `provider_intent_reference` | second intent impossible; matching replay returns existing session |
| B6 | Session expiry / revoke | unpaid session expires clean; revoke idempotent; bound transaction unaffected |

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

### D. Withdrawals
| # | Scenario | Expected |
|---|---|---|
| D1 | Successful withdrawal end-to-end | hold → finalize called once; held funds unspendable in between; CONFIRMED |
| D2 | Cancellation before payout | release called once; player balance restored; CANCELLED |
| D3 | Finalize timeout after payout (fault-injected) | recovery via same-reference retry/status; exactly one finalize; never a release after finalize |
| D4 | Hold failure | clean terminal failure; no orphaned hold on your side |
| D5 | Withdrawal-mode conformance | behavior matches your declared mode (reserve/confirm/release, debit+refund, or callback model) in every branch above |

### E. Events
| # | Scenario | Expected |
|---|---|---|
| E1 | Duplicate webhook delivery to you | you 2xx both; visibly single-effect on your side (dedup on `event_id`) |
| E2 | Out-of-order webhooks | stale update discarded via `resource_version` |
| E3 | Your callback replayed to us (same `provider_event_ref`) | acknowledged; provably not reprocessed |
| E4 | Callback signature failure | 401; the event has no effect |
| E5 | Ack semantics conformance | your integration's declared 2xx meaning (finality vs receipt) verified in a crash-recovery drill |

### E6. Reconciliation v2 (all integrations)
- **E6.1 Exact fixtures and digest:** validate the three integration/fixtures JSON examples against OpenAPI. Recompute every count/amount and canonical whole-artifact SHA-256. Five2,000 withdrawals give10,000 requested/8,000 provider-finalized/2,000 cancelled; creation dates intentionally differ from the finality day. Empty proven day is FINAL with zeros and a valid digest.
- **E6.2 Closure:** the sandbox holds a financial writer across midnight while the client fetches the day. The endpoint must stay CLOSING (closed:false) until a complete capture is published; a timeout/failed capture must not produce FINAL. After the held writer commits or aborts, reconcile the definitive result. Keep the logs; elapsed time alone is not proof.
- **E6.3 Snapshot paging:** page a feed snapshot while new finalizations occur; its pages/digest membership do not change. Expired snapshot gives validation guidance and clean restart. Another tenant/credential cannot use the cursor; rotated credentials retain their lineage.
- **E6.4 Replacement:** publish revision1 containing provider_finality NONE, then prove a later reconfirmation and publish revision2 with FINALIZED. Finish an in-progress revision1 download unchanged; fetch revision2 through its notice and replace classification without another wallet credit. Replay the notice and verify no duplicate contribution. Poll from a previous empty-page cursor and receive the later notice.
- **E6.5 Historical day:** changing the tenant timezone does not alter an existing window/revision. A transaction first finalizing on a later day appears there; a correction to a prior row remains a versioned correction to that original day.
- **E6.6 Full day:** after sandbox completion, reconcile the latest FINAL revisions to your wallet; zero unexplained differences. Provider exception amounts must remain distinguishable from wallet-finalized amounts. A subsequent source mutation cannot change the saved canonical row bytes.

These are required certification scenarios. PASS requires recorded execution against a working implementation; inclusion in this guide is not evidence of execution.

### E6A. Capture-limit and historical-correction behavior (CHG-0008)

Verify that an oversized investigative range gives `VALIDATION_FAILED` with safe range-narrowing guidance, and transient capture failure gives `SERVICE_UNAVAILABLE` with `Retry-After`. Verify CLOSING during incomplete daily capture, continued access to an existing FINAL revision during corrective capture failure, and a later replacement notice for old-day finality evidence. Across lineage/date queries, an already advanced tenant horizon never yields falsely empty older results. No silent truncation or mixed snapshot/revision is accepted. Server-side gate performance, cancellation and source-coverage proofs are internal pre-production prerequisites, not claims that partner tests alone certify them.

### E7. Reversal / revocation events (only if you declared them)
- **E7.1** Well-formed `player_credit.reversed` on a confirmed deposit ⇒ acknowledged, `deposit.provider_reversal_reported` observed, no balance effect visible on the transaction status. **E7.2** Mismatched amount ⇒ acknowledged, quarantined (no event). **E7.3** `withdrawal_hold.revoked` before an agent started ⇒ `withdrawal.cancelled` with `cancel_origin: SYSTEM`; after payout claim ⇒ transaction stays `PROCESSING` then resolves via our exception handling.

### F. Recovery & status
| # | Scenario | Expected |
|---|---|---|
| F1 | Transaction status recovery | after any injected fault, `GET /v1/transactions/{ref}` converges to the true terminal state |
| F2 | Status projection | your credential sees only its own transactions; internal states surface as PROCESSING |

### G. Non-functional
| # | Scenario | Expected |
|---|---|---|
| G1 | Rate-limit behavior | 429 + `Retry-After` honored by your client; no retry storm |
| G2 | Load sanity | agreed sandbox throughput sustained without contract violations |
| G3 | Log hygiene | joint review confirms neither side logs secrets/signatures/full account numbers |

## 3. Applicability

Sections apply per your questionnaire: e.g., D-series branches follow your declared withdrawal mode; E3–E5 apply only to callback-model integrations; C-series manual-deposit variants apply only if your API supports the manual credit operation. The certification record lists each scenario as PASS / N/A-with-reason — no silent skips.

## 4. Go-live checklist

- [ ] All applicable scenarios PASS; record signed by both parties
- [ ] Questionnaire finalized and matching observed sandbox behavior
- [ ] Production callback URL(s) + webhook endpoints registered; production secrets exchanged
- [ ] Iframe parent origins registered for production
- [ ] Joint controlled transactions executed in production at minimum limits (one deposit, one customized deposit, one withdrawal, one cancellation)
- [ ] One production day reconciled against `GET /v2/statements/{day}` (digest matched) before the controlled-go-live window ends
- [ ] Support escalation contacts exchanged both directions

## 5. Recertification triggers

Your API version change affecting any certified operation; a change of withdrawal mode or ack semantics; credential-scheme changes; a Lala Pay API version bump (we notify with migration notes and lead time).
