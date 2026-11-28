---
doc_id: domains/25
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005 (gap batch B6)
---

# DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS
## When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked

**Classification:** NORMATIVE. Normative owner of: the two inbound event classes and their content rules (§3), the deposit-side reversal case model (§4), the withdrawal-side revocation dispositions by state (§5), and loss-ownership policy hooks. Capabilities: `domains/19 §5` (rows added by this batch). Inbox transport: `api/07 §2–§6`. Money mechanics: **no new flow** — Flow 21 (credit-direction REVERSAL) and Flow 24 (exception) are reused verbatim; Flow 10's cancel pipeline is reused with the revocation event as the release-finality artifact.
**Source requirements:** Spec §26.7 (visibility), §30.4 (callbacks), §34.3 (provider coupling), §38.3 (reversals are new entries), §46.5.8 (provider/ledger coupling); `domains/19 §6.1` (stronger-artifact rule); INV-020 (callback content); `spec/ERRATA-V4.4.md` entry 6 (addition — the spec has no provider-initiated reversal scenario).

---

## 1. Purpose

Our finality is coupled to the provider's success artifact. Providers can later reverse a player credit (their fraud rules, account closure, court order) or revoke a withdrawal hold (account freeze, their own expiry). Without a model, such events are "orphan events" that a human must guess about while the agent's float is already wrong or the player is about to be double-paid. This document makes them typed, evidence-driven, and never automatic on the ledger.

## 2. Scope / Non-goals

In scope: capabilities, event classes, deposit reversal case lifecycle, withdrawal hold-revocation dispositions, loss policy hooks, reporting/fraud, tests. Not in scope: provider *timeouts* (AMBIGUOUS regime), disputes the player raises with the tenant (support process), partial reversals (unrepresentable — a provider partial reversal is recorded as a case fact; the ledger response, if any, is a full typed entry per `domains/05 §6.8`/§4.3 here).

## 3. Capabilities and inbox event classes

| Capability (`domains/19 §5`) | Values | Effect |
|---|---|---|
| `emits_credit_reversal_events` | bool | provider may push `player_credit.reversed` |
| `emits_hold_revocation_events` | bool | provider may push `withdrawal_hold.revoked` |
| `reversal_reference_model` | `OUR_REFERENCE` \| `PROVIDER_REF` \| `BOTH` | which reference the event carries; adapter maps to our transaction |

Event classes (`api/07 §2` inbox; `event_type` values `player_credit.reversed`, `withdrawal_hold.revoked`): mandatory content = our reference (or provider ref mappable via `provider_operations.provider_ref`), amount, currency, provider reason code, `occurred_at`, provider event ref. **INV-020 applies**: amount/currency must equal the original credit/hold, the reference must resolve within the credential's tenant, otherwise the event is a contradiction case (stored MISMATCH, P1, never applied). Dedup: inbox uniqueness; a second event for the same original is `SUPERSEDED`.

## 4. Deposits (routed and manual)

### 4.1 The deposit stays terminal

`CONFIRMED` is never reopened (Spec §2.6/§46.1). The deposit gains write-once attributes (`deposit_requests`, `manual_deposits` — `database/02 §5.5/§5.6`, EXPAND): `provider_reversal_status TEXT NOT NULL DEFAULT 'NONE' CHECK (IN ('NONE','REPORTED','RESOLVED_AGENT_RECREDITED','RESOLVED_NO_RECREDIT'))`, `provider_reversal_event_ref`, `provider_reversal_case_id`, `provider_reversal_reported_at`. Transitions are CAS on `provider_reversal_status`; `NONE → REPORTED` is the only system-authored step.

### 4.2 On event

The inbox processor (CAS-guarded, `api/07 §2`) sets `REPORTED`, opens a **risk case** (`domains/15` case workflow; subject = deposit, agent, player), emits `deposit.provider_reversal_reported` (register in `domains/17 §3`; staff realtime + tenant webhook class), and **does nothing to the ledger**. The agent is not notified until resolution (their float is unchanged; notifying earlier invites disputes with no facts). If the deposit is not yet `CONFIRMED` when the event arrives (`PROVIDER_CREDIT_PENDING`/`RECOVERY_PENDING`), the event is a contradiction case (`domains/19 §6.1`): the credit's Phase C proceeds on its own evidence; the reversal is queued as a case against the resulting state — never applied to a non-final deposit.

### 4.3 Resolution (staff, dual-controlled)

| Verdict | Ledger | Conditions |
|---|---|---|
| `RESOLVED_AGENT_RECREDITED` | Flow 21: credit-direction `REVERSAL` with `reversal_of` = the deposit's `DEPOSIT_DEBIT` (or `MANUAL_DEPOSIT_DEBIT`), full amount, evidence = the event ref + case; `ux_one_reversal_per_original` makes it exactly-once | agent not complicit; dual control **mandatory** for this path regardless of D-50.9 (the tenant is choosing to bear a loss — two people must agree), MFA, evidence refs |
| `RESOLVED_NO_RECREDIT` | none | evidence of agent complicity or agent-side fault (fraud case outcome); lifecycle action per `domains/02` (BLOCKED/RISK_FROZEN only) |

Reversal eligibility, no partials, and non-reversibility of reversals follow `domains/05 §6.8`. If the agent is RISK_FROZEN with obligations, the credit-direction reversal is a credit posting and triggers Flow 23 evaluation (correct: the tenant's re-credit first satisfies the agent's obligations).

