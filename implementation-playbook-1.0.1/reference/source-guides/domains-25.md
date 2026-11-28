# Source guide — domains/25

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md](../baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md). SHA-256: `b7e193b504d00233153f0d6caafc60e0fbad6d12d7455f4cf14268faf55f9f61`.

Primary planning allocation: [E6](../../engineering/E06/README.md). Consuming work packages: [E5.04](../../engineering/E05/E5.04/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U7.06](../../ui/U07/U7.06/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U13.01](../../ui/U13/U13.01/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.04](../../ui/U14/U14.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC063-S001: Document preamble and metadata](#src063-s001)
- [SRC063-S002: DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS](#src063-s002)
- [SRC063-S003: When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked](#src063-s003)
- [SRC063-S004: 1. Purpose](#src063-s004)
- [SRC063-S005: 2. Scope / Non-goals](#src063-s005)
- [SRC063-S006: 3. Capabilities and inbox event classes](#src063-s006)
- [SRC063-S007: 4. Deposits (routed and manual)](#src063-s007)
- [SRC063-S008: 4.1 The deposit stays terminal](#src063-s008)
- [SRC063-S009: 4.2 On event](#src063-s009)
- [SRC063-S010: 4.3 Resolution (staff, dual-controlled)](#src063-s010)
- [SRC063-S011: 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)`](#src063-s011)
- [SRC063-S012: 4.5 Reporting and fraud](#src063-s012)
- [SRC063-S013: 5. Withdrawals — hold revoked by the provider](#src063-s013)
- [SRC063-S014: 6. Concurrency & idempotency](#src063-s014)
- [SRC063-S015: 7. Adversarial](#src063-s015)
- [SRC063-S016: 8. Tests / acceptance criteria](#src063-s016)
- [SRC063-S017: 9. Open decisions](#src063-s017)
- [SRC063-S018: 10. Dependencies](#src063-s018)

<a id="src063-s001"></a>

## SRC063-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/25
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005 (gap batch B6)
---


---

<a id="src063-s002"></a>

## SRC063-S002 — DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS

Original source lines 9–9. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 25 — PROVIDER-INITIATED REVERSALS AND HOLD REVOCATIONS

---

<a id="src063-s003"></a>

## SRC063-S003 — When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked

Original source lines 10–16. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## When the provider undoes something we already treated as final: credited deposits reversed, withdrawal holds revoked

**Classification:** NORMATIVE. Normative owner of: the two inbound event classes and their content rules (§3), the deposit-side reversal case model (§4), the withdrawal-side revocation dispositions by state (§5), and loss-ownership policy hooks. Capabilities: `domains/19 §5` (rows added by this batch). Inbox transport: `api/07 §2–§6`. Money mechanics: **no new flow** — Flow 21 (credit-direction REVERSAL) and Flow 24 (exception) are reused verbatim; Flow 10's cancel pipeline is reused with the revocation event as the release-finality artifact.
**Source requirements:** Spec §26.7 (visibility), §30.4 (callbacks), §34.3 (provider coupling), §38.3 (reversals are new entries), §46.5.8 (provider/ledger coupling); `domains/19 §6.1` (stronger-artifact rule); INV-020 (callback content); `spec/ERRATA-V4.4.md` entry 6 (addition — the spec has no provider-initiated reversal scenario).

---


---

<a id="src063-s004"></a>

## SRC063-S004 — 1. Purpose

Original source lines 17–20. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Our finality is coupled to the provider's success artifact. Providers can later reverse a player credit (their fraud rules, account closure, court order) or revoke a withdrawal hold (account freeze, their own expiry). Without a model, such events are "orphan events" that a human must guess about while the agent's float is already wrong or the player is about to be double-paid. This document makes them typed, evidence-driven, and never automatic on the ledger.


---

<a id="src063-s005"></a>

## SRC063-S005 — 2. Scope / Non-goals

Original source lines 21–24. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: capabilities, event classes, deposit reversal case lifecycle, withdrawal hold-revocation dispositions, loss policy hooks, reporting/fraud, tests. Not in scope: provider *timeouts* (AMBIGUOUS regime), disputes the player raises with the tenant (support process), partial reversals (unrepresentable — a provider partial reversal is recorded as a case fact; the ledger response, if any, is a full typed entry per `domains/05 §6.8`/§4.3 here).


---

<a id="src063-s006"></a>

## SRC063-S006 — 3. Capabilities and inbox event classes

Original source lines 25–34. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Capabilities and inbox event classes

| Capability (`domains/19 §5`) | Values | Effect |
|---|---|---|
| `emits_credit_reversal_events` | bool | provider may push `player_credit.reversed` |
| `emits_hold_revocation_events` | bool | provider may push `withdrawal_hold.revoked` |
| `reversal_reference_model` | `OUR_REFERENCE` \| `PROVIDER_REF` \| `BOTH` | which reference the event carries; adapter maps to our transaction |

Event classes (`api/07 §2` inbox; `event_type` values `player_credit.reversed`, `withdrawal_hold.revoked`): mandatory content = our reference (or provider ref mappable via `provider_operations.provider_ref`), amount, currency, provider reason code, `occurred_at`, provider event ref. **INV-020 applies**: amount/currency must equal the original credit/hold, the reference must resolve within the credential's tenant, otherwise the event is a contradiction case (stored MISMATCH, P1, never applied). Dedup: inbox uniqueness; a second event for the same original is `SUPERSEDED`.


---

<a id="src063-s007"></a>

## SRC063-S007 — 4. Deposits (routed and manual)

Original source lines 35–36. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Deposits (routed and manual)


---

<a id="src063-s008"></a>

## SRC063-S008 — 4.1 The deposit stays terminal

Original source lines 37–40. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.1 The deposit stays terminal

`CONFIRMED` is never reopened (Spec §2.6/§46.1). The deposit gains write-once attributes (`deposit_requests`, `manual_deposits` — `database/02 §5.5/§5.6`, EXPAND): `provider_reversal_status TEXT NOT NULL DEFAULT 'NONE' CHECK (IN ('NONE','REPORTED','RESOLVED_AGENT_RECREDITED','RESOLVED_NO_RECREDIT'))`, `provider_reversal_event_ref`, `provider_reversal_case_id`, `provider_reversal_reported_at`. Transitions are CAS on `provider_reversal_status`; `NONE → REPORTED` is the only system-authored step.


---

<a id="src063-s009"></a>

## SRC063-S009 — 4.2 On event

Original source lines 41–44. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.2 On event

The inbox processor (CAS-guarded, `api/07 §2`) sets `REPORTED`, opens a **risk case** (`domains/15` case workflow; subject = deposit, agent, player), emits `deposit.provider_reversal_reported` (register in `domains/17 §3`; staff realtime + tenant webhook class), and **does nothing to the ledger**. The agent is not notified until resolution (their float is unchanged; notifying earlier invites disputes with no facts). If the deposit is not yet `CONFIRMED` when the event arrives (`PROVIDER_CREDIT_PENDING`/`RECOVERY_PENDING`), the event is a contradiction case (`domains/19 §6.1`): the credit's Phase C proceeds on its own evidence; the reversal is queued as a case against the resulting state — never applied to a non-final deposit.


---

<a id="src063-s010"></a>

## SRC063-S010 — 4.3 Resolution (staff, dual-controlled)

Original source lines 45–53. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.3 Resolution (staff, dual-controlled)

| Verdict | Ledger | Conditions |
|---|---|---|
| `RESOLVED_AGENT_RECREDITED` | Flow 21: credit-direction `REVERSAL` with `reversal_of` = the deposit's `DEPOSIT_DEBIT` (or `MANUAL_DEPOSIT_DEBIT`), full amount, evidence = the event ref + case; `ux_one_reversal_per_original` makes it exactly-once | agent not complicit; dual control **mandatory** for this path regardless of D-50.9 (the tenant is choosing to bear a loss — two people must agree), MFA, evidence refs |
| `RESOLVED_NO_RECREDIT` | none | evidence of agent complicity or agent-side fault (fraud case outcome); lifecycle action per `domains/02` (BLOCKED/RISK_FROZEN only) |

Reversal eligibility, no partials, and non-reversibility of reversals follow `domains/05 §6.8`. If the agent is RISK_FROZEN with obligations, the credit-direction reversal is a credit posting and triggers Flow 23 evaluation (correct: the tenant's re-credit first satisfies the agent's obligations).


---

<a id="src063-s011"></a>

## SRC063-S011 — 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)`

Original source lines 54–57. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.4 Loss ownership — `OPEN BUSINESS DECISION (DEC-020)`

Interim default in force: the **tenant** bears provider/player-side reversals not attributable to the agent (the agent delivered cash and was correctly debited; the provider's later reversal is a tenant↔provider/player matter); the **agent** bears reversals with evidence of complicity (`RESOLVED_NO_RECREDIT`). Player-side recourse (their balance was reversed by their own provider) is outside the platform. Ties to D-50.1.1 commercial terms.


---

<a id="src063-s012"></a>

## SRC063-S012 — 4.5 Reporting and fraud

Original source lines 58–61. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.5 Reporting and fraud

Report family "Provider reversals" (`domains/20` catalog): counts/amounts by provider reason, agent, player, verdict, time-to-resolution. The deposit **remains counted CONFIRMED** in deposit KPIs (it was), with `provider_reversal_status` as a dimension; re-credits appear in the corrections family. Signals (`domains/15`): player reversal rate; agent reversal concentration (reversals per confirmed deposit vs tenant baseline — a collusion signature); reversal-adjacent manual deposits. Flag-only; lifecycle consequences via cases.


---

<a id="src063-s013"></a>

## SRC063-S013 — 5. Withdrawals — hold revoked by the provider

Original source lines 62–75. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src063-s014"></a>

## SRC063-S014 — 6. Concurrency & idempotency

Original source lines 76–79. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Concurrency & idempotency

Inbox uniqueness; CAS on `provider_reversal_status` / withdrawal `status`; `ux_one_reversal_per_original`; Flow 24's existing single-writer guards. Race: revocation event vs agent claim on `PROCESSING` — whichever commits first (freeze vs claim, `qa/06` R7 pattern); a claim that wins lands in Flow 24 on the next confirm. Race: reversal event vs staff direct reversal of the same debit — unique constraint arbitration (R13 pattern).


---

<a id="src063-s015"></a>

## SRC063-S015 — 7. Adversarial

Original source lines 80–88. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Adversarial

| Attack | Layers |
|---|---|
| Forged/replayed reversal to trigger an agent re-credit | (1) signature + window + inbox; (2) INV-020 content check; (3) **no automatic ledger effect** — human dual verdict |
| Revocation for a paid-out withdrawal to make us release | (1) state table: PAYOUT_CLAIMED+ never releases (Flow 24 path); (2) allow-lists unchanged |
| Provider reverses before our finality to desync the hold | (1) contradiction case; (2) Phase C proceeds on its own artifact; (3) reconciliation provider-coupling suite |
| Agent+player collusion: deposit, cash out, then trigger a provider reversal | (1) `RESOLVED_NO_RECREDIT` verdict path; (2) concentration signal; (3) lifecycle restriction |


---

<a id="src063-s016"></a>

## SRC063-S016 — 8. Tests / acceptance criteria

Original source lines 89–92. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Tests / acceptance criteria

`qa/08`: event content matrix (mismatch ⇒ MISMATCH, never applied), replay, before-finality contradiction. `qa/04`: §5 state × revocation table. `qa/05`: re-credit exactly-once; conservation with revocation refs. `qa/06`: R7-pattern and R13-pattern races. Scenario: full §4 case lifecycle incl. dual control and RISK_FROZEN interaction. Acceptance: zero automatic ledger writes from either event class (static + runtime assertion); every §5 row has a fixture.


---

<a id="src063-s017"></a>

## SRC063-S017 — 9. Open decisions

Original source lines 93–96. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Open decisions

`DEC-020` (loss ownership, interim above). Whether `RESOLVED_AGENT_RECREDITED` may be single-approver below a threshold (interim: **no** — always dual).


---

<a id="src063-s018"></a>

## SRC063-S018 — 10. Dependencies

Original source lines 97–99. Mapping: document-level fallback. Review queue: E5.04, E6.07, E7.10, E8.02, U5.03, U6.05, U7.06, U9.06, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies

`api/07`, `domains/19 §5/§6.1`, `backend/04` Flows 10/13/21/23/24, `domains/05 §6.8`, `domains/10/11/15/17/20`, `database/02 §5.5–5.7`, `operations/03`, `spec/ERRATA-V4.4.md` entry 6.
