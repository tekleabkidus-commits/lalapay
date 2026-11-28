# Source guide — docs-external/partners/06

Baseline version: **1.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/partners/06-PAYDROM-QUESTION-LETTER.md](../baseline-2.1.0/docs-external/partners/06-PAYDROM-QUESTION-LETTER.md). SHA-256: `0b89708f11b87102f9e9ea1462521c098d2fa12bcab9f723ae86cf2a8a898c9d`.

Primary planning allocation: [E17](../../engineering/E17/README.md). Consuming work packages: [E17.01](../../engineering/E17/E17.01/README.md), [U17.01](../../ui/U17/U17.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC154-S001: Document preamble and metadata](#src154-s001)
- [SRC154-S002: Lala Pay — Formal Capability Questions to Paydrom](#src154-s002)
- [SRC154-S003: The written answers that unblock our integration build](#src154-s003)
- [SRC154-S004: A. PSP onboarding model](#src154-s004)
- [SRC154-S005: B. Methods under one PSP](#src154-s005)
- [SRC154-S006: C. Checkout experience](#src154-s006)
- [SRC154-S007: D. Deposit flow contract](#src154-s007)
- [SRC154-S008: E. Withdrawal flow contract](#src154-s008)
- [SRC154-S009: F. Security & operations](#src154-s009)
- [SRC154-S010: G. Commercial & process](#src154-s010)

<a id="src154-s001"></a>

## SRC154-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/partners/06
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src154-s002"></a>

## SRC154-S002 — Lala Pay — Formal Capability Questions to Paydrom

Original source lines 9–9. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Formal Capability Questions to Paydrom

---

<a id="src154-s003"></a>

## SRC154-S003 — The written answers that unblock our integration build

Original source lines 10–19. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The written answers that unblock our integration build

**Format:** send as a letter/email following the brief (`05-PAYDROM-PARTNER-BRIEF.md`), or as an agenda for the solutions call with written follow-up. Written answers are required before we commit engineering — this is our standard practice for all partners.

---

Dear Paydrom Solutions Team,

Following our introduction of Lala Pay as a prospective PSP within the Paydrom cashier, we request written answers to the questions below. They determine our integration architecture; where documentation already answers a question, a documentation reference is a complete answer.


---

<a id="src154-s004"></a>

## SRC154-S004 — A. PSP onboarding model

Original source lines 20–25. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A. PSP onboarding model

A1. Does Paydrom provide a **generic third-party PSP connector** (configuration-based onboarding), or does each new PSP require connector development by Paydrom engineering? If the latter: typical scope, timeline, and commercial terms.
A2. What information, endpoints, and certifications must a PSP supply to be onboarded?
A3. Is PSP availability configured per operator/brand, and who controls enablement?


---

<a id="src154-s005"></a>

## SRC154-S005 — B. Methods under one PSP

Original source lines 26–31. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### B. Methods under one PSP

B1. Can a single onboarded PSP present **multiple underlying payment methods** (Telebirr, CBE, M-Pesa, banks) to the player, managed entirely on the PSP side?
B2. If methods must be registered individually with Paydrom: what is registered (name/logo/limits?), and can we add a method without a new certification cycle?
B3. How are per-method display names, logos, and limits controlled in the cashier?


---

<a id="src154-s006"></a>

## SRC154-S006 — C. Checkout experience

Original source lines 32–37. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### C. Checkout experience

C1. Can the PSP's own **checkout iframe be embedded** within the cashier flow? If yes: the embedding mechanism, size/resize handling, and any content restrictions.
C2. If iframe embedding is unsupported: is redirect/hosted-page the alternative, and what are its session-handoff parameters?
C3. What browser environments must we support (in-app WebViews, mobile browsers), and are there known cookie/storage restrictions in the cashier context we should design around?


---

<a id="src154-s007"></a>

## SRC154-S007 — D. Deposit flow contract

Original source lines 38–44. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### D. Deposit flow contract

D1. The full deposit lifecycle from cashier → PSP: session/payment initiation parameters, amount handling (fixed vs player-entered), and player identification passed to the PSP.
D2. The **success/finality mechanism**: how does the PSP report a completed deposit — callback, API call from us, or both? Exact endpoint/payload specifications.
D3. **Acknowledgement semantics:** when Paydrom's system responds 2xx to our deposit-result notification, does that constitute financial finality on the player's wallet, or delivery receipt only? If receipt only: what establishes finality, and is there a status-lookup endpoint we can query?
D4. Is there **idempotency support** on the deposit-result interface — can we safely retransmit the same result with the same reference after a timeout without double-crediting?


---

<a id="src154-s008"></a>

## SRC154-S008 — E. Withdrawal flow contract

Original source lines 45–51. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### E. Withdrawal flow contract

E1. Does the Paydrom model support PSP-processed withdrawals? Full lifecycle and payloads.
E2. Balance semantics: is the withdrawal amount **held/reserved** on the player wallet when the withdrawal is initiated toward the PSP, and does the PSP finalize/release — or is it debit-first with refund on cancellation? Exact operations and their idempotency behavior.
E3. Payout destination: does Paydrom pass the player's payout account details to the PSP, or does the player enter them within the PSP checkout?
E4. Cancellation/timeout handling: who may cancel, at which stages, and what does Paydrom expect from the PSP in each case?


---

<a id="src154-s009"></a>

## SRC154-S009 — F. Security & operations

Original source lines 52–61. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### F. Security & operations

F1. Authentication between our systems: scheme (OAuth2 / signatures / mTLS), credential issuance, and rotation procedures.
F2. Callback signing and replay protection on both directions; timestamp/window rules.
F3. IP allowlisting requirements (we can provide stable egress IPs).
F4. **Sandbox:** availability, credential process, test-player provisioning, fault-simulation capabilities (timeouts, duplicate callbacks), and reset policies.
F5. **Certification:** the test suite, execution process, evidence requirements, and typical duration.
F6. Status/reconciliation: transaction status lookup by reference, and any bulk reconciliation exports.
F7. Production support: escalation contacts and response expectations for financial ambiguities (e.g., a timed-out finalization).


---

<a id="src154-s010"></a>

## SRC154-S010 — G. Commercial & process

Original source lines 62–75. Mapping: document-level fallback. Review queue: E17.01, U17.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### G. Commercial & process

G1. Commercial model for PSP participation (fees, revenue share, minimums).
G2. Contractual prerequisites (agreements, compliance attestations) and expected onboarding timeline end-to-end.
G3. Which existing operators on the Digitain platform target Ethiopia today, and is a pilot introduction possible?

We are certification-ready: our platform ships with mandatory idempotency, signed-callback verification, replay shields, and a sandbox scenario suite mirroring the cases above. On receipt of documentation we will return a mapped integration plan within two weeks.

Kind regards,
**Lala Pay — Integrations**
integrations@lalapay.example

---
*Internal note (not sent): answers map directly onto `04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md` Parts 3–6 and resolve open decision D-50.10; D3/D4 and E2 are the architecture-determining answers — deposits cannot be enabled under "receipt-only ack + no status lookup", and withdrawals cannot be enabled under "debit-first + no reliable refund" (platform rules).*
