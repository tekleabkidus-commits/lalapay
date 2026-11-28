---
doc_id: frontend/02
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# FRONTEND 02 — AGENT PORTAL UX
## Every screen of the agent PWA: purpose, data, actions, realtime, and the financial action dialogs

**Classification:** NORMATIVE for screen inventory, action availability rules, and dialog contracts. Rendering rules inherit `frontend/01 §4–5`; realtime/refresh behavior inherits `frontend/06` (every screen below is live-updating + Manual-Refresh-covered unless marked static); state discipline inherits `frontend/08`. Status→action availability derives from the constants maps mirroring `domains/02 §3`, `domains/07 §4`, `domains/10 §5` — this document never restates state machines.
**Source requirements:** Spec §11A, §12, §13, §15, §16, §8/§38.2 (float display); master prompt §7.3–7.4.

---

## 1. Purpose

Specify the agent's entire working surface so a distributed team builds one coherent portal: what each page shows, what each role/status may do there, and exactly how the dangerous moments (confirm, PNF, claim, cancel/redirect) are framed.

## 2. Global chrome

Header: tenant branding, connection indicator + `Updated Ns ago` + `[⟳ Refresh]` (`frontend/06 §2/§4`), notification bell (center drawer), presence/BUSY toggle, profile menu. Nav (responsive: sidebar → bottom tabs on mobile): Dashboard, Deposits, Withdrawals, Manual Deposit (grant-gated), Float (Ledger, Funding Requests, Transfers where enabled), Performance, More (Accounts, Telegram, Notifications, Profile/Security, Support). Lifecycle banner: SUSPENDED/PENDING states render a persistent explanatory banner; BLOCKED/RISK_FROZEN never render (sessions revoked, `backend/08 §4`).

## 3. Screen inventory

Format: route · purpose · key data · actions (all server-gated; UI mirrors `AgentCapabilityGate`) · notes.

| Screen | Route | Purpose / key data / actions |
|---|---|---|
| **Login / MFA** | `/login` | credentials → optional TOTP step; lockout messaging per `backend/08 §3`; no enumeration hints |
| **Dashboard** | `/` | today counters (assigned/completed/pending action), AVAILABLE headline + three components compact (`domains/05 §3`), SLA-at-risk list, alerts feed; actions: jump-ins only |
| **Assigned Deposits** | `/deposits` | live list of active assignments (status badge, amount, method, countdown-to-expiry, SLA timer for submitted); filters status/method; virtualized; row → details |
| **Deposit Details** | `/deposits/{ref}` | §4 below — the primary financial screen |
| **Assigned Withdrawals** | `/withdrawals` | live list (status, amount, method, assignment age); row → details |
| **Withdrawal Details** | `/withdrawals/{ref}` | §5 below |
| **Manual Deposit** | `/manual-deposit` | grant-gated wizard, §6 below; hidden entirely without `manual_deposits.create` |
| **Manual Deposit History** | `/manual-deposit/history` | own manual deposits list + statuses |
| **Payment Accounts** | `/accounts` | accounts grouped by method: status, masked identifier, version note, ceiling meters; actions: add (→ approval), activate/deactivate within ceilings, edit-as-new-version with "live deposits keep old details" notice (`domains/04 §2`) |
| **Digital Float / Ledger** | `/float` | four numbers prominently (`domains/05 §3` labels), drill-down: active exposures (per deposit), active holds (per source), obligations banner if any; statement list (entry, signed amount, balance_after, counterpart ref) + date filter + export request |
| **Float Transfers** | `/float/transfers` | own incoming/outgoing transfer history and receipt, both gross movement and any linked recovery; new parent-to-child transfer wizard under §6B |
| **Performance** | `/performance` | own KPIs per current config, published rank + confidence/probation badge (`domains/14 §5`), period selector; read-only |
| **Ranking** | `/ranking` | tenant leaderboard per tenant visibility policy; own position highlighted |
| **Activity / Presence** | `/activity` | own presence timeline (aggregates), BUSY schedule note; BUSY toggle mirrors header |
| **Telegram** | `/telegram` | connection state per account (primary/secondary), connect flow (deep-link + live status via linking events), disconnect, re-link on stale (`domains/16 §4/§6`) |
| **Notifications** | `/notifications` | center full view + preferences (locked rows rendered locked, `frontend/06 §7`) |
| **Profile / Security** | `/profile` | display info, password change, MFA enrollment, sessions list + revoke-others (`backend/08 §4`) |
| **Support** | `/support` | tenant support links/contacts (branding-config) |

