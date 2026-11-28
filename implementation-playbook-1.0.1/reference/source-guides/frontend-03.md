# Source guide — frontend/03

Baseline version: **1.2.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md](../baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md). SHA-256: `ce28d3ade44f8b56a9caf0c86117e2d9d78b2ce8f10a334f1817b192d12d9285`.

Primary planning allocation: [U14](../../ui/U14/README.md). Consuming work packages: [E4.05](../../engineering/E04/E4.05/README.md), [E14.01](../../engineering/E14/E14.01/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U2.01](../../ui/U02/U2.01/README.md), [U2.02](../../ui/U02/U2.02/README.md), [U2.03](../../ui/U02/U2.03/README.md), [U2.04](../../ui/U02/U2.04/README.md), [U2.05](../../ui/U02/U2.05/README.md), [U3.01](../../ui/U03/U3.01/README.md), [U3.02](../../ui/U03/U3.02/README.md), [U3.03](../../ui/U03/U3.03/README.md), [U3.04](../../ui/U03/U3.04/README.md), [U3.05](../../ui/U03/U3.05/README.md), [U4.01](../../ui/U04/U4.01/README.md), [U4.02](../../ui/U04/U4.02/README.md), [U4.03](../../ui/U04/U4.03/README.md), [U4.04](../../ui/U04/U4.04/README.md), [U4.05](../../ui/U04/U4.05/README.md), [U5.01](../../ui/U05/U5.01/README.md), [U5.02](../../ui/U05/U5.02/README.md), [U5.03](../../ui/U05/U5.03/README.md), [U5.04](../../ui/U05/U5.04/README.md), [U6.01](../../ui/U06/U6.01/README.md), [U6.02](../../ui/U06/U6.02/README.md), [U6.03](../../ui/U06/U6.03/README.md), [U6.04](../../ui/U06/U6.04/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U7.01](../../ui/U07/U7.01/README.md), [U7.02](../../ui/U07/U7.02/README.md), [U7.03](../../ui/U07/U7.03/README.md), [U7.04](../../ui/U07/U7.04/README.md), [U7.05](../../ui/U07/U7.05/README.md), [U7.06](../../ui/U07/U7.06/README.md), [U8.01](../../ui/U08/U8.01/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U8.04](../../ui/U08/U8.04/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U10.01](../../ui/U10/U10.01/README.md), [U10.02](../../ui/U10/U10.02/README.md), [U10.03](../../ui/U10/U10.03/README.md), [U12.01](../../ui/U12/U12.01/README.md), [U12.02](../../ui/U12/U12.02/README.md), [U12.03](../../ui/U12/U12.03/README.md), [U12.04](../../ui/U12/U12.04/README.md), [U13.01](../../ui/U13/U13.01/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md), [U18.03](../../ui/U18/U18.03/README.md), [U18.04](../../ui/U18/U18.04/README.md), [U18.05](../../ui/U18/U18.05/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U11.01](../../ui/U11/U11.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U16.03](../../ui/U16/U16.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC072-S001: Document preamble and metadata](#src072-s001)
- [SRC072-S002: FRONTEND 03 — TENANT BACKOFFICE UX](#src072-s002)
- [SRC072-S003: The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces](#src072-s003)
- [SRC072-S004: 1. Purpose](#src072-s004)
- [SRC072-S005: 2. Global chrome](#src072-s005)
- [SRC072-S006: 3. Page catalog](#src072-s006)
- [SRC072-S007: 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts)](#src072-s007)
- [SRC072-S008: 5. Resolve-on-behalf dialogs](#src072-s008)
- [SRC072-S009: 6. Cross-cutting staff UX rules](#src072-s009)
- [SRC072-S010: 7. Tests / acceptance criteria](#src072-s010)
- [SRC072-S011: 8. Dependencies](#src072-s011)
- [SRC072-S012: 6A. Final statements, corrections and limits (CHG-0007)](#src072-s012)
- [SRC072-S013: 6B. Debt Write-offs workbench (CHG-0007)](#src072-s013)
- [SRC072-S014: 6C. Float Transfers workbench (CHG-0007)](#src072-s014)

<a id="src072-s001"></a>

## SRC072-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/03
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---


---

<a id="src072-s002"></a>

## SRC072-S002 — FRONTEND 03 — TENANT BACKOFFICE UX

Original source lines 10–10. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 03 — TENANT BACKOFFICE UX

---

<a id="src072-s003"></a>

## SRC072-S003 — The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces

Original source lines 11–17. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The tenant staff application: menu catalog, page contracts, and the dual-control/dangerous-action surfaces

**Classification:** NORMATIVE for page inventory, action gating, and the staff dialog contracts (freeze exits, resolve-on-behalf, ledger ops). Inherits `frontend/01 §4–5`, `frontend/06 §2–3` (staff channel), `frontend/08`. Permission strings: `security/03 §3`; every action below is Policy-gated server-side — UI gating is `<PermissionGate>` rendering only.
**Source requirements:** Spec §5, §12.13, §16.15, §16.17/§47, §21, §22, §23, §25, §35, §36, §38.4; master prompt §7.8.

---


---

<a id="src072-s004"></a>

## SRC072-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give tenant staff one operational cockpit: monitor money movement, govern configuration, execute the dangerous/dual-controlled interventions, and investigate — with every capability mapped to a permission and every risky surface framed by the platform's confirmation patterns.


---

<a id="src072-s005"></a>

## SRC072-S005 — 2. Global chrome

Original source lines 22–25. Mapping: section-level. Review queue: U0.03, U1.01, U11.01, U11.02, U14.10. Basis: Backoffice chrome establishes tenant and environment context, notifications, authoritative refresh and reference search.

## 2. Global chrome

Header: tenant identity, environment badge, staff notification bell (staff channel families), global search (refs: DP-/WD-/MD-/agent), `Updated Ns ago` + Refresh. Nav groups: **Operate** (Dashboard, Deposits, Manual Deposits, Withdrawals, Frozen Reviews, Pending Reversals, Debt Write-offs), **Agents** (Agents, Payment Accounts, Hierarchy, Float Management, Float Transfers), **Configure** (Withdrawal Reasons, Routing, Presence, Ranking, Payment Methods, Notifications, Telegram, Branding, Settings), **Risk & Insight** (Fraud & Risk, Reports, Support Lookup, Audit), **Admin** (Users, Roles, Permissions, Emergency Controls, System Health).


---

<a id="src072-s006"></a>

## SRC072-S006 — 3. Page catalog

Original source lines 26–73. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src072-s007"></a>

## SRC072-S007 — 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts)

Original source lines 74–81. Mapping: section-level. Review queue: U7.05, U2.04. Basis: The frozen review frame requires exact evidence, distinct maker/checker and exactly the three permitted exits.

## 4. FROZEN_FOR_REVIEW exit flows (normative dialog contracts)

Shared frame: case header (ref, amount, agent, frozen age), evidence checklist (attachments/notes mandatory), reason text mandatory, MFA step-up, then **maker/checker**: initiator submits → pending card with payload summary; a *different* holder opens the same case → sees exact payload (hash-matched) → approve/reject with reason; approver UI blocks self-approval visibly (server CHECK is truth).
- **Verified PAID** (`withdrawals.resolve_frozen_paid`): staff-entered payout reference field with duplicate-rejection warning; consequence copy: "credits agent float at provider finality".
- **Verified UNPAID → Redirect** (`…_unpaid_redirect`): consequence copy: "reassigns to a new agent; all prior assignees excluded".
- **Verified UNPAID → Cancel** (`…_unpaid_cancel`): consequence copy: "returns funds to player after provider release".
No fourth action exists anywhere on the case (matching `domains/10 §8.6`).


---

<a id="src072-s008"></a>

## SRC072-S008 — 5. Resolve-on-behalf dialogs

Original source lines 82–85. Mapping: section-level. Review queue: U6.04, U2.04. Basis: On-behalf dialogs distinguish dual-controlled confirmation from the single-authorized PNF path and explain float consequences.

## 5. Resolve-on-behalf dialogs

Entry from Deposit Detail on PAYMENT_SUBMITTED with unavailable-agent context banner. **Confirm/Customized on behalf**: evidence mandatory + "this debits the agent's float — evidence must show the agent received the money" warning; maker/checker as §4 frame. **PNF on behalf**: single approver, evidence encouraged, standard PNF consequence copy.


---

<a id="src072-s009"></a>

## SRC072-S009 — 6. Cross-cutting staff UX rules

Original source lines 86–89. Mapping: section-level. Review queue: U0.02, U0.04, U2.04, U16.03. Basis: Shared staff rules cover dangerous confirmation, audit notice, server-filtered lists, exact money and audited masking.

## 6. Cross-cutting staff UX rules

Dangerous actions use the design-system dangerous-dialog (type-to-confirm on the most severe: block, reversal, emergency); every mutation shows the audit note ("this action is recorded"); all lists virtualize + server-filter; every money figure uses the shared decimal renderer; masked-by-default everywhere with audited reveal components.


---

<a id="src072-s010"></a>

## SRC072-S010 — 7. Tests / acceptance criteria

Original source lines 90–93. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

Permission-render matrix generated from `security/03 §3` (every action node × permission present/absent); dual-flow E2E incl. self-approval block and hash-drift rejection; freeze-queue exit trio journeys; on-behalf journeys; emergency-control frozen-exemption copy assertion; reason-page protected-row lock tests; reports basis-label presence scan. Acceptance: zero staff mutation reachable without its catalog permission (route×permission audit), all dialogs' consequence copy matches domain-doc semantics (fixture-linked).


---

<a id="src072-s011"></a>

## SRC072-S011 — 8. Dependencies

Original source lines 94–97. Mapping: document-level fallback. Review queue: E4.05, E14.01, U0.01, U1.01, U1.02, U1.03, U1.04, U1.05, U2.01, U2.02, U2.03, U2.04, U2.05, U3.01, U3.02, U3.03, U3.04, U3.05, U4.01, U4.02, U4.03, U4.04, U4.05, U5.01, U5.02, U5.03, U5.04, U6.01, U6.02, U6.03, U6.04, U6.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U10.01, U10.02, U10.03, U12.01, U12.02, U12.03, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13, U15.01, U15.02, U15.03, U15.04, U15.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`security/03`, `domains/02/05–12/15/20/23-equivalents`, `api/05`, `frontend/01/06/08/09/10`.


---

<a id="src072-s012"></a>

## SRC072-S012 — 6A. Final statements, corrections and limits (CHG-0007)

Original source lines 98–105. Mapping: section-level. Review queue: U14.05, U14.06, U1.03. Basis: Staff reporting shows historical day windows and immutable revisions while limit editors explain event-day consumption and refusals.

## 6A. Final statements, corrections and limits (CHG-0007)

The report page shows each day's persisted historical timezone and UTC boundaries, **OPEN | CLOSING | FINAL**, revision, publication timestamp and download action. OPEN/Closing data is provisional and cannot be presented as a final statement. If completeness is uncertain, explain “Still closing” and link the support/ops case; do not offer “force final.” Final artifacts contain saved canonical rows and totals. Pagination and exports pin one revision. A correction publishes a new revision with supersedes link and durable notice; retain and label the old revision rather than overwriting it. Authorized staff follow the correction owner in `api/02 §8`/`api/03`, with evidence, reason and audit. Corrections change reporting, never execute a second wallet operation.

Use the shared five-withdrawal fixture in `domains/20`: five requests ×2,000, four completed, one cancelled ⇒ requested 10,000 if viewing creation-based requests; confirmed 8,000 and cancelled 2,000 if all terminal events fall in the selected finality window. The request and completion days need not match. Exceptional provider-unfinalized agent credits have their own field and label. A zero-activity FINAL day has a valid empty artifact and zero-valued totals; “not available” is different from zero.

Limit editors and rejection details name the consumption event/day from `domains/24`, effective policy and server reset window. Daily assignment counters are not request-creation counters. An unsuccessful 2,000→2,500 cross-day increase leaves the request unchanged; guide staff to the normal evidence and resolution path, never advise an agent to enter a false received amount.


---

<a id="src072-s013"></a>

## SRC072-S013 — 6B. Debt Write-offs workbench (CHG-0007)

Original source lines 106–115. Mapping: section-level. Review queue: U13.04, U13.05, U13.06, U3.04, U4.02. Basis: The workbench covers policy-gated write-off, external-recovery disputes, explicit obligation evaluation and separate risk-freeze release.

## 6B. Debt Write-offs workbench (CHG-0007)

Owner `domains/30`; routes `/debt-writeoffs` and `/debt-writeoffs/{ref}`. Read permission `debt_writeoffs.view`; proposal/notes `debt_writeoffs.propose`; submission as first approver additionally `debt_writeoffs.approve`; independent checker `debt_writeoffs.approve`; policy configuration `debt_writeoffs.policy.manage` with two distinct authorized holders. Policies remain disabled until the loss-bearing party and authority are explicitly approved. The page may show existing cases while creation/execution are disabled and explains the missing policy.

Show original obligation/entry, agent, original amount, full remaining amount, age, recovery efforts and immutable evidence links, policy version/loss bearer, maker/checker identities and timeline. State/action map follows `domains/30`: OPEN editing; APPROVAL_PENDING submitted evidence; APPROVED awaiting or retrying execution; EXECUTED terminal; REJECTED/WITHDRAWN/SUPERSEDED with reasons. No partial amount input in this release. For a mistaken RECORDED recovery receipt, show **Mark receipt disputed** only with `debt_writeoffs.record_recovery`, fresh MFA and the current version. It calls `POST /backoffice/v1/debt-recoveries/{ref}/disputes` with reason/evidence and Idempotency-Key. The original receipt remains RECORDED; its live verification badge becomes DISPUTED and its amount leaves verified-recovery totals. Preserve the receipt and linked immutable dispute evidence. Receipt replacement, restoring verified status and dispute-resolution actions remain disabled pending explicit policy; there is no resolve button or second recovery amount. Independent approval rechecks the exact payload and current obligation version; recovery that already satisfied the obligation makes an old proposal inapplicable, not a write-off success.

Consequence-first confirmation: “Record {amount} as written off under {policy}. This does not pay the debt, add float, or restore the agent's access.” Written-off and recovered badges/amounts are distinct. If AVAILABLE now covers the debt, write-off is refused; staff holding `ledger.reverse` with MFA may request **Evaluate outstanding obligations** (the existing Flow-23 evaluator, full oldest-first recovery without a fabricated top-up), then refresh the case. The existing release-risk-freeze action remains separate and checks all obligations and facts. A later external recovery uses `debt_writeoffs.record_recovery` only with a separately approved recovery policy, full amount, evidence and dual approval; otherwise show escalation guidance and keep the financial action disabled. Do not present it as a top-up or a reopening of the old obligation.

Example: a 10,000-birr obligation that cannot be collected can, under the approved policy, become written off after independent review. Original ledger history remains visible and unchanged; the agent's balance and restrictions do not change automatically.


---

<a id="src072-s014"></a>

## SRC072-S014 — 6C. Float Transfers workbench (CHG-0007)

Original source lines 116–122. Mapping: section-level. Review queue: U8.07, U13.04, U13.05, U13.06, U14.06. Basis: The transfer-correction workbench ends with write-off and recovery acceptance additions plus retention of corrected statement revisions.

## 6C. Float Transfers workbench (CHG-0007)

Owner `domains/31`; `/float/transfers[/{ref}]` with `float_transfers.view`. List own-tenant transfers by time, parent/child, kind/status and shared FT reference; detail shows both balanced ledger legs, gross movement, recipient recovery and actor/relationship snapshot. It is internal movement, excluded from tenant top-up totals and revenue.

Correction permission `float_transfers.correct` requires evidence, reason, MFA and independent approval. Full original amount only; correction sends the same amount from original recipient to original sender, linking both receipts without modifying the original POSTED record. Show preview including availability and recovery consequences. Insufficient original-recipient AVAILABLE refuses execution with both balances unchanged; approved requests remain reviewable/retryable/withdrawable under the owner. Never offer generic reversal of a single leg, correction-of-correction or partial correction. The general dual-approval inbox supplies approve/reject, not a new bypass button. Tenant/platform financial stops and a stop on either party gate correction execution; an approved case remains visible and retryable after the stop lifts (`domains/23 §3.4`). A risk-frozen-recipient policy opt-in uses distinct `TRANSFER_POLICY_APPROVE`, with `settings.features.edit` and a checker also holding `agents.risk_freeze` (`security/03 §14.1`).

Acceptance additions: write-off policy absent, self-approval denial, full recovery vs write-off race, retry/withdraw/reject, later recovery policy gate, no auto-unblock; transfer full correction, insufficient recipient, duplicate checker, permissions and invariant/statement links; corrections retain old statement revisions. These are required validation scenarios, not executed test results.
