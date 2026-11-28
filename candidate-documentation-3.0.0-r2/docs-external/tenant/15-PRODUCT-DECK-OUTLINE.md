---
doc_id: docs-external/tenant/15
doc_version: 1.0.0
status: EXTERNAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---

# Lala Pay — Product Deck Outline
## 13 slides for the operator sales conversation; talking points per slide

**Audience & use:** internal — the script for building the actual deck (design pass later). 25–30 minute meeting: ~15 slides-and-talk, rest demo + discussion. Companion: `09-SALES-ONE-PAGER.md` (the leave-behind), demo environment (pending build).

---

**1 — Title.** Lala Pay: agent-payment infrastructure for betting in Ethiopia. One line, logo, presenter. *Say:* "We're the layer between your players and the agents who actually move their money."

**2 — The Ethiopian reality.** How players fund play today: Telebirr/CBE/M-Pesa via trusted human agents; card-style PSP coverage misses the market. *Say it with their pain:* deposits they can't see, disputes they can't resolve, agents they can't control. *(Insert market figures when competitive research lands — placeholder.)*

**3 — The build-vs-buy trap.** What building agent operations really means: recruitment & vetting, float accounting, verification workflows, fraud analytics, reconciliation, 7-day support. 12+ months, permanent headcount, and it's not their core business.

**4 — Lala Pay in one picture.** The stack diagram: Your platform → Lala Pay checkout (your brand) → agent network → Ethiopian rails → player. One integration; new banks/wallets appear underneath with zero work on their side.

**5 — The deposit flow (player's eyes).** Screenshots/demo stills of the checkout journey: method → assigned agent's account → pay → submit transaction ID → confirmed. *Key line:* "Mandatory transaction IDs and duplicate blocking — the same payment can never be credited twice, anywhere, ever."

**6 — The withdrawal flow (risk manager's eyes).** Balance held before anything moves; agent pays; payout reference locks it; finalization credits the agent. *Key line:* "Once an agent declares payout, cancellation is impossible — double-payment is designed out, and edge cases resolve with evidence and two approvers."

**7 — Prepaid float: bounded exposure.** Agents pay in before they can process a birr; every movement is an append-only ledger entry; available-float math means over-commitment can't happen. *Key line:* "Your exposure to an agent is structurally capped at money they've already given you."

**8 — Your team's cockpit.** Backoffice tour stills: granular permissions, dual control on money actions, live agent board, instant transaction lookup for support, one-click emergency pauses. *Key line:* "There's no player dispute button by design — your existing Telegram support plus our timeline lookup resolves complaints in minutes."

**9 — Fraud & risk, built for agent networks.** The dedicated risk center: customized-deposit analysis, downward-adjustment concentration, cancellation patterns, ID reuse, velocity, agent↔player concentration. *Key line:* "Signals trigger review, not blind automation — your risk team stays in charge."

**10 — Performance-routed network.** Better agents automatically earn more traffic; new agents build track records fairly; abandoned player requests never punish anyone. Players feel it as speed.

**11 — Integration.** Two lanes: direct API + embedded checkout (sandbox, certification suite, weeks) — or via their existing platform's cashier where supported. *Show* the OpenAPI/docs for credibility. Timeline claim: *(placeholder until first onboarding validates it).*

**12 — Trust & numbers for finance.** Daily closing that reproduces every agent balance from the ledger; immutable audit on everything; corrections separated from performance stats; export-controlled reports. *(Compliance/licensing slide content BLOCKED pending counsel — say nothing regulatory that isn't signed off.)*

**13 — Commercial & next step.** Pricing frame *(BLOCKED: pricing model)*; pilot structure for a first market; ask: a scoping session + sandbox credentials this week. Contacts.

**Appendix slides (have ready, don't present):** A1 architecture-for-their-CTO (session model, idempotency, webhooks) · A2 agent onboarding & handbook rules · A3 the customized-deposit report walkthrough · A4 emergency-controls demo path.

**Deck gates before use:** pricing (slide 13), market figures (slide 2), timeline claim (slide 11), regulatory language (slide 12), real screenshots once the demo environment exists — currently the deck's biggest dependency.