## 4. Deposit Details (normative contract)

**Data:** reference, status timeline (state events), amount requested, method, player masked ref, payment window countdown (AWAITING/none), submission block (external ref, proof thumbnail if any, submitted_at, SLA timer), snapshot notice ("player pays the account shown at assignment"), resolution outcome (confirmed amount + customization presentation, or PNF/EXPIRED/FAILED).

**Actions by status** (buttons exist only where the constants map yields them; server CAS is truth):
- `PAYMENT_SUBMITTED`: **Confirm exact** · **Confirm different amount** · **Payment not found**.
- All other statuses: no actions (read-only timeline).

**Confirm exact dialog:** shows amount, player ref, method; explicit "I verified this exact amount arrived in my account" checkbox; submit → in-flight per `frontend/08 §6`.

**Confirm different dialog:** amount input (decimal-string field); live derived consequence line — downward: "Credits {C}; releases {R−C} back to Available"; upward: "Credits {C}; holds additional {C−R} from Available (currently {AVAILABLE})" (`domains/08 §15` requirement); `INSUFFICIENT_AVAILABLE_FLOAT` renders inline with the deposit remaining actionable (retry/exact/downward/PNF still offered — `domains/08 §4.3`). A cap-rejected increase likewise leaves the deposit actionable and its original reserved amount unchanged; show the server limit/reset details, never silently submit the smaller amount. If the player actually sent the higher amount, direct the agent to support with evidence instead of encouraging a false confirmation.

**PNF dialog:** warning copy ("player will be notified; the reference stays recorded"), optional note, confirm. Post-terminal: link to Manual Deposit prefilled with related-deposit when the late-payment case applies (`domains/09 §7` entry point).

**Errors:** 409s auto-refresh the record (stale tab convergence, `frontend/06 §5`); expiry-while-open flips the screen live to EXPIRED.

## 5. Withdrawal Details (normative contract)

**Data:** reference, status timeline, amount, method, payout destination card (unmasked to the current assignee only — reveal component, audited; holder name + match guidance where tenant enforces `domains/10 §9.2`), assignment_version (internal; drives actions), redirect-count context per tenant handover policy (`domains/10 §6.4`), reason picker data (live reasons with versions + shown action, `domains/11 §6`).

**Actions by status:**
- `AGENT_ASSIGNED`: **Start processing** · **Report issue** (reason picker → shows resulting CANCEL/REDIRECT before submit).
- `PROCESSING`: **Enter payout reference** (→ claim) · **Report issue** — destructive picks from PROCESSING interpose the §16.16 dialog verbatim-equivalent (`domains/10 §7`): *"Have you already sent money for this withdrawal? If yes, do not cancel or redirect. Enter the payout transaction reference instead."* with explicit "I have NOT sent money" confirmation required to proceed.
- `PAYOUT_CLAIMED`+ / `FROZEN_FOR_REVIEW`: read-only ("being finalized" / generic locked card; frozen shows no investigation detail to the agent beyond locked status).

**Claim dialog:** payout reference input (mandatory; method-format hint), optional proof, "reference must be the real transaction ID — duplicates are rejected" notice; `EXTERNAL_REFERENCE_ALREADY_USED` renders as a hard inline error with support guidance.

**Reason picker:** grouped by category; each row shows label + resulting action chip; on 409 `REASON_CONFIGURATION_CHANGED`: re-fetch, re-render, explicit re-confirmation (never auto-resubmit — `domains/11 §6.6`).

## 6. Manual Deposit wizard (normative contract)

