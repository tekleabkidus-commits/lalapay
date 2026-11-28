# Source guide — docs-external/integration/04

Baseline version: **1.1.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md](../baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md). SHA-256: `0ab3355aab35a3338004d3b9b2b67250df2850fbb453457380084cfbc293e930`.

Primary planning allocation: [E17](../../engineering/E17/README.md). Consuming work packages: [E5.07](../../engineering/E05/E5.07/README.md), [E17.01](../../engineering/E17/E17.01/README.md), [U17.01](../../ui/U17/U17.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC146-S001: Document preamble and metadata](#src146-s001)
- [SRC146-S002: Lala Pay — Provider Capability Questionnaire](#src146-s002)
- [SRC146-S003: Tell us what your wallet/PAM API supports; we build the adapter from your answers](#src146-s003)
- [SRC146-S004: Part 1 — Identity & environments](#src146-s004)
- [SRC146-S005: Part 2 — Player operations](#src146-s005)
- [SRC146-S006: Part 3 — Deposits (crediting the player)](#src146-s006)
- [SRC146-S007: Part 4 — Withdrawals (the critical section)](#src146-s007)
- [SRC146-S008: Part 5 — Asynchronous events (if applicable)](#src146-s008)
- [SRC146-S009: Part 6 — Status & reconciliation](#src146-s009)
- [SRC146-S010: Part 7 — Errors, limits, operations](#src146-s010)
- [SRC146-S011: Part 8 — Declaration](#src146-s011)

<a id="src146-s001"></a>

## SRC146-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/integration/04
doc_version: 1.1.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.0.0
---


---

<a id="src146-s002"></a>

## SRC146-S002 — Lala Pay — Provider Capability Questionnaire

Original source lines 10–10. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Provider Capability Questionnaire

---

<a id="src146-s003"></a>

## SRC146-S003 — Tell us what your wallet/PAM API supports; we build the adapter from your answers

Original source lines 11–16. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tell us what your wallet/PAM API supports; we build the adapter from your answers

**Who fills this in:** the engineering owner of your wallet/PAM API. Attach API documentation, sandbox credentials details, and example payloads wherever referenced. Answers become the certified capability declaration for your integration — observed sandbox behavior must match them (`03-CERTIFICATION-GUIDE.md §2/§5`).

---


---

<a id="src146-s004"></a>

## SRC146-S004 — Part 1 — Identity & environments

Original source lines 17–23. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 1 — Identity & environments

1.1 Company / platform name, and the wallet/PAM product name+version we integrate with.
1.2 Sandbox availability: URL, credential process, data-reset policy, uptime expectations.
1.3 Production onboarding requirements on your side (IP allowlisting? certification? contractual steps?). If you require IP allowlisting, note it — we will supply stable egress IPs.
1.4 Authentication your API requires from us: ☐ OAuth2 client credentials ☐ HMAC request signing ☐ API key ☐ mTLS ☐ other (describe). Token lifetimes/rotation rules.


---

<a id="src146-s005"></a>

## SRC146-S005 — Part 2 — Player operations

Original source lines 24–29. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 2 — Player operations

2.1 **Player lookup:** endpoint to verify a player exists and return display-safe info (masked name etc.)? ☐ yes ☐ no. If no: how do we validate a player ID before showing a checkout?
2.2 **Balance inquiry:** available? ☐ yes ☐ no (not required for deposits; relevant to withdrawal preconditions).
2.3 Player ID format, stability, and whether IDs are unique per brand/skin or global.


---

<a id="src146-s006"></a>

## SRC146-S006 — Part 3 — Deposits (crediting the player)

Original source lines 30–36. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 3 — Deposits (crediting the player)

3.1 Credit endpoint: request/response, and **the exact success criterion** (what response field/state means "the player's wallet is credited, finally").
3.2 **Idempotency:** does the credit operation accept our unique reference such that replays cannot double-credit? ☐ native (same reference ⇒ same result) ☐ emulated (we must check first) ☐ none. Describe precisely — this is the single most important answer in this document.
3.3 Can a credited amount differ per call (required — customized deposits credit the verified amount, which may differ from the requested amount)? Any per-call or per-player limits we should mirror?
3.4 **Manual/correction credits:** may we call credit outside an original cashier flow (support corrections)? ☐ yes ☐ no ☐ separate endpoint.


---

<a id="src146-s007"></a>

## SRC146-S007 — Part 4 — Withdrawals (the critical section)

Original source lines 37–46. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 4 — Withdrawals (the critical section)

4.1 Which model does your API support? (tick one; describe hybrids)
   ☐ **RESERVE / CONFIRM / RELEASE** — you can hold an amount, then finalize or release it.
   ☐ **DEBIT + REFUND** — you immediately debit; cancellation requires a refund/credit operation. If ticked: is the refund guaranteed available and idempotent? *(If no reliable refund exists, withdrawals are disabled on this integration by default — this is a Lala Pay platform rule.)*
   ☐ **CALLBACK-DRIVEN** — you orchestrate and notify us of outcomes (answer Part 5 fully).
4.2 For your model: exact endpoints/payloads for hold-equivalent, finalize-equivalent, release/refund-equivalent, and the idempotency behavior of **each** (same questions as 3.2, per operation).
4.3 Are held funds unspendable by the player during the hold? How long may a hold live? What happens to an expired hold on your side?
4.4 Payout destination: does your platform supply the player's payout account details, or does the player enter them at checkout? ☐ provider-supplied ☐ player-entered ☐ either.


---

<a id="src146-s008"></a>

## SRC146-S008 — Part 5 — Asynchronous events (if applicable)

Original source lines 47–59. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 5 — Asynchronous events (if applicable)

5.1 Do you push callbacks/webhooks to us? ☐ yes ☐ no. If yes: event catalog, delivery guarantees (at-least-once? ordered?), retry schedule, and your unique event identifier field.
5.2 Signature scheme on your callbacks (algorithm, what is signed, key exchange/rotation).
5.3 **Acknowledgement semantics — answer with care:** when we return HTTP 2xx to your callback, what does that mean *on your side*?
   ☐ **FINANCIAL FINALITY** — you treat the event's financial effect as settled once acknowledged.
   ☐ **RECEIPT ONLY** — 2xx only confirms delivery; finality is established elsewhere (state where).
   *(If RECEIPT ONLY and you also offer no status-lookup endpoint (6.1), be aware: Lala Pay cannot safely run deposits in that configuration — one of the two must exist.)*

5.4 **Do you ever reverse a player credit after you have confirmed it** (fraud rules, account closure, court order)? ☐ never ☐ yes — if yes: do you push a `player_credit.reversed`-class event? ☐ yes ☐ no; which reference does it carry — ☐ our reference ☐ your reference ☐ both; does it carry the original amount/currency and a reason code?
5.5 **Do you ever revoke a withdrawal hold you granted** (account freeze, your own hold expiry)? ☐ never ☐ yes — if yes: do you push a `withdrawal_hold.revoked`-class event? ☐ yes ☐ no; timing relative to the hold lifetime you declared in 4.3; reference carried as in 5.4.
   *(If you answered "yes" without an event, tell us how we would learn of it — a status-lookup difference? a statement line? We will not build a guess.)*


---

<a id="src146-s009"></a>

## SRC146-S009 — Part 6 — Status & reconciliation

Original source lines 60–67. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 6 — Status & reconciliation

6.1 **Transaction status lookup:** endpoint to query an operation by our reference? ☐ yes ☐ no.
6.2 **Lookup visibility — precise semantics required:** does a lookup return records for operations you *received but have not completed*, or **completed operations only**? ☐ accepted-and-completed visible ☐ completed-only. *(This determines whether "not found" proves non-execution after a timeout.)*
6.3 Reconciliation support: bulk export/report of operations for a time range? Format, cadence, delivery.
6.4 **Numeric representation of amounts** in your API: ☐ decimal strings ☐ integer minor units ☐ JSON numbers/floats. *(JSON floats trigger an exactness proof during certification — every amount at your currency's scale must round-trip byte-identically, or the integration is limited to amounts you represent exactly.)*
6.5 Will you reconcile against our daily statement endpoint (see Integration Guide §6A)? ☐ yes ☐ we use our own export only.


---

<a id="src146-s010"></a>

## SRC146-S010 — Part 7 — Errors, limits, operations

Original source lines 68–74. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 7 — Errors, limits, operations

7.1 Error catalog: how do we distinguish **definitive rejection** (invalid player, insufficient balance) from **temporary failure** (retry-safe) in your responses? List codes/classes.
7.2 Rate limits we must respect; burst behavior; maintenance windows and how they're announced.
7.3 Currency: ETB supported natively? Decimal handling (string/minor units/decimals)?
7.4 Escalation: 24/7 technical contact for production financial ambiguities (timeout on a finalize call is a page-level event on our side; we need a counterpart).


---

<a id="src146-s011"></a>

## SRC146-S011 — Part 8 — Declaration

Original source lines 75–81. Mapping: document-level fallback. Review queue: E5.07, E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Part 8 — Declaration

Signed by your integration owner: answers above accurately describe the API version we will certify against; material changes will be notified before deployment (recertification triggers per `03-CERTIFICATION-GUIDE.md §5`).

```text
Name / Role / Date / API version covered
```
