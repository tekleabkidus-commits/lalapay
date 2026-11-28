---
doc_id: docs-external/partners/06
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# Lala Pay — Formal Capability Questions to Paydrom
## The written answers that unblock our integration build

**Format:** send as a letter/email following the brief (`05-PAYDROM-PARTNER-BRIEF.md`), or as an agenda for the solutions call with written follow-up. Written answers are required before we commit engineering — this is our standard practice for all partners.

---

Dear Paydrom Solutions Team,

Following our introduction of Lala Pay as a prospective PSP within the Paydrom cashier, we request written answers to the questions below. They determine our integration architecture; where documentation already answers a question, a documentation reference is a complete answer.

### A. PSP onboarding model

A1. Does Paydrom provide a **generic third-party PSP connector** (configuration-based onboarding), or does each new PSP require connector development by Paydrom engineering? If the latter: typical scope, timeline, and commercial terms.
A2. What information, endpoints, and certifications must a PSP supply to be onboarded?
A3. Is PSP availability configured per operator/brand, and who controls enablement?

### B. Methods under one PSP

B1. Can a single onboarded PSP present **multiple underlying payment methods** (Telebirr, CBE, M-Pesa, banks) to the player, managed entirely on the PSP side?
B2. If methods must be registered individually with Paydrom: what is registered (name/logo/limits?), and can we add a method without a new certification cycle?
B3. How are per-method display names, logos, and limits controlled in the cashier?

### C. Checkout experience

C1. Can the PSP's own **checkout iframe be embedded** within the cashier flow? If yes: the embedding mechanism, size/resize handling, and any content restrictions.
C2. If iframe embedding is unsupported: is redirect/hosted-page the alternative, and what are its session-handoff parameters?
C3. What browser environments must we support (in-app WebViews, mobile browsers), and are there known cookie/storage restrictions in the cashier context we should design around?

### D. Deposit flow contract

D1. The full deposit lifecycle from cashier → PSP: session/payment initiation parameters, amount handling (fixed vs player-entered), and player identification passed to the PSP.
D2. The **success/finality mechanism**: how does the PSP report a completed deposit — callback, API call from us, or both? Exact endpoint/payload specifications.
D3. **Acknowledgement semantics:** when Paydrom's system responds 2xx to our deposit-result notification, does that constitute financial finality on the player's wallet, or delivery receipt only? If receipt only: what establishes finality, and is there a status-lookup endpoint we can query?
D4. Is there **idempotency support** on the deposit-result interface — can we safely retransmit the same result with the same reference after a timeout without double-crediting?

### E. Withdrawal flow contract

E1. Does the Paydrom model support PSP-processed withdrawals? Full lifecycle and payloads.
E2. Balance semantics: is the withdrawal amount **held/reserved** on the player wallet when the withdrawal is initiated toward the PSP, and does the PSP finalize/release — or is it debit-first with refund on cancellation? Exact operations and their idempotency behavior.
E3. Payout destination: does Paydrom pass the player's payout account details to the PSP, or does the player enter them within the PSP checkout?
E4. Cancellation/timeout handling: who may cancel, at which stages, and what does Paydrom expect from the PSP in each case?

### F. Security & operations

F1. Authentication between our systems: scheme (OAuth2 / signatures / mTLS), credential issuance, and rotation procedures.
F2. Callback signing and replay protection on both directions; timestamp/window rules.
F3. IP allowlisting requirements (we can provide stable egress IPs).
F4. **Sandbox:** availability, credential process, test-player provisioning, fault-simulation capabilities (timeouts, duplicate callbacks), and reset policies.
F5. **Certification:** the test suite, execution process, evidence requirements, and typical duration.
F6. Status/reconciliation: transaction status lookup by reference, and any bulk reconciliation exports.
F7. Production support: escalation contacts and response expectations for financial ambiguities (e.g., a timed-out finalization).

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