### 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)`

Interim default in force: the **tenant** bears provider/player-side reversals not attributable to the agent (the agent delivered cash and was correctly debited; the provider's later reversal is a tenant↔provider/player matter); the **agent** bears reversals with evidence of complicity (`RESOLVED_NO_RECREDIT`). Player-side recourse (their balance was reversed by their own provider) is outside the platform. Ties to D-50.1.1 commercial terms.

### 4.5 Reporting and fraud

Report family "Provider reversals" (`domains/20` catalog): counts/amounts by provider reason, agent, player, verdict, time-to-resolution. The deposit **remains counted CONFIRMED** in deposit KPIs (it was), with `provider_reversal_status` as a dimension; re-credits appear in the corrections family. Signals (`domains/15`): player reversal rate; agent reversal concentration (reversals per confirmed deposit vs tenant baseline — a collusion signature); reversal-adjacent manual deposits. Flag-only; lifecycle consequences via cases.

## 5. Withdrawals — hold revoked by the provider

`withdrawal_hold.revoked` (authenticated, content-validated) is a **finality-grade artifact that the hold no longer exists** (stronger-artifact rule, `domains/19 §6.1`). Disposition by state (system-authored, CAS-guarded, each an existing mechanism):

| State | Disposition |
|---|---|
| `HOLD_PENDING` | resolves the pending hold as `HOLD_FAILED` (definitive) |
| `PLAYER_BALANCE_HELD`, `AGENT_ASSIGNED` | Flow 10 cancel with protected system reason `PROVIDER_HOLD_REVOKED_SYSTEM` (`domains/11 §7`, CANCEL-locked, system-only, impact NONE); **no release call** — the event is recorded as `provider_finality_ref`; `CANCEL_PENDING → CANCELLED` in the same recovery step; assignment revoked (`revoke_cause = PROVIDER_HOLD_REVOKED`); agent card removed; player sees cancelled copy `provider_cancelled` |
| `PROCESSING` | Flow 13 freeze, cause `PROVIDER_HOLD_REVOKED` (register in `domains/10` cause vocabulary); staff resolve via the three exits — a VERIFIED PAID exit now leads to a confirm that fails definitively ⇒ Flow 24 with `hold_disposition = LAPSED_OR_NOT_FOUND` and the event as evidence |
| `PAYOUT_CLAIMED`, `PROVIDER_CONFIRM_PENDING`, `RECOVERY_PENDING` | the confirm (or its recovery) fails definitively ⇒ Flow 24 entry with `hold_disposition = LAPSED_OR_NOT_FOUND` |
| `FROZEN_FOR_REVIEW`, `EXCEPTION_*`, `CANCEL_PENDING+`, terminal | event stored as case evidence; no transition (a frozen case already requires human verdict; a cancelling one already releases) |

Conservation: the withdrawal-conservation suite (`operations/03 §2`) accepts a revocation event ref as the "one release/refund finality" for CANCELLED rows created this way (the suite reads `provider_finality_ref` kind).

## 6. Concurrency & idempotency

Inbox uniqueness; CAS on `provider_reversal_status` / withdrawal `status`; `ux_one_reversal_per_original`; Flow 24's existing single-writer guards. Race: revocation event vs agent claim on `PROCESSING` — whichever commits first (freeze vs claim, `qa/06` R7 pattern); a claim that wins lands in Flow 24 on the next confirm. Race: reversal event vs staff direct reversal of the same debit — unique constraint arbitration (R13 pattern).

## 7. Adversarial

| Attack | Layers |
|---|---|
| Forged/replayed reversal to trigger an agent re-credit | (1) signature + window + inbox; (2) INV-020 content check; (3) **no automatic ledger effect** — human dual verdict |
| Revocation for a paid-out withdrawal to make us release | (1) state table: PAYOUT_CLAIMED+ never releases (Flow 24 path); (2) allow-lists unchanged |
| Provider reverses before our finality to desync the hold | (1) contradiction case; (2) Phase C proceeds on its own artifact; (3) reconciliation provider-coupling suite |
| Agent+player collusion: deposit, cash out, then trigger a provider reversal | (1) `RESOLVED_NO_RECREDIT` verdict path; (2) concentration signal; (3) lifecycle restriction |

## 8. Tests / acceptance criteria

`qa/08`: event content matrix (mismatch ⇒ MISMATCH, never applied), replay, before-finality contradiction. `qa/04`: §5 state × revocation table. `qa/05`: re-credit exactly-once; conservation with revocation refs. `qa/06`: R7-pattern and R13-pattern races. Scenario: full §4 case lifecycle incl. dual control and RISK_FROZEN interaction. Acceptance: zero automatic ledger writes from either event class (static + runtime assertion); every §5 row has a fixture.

## 9. Open decisions

`DEC-020` (loss ownership, interim above). Whether `RESOLVED_AGENT_RECREDITED` may be single-approver below a threshold (interim: **no** — always dual).

## 10. Dependencies

`api/07`, `domains/19 §5/§6.1`, `backend/04` Flows 10/13/21/23/24, `domains/05 §6.8`, `domains/10/11/15/17/20`, `database/02 §5.5–5.7`, `operations/03`, `spec/ERRATA-V4.4.md` entry 6.
