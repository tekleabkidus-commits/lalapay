---
doc_id: docs-external/partners/05
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# Lala Pay — Partner Brief for Paydrom / Digitain
## One PSP integration. Every Ethiopian payment rail underneath it.

**Audience:** Paydrom partnership & solutions engineering. **Companion:** `06-PAYDROM-QUESTION-LETTER.md` (the formal capability questions), `01-lalapay-openapi.yaml`, `02-INTEGRATION-GUIDE.md`.

---

## 1. Who we are

Lala Pay is a payment infrastructure platform purpose-built for the Ethiopian betting market. We operate managed networks of verified human payment agents who process player deposits and withdrawals over the rails Ethiopian players actually use — **Telebirr, CBE, M-Pesa, and local bank transfers** — with real-time routing, an embedded white-label checkout, fraud analytics, and full auditability. Operators get local-rail coverage without building agent operations themselves.

## 2. What we propose

Onboard **Lala Pay as a single PSP / payment product inside the Paydrom cashier**. Under that one connector:

```text
Digitain / Paydrom Cashier
        ↓  (one PSP connector)
      Lala Pay
        ↓  (our embedded checkout iframe)
Telebirr · CBE · M-Pesa · Ethiopian banks
        ↓
  Lala Pay agent network → player
```

The commercial point: when we add a new Ethiopian bank or wallet, **nothing changes on Paydrom's side** — methods live inside our product. One certification, whole-market coverage, for every Digitain-platform operator targeting Ethiopia.

## 3. What the integration looks like technically

- **Session model:** server-to-server checkout-session creation; our checkout renders as an embedded iframe inside (or alongside) the cashier flow; amounts and player identity are fixed server-side — the browser controls nothing financial.
- **Deposits:** player pays an assigned agent on a local rail; on verified receipt we finalize via the agreed callback/finality mechanism toward Paydrom/the operator wallet.
- **Withdrawals:** hold-based flow — balance reserved before agent payout, finalized on confirmation, released on cancellation — mapped to whatever reserve/confirm/release or debit/refund semantics the Paydrom side supports.
- **Reliability engineering is our default posture:** mandatory idempotency on every financial operation, permanent intent deduplication that survives credential rotation, signed callbacks with replay protection, and a strict rule that timeouts are treated as *ambiguous* and resolved by status lookup — never assumed failures. Full machine-readable contract attached (OpenAPI).

## 4. What we need from Paydrom

Only what a standard PSP onboarding needs: connector documentation, sandbox access and credentials, callback/endpoint specifications, certification requirements, and production enablement. Our engineering absorbs the integration work. The precise capability questions — the ones that determine architecture on our side — are in the attached question letter; the headline four:

1. Does Paydrom support onboarding a third-party PSP through a **generic connector**, or is bespoke connector development required?
2. Can one PSP expose **multiple internal methods/banks** without Paydrom registering each?
3. Can our **iframe checkout** be embedded within the cashier experience?
4. What are the **deposit/withdrawal callback, authentication, sandbox, and certification** requirements?

## 5. Why this is worth Paydrom's time

Ethiopia is a mobile-money-first market where card-style PSP coverage under-serves the player base; agent-mediated payments are how deposits actually happen. Every Digitain-platform operator entering Ethiopia needs this solved; one Lala Pay connector solves it for all of them. We bring the local rails, the agent operations, the compliance-conscious architecture, and a certification-ready integration team.

## 6. Proposed next steps

1. Intro call between our integration lead and your solutions team (30 min).
2. NDA if required → connector documentation exchange.
3. We return a mapped integration plan within two weeks of documentation receipt.
4. Sandbox build + joint certification → pilot with a first operator.

**Contact:** partnerships@lalapay.example · integrations@lalapay.example

*Note on posture: our platform treats all Paydrom capabilities as unconfirmed until documented — we build against your documentation, not assumptions. It's why our integrations certify cleanly.*