Steps (matching `domains/09 §19`): (1) Player lookup by ID → provider identity card → explicit "this is the correct player" confirmation; (2) Inputs: amount, method, external reference (format hints), reason code, optional related-deposit picker (only eligible EXPIRED/PNF own deposits listed), optional proof; (3) Review: all inputs + advisory AVAILABLE impact line; (4) MFA step-up → submit (intent key rules `frontend/08 §5`). Cap meters (daily count/amount) visible on step 2; cap/registry/float rejections render inline with corrective guidance. History screen shows provider-pending/recovery states with generic "confirming" language.

## 6A. Funding requests and release-1.5.0 rules (CHG-0005)

**Funding Request wizard** (features `agent_topup_requests` / `agent_cashout_requests`, `domains/29 §7`): (1) kind (top-up / cash-out — each rendered only when its key is effective for this agent, `domains/28 §5.4`); (2) amount (string money, `frontend/08`), bank/transfer reference, proof upload when required by policy or voluntarily attached (Files pipeline; an attached upload must **complete** before submit is enabled — its returned content digest is what the payload hash seals, `domains/29 §3` RV-002; the scan may still be pending: a scan-pending badge is shown and gates finance review, not submission; a policy-permitted proofless request seals a null proof digest and does not wait for a nonexistent upload); (3) review — the exact payload that will be hashed; (4) MFA step-up → submit (intent key rules `frontend/08 §5`). **Status timeline** per request (SUBMITTED → UNDER_REVIEW → APPROVED/REJECTED → EXECUTED; WITHDRAWN); a `SUBMITTED`, `UNDER_REVIEW`, or first-approved (`APPROVED`) request may be withdrawn from the timeline (RV-003); `NORMATIVE:` the portal never shows a float change until the request is `EXECUTED` (the realtime `agent.float_changed` event drives the balance, not the request status); `NORMATIVE:` one open request per kind — the wizard is disabled while one is open (server enforces `ux_ffr_one_open_per_agent_kind`). `NORMATIVE:` a REJECTED request renders the reviewer's reason and, from `rejection_resubmittable`, either "you may resubmit with the same proof" or "this proof cannot be used again" (R4-002).

`NORMATIVE:` **feature banners** — on `tenant.feature_changed` for an agent-facing key the portal shows a banner explaining what stopped and that in-flight work continues (`domains/28 §6`); affordances render from the effective-feature projection delivered with `/sync/state`, never from cached assumptions. `NORMATIVE:` **emergency stop** — an agent-scoped control shows a scope-explaining banner; in-flight cards stay actionable; the manual-deposit, funding and normal transfer wizards are disabled; a pre-stop transfer draft cannot be confirmed while either party is stopped (`domains/23 §3.1/§3.4`). `NORMATIVE:` cap rejections render the `limit_key`, bound, and "resets at <local time>" from the error payload's `window_ends_at` (`api/09 §3.2`) — never client-computed. Player cancels remove the card via `withdrawal.cancelled` with no penalty badge (`domains/27 §7`).

## 7. Responsive & PWA notes

All lists card-collapse on narrow widths; countdowns/timers visible without scroll on details; dialogs full-screen sheets on mobile; numeric keypads for amount/ref inputs; bank-app switching flows covered by presence grace (`domains/13 §5`) with a returning-context banner ("still processing WD-…"). Install/offline behavior: `frontend/07`.

## 8. Empty/loading/error states

Every list: skeletons → empty-state with explanation (e.g., Deposits empty: "You'll see new assignments here — stay Active to receive routing"); every details screen: not-found renders uniform 404 copy; degraded realtime banners per `frontend/06 §6`.

## 9. Security notes

Unmasked destination/identifier renders only in assignee context via reveal components; no sensitive values in URLs; copy-to-clipboard allowed for payout destination (working need) with audit event; screenshots not technically preventable — training copy notes discretion; all inputs sanitized/escaped by default (React) with no dangerouslySetInnerHTML anywhere in this app (`frontend/09`).

## 10. Tests / acceptance criteria

Per screen: constants-map render tests (every status → exact action set); dialog contract tests (§4–6 copy/consequence lines, §16.16 interposition, 409 re-confirmation loops); wizard validation matrix; reveal-component audit emission; responsive snapshots at breakpoints; E2E: the three golden journeys (deposit confirm exact; withdrawal assign→process→claim; manual-deposit late-payment recovery) on mobile viewport. Acceptance: no action button exists for any status outside the maps (generated test), Manual Refresh reachable from every screen.

