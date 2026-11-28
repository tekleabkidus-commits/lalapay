# Source guide — docs-external/tenant/08

Baseline version: **2.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md](../baseline-2.1.0/docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md). SHA-256: `6817987a35ba1158b5a2bfa8b4b9cd6bb4cfb5c21b76b9de144f5899d6e917f8`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E14.07](../../engineering/E14/E14.07/README.md), [E18.05](../../engineering/E18/E18.05/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md), [U18.03](../../ui/U18/U18.03/README.md), [U18.04](../../ui/U18/U18.04/README.md), [U18.05](../../ui/U18/U18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC156-S001: Document preamble and metadata](#src156-s001)
- [SRC156-S002: Lala Pay — Backoffice User Guide](#src156-s002)
- [SRC156-S003: What each role does, screen by screen](#src156-s003)
- [SRC156-S004: 1. Orientation (all roles)](#src156-s004)
- [SRC156-S005: 2. Finance role](#src156-s005)
- [SRC156-S006: 3. Agent Manager role](#src156-s006)
- [SRC156-S007: 4. Support role](#src156-s007)
- [SRC156-S008: 5. Risk / Fraud role](#src156-s008)
- [SRC156-S009: 6. Tenant Admin role](#src156-s009)
- [SRC156-S010: 7. Things the backoffice will refuse to do (and why)](#src156-s010)
- [SRC156-S011: 8. Daily statements you can finish reconciling](#src156-s011)
- [SRC156-S012: 9. Daily-limit examples](#src156-s012)
- [SRC156-S013: 10. Debt Write-offs (approved policy required)](#src156-s013)
- [SRC156-S014: 11. Parent-to-sub-agent Float Transfers (optional)](#src156-s014)

<a id="src156-s001"></a>

## SRC156-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: docs-external/tenant/08
doc_version: 2.0.0
status: EXTERNAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src156-s002"></a>

## SRC156-S002 — Lala Pay — Backoffice User Guide

Original source lines 10–10. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# Lala Pay — Backoffice User Guide

---

<a id="src156-s003"></a>

## SRC156-S003 — What each role does, screen by screen

Original source lines 11–16. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## What each role does, screen by screen

**Audience:** tenant staff. Your visible menus depend on your permissions — this guide covers each role's daily surface. Everything you do is audited; every list exports only if you hold that report's export permission.

---


---

<a id="src156-s004"></a>

## SRC156-S004 — 1. Orientation (all roles)

Original source lines 17–23. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Orientation (all roles)

- **Navigation:** Dashboard · Deposits · Customized Deposits · Manual Deposits · Withdrawals · Withdrawal Reasons · Agents · Payment Accounts · Float Management · Float Transfers · Pending Reversals / Debt Write-offs · Routing · Presence · Ranking · Fraud & Risk · Reports · Support Lookup · Telegram · Branding/Settings · Roles & Users · Audit · Emergency Controls.
- **Statuses are live:** screens update in real time; the Refresh button forces a full authoritative re-sync and never repeats an action.
- **Conflicts are normal:** if someone acted before you, your action returns a "state changed — refreshed" notice. Re-check, then act. Nothing double-executes.
- **Timestamps** display in your tenant timezone; stored records are UTC.


---

<a id="src156-s005"></a>

## SRC156-S005 — 2. Finance role

Original source lines 24–34. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Finance role

**Float Management** is your home. Per agent: current float, available float (float minus amounts reserved for in-flight work), and the full ledger.
- **Top-up:** agent sends the bank slip via your Telegram channel → verify it → post Top-up with amount + bank reference + note. The ledger entry is immutable; typos are corrected by a compensating adjustment, never by editing.
- **Funding Requests queue (if your operator enables agent requests):** agents can submit a top-up or cash-out request in their portal with the slip attached. The queue shows each request with its review deadline; claim it, check the proof (the platform tells you if that proof was already used elsewhere), then approve or reject with a reason. Approving *is* the top-up/deduction — the ledger entry posts in the same action, tagged with the request reference, and the agent's float changes only then. Cash-outs always need a second approver, and the colleague who reviewed a cash-out cannot be the one who approves it. The requesting agent can never approve anything. Switching the feature off stops new requests; requests already in your queue stay reviewable.
- **Deduction:** requires a second approver (dual control) — initiate, a colleague with approval permission confirms the exact same details, then it posts.
- **Commission:** post as the dedicated Commission Credit type (keeps it distinguishable from top-ups in every report).
- **Daily closing:** the Closing Report reproduces each agent's float from the ledger identity (opening plus all signed ledger movements = closing; the breakdown includes deposits, manual deposits, withdrawals, funding, commissions, adjustments/reversals and transfers in/out). Any mismatch alert is a stop-and-investigate, not a note-for-later.
- **Float Control:** the tenant-level version of the same identity — what you owe all your agents in prepaid float at the end of each day (in your timezone), with every movement type broken out and the outstanding obligations, reserved amounts, and holds shown as memo lines (never netted). Its "external tie" numbers are the ones to reconcile against your bank statements (top-ups/deductions with a bank reference) and your wallet ledger (deposits/withdrawals). Daily reporting uses the recorded tenant business-day window. Each limit names the event that consumes it: request creation, agent assignment, confirmation increase or staff execution. A later timezone change does not rewrite previous days.
- **Provider reversal cases:** if your wallet provider later reverses a player credit we had confirmed, the deposit stays confirmed and a case opens for Risk/Finance. Nothing moves on the agent's float automatically; re-crediting the agent is a dual-approved decision with evidence.


---

<a id="src156-s006"></a>

## SRC156-S006 — 3. Agent Manager role

Original source lines 35–40. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Agent Manager role

**Agents:** create agents/sub-agents, manage the hierarchy (reparenting preserves history — old transactions keep their old parent), and control lifecycle: Activate, Suspend (temporary, no new work), Block (serious — in-flight work follows strict safety handling). Agents are never deleted.
**Payment Accounts:** approve/reject agent account submissions (check holder-name match against the agent identity — this matters later for withdrawals); activation limits apply automatically. Edits create new versions; players mid-transaction always keep the account they were originally shown.
**Presence & Routing:** watch the live availability board; tune per-agent limits and concurrency where an agent proves more or less capacity. Ranking runs on schedule; a manual rank override is possible with a reason and expires automatically at the next scheduled run.


---

<a id="src156-s007"></a>

## SRC156-S007 — 4. Support role

Original source lines 41–49. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Support role

**Support Lookup** is your whole job's power tool: search by internal reference, external transaction ID, player ID/phone, agent, amount, account, or date range — the result is the complete immutable event timeline of the transaction.
Playbook for the common calls:
- *"I paid but wasn't credited":* find by external TX ID. Payment-not-found outcome? Check the ID the player quotes vs what was submitted. Genuine missed payment → escalate to whoever holds manual-deposit rights with the evidence.
- *"Agent credited less than I paid":* it's a customized deposit — the timeline shows requested vs confirmed. Escalate to Risk if the player disputes the confirmed amount.
- *"My withdrawal is stuck":* the timeline shows exactly where; anything in review states goes to your Risk/Manager queue — don't promise timelines you don't control.
Never quote internal state names to players; the player-facing status wording is in the timeline's "player view" column.


---

<a id="src156-s008"></a>

## SRC156-S008 — 5. Risk / Fraud role

Original source lines 50–56. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Risk / Fraud role

**Fraud & Risk Center** pages: agent signals, customized-deposit analysis (watch downward-adjustment concentration), manual-deposit patterns, duplicate transaction IDs, payment-not-found clusters, withdrawal-cancellation analysis, velocity/amount anomalies, account-switching, player abuse, agent↔player concentration, flags.
Working rules: signals are cues for review, not automatic verdicts; your lifecycle levers from a fraud finding are **Block** or **Risk-Freeze** (suspension isn't available from fraud workflows — deliberately). Flag first, investigate with Support Lookup, act with a reason. Threshold tuning is permissioned and audited.
**Provider reversal cases:** when the provider reverses a confirmed player credit, the case lands with you: decide *agent re-credited* (dual approval, evidence — the tenant bears the loss unless the agent was complicit) or *no re-credit* (fraud case outcome, with Block/Risk-Freeze as your levers). New signal families to watch: player cancel velocity, provider reversal concentration per agent, end-of-day cap-edge activity, funding-request patterns.
**Frozen withdrawals queue:** withdrawals frozen mid-flight (e.g., agent blocked while money may be moving, or the provider revoked the hold) land here. Three resolutions exist — verified paid, verified unpaid → redirect, verified unpaid → cancel — every one needs evidence attached and a second approver. The wrong "unpaid" verdict pays a player twice; take the evidence seriously.


---

<a id="src156-s009"></a>

## SRC156-S009 — 6. Tenant Admin role

Original source lines 57–60. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Tenant Admin role

Everything above, plus: **Roles & Users** (grant least privilege; per-user allow/deny overrides exist; you cannot grant beyond the platform boundary, and nobody can self-escalate), **Branding/Settings** (white-label assets, limits, expiry windows, presence thresholds — changes apply to *new* transactions), **Withdrawal Reasons** (add/edit labels; codes are permanent; platform-protected reasons can't be altered; deactivated reasons revive rather than recreate), **Telegram** (bot config, agent-connection oversight), **Feature Toggles** (switch optional features on or off within what the platform makes available to you — player-initiated withdrawal cancel, agent funding requests, proof requirements, webhooks, Telegram, the reconciliation feed, parent-to-direct-sub-agent transfers; a switch-off stops *new* uses only and never touches work in flight; money-adjacent switches ask for MFA), **Emergency Controls** (pause deposits/withdrawals/a method/**stop one agent** — the agent gets no new work but may finish what is in flight; **block amounts above/below a threshold** for new requests; in-flight work completes safely under its own rules; disabling a whole payment rail across operators is a platform action), and **Audit** (every sensitive action, before/after, actor, forever — nobody, including you, can delete it).


---

<a id="src156-s010"></a>

## SRC156-S010 — 7. Things the backoffice will refuse to do (and why)

Original source lines 61–64. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Things the backoffice will refuse to do (and why)

Reassign a paid deposit (player already sent money to a specific account) · cancel a withdrawal after payout is declared (double-payment protection) · edit a ledger entry or historical snapshot (immutability is your audit defense) · let one person both initiate and approve a dual-controlled action · show another tenant's anything (isolation is absolute). When the system refuses, it's protecting your money — the audit trail shows exactly what was attempted.


---

<a id="src156-s011"></a>

## SRC156-S011 — 8. Daily statements you can finish reconciling

Original source lines 65–78. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Daily statements you can finish reconciling

The three labels have different meanings:

| Label | Meaning and staff action |
|---|---|
| Open | The day is still in progress; figures are provisional. |
| Closing | The day has ended; the platform is checking completeness. Wait for Final and follow the incident notice if delayed. Staff cannot force it complete just because midnight passed. |
| Final | A saved, numbered statement is ready. Repeated downloads of this version return the same rows and totals. |

Example: a transaction begins just before midnight and finishes just after. The closing process checks which reporting day includes it before publishing the final version. It never silently changes an issued final version. If later information requires correction, you receive a **new version and correction notice** linked to the earlier one. Replace the earlier version in your reconciliation; do not add both versions together or process a customer's wallet credit again. Keep both as part of the history. A Final day with no activity is a valid zero statement; unavailable data is not zero.

Use the amount and date labels. **Five withdrawals of 2,000 birr** with four completed and one cancelled can mean **10,000 requested**, **8,000 completed**, **2,000 cancelled**. Request-based and completion-based reports can cover different days. A request made yesterday and completed today belongs to yesterday's request count and today's completion count. Exceptional credits where the provider has not finalized are labelled separately.


---

<a id="src156-s012"></a>

## SRC156-S012 — 9. Daily-limit examples

Original source lines 79–84. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Daily-limit examples

A withdrawal created **Monday 11:58 p.m.** and assigned **Tuesday 12:03 a.m.** consumes the receiving agent's Tuesday assignment allowance. A later reassignment uses the new agent's assignment day; the earlier assignment count remains recorded. The system releases any applicable amount allowance from its original recorded bucket under the assignment rules.

A deposit assigned for **2,000 birr Monday** and confirmed at **2,500 birr Tuesday** adds **500** to Tuesday's increase allowance. If the increase is refused, no partial balance/reservation/limit change is made. Finance/support should review the actual receipt and normal resolution options; do not ask the agent to report a smaller amount than was received. Staff acting on an agent's behalf use the applicable staff-execution allowance as well.


---

<a id="src156-s013"></a>

## SRC156-S013 — 10. Debt Write-offs (approved policy required)

Original source lines 85–94. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Debt Write-offs (approved policy required)

This page helps Finance/Risk record recovery efforts and, where authorized, close an obligation the business has decided it cannot recover. It stays disabled for execution until an approved policy states who bears the loss and who can authorize the decision.

Example: an agent owes **10,000 birr**, stops operating and does not repay despite documented efforts. An authorized colleague proposes a write-off, attaches evidence and identifies the approved policy. A different authorized colleague independently approves the same details. The obligation is recorded as **written off**, separately from **money recovered**.

The original history stays intact. **No float is created, the balance does not change, and the agent is not automatically unblocked.** Only the full remaining obligation can be written off in this release. If money is recovered while the proposal is being reviewed, the system rechecks the facts and refuses an outdated decision. Repeated approval cannot repeat the effect.

Money received after write-off follows a separate approved recovery policy, full-amount evidence and two approvers. If that policy is missing, record the evidence and escalate; do not improvise a top-up, rewrite the old case or record a partial collection in this feature. If a recorded recovery receipt is wrong, authorized staff can mark it disputed with a reason and evidence. Its history remains visible and the disputed amount is excluded from verified recovery totals. Replacing the receipt or resolving the dispute to restore verified status is not enabled until a separate policy is approved. Account restoration remains a separate staff decision after all outstanding obligations and risk concerns are checked.


---

<a id="src156-s014"></a>

## SRC156-S014 — 11. Parent-to-sub-agent Float Transfers (optional)

Original source lines 95–105. Mapping: document-level fallback. Review queue: E14.07, E18.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Parent-to-sub-agent Float Transfers (optional)

This moves existing float within your tenant. It does not record a bank deposit, increase your total funded float or earn Lala Pay revenue. It is disabled until you enable it, grant the agent allowance and configure the required minimum/maximum/daily amount/count limits.

Example: parent **30,000 birr**, child **2,000**, transfer **5,000** ⇒ parent **25,000**, child **7,000**. Both ledger entries share one transfer reference. A recipient debt recovery may reduce the child's resulting spendable amount; that consequence is shown during review and in the linked history.

Eligible parents send only to their direct children. A risk-frozen recipient is excluded by default; allowing such recipients is a separate independently approved policy choice and does not release the recipient's restrictions. Staff can view transfers with the correct permission; they cannot silently take control of a parent's transfer form.

If a mistake is confirmed, authorized staff initiate a **full correction** with evidence, reason and a second approver. It moves the original amount back between the same two accounts and links a new receipt to the original. If the original child lacks enough available float, the correction waits for review/resolution; it cannot leave one account changed or create a negative balance. Never reverse just one ledger side or edit the original transfer.

These guides describe the release-2.0 specification. New controls require implementation, validation and their enablement policies before use. Your existing cash-out process stays the same: finance deducts the balance through the normal approved action, then makes the external bank payment and retains the bank receipt; both parties can see the deduction report.
