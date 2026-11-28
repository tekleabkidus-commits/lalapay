# Source guide — docs-external/web/11

Baseline version: **1.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/web/11-WEBSITE-COPY.md](../baseline-2.1.0/docs-external/web/11-WEBSITE-COPY.md). SHA-256: `61646a83a880985d21abfa662686d6a49f17a1dedc86d2b6022fb63faad348d5`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E18.05](../../engineering/E18/E18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC160-S001: Document preamble and metadata](#src160-s001)
- [SRC160-S002: Lala Pay — Website Copy](#src160-s002)
- [SRC160-S003: Full copy deck for lalapay.example — placeholders marked [BLOCKED: …] where business inputs are pending](#src160-s003)
- [SRC160-S004: HOME](#src160-s004)
- [SRC160-S005: The payment rails behind Ethiopia's betting industry.](#src160-s005)
- [SRC160-S006: HOW IT WORKS](#src160-s006)
- [SRC160-S007: FOR OPERATORS](#src160-s007)
- [SRC160-S008: Your brand. Our agent infrastructure.](#src160-s008)
- [SRC160-S009: FOR AGENTS](#src160-s009)
- [SRC160-S010: Earn by moving money you already know how to move.](#src160-s010)
- [SRC160-S011: DEVELOPERS](#src160-s011)
- [SRC160-S012: An API that respects your on-call rotation.](#src160-s012)
- [SRC160-S013: SECURITY & TRUST](#src160-s013)
- [SRC160-S014: Built like the financial system it is.](#src160-s014)
- [SRC160-S015: CONTACT](#src160-s015)
- [SRC160-S016: Publication gates (internal)](#src160-s016)

<a id="src160-s001"></a>

## SRC160-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/web/11
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src160-s002"></a>

## SRC160-S002 — Lala Pay — Website Copy

Original source lines 9–9. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Website Copy

---

<a id="src160-s003"></a>

## SRC160-S003 — Full copy deck for lalapay.example — placeholders marked [BLOCKED: …] where business inputs are pending

Original source lines 10–15. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Full copy deck for lalapay.example — placeholders marked [BLOCKED: …] where business inputs are pending

**Pages:** Home · How It Works · For Operators · For Agents · Developers · Security & Trust · Contact. Tone: confident infrastructure company; concrete over hype; Ethiopian-market fluent.

---


---

<a id="src160-s004"></a>

## SRC160-S004 — HOME

Original source lines 16–18. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## HOME

**Hero**

---

<a id="src160-s005"></a>

## SRC160-S005 — The payment rails behind Ethiopia's betting industry.

Original source lines 19–33. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src160-s006"></a>

## SRC160-S006 — HOW IT WORKS

Original source lines 34–49. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src160-s007"></a>

## SRC160-S007 — FOR OPERATORS

Original source lines 50–51. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## FOR OPERATORS


---

<a id="src160-s008"></a>

## SRC160-S008 — Your brand. Our agent infrastructure.

Original source lines 52–58. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Your brand. Our agent infrastructure.
Everything is white-label — the checkout, the notifications, the staff backoffice. Your team gets granular permissions, dual control on sensitive money actions, a dedicated fraud & risk center, per-flow reports with export control, instant transaction lookup for support, and one-click emergency pauses. Your agents get a mobile-first portal, personal Telegram notifications, and performance-based routing that rewards the reliable ones.
**Integration your way:** REST API + embedded checkout with sandbox and certification — or through your existing platform's cashier where supported. Typical time to first live transaction: **[BLOCKED: validated timeline claim — set after first onboarding]**.
**Pricing:** [BLOCKED: pricing model undecided — D-tier business input]. **[Talk to sales]**

---


---

<a id="src160-s009"></a>

## SRC160-S009 — FOR AGENTS

Original source lines 59–60. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## FOR AGENTS


---

<a id="src160-s010"></a>

## SRC160-S010 — Earn by moving money you already know how to move.

Original source lines 61–66. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Earn by moving money you already know how to move.
If you run Telebirr, CBE, or M-Pesa payments for customers today, Lala Pay turns that into structured, protected income: requests routed to you automatically, clear verification steps, commission from your operator, and a ledger where every birr of your float is visible and nothing can be silently changed. Fund your float, stay available, confirm honestly — the routing engine does the rest.
**[How to become an agent →]** (routes to operator recruitment — [BLOCKED: agent recruitment ownership decision])

---


---

<a id="src160-s011"></a>

## SRC160-S011 — DEVELOPERS

Original source lines 67–68. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## DEVELOPERS


---

<a id="src160-s012"></a>

## SRC160-S012 — An API that respects your on-call rotation.

Original source lines 69–78. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# An API that respects your on-call rotation.
- OpenAPI-specified REST over HTTPS; decimal-string money, explicit currencies.
- Mandatory idempotency on every financial mutation; intent references deduplicated permanently — surviving even credential rotation.
- Signed webhooks with replay protection; at-least-once delivery with versioned resources so stale events are trivially discarded.
- Timeouts are treated as *unknown*, never as failure — status lookup and safe retries are first-class citizens.
- Full sandbox with fault injection (timeouts, duplicate callbacks, 5xx) and a certification suite that means production surprises don't happen.
**[Read the Integration Guide] [Download the OpenAPI spec]**

---


---

<a id="src160-s013"></a>

## SRC160-S013 — SECURITY & TRUST

Original source lines 79–80. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## SECURITY & TRUST


---

<a id="src160-s014"></a>

## SRC160-S014 — Built like the financial system it is.

Original source lines 81–90. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Built like the financial system it is.
- **Money integrity:** append-only ledgers; exactly-once financial effects enforced at the database layer; no balance is ever edited — only moved, with an audit entry.
- **Access control:** per-action permissions, deny-by-default, MFA step-up on dangerous operations, dual control on the ones that matter most.
- **Isolation:** every operator is a fully isolated tenant — data, configuration, agents, money, reports.
- **Player data minimalism:** we hold what's needed to move a payment and nothing more; sensitive values are encrypted with erasure-capable keys.
- **Verified integrations:** every provider connection passes a certification suite covering duplicate delivery, timeout recovery, and signature attacks before it touches production.
- **Continuous assurance:** independent security testing on every release cycle. [BLOCKED: compliance/licensing claims — publish nothing here until Tier-1 legal work concludes; no "licensed/regulated" wording without counsel sign-off]

---


---

<a id="src160-s015"></a>

## SRC160-S015 — CONTACT

Original source lines 91–97. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## CONTACT

**Operators:** sales@lalapay.example · **Integrations:** integrations@lalapay.example · **Partnerships:** partnerships@lalapay.example
[BLOCKED: company legal name, registered address, imprint — pending entity details]

---


---

<a id="src160-s016"></a>

## SRC160-S016 — Publication gates (internal)

Original source lines 98–100. Mapping: document-level fallback. Review queue: E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Publication gates (internal)

Ship nothing public until: (1) domain + trademark cleared for "Lala Pay"; (2) pricing model decided (For Operators section); (3) legal review of Security & Trust claims and the "what we are/aren't" framing (money-touching language especially — the site must never imply Lala Pay holds or transmits funds); (4) real contact addresses replace `.example`. Every `[BLOCKED: …]` marker above is a launch checklist item.
