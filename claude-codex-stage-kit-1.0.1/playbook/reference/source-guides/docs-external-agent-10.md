# Source guide — docs-external/agent/10

Baseline version: **2.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/agent/10-AGENT-HANDBOOK.md](../baseline-2.1.0/docs-external/agent/10-AGENT-HANDBOOK.md). SHA-256: `cd4917c2090ed494884ddb3cabb91684902c338d62574c0ba816398210f0acb3`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E18.05](../../engineering/E18/E18.05/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md), [U18.03](../../ui/U18/U18.03/README.md), [U18.04](../../ui/U18/U18.04/README.md), [U18.05](../../ui/U18/U18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC141-S001: Document preamble and metadata](#src141-s001)
- [SRC141-S002: Lala Pay — Agent Handbook](#src141-s002)
- [SRC141-S003: Your guide to earning with Lala Pay — and the rules that protect your money](#src141-s003)
- [SRC141-S004: 1. How you earn](#src141-s004)
- [SRC141-S005: 2. Your float — the one balance that matters](#src141-s005)
- [SRC141-S006: 3. Being available](#src141-s006)
- [SRC141-S007: 4. Handling a deposit](#src141-s007)
- [SRC141-S008: 5. Handling a withdrawal](#src141-s008)
- [SRC141-S009: 6. The five rules that are never negotiable](#src141-s009)
- [SRC141-S010: 7. Your accounts, Telegram, and security](#src141-s010)
- [SRC141-S011: 8. When things go wrong](#src141-s011)
- [SRC141-S012: 9. Getting help](#src141-s012)
- [SRC141-S013: 10. Sending float to your sub-agent (when enabled)](#src141-s013)
- [SRC141-S014: 11. Understanding daily allowances and statements](#src141-s014)

<a id="src141-s001"></a>

## SRC141-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/agent/10
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src141-s002"></a>

## SRC141-S002 — Lala Pay — Agent Handbook

Original source lines 10–10. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Agent Handbook

---

<a id="src141-s003"></a>

## SRC141-S003 — Your guide to earning with Lala Pay — and the rules that protect your money

Original source lines 11–16. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Your guide to earning with Lala Pay — and the rules that protect your money

**Audience:** agents and sub-agents. Read fully before your first transaction. *(Amharic version: to be produced from this master — the rules in §6 must translate exactly.)*

---


---

<a id="src141-s004"></a>

## SRC141-S004 — 1. How you earn

Original source lines 17–20. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. How you earn

You process player **deposits** and **withdrawals** through your own Telebirr/CBE/M-Pesa/bank accounts and earn commission, credited to your balance by your operator on their schedule. More reliability = better ranking = more requests routed to you. Simple loop: stay available, verify carefully, confirm honestly, pay out promptly.


---

<a id="src141-s005"></a>

## SRC141-S005 — 2. Your float — the one balance that matters

Original source lines 21–32. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Your float — the one balance that matters

Your **digital float** is prepaid credit: you fund it first (send your deposit slip to your operator's finance team via Telegram — or, if your operator has turned on **funding requests**, submit a top-up request in the portal with the slip attached and watch its status; either way finance verifies and credits it, and your float changes only when they do), and it moves like this:

- Player deposit you confirm → your float **goes down** by the confirmed amount (the player got credited; you received their cash in your account).
- Withdrawal you complete → your float **goes up** (you paid the player from your account; the platform credits you back).
- Top-ups and commission → up. Verified corrections → down.

Your **available float** can be less than your balance — amounts reserved for deposits already assigned to you are held aside so you're never over-committed. If your available float is below a request's amount, that request simply won't route to you: not a penalty, just math. Every movement is in your Ledger screen; nothing is ever edited or hidden.

**Cash-out requests** (where enabled): you can ask to be paid back part of your prepaid float. Finance reviews it; the deduction posts when they approve, and they pay you outside the platform. You cannot cash out while you have an outstanding obligation or while you are blocked/risk-frozen, and only one request of each kind can be open at a time. A slip already attached to an active/executed request cannot be reused for another request. For a rejected request, follow its explicit “may resubmit” or “cannot use again” instruction; the platform checks that rule. **Daily limits** use your operator's local business day; the app identifies the allowance and shows its reset time. The day a request was created can differ from the day it is assigned to you (examples below).


---

<a id="src141-s006"></a>

## SRC141-S006 — 3. Being available

Original source lines 33–36. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Being available

The portal knows when you're really there: connection, activity, and your Busy toggle all count. Go **Busy** when you step away; the app allows a grace window when you switch to your banking app mid-transaction. Abandoned player requests (they never pay) cost you **nothing** — no penalty, ever. What *does* shape your ranking: confirmation speed, completion rate, and honesty metrics.


---

<a id="src141-s007"></a>

## SRC141-S007 — 4. Handling a deposit

Original source lines 37–46. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Handling a deposit

1. Notification arrives (portal + your linked Telegram) **when the player has submitted payment** — that's your cue; act fast, your response time counts.
2. Open the request: player reference, amount, method, the **external transaction ID** they submitted, and which of your accounts they paid.
3. **Check your actual bank/wallet app.** Find that exact transaction ID and amount.
4. Then choose honestly:
   - **Confirm** — the exact amount arrived.
   - **Different amount received** — enter what *actually* arrived (player typo'd or sent less/more). Only the real amount gets credited and deducted from your float. This is normal and allowed — but every case is recorded and reviewed, so it must be true.
   - **Payment not found** — nothing matching arrived. The player gets directed to support; your float doesn't move.


---

<a id="src141-s008"></a>

## SRC141-S008 — 5. Handling a withdrawal

Original source lines 47–54. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Handling a withdrawal

1. Request arrives: amount, method, the player's payout destination (name + account).
2. **Check the name.** If the account name doesn't match what's required, use the mismatch reason — never pay a name that doesn't match.
3. Pay the player from your account. **Save the transaction reference.**
4. Return to the portal and confirm payout, entering that reference. Your float credits once the confirmation finalizes.
5. Can't process it? Use a reason to pass it back **before** paying — it redirects to another agent with no drama. The reasons and their fairness rules are shown in-app; system-side reasons (like "player unreachable") never count against you.


---

<a id="src141-s009"></a>

## SRC141-S009 — 6. The five rules that are never negotiable

Original source lines 55–62. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. The five rules that are never negotiable

1. **Never confirm money you have not seen in your own account.** Confirming first "to be fast" is the single fastest way to lose your float and your account.
2. **After you declare a payout, there is no cancel.** The moment you submit the payout reference, that withdrawal is yours. Pay first, confirm second — never confirm speculatively.
3. **Never reuse a transaction reference.** Every deposit ID and every payout reference is checked against everything the platform has ever seen. Duplicates are blocked and flagged automatically.
4. **Report the real amount, always.** "Different amount received" exists so you never have to choose between honesty and the button. Patterns of under-reporting are visible to risk teams in dedicated reports.
5. **Your accounts, your responsibility.** Only use payment accounts registered and approved in your portal; players are always shown exactly the account snapshot from assignment time, so keep approved accounts genuinely yours and active.


---

<a id="src141-s010"></a>

## SRC141-S010 — 7. Your accounts, Telegram, and security

Original source lines 63–68. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Your accounts, Telegram, and security

- Store up to the allowed number of accounts per method; keep the active one truly working. Switching accounts affects **new** requests only — anything already assigned uses the account the player was shown.
- Link Telegram from inside the portal only (one-time secure link; we never ask for codes in chat). You can add a second notification account if your operator allows it, and disconnect any device instantly.
- Nobody from Lala Pay or your operator will ever ask for your portal password. Log out on shared devices; review your sessions in Security.


---

<a id="src141-s011"></a>

## SRC141-S011 — 8. When things go wrong

Original source lines 69–72. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. When things go wrong

A player cancels a withdrawal before you started paying → the card simply disappears; it costs you nothing and is never counted against you. Your operator "stops" you during an incident → you get a banner, receive no new work, and **must still finish what is in flight** (confirm the deposit that was already submitted to you, complete the withdrawal you already started) — that is not a suspension. Player says they paid but you can't find it → Payment not found; they'll reach support with the reference — the record protects you both. App/network dies mid-action → nothing double-executes; reopen, refresh, the true state is shown. You get blocked mid-withdrawal → in-flight money situations go to a careful staff review; cooperate with evidence requests (your payout reference is your proof). A mistake happened → tell your operator immediately with references; corrections exist for honest errors, and the audit trail distinguishes honest errors from patterns.


---

<a id="src141-s012"></a>

## SRC141-S012 — 9. Getting help

Original source lines 73–76. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Getting help

Your operator's agent support channel (in your portal's Support section) is the route for everything: float questions, stuck requests, account approvals. Always include the request reference — it makes every answer faster.


---

<a id="src141-s013"></a>

## SRC141-S013 — 10. Sending float to your sub-agent (when enabled)

Original source lines 77–86. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Sending float to your sub-agent (when enabled)

If your operator enables transfers and grants you access, you can send available float to one of your **direct sub-agents** in the same operator network. Open Float → Transfers, choose the eligible sub-agent, enter the amount and review the consequences before confirming with the required security check.

Example: you have **30,000 birr**, your sub-agent has **2,000 birr**, and you send **5,000 birr**. After success, your balance is **25,000** and theirs is **7,000**. Both of you see the same transfer reference in your history. This moves existing float; it is not a bank payment or new funding to your operator.

You can send only available money after existing commitments. Your operator may restrict recipients and transfer size/count. If recovery may apply, the review screen warns that some or all of the incoming credit may be used to recover a debt; the gross transfer is not necessarily ready-to-spend float. As the sender, you see your own balance and the amount sent, but not the sub-agent's exact debt or balance. The recipient sees their own recovery and resulting balance. Review the warning carefully. Changed circumstances may require you to refresh and confirm again.

A failed connection does not mean a failed transfer: reopen and check the receipt before trying again. A posted transfer cannot be edited or cancelled by either agent. Report a mistake to finance with the transfer reference; staff investigate and use the controlled correction process, which requires sufficient available money in the original recipient's account. You cannot send to siblings, unrelated agents or another operator's agents using this feature.


---

<a id="src141-s014"></a>

## SRC141-S014 — 11. Understanding daily allowances and statements

Original source lines 87–97. Mapping: document-level fallback. Review queue: E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Understanding daily allowances and statements

**Across midnight:** a player creates a withdrawal Monday at **11:58 p.m.**, and it is assigned to you Tuesday at **12:03 a.m.** That assignment counts toward **your Tuesday** assignment allowance. If it later moves to another agent, their assignment counts on their own assignment day; the earlier assignment count remains recorded.

**A different received amount:** a deposit was assigned at **2,000 birr** Monday, but you verify **2,500 birr** Tuesday. The original 2,000 stays with its recorded assignment day; the additional **500** uses Tuesday's increase allowance. If that increase exceeds a limit, the request stays unchanged and you receive an explanation. Contact support with the evidence if needed; never report a false amount to get past a limit.

Statements show **Open** while a day is in progress, **Closing** while all records are being checked, and **Final** when a saved version is ready. Closing may take longer during an incident. A final version does not silently change. If a later correction is necessary, a new numbered version explains what it replaces and preserves the earlier version. Use the latest version for your reconciliation and retain the correction notice. A final day with no activity shows zero; an unavailable report is labelled unavailable, not zero.

If finance formally writes off an obligation under its approved policy, this is a recorded decision about the debt. It does not give you extra float or automatically restore your account; staff decide access separately.

**Welcome to Lala Pay. Verify carefully and confirm honestly.**
