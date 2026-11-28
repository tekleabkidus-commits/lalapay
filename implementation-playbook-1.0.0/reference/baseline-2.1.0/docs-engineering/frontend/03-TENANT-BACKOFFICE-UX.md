---
doc_id: frontend/03
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# FRONTEND 03 — TENANT BACKOFFICE UX
## The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces

**Classification:** NORMATIVE for page inventory, action gating, and the staff dialog contracts (freeze exits, resolve-on-behalf, ledger ops). Inherits `frontend/01 §4–5`, `frontend/06 §2–3` (staff channel), `frontend/08`. Permission strings: `security/03 §3`; every action below is Policy-gated server-side — UI gating is `<PermissionGate>` rendering only.
**Source requirements:** Spec §5, §12.13, §16.15, §16.17/§47, §21, §22, §23, §25, §35, §36, §38.4; master prompt §7.8.

---

## 1. Purpose

Give tenant staff one operational cockpit: monitor money movement, govern configuration, execute the dangerous/dual-controlled interventions, and investigate — with every capability mapped to a permission and every risky surface framed by the platform's confirmation patterns.

## 2. Global chrome

Header: tenant identity, environment badge, staff notification bell (staff channel families), global search (refs: DP-/WD-/MD-/agent), `Updated Ns ago` + Refresh. Nav groups: **Operate** (Dashboard, Deposits, Manual Deposits, Withdrawals, Frozen Reviews, Pending Reversals, Debt Write-offs), **Agents** (Agents, Payment Accounts, Hierarchy, Float Management, Float Transfers), **Configure** (Withdrawal Reasons, Routing, Presence, Ranking, Payment Methods, Notifications, Telegram, Branding, Settings), **Risk & Insight** (Fraud & Risk, Reports, Support Lookup, Audit), **Admin** (Users, Roles, Permissions, Emergency Controls, System Health).

## 3. Page catalog

Format: page — data/filters — actions (permission) — notes.

**Dashboard** — tenant KPIs (volumes, funnel, SLA breaches, no-agent rate), health strip (frozen count+age, recovery-pending, obligations, outbox/provider health), alert feed — jump-ins only.

**Deposits** — table: ref, status, amount R/C, method, agent, player masked, timers; filters: status/method/agent/date/customization/resolved-by-staff — row → Deposit Detail. Detail: full timeline, submission block incl. proof view (`deposits.view_player_details`/`deposits.view_payment_proof` for unmasked), snapshot copy; actions: **Resolve on behalf** (`deposits.resolve_on_behalf_confirm` dual / `…_pnf` single) — §5 dialogs.

**Manual Deposits** — separate table (structural separation mirrored in UI, `domains/09 §8`); filters incl. supersede-flagged; read + report links.

**Withdrawals** — table: ref, status, amount, method, agent, version/redirect count, ages; filters incl. status families; Detail: timeline, destination masked (unmask `withdrawals.view_sensitive`, audited), reason snapshots per assignment, claim block (payout ref), staff actions: **Cancel with reason** (`withdrawals.cancel`, §16.16-equivalent guard when PROCESSING), **Manual freeze** (`withdrawals.freeze`, PROCESSING only), post-payout exception entry (`withdrawals.resolve_post_payout_exception`, runbook-linked).

**Frozen Reviews** — dedicated queue: frozen list with age escalation badges (P2/P1), evidence workspace per case (agent claim data, timeline, attachments), the three exits as separate flows — §4.

**Pending Reversals** — obligations list per `domains/06 §8` (agent, original entry link, amount, age, status, posted link); create-obligation screen (eligible-entry picker, full-amount prefill, evidence; MFA) (`ledger.create_pending_reversal`); linked debt-resolution case entry; separate OUTSTANDING, POSTED (recovered) and WRITTEN_OFF outcome filters, never combining written-off amounts with recovery; release-risk-freeze screen with zero-outstanding verification and a separate reason/decision (`agents.release_risk_freeze`).

