---
doc_id: docs-external/tenant/07
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# Lala Pay — Tenant Onboarding Guide
## From signed agreement to first live transaction, step by step

**Audience:** the operator's project owner + their finance/risk/ops leads. Lala Pay runs onboarding jointly with you; your side's checklist is below in order.

---

## 1. What you get as a tenant

A fully isolated, white-label agent-payment environment: your branding on the player checkout and staff backoffice, your payment methods and limits, your agents and their prepaid float accounts, your reports and fraud analytics — separated completely from every other operator on the platform.

## 2. Onboarding stages

### Stage 1 — Commercial & compliance (before any configuration)
- Master agreement signed; pricing schedule attached.
- Agent agreement template adopted (float prepayment terms, confirmation liability, payout conduct — Lala Pay provides the base template; your counsel localizes).
- Named contacts exchanged: operations lead, finance approver pair (dual-control actions need two people), risk contact, 24/7 escalation.

### Stage 2 — Tenant configuration (Lala Pay + you, ~1 session)
- Branding pack delivered: logos (light/dark/favicon/app icon), colors, display names, support Telegram/phone/email.
- Operating currency (ETB) and business/display timezone confirmed; daily limits and reporting windows follow the recorded historical settings, not a browser clock.
- Payment methods selected from the catalog (Telebirr, CBE, M-Pesa, banks) with per-method deposit/withdrawal toggles, min/max amounts, and player instructions text.
- Transaction limits: deposit/withdrawal min/max, daily caps, concurrency defaults. Start conservative — raising later is one audited change.
- Deposit expiry window (default 20 minutes) and agent-action SLA confirmed.
- Withdrawal cancellation/redirect reasons reviewed: platform-protected reasons are preinstalled; add your own labels as needed.
- Telegram notification bot: you create the bot (we guide), we configure it — agents link their own accounts later, individually and securely.

### Stage 3 — Staff onboarding
- Roles assigned from templates (Tenant Admin, Finance, Agent Manager, Risk, Support, Read-Only) — permissions are granular; grant what each person needs, nothing more.
- MFA enrollment for every account holding sensitive permissions (float adjustments, agent blocking, reason configuration).
- Dual-approver pairs confirmed for: float deductions, frozen-withdrawal resolutions, staff-resolved deposits.
- Training session: backoffice walkthrough per role (`08-BACKOFFICE-USER-GUIDE.md` is the reference), including the support-lookup workflow — player disputes come to *your* Telegram support, and the backoffice gives them the full immutable transaction timeline.

### Stage 4 — Agent onboarding
- Agents vetted per your agreement's KYC standard and created (never deleted later — blocked/suspended instead; plan identities accordingly).
- Sub-agent hierarchy set up if used. Optional parent-to-direct-child transfers remain OFF until permissions/allowances and required amount/count limits are set and the implementation is verified. Review transfer corrections and debt-recipient consequences with finance.
- Each agent adds payment accounts (up to the stored limit per method); your approval mode applies (auto-approve or admin review — admin review is the recommended default).
- Each agent links Telegram from inside their portal (one-time secure link; no usernames, no shared groups).
- **Float funding:** agents send prepayment; your finance verifies the bank slip and posts the top-up in the backoffice with the reference attached. Direct balance edits do not exist — every movement is a ledger entry.
- Agents receive the handbook (`10-AGENT-HANDBOOK.md`) and confirm the payout rules (especially: never confirm unreceived money; never cancel after paying out).

### Stage 5 — Integration
- Your platform/PAM connects per the Integration Guide (or via your existing cashier/PSP arrangement where applicable): sandbox first, certification suite, then production credentials.
- Iframe parent origins registered for your cashier domains.
- Webhook endpoints registered if you consume events.

### Stage 6 — Controlled go-live
- Deposits enabled first at minimum limits; joint controlled transactions (one normal deposit, one customized, one payment-not-found) executed with staff accounts and verified end-to-end in reports.
- Withdrawals enabled; one controlled withdrawal + one controlled cancellation verified.
- Limits raised stepwise over the first days as volumes prove clean; your finance verifies the daily closing report against expectations each day of the first week.

## 3. The rules that surprise new tenants (read twice)

1. **Deposits are never reassigned** once a player has been shown an agent's account. Wrong payments resolve through support + correction credits, not reassignment.
2. **A withdrawal can't be cancelled after the agent declares payout.** Disputed claims go through an evidence-based staff resolution with dual approval.
3. **Customized deposits are a feature, not an error:** if a player pays a different amount than requested, the verified amount is what's credited — and every such case lands in a dedicated report your risk team should actually read.
4. **Manual deposits** (support corrections) never appear in main deposit KPIs — by design, so performance stats stay honest.
5. **Original financial history is preserved.** Money corrections are new, typed, audited entries. A governed debt write-off resolves the obligation record without creating float; a statement correction publishes a new numbered version while preserving the old one.
6. **There is no player dispute button.** Player complaints flow to your existing Telegram support; the backoffice support-lookup is built to make those conversations fast.

## 4. Ongoing operations rhythm

Daily: closing report vs float expectations; pending-transaction ages. Weekly: customized-deposit and payment-not-found reviews; withdrawal-cancellation patterns; agent performance/ranking movement. Monthly: fraud-signal review with your risk contact; limit and reason-configuration review. Emergency controls (pause deposits/withdrawals/methods/agents) are one click for permitted staff — know where they are before you need them.

## 5. Support

Tenant support: support@lalapay.example (business hours EAT) · incident line per your agreement (24/7 for financial-impact events). Include transaction references in every request — the timeline lookup is instant with them.

## 6. Release-2.0 onboarding checks

Train finance and risk on Open/Closing/Final reports and correction notices, the midnight assignment and increased-deposit examples, full transfer corrections and separate written-off/recovered figures (`08-BACKOFFICE-USER-GUIDE.md §§8–11`). Verify two distinct authorized approvers where required. New debt write-off and later external recovery remain disabled without their separately approved policies; partial collections remain disabled. Do not mark these ready solely because this guide exists.

The Lala Pay platform team has its own business dashboard, separate from your tenant reports. Commercial metrics require approved pricing and reliable billing records; absent setup is shown as “Not configured.” No automatic billing commitment is created by that dashboard specification.
