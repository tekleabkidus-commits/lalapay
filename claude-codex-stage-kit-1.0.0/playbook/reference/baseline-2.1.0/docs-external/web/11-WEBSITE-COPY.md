---
doc_id: docs-external/web/11
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# Lala Pay — Website Copy
## Full copy deck for lalapay.example — placeholders marked [BLOCKED: …] where business inputs are pending

**Pages:** Home · How It Works · For Operators · For Agents · Developers · Security & Trust · Contact. Tone: confident infrastructure company; concrete over hype; Ethiopian-market fluent.

---

## HOME

**Hero**
# The payment rails behind Ethiopia's betting industry.
Lala Pay connects betting operators to verified human payment agents across Telebirr, CBE, M-Pesa, and bank transfers — with real-time routing, embedded white-label checkout, and a ledger your auditors will love.
**[Book a demo]  [Read the docs]**

**Three-column strip**
- **One integration, every rail.** Add Lala Pay once; new banks and wallets appear under it without another line of code on your side.
- **Prepaid by design.** Agents fund their float before they can move a birr. Exposure is bounded structurally, not by policy.
- **Verified, not assumed.** Mandatory transaction IDs, duplicate blocking, dual-controlled resolutions, and daily reconciliation to the cent.

**Social proof band:** [BLOCKED: logos/testimonials — pending first tenants]

**Closing CTA:** Launching in Ethiopia? Talk to us before you build agent operations yourself. **[Book a demo]**

---

## HOW IT WORKS

**Deposits, the way players actually pay**
1. Your player taps Deposit — the Lala Pay checkout opens inside your product, in your brand.
2. We route the request to the best available agent with sufficient float, and show the player exactly where to send the money.
3. The player pays via Telebirr, CBE, M-Pesa, or bank transfer and submits the transaction ID.
4. The agent verifies it against their own account and confirms; the player's wallet credits. If the amounts differ, the *verified* amount is what moves — recorded, reported, reviewable.

**Withdrawals, without double-payment risk**
Balance is held before anything happens. An agent pays the player from their own account, submits the payout reference, and only then does the platform settle the agent's float. Once a payout is declared, cancellation is impossible — and disputed edge cases resolve through evidence-based staff review with two sets of eyes.

**Underneath it all**
An append-only ledger, immutable audit trails, idempotent money operations, and a reconciliation identity that reproduces every agent balance from first principles, daily.

---

## FOR OPERATORS

# Your brand. Our agent infrastructure.
Everything is white-label — the checkout, the notifications, the staff backoffice. Your team gets granular permissions, dual control on sensitive money actions, a dedicated fraud & risk center, per-flow reports with export control, instant transaction lookup for support, and one-click emergency pauses. Your agents get a mobile-first portal, personal Telegram notifications, and performance-based routing that rewards the reliable ones.
**Integration your way:** REST API + embedded checkout with sandbox and certification — or through your existing platform's cashier where supported. Typical time to first live transaction: **[BLOCKED: validated timeline claim — set after first onboarding]**.
**Pricing:** [BLOCKED: pricing model undecided — D-tier business input]. **[Talk to sales]**

---

## FOR AGENTS

# Earn by moving money you already know how to move.
If you run Telebirr, CBE, or M-Pesa payments for customers today, Lala Pay turns that into structured, protected income: requests routed to you automatically, clear verification steps, commission from your operator, and a ledger where every birr of your float is visible and nothing can be silently changed. Fund your float, stay available, confirm honestly — the routing engine does the rest.
**[How to become an agent →]** (routes to operator recruitment — [BLOCKED: agent recruitment ownership decision])

---

## DEVELOPERS

# An API that respects your on-call rotation.
- OpenAPI-specified REST over HTTPS; decimal-string money, explicit currencies.
- Mandatory idempotency on every financial mutation; intent references deduplicated permanently — surviving even credential rotation.
- Signed webhooks with replay protection; at-least-once delivery with versioned resources so stale events are trivially discarded.
- Timeouts are treated as *unknown*, never as failure — status lookup and safe retries are first-class citizens.
- Full sandbox with fault injection (timeouts, duplicate callbacks, 5xx) and a certification suite that means production surprises don't happen.
**[Read the Integration Guide] [Download the OpenAPI spec]**

---

## SECURITY & TRUST

# Built like the financial system it is.
- **Money integrity:** append-only ledgers; exactly-once financial effects enforced at the database layer; no balance is ever edited — only moved, with an audit entry.
- **Access control:** per-action permissions, deny-by-default, MFA step-up on dangerous operations, dual control on the ones that matter most.
- **Isolation:** every operator is a fully isolated tenant — data, configuration, agents, money, reports.
- **Player data minimalism:** we hold what's needed to move a payment and nothing more; sensitive values are encrypted with erasure-capable keys.
- **Verified integrations:** every provider connection passes a certification suite covering duplicate delivery, timeout recovery, and signature attacks before it touches production.
- **Continuous assurance:** independent security testing on every release cycle. [BLOCKED: compliance/licensing claims — publish nothing here until Tier-1 legal work concludes; no "licensed/regulated" wording without counsel sign-off]

---

## CONTACT

**Operators:** sales@lalapay.example · **Integrations:** integrations@lalapay.example · **Partnerships:** partnerships@lalapay.example
[BLOCKED: company legal name, registered address, imprint — pending entity details]

---

## Publication gates (internal)

Ship nothing public until: (1) domain + trademark cleared for "Lala Pay"; (2) pricing model decided (For Operators section); (3) legal review of Security & Trust claims and the "what we are/aren't" framing (money-touching language especially — the site must never imply Lala Pay holds or transmits funds); (4) real contact addresses replace `.example`. Every `[BLOCKED: …]` marker above is a launch checklist item.