**Agents** — roster: status, presence, AVAILABLE, open work, rank; filters; Detail tabs: profile, lifecycle (transition buttons per `domains/02 §2` matrix with reason dialogs; block/risk-freeze dangerous-framed), accounts, float (four numbers + statement + staff ops entry), limits/overrides, hierarchy, Telegram, sessions (revoke), performance, risk flags.

**Float Management** — staff ledger operations console: top-up / deduction / adjustment / reversal forms (per-type required fields from `domains/05 §6`; MFA step-up; optional dual-approval flow when threshold configured — pending-approvals inbox included); funding reports links.

**Payment Accounts** — approval queue (`agent_payment_accounts.approve`) with SLA aging; account browser; ceiling-config view.

**Withdrawal Reasons** — the Spec §47 page verbatim: table (code, label, category, action, impact, active, version, protected-lock icon), create/edit dialogs with action/impact changes MFA-framed and version-bump notice; protected rows read-only on action, text-customizable (`domains/11 §7`); reorder drag with sort-only note.

**Routing / Presence / Ranking config** — policy editors (weights, thresholds, caps) with config-version display, audited saves, `STALE_RESOURCE_VERSION` handling; Ranking adds run-now button (`ranking.run_now`), runs history, override editor (`ranking.override_agent` / `ranking.remove_override`, expiry note, badge preview).

**Fraud & Risk** — signal feed with filters (rule, subject, severity), flag workflow (open/review/confirm/dismiss with notes), rule config (`fraud.rules.edit` / `fraud.thresholds.edit`), cherry-picking cases view (`domains/11 §9`).

**Reports** — catalog per `domains/20`; every report labels its amount basis, creation/finality date basis, currency and source separation; daily statements expose OPEN/CLOSING/FINAL and revision notices under §6A; export requests (`reports.<id>.export`, audited, tenant-scoped artifacts).

**Support Lookup** — unified ref/player search → immutable timeline view (Spec §25); sensitive expansions gated (`support_lookup.view_sensitive`).

**Audit** — event browser: actor/entity/action/time filters; before/after diff view; export gated.

**Users / Roles / Permissions** — role editor bounded by the grant-boundary view (out-of-boundary permissions rendered locked with "not granted to your tenant"); user overrides editor (no-self rule surfaced); dangerous grants MFA-framed; dual-approval inbox for maker/checker items surfaces here and contextually.

**Feature Toggles** (CHG-0005, `domains/28`) — catalog-driven list rendered from the effective-feature projection: boundary (locked "not available to your tenant" when excised), tenant setting, per-key config (e.g., proof threshold as string money), dependency status ("effectively off: <dependency>"); `settings.features.edit`, MFA-framed for money-adjacent keys; every change shows the "in-flight work continues" notice; version conflict ⇒ `STALE_RESOURCE_VERSION` refetch. `NORMATIVE:` the UI never lists a key absent from the catalog.

**Float Control** (CHG-0005, `domains/26 §7`) — closing statement per tenant-local day/month, twelve-type drill-down to entries, memo lines (never netted) linking to the outstanding-obligations list, evidence-coverage gauge, export (`reports.float_control.export`, dangerous class, masked, string money); "data as of" label from the projector.

**Funding Requests queue** (CHG-0005, `domains/29 §7`) — finance queue with review-SLA countdown, claim-for-review, evidence viewer (scanned proof only; proof digest reuse flagged), approve (MFA; dual where D-50.9/DEC-022 requires — the dual inbox item surfaces here) / reject with reason; `NORMATIVE:` the approve control is disabled for the request's reviewer on cash-outs and shows the resulting `AVAILABLE` impact line; the queue never renders a float balance change before `EXECUTED`.

**Provider Reversal cases** (CHG-0005, `domains/25`) — case workbench: event content vs original credit, player/agent history, verdict actions (`RESOLVED_AGENT_RECREDITED` — dual, MFA, evidence mandatory; `RESOLVED_NO_RECREDIT` — case outcome + lifecycle action); `NORMATIVE:` no direct ledger control exists on this screen.

**Emergency Controls** — scoped pause switches (per method/direction/provider/all, plus **agent**, **threshold** `block_above`/`block_below` as string money, and — platform surface only — **rail**; `domains/23 §2`) with impact preview, reason mandatory, `emergency.activate/deactivate`; **frozen-exemption notice** rendered on any cancellation-affecting control (Spec §21 allowlist surfaced to the operator).