## 11. Dependencies

`frontend/01/06/07/08/09/10`, `domains/02/04/05/07–11/13/16`, `api/04`.

## 6B. Parent-to-sub-agent float transfers (CHG-0007)

Owner: `domains/31`, Flow 25; API `api/04`. This is a new optional parent-to-direct-child movement, available only when `parent_subagent_transfers` is effective, the parent holds `agent_float.transfer_to_child`, and the allowance, lifecycle, hierarchy, emergency and configured limit checks permit it. Feature default is OFF; do not expose an enabled form while mandatory transfer limits are unconfigured.

Wizard: (1) server-supplied eligible direct child, showing only permitted identity details; (2) amount and optional note; (3) server preview showing the parent's debit and resulting own availability, recipient gross credit, and a safe warning when recovery may consume incoming credit; (4) MFA step-up and explicit confirmation, including acknowledgement of the warning when present. The parent's view never reveals the child's exact debt, recovery amount or resulting balances. Private server-side impact versions/hash bind the full evaluation; preview/version tokens are carried unchanged. Changed impact requires refresh and a new explicit confirmation without exposing private details. A risk-frozen recipient is allowed only under the owner's explicit opt-in rule (default false).

Example without obligations: parent 30,000 birr, child 2,000; transfer 5,000 → parent 25,000, child 7,000. Each party sees its own resulting balance; the example does not grant the parent visibility of the child's balance. With a permitted risk-frozen child, gross credit 5,000 may be followed by recovery in the same commit. The parent sees the safe warning and gross amount; only the recipient and authorized staff see exact recovery and resulting child availability. Never label the gross credit “5,000 ready to spend” without the recipient's own server-supplied net result.

Normal transfer states are `DRAFT → POSTED` (or `WITHDRAWN`/`REJECTED` before posting; ordinary guard failures leave DRAFT actionable); the same receipt UI can render correction approval states from the owner map. A submitted command with an uncertain network outcome renders “checking result”; look up the existing intent/receipt before retrying with the original key. No optimistic balance changes, offline queue or second transfer to “undo” uncertainty. A POSTED receipt contains shared `FT-…` reference, time, gross amount, direction, masked counterparty and the viewer's own ledger leg. Parent receipts use the safe recovery flag; recipient receipts may show their own exact recovery and resulting balance. Both legs and detailed recipient consequences are visible together only to authorized staff. Neither party can edit or cancel a posted transfer; correction is an authorized staff process and can fail for insufficient recipient availability.

## 6C. Day limits and statements (CHG-0007)

Limits use the owner `domains/24` per-limit basis table. Explain which event consumed the allowance in history and use its persisted reporting window. Example: a request created Monday 23:58 and assigned Tuesday 00:03 consumes that agent's Tuesday assignment allowance. Reassignment consumes the new agent's assignment day; prior count consumption remains recorded. A deposit assigned at 2,000 on Monday and confirmed at 2,500 Tuesday adds only 500 to Tuesday's upward-delta allowance. If the increase is refused, no amount, exposure, hold or cap consumption is partly changed; the agent must not understate actual receipt to bypass the cap.

Daily statement screens distinguish **Open**, **Closing**, and **Final**. Closing copy: “The day has ended; we are checking that all entries are included.” No guaranteed completion countdown. Show persisted timezone/window, revision and publication time; final downloads pin one revision across all pages. A corrected final statement shows its notice/reason, superseded revision and access to both versions; never replace already displayed rows beneath the user without notice. An empty FINAL day says “No activity” with zero counts/amounts, not “unavailable.” A missing/failed statement says unavailable or Closing as supplied by the server, never zero. Contract owner: `api/02 §8`, `domains/20`.

Additional acceptance obligations: transfer duplicate click, stale preview, parent-child change, feature OFF, blocked sender, permitted debt recipient, insufficient available float, both receipt parties, correction linkage, and no cross-child ledger access; statement all three states, correction notice, pinned pagination and true zero day; cross-midnight delta refusal. These are required software scenarios, not evidence of tests executed by this documentation release.