**System / Integration Health** — tenant-visible Health Center: provider circuits, callback lag, outbox lag, queue depths, no-agent rate, frozen/recovery/obligation gauges with thresholds (Spec §36).

## 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts)

Shared frame: case header (ref, amount, agent, frozen age), evidence checklist (attachments/notes mandatory), reason text mandatory, MFA step-up, then **maker/checker**: initiator submits → pending card with payload summary; a *different* holder opens the same case → sees exact payload (hash-matched) → approve/reject with reason; approver UI blocks self-approval visibly (server CHECK is truth).
- **Verified PAID** (`withdrawals.resolve_frozen_paid`): staff-entered payout reference field with duplicate-rejection warning; consequence copy: "credits agent float at provider finality".
- **Verified UNPAID → Redirect** (`…_unpaid_redirect`): consequence copy: "reassigns to a new agent; all prior assignees excluded".
- **Verified UNPAID → Cancel** (`…_unpaid_cancel`): consequence copy: "returns funds to player after provider release".
No fourth action exists anywhere on the case (matching `domains/10 §8.6`).

## 5. Resolve-on-behalf dialogs

Entry from Deposit Detail on PAYMENT_SUBMITTED with unavailable-agent context banner. **Confirm/Customized on behalf**: evidence mandatory + "this debits the agent's float — evidence must show the agent received the money" warning; maker/checker as §4 frame. **PNF on behalf**: single approver, evidence encouraged, standard PNF consequence copy.

## 6. Cross-cutting staff UX rules

Dangerous actions use the design-system dangerous-dialog (type-to-confirm on the most severe: block, reversal, emergency); every mutation shows the audit note ("this action is recorded"); all lists virtualize + server-filter; every money figure uses the shared decimal renderer; masked-by-default everywhere with audited reveal components.

## 7. Tests / acceptance criteria

Permission-render matrix generated from `security/03 §3` (every action node × permission present/absent); dual-flow E2E incl. self-approval block and hash-drift rejection; freeze-queue exit trio journeys; on-behalf journeys; emergency-control frozen-exemption copy assertion; reason-page protected-row lock tests; reports basis-label presence scan. Acceptance: zero staff mutation reachable without its catalog permission (route×permission audit), all dialogs' consequence copy matches domain-doc semantics (fixture-linked).

## 8. Dependencies

`security/03`, `domains/02/05–12/15/20/23-equivalents`, `api/05`, `frontend/01/06/08/09/10`.

## 6A. Final statements, corrections and limits (CHG-0007)

The report page shows each day's persisted historical timezone and UTC boundaries, **OPEN | CLOSING | FINAL**, revision, publication timestamp and download action. OPEN/Closing data is provisional and cannot be presented as a final statement. If completeness is uncertain, explain “Still closing” and link the support/ops case; do not offer “force final.” Final artifacts contain saved canonical rows and totals. Pagination and exports pin one revision. A correction publishes a new revision with supersedes link and durable notice; retain and label the old revision rather than overwriting it. Authorized staff follow the correction owner in `api/02 §8`/`api/03`, with evidence, reason and audit. Corrections change reporting, never execute a second wallet operation.

Use the shared five-withdrawal fixture in `domains/20`: five requests ×2,000, four completed, one cancelled ⇒ requested 10,000 if viewing creation-based requests; confirmed 8,000 and cancelled 2,000 if all terminal events fall in the selected finality window. The request and completion days need not match. Exceptional provider-unfinalized agent credits have their own field and label. A zero-activity FINAL day has a valid empty artifact and zero-valued totals; “not available” is different from zero.

Limit editors and rejection details name the consumption event/day from `domains/24`, effective policy and server reset window. Daily assignment counters are not request-creation counters. An unsuccessful 2,000→2,500 cross-day increase leaves the request unchanged; guide staff to the normal evidence and resolution path, never advise an agent to enter a false received amount.

## 6B. Debt Write-offs workbench (CHG-0007)

Owner `domains/30`; routes `/debt-writeoffs` and `/debt-writeoffs/{ref}`. Read permission `debt_writeoffs.view`; proposal/notes `debt_writeoffs.propose`; submission as first approver additionally `debt_writeoffs.approve`; independent checker `debt_writeoffs.approve`; policy configuration `debt_writeoffs.policy.manage` with two distinct authorized holders. Policies remain disabled until the loss-bearing party and authority are explicitly approved. The page may show existing cases while creation/execution are disabled and explains the missing policy.

Show original obligation/entry, agent, original amount, full remaining amount, age, recovery efforts and immutable evidence links, policy version/loss bearer, maker/checker identities and timeline. State/action map follows `domains/30`: OPEN editing; APPROVAL_PENDING submitted evidence; APPROVED awaiting or retrying execution; EXECUTED terminal; REJECTED/WITHDRAWN/SUPERSEDED with reasons. No partial amount input in this release. For a mistaken RECORDED recovery receipt, show **Mark receipt disputed** only with `debt_writeoffs.record_recovery`, fresh MFA and the current version. It calls `POST /backoffice/v1/debt-recoveries/{ref}/disputes` with reason/evidence and Idempotency-Key. The original receipt remains RECORDED; its live verification badge becomes DISPUTED and its amount leaves verified-recovery totals. Preserve the receipt and linked immutable dispute evidence. Receipt replacement, restoring verified status and dispute-resolution actions remain disabled pending explicit policy; there is no resolve button or second recovery amount. Independent approval rechecks the exact payload and current obligation version; recovery that already satisfied the obligation makes an old proposal inapplicable, not a write-off success.

Consequence-first confirmation: “Record {amount} as written off under {policy}. This does not pay the debt, add float, or restore the agent's access.” Written-off and recovered badges/amounts are distinct. If AVAILABLE now covers the debt, write-off is refused; staff holding `ledger.reverse` with MFA may request **Evaluate outstanding obligations** (the existing Flow-23 evaluator, full oldest-first recovery without a fabricated top-up), then refresh the case. The existing release-risk-freeze action remains separate and checks all obligations and facts. A later external recovery uses `debt_writeoffs.record_recovery` only with a separately approved recovery policy, full amount, evidence and dual approval; otherwise show escalation guidance and keep the financial action disabled. Do not present it as a top-up or a reopening of the old obligation.

Example: a 10,000-birr obligation that cannot be collected can, under the approved policy, become written off after independent review. Original ledger history remains visible and unchanged; the agent's balance and restrictions do not change automatically.

## 6C. Float Transfers workbench (CHG-0007)

Owner `domains/31`; `/float/transfers[/{ref}]` with `float_transfers.view`. List own-tenant transfers by time, parent/child, kind/status and shared FT reference; detail shows both balanced ledger legs, gross movement, recipient recovery and actor/relationship snapshot. It is internal movement, excluded from tenant top-up totals and revenue.

Correction permission `float_transfers.correct` requires evidence, reason, MFA and independent approval. Full original amount only; correction sends the same amount from original recipient to original sender, linking both receipts without modifying the original POSTED record. Show preview including availability and recovery consequences. Insufficient original-recipient AVAILABLE refuses execution with both balances unchanged; approved requests remain reviewable/retryable/withdrawable under the owner. Never offer generic reversal of a single leg, correction-of-correction or partial correction. The general dual-approval inbox supplies approve/reject, not a new bypass button. Tenant/platform financial stops and a stop on either party gate correction execution; an approved case remains visible and retryable after the stop lifts (`domains/23 §3.4`). A risk-frozen-recipient policy opt-in uses distinct `TRANSFER_POLICY_APPROVE`, with `settings.features.edit` and a checker also holding `agents.risk_freeze` (`security/03 §14.1`).

Acceptance additions: write-off policy absent, self-approval denial, full recovery vs write-off race, retry/withdraw/reject, later recovery policy gate, no auto-unblock; transfer full correction, insufficient recipient, duplicate checker, permissions and invariant/statement links; corrections retain old statement revisions. These are required validation scenarios, not executed test results.
