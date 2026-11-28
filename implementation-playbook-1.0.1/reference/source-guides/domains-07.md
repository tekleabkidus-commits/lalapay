# Source guide — domains/07

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/07-DEPOSITS.md](../baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md). SHA-256: `b04cd303d5bc3328e91d92c85b6c8056f840cb3e685f9473d88a400b9361ab4d`.

Primary planning allocation: [E6](../../engineering/E06/README.md). Consuming work packages: [E6.01](../../engineering/E06/E6.01/README.md), [E6.02](../../engineering/E06/E6.02/README.md), [E6.03](../../engineering/E06/E6.03/README.md), [E6.04](../../engineering/E06/E6.04/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E9.03](../../engineering/E09/E9.03/README.md), [E10.05](../../engineering/E10/E10.05/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U6.01](../../ui/U06/U6.01/README.md), [U6.02](../../ui/U06/U6.02/README.md), [U6.03](../../ui/U06/U6.03/README.md), [U6.04](../../ui/U06/U6.04/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U14.02](../../ui/U14/U14.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC045-S001: Document preamble and metadata](#src045-s001)
- [SRC045-S002: DOMAINS 07 — DEPOSITS](#src045-s002)
- [SRC045-S003: Full engineering design of the player deposit lifecycle](#src045-s003)
- [SRC045-S004: 1. Purpose](#src045-s004)
- [SRC045-S005: 2. Scope / Non-goals](#src045-s005)
- [SRC045-S006: 3. Definitions](#src045-s006)
- [SRC045-S007: 4. State machine (normative)](#src045-s007)
- [SRC045-S008: 5. Transition catalog](#src045-s008)
- [SRC045-S009: 5.1 `→ CREATED`](#src045-s009)
- [SRC045-S010: 5.2 `CREATED → AGENT_ASSIGNED (→ AWAITING_PAYMENT)` — Flow 1](#src045-s010)
- [SRC045-S011: 5.3 `AWAITING_PAYMENT → EXPIRED` — expiry worker](#src045-s011)
- [SRC045-S012: 5.4 `AWAITING_PAYMENT → PAYMENT_SUBMITTED`](#src045-s012)
- [SRC045-S013: 5.5 `PAYMENT_SUBMITTED → PROVIDER_CREDIT_PENDING → …` — confirmation (Flows 2–4)](#src045-s013)
- [SRC045-S014: 5.6 `PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND` — Flow 6](#src045-s014)
- [SRC045-S015: 6. PSP-callback-mode deposits (capability-gated variant)](#src045-s015)
- [SRC045-S016: 7. Resolve-on-behalf (staff)](#src045-s016)
- [SRC045-S017: 8. Cross-cutting rules](#src045-s017)
- [SRC045-S018: 9. Authorization](#src045-s018)
- [SRC045-S019: 10. Errors](#src045-s019)
- [SRC045-S020: 11. Concurrency & idempotency](#src045-s020)
- [SRC045-S021: 12. Audit & observability](#src045-s021)
- [SRC045-S022: 13. Edge cases (spec-anchored)](#src045-s022)
- [SRC045-S023: 14. Failure modes](#src045-s023)
- [SRC045-S024: 15. Tests](#src045-s024)
- [SRC045-S025: 16. Acceptance criteria](#src045-s025)
- [SRC045-S026: 17. Open decisions](#src045-s026)
- [SRC045-S027: 18. Dependencies](#src045-s027)
- [SRC045-S028: 19. Implementation notes](#src045-s028)
- [SRC045-S029: Addendum (audit P1-004/DEC-006) — FAILED_PROVIDER reachability and disposition](#src045-s029)

<a id="src045-s001"></a>

## SRC045-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/07
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.1
---


---

<a id="src045-s002"></a>

## SRC045-S002 — DOMAINS 07 — DEPOSITS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 07 — DEPOSITS

---

<a id="src045-s003"></a>

## SRC045-S003 — Full engineering design of the player deposit lifecycle

Original source lines 11–17. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Full engineering design of the player deposit lifecycle

**Classification:** NORMATIVE. Normative owner of: the deposit state machine (names, transitions, guards), the never-redirect rule, expiry semantics, Payment-Not-Found semantics, submission/external-reference rules, and resolve-on-behalf staff workflows. Money mechanics: `backend/04` Flows 1–4, 6 (cited). Customized amounts: `domains/08`. Physical tables: `database/02 §5.5, §6` + `database/03`. Routing candidate computation: `domains/12`. Iframe UX: `frontend/05` / `domains/18`.
**Source requirements:** Spec §12 (all), §13 (interface points), §14, §17.2, §33.1, §39.1–39.10, §46.4, §49.1–49.3, §49.8, §49.10–49.23.

---


---

<a id="src045-s004"></a>

## SRC045-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Specify the cash-deposit flow — player asks, platform routes to a float-backed agent, player pays the agent's real-world account, agent confirms, provider credits the player — precisely enough that every team implements the same machine, including its two hardest properties: **the displayed account never changes** (Spec §12.5) and **the player is never credited without a committed float hold backing the debit** (Spec §12.10, §46.4).


---

<a id="src045-s005"></a>

## SRC045-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: lifecycle CREATED→terminal, assignment/exposure coupling, payment window, submission, confirmation handoff, PNF, provider-credit states, staff resolve-on-behalf, PSP-callback-mode variant. Not in scope: customization deltas (`domains/08`), manual deposits (`domains/09`), weighted agent selection (`domains/12`), checkout session security (`domains/18`).


---

<a id="src045-s006"></a>

## SRC045-S006 — 3. Definitions

Original source lines 26–33. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions

- **Assignment**: the single, permanent agent binding of a deposit (`deposit_assignments`, `UNIQUE (deposit_id)`).
- **Account snapshot**: immutable copy of the payment account version shown to the player (`deposit_payment_account_snapshots`).
- **Payment window**: `expiry_at` — tenant-configured duration **snapshotted at assignment** (later config changes never affect live deposits, Spec §12.6).
- **Submission**: player's declaration of payment: mandatory external transaction reference (+ optional proof), `deposit_payment_submissions`.
- **PNF**: Payment Not Found — assigned agent's (or staff-on-behalf) determination that no matching payment arrived.


---

<a id="src045-s007"></a>

## SRC045-S007 — 4. State machine (normative)

Original source lines 34–50. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. State machine (normative)

```text
CREATED
 ├→ NO_AGENT_AVAILABLE                                [terminal; player retries new request]
 └→ AGENT_ASSIGNED → AWAITING_PAYMENT
      ├→ EXPIRED                                      [terminal; timer, CAS-arbitrated]
      └→ PAYMENT_SUBMITTED
           ├→ PAYMENT_NOT_FOUND                       [terminal; no money moved]
           └→ PROVIDER_CREDIT_PENDING
                ├→ RECOVERY_PENDING  → (resolves to CONFIRMED | FAILED_PROVIDER)
                ├→ FAILED_PROVIDER                    [terminal; hold released]
                └→ CONFIRMED                          [terminal; exactly one DEPOSIT_DEBIT]
```

Notes: `AGENT_ASSIGNED → AWAITING_PAYMENT` is a single commit in practice (assignment immediately opens the payment window; two names kept for event granularity). CONFIRMED carries `customization_type ∈ {NONE, DOWNWARD, UPWARD}` as an attribute — customization is never a distinct terminal state (Spec §33.1). "Agent opened the request" is analytics, not a state. Exact stored strings: `database/02 §5.5`. Illegal pairs audited by the transition-legality detector.


---

<a id="src045-s008"></a>

## SRC045-S008 — 5. Transition catalog

Original source lines 51–52. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Transition catalog


---

<a id="src045-s009"></a>

## SRC045-S009 — 5.1 `→ CREATED`

Original source lines 53–58. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.1 `→ CREATED`

- **Actor:** player via iframe checkout session (session is the sole context authority — `domains/18`).
- **Validation:** tenant active; session valid; method deposit-enabled + not in maintenance; amount within method/tenant limits and matching session amount policy; currency = tenant currency; player-side request caps (§20.1: max concurrent open deposits, per-day counts) — cap violations reject creation with player-safe messaging.
- **Writes:** `deposit_requests` row + `checkout_events`; no financial rows.


---

<a id="src045-s010"></a>

## SRC045-S010 — 5.2 `CREATED → AGENT_ASSIGNED (→ AWAITING_PAYMENT)` — Flow 1

Original source lines 59–66. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.2 `CREATED → AGENT_ASSIGNED (→ AWAITING_PAYMENT)` — Flow 1

- **Actor:** system (routing). Candidate list (presence/rank-weighted) computed outside the transaction; the winning candidate's **full eligibility set re-verified under the account lock**: ACTIVE lifecycle, presence, active approved account for the method, capacity, limits, `AVAILABLE ≥ amount`.
- **Atomic couple:** assignment + account snapshot + `RoutingExposure(ACTIVE)` + status, one commit. Exposure without assignment or vice versa is unrepresentable at the flow level and hygiene-swept at the reconciliation level (Spec §34.2).
- **Snapshot rule (normative):** from this commit, the player-visible account details come only from the snapshot. Agent edits/deactivations of the underlying account, agent status changes, config changes — none of it alters what the player sees or where they may pay (Spec §12.5, §39.2–39.3). Mid-transaction account edits create a new account **version** for future deposits only (`database/02 §5.4`).
- **Failure:** all candidates exhausted ⇒ CAS `CREATED → NO_AGENT_AVAILABLE`, player-facing "try again later," Health metric + threshold alert (Spec §12.12). No queueing/waitlist in V1 (Spec §49.13: OPEN BUSINESS DECISION ODR/Spec §50.6 on retry UX guidance only; the state model is closed).
- **Events:** `deposit.assigned` → agent realtime + Telegram; player UI renders account + countdown.


---

<a id="src045-s011"></a>

## SRC045-S011 — 5.3 `AWAITING_PAYMENT → EXPIRED` — expiry worker

Original source lines 67–73. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.3 `AWAITING_PAYMENT → EXPIRED` — expiry worker

- **Actor:** system timer (scheduler scanning `ix_deposit_expiry`).
- **Mechanics:** CAS on `AWAITING_PAYMENT` where `now() ≥ expiry_at`; release exposure (conservative release permitted — increase-only, `backend/04 §5`); terminal EXPIRED; events (`deposit.expired` → player UI + agent card removal).
- **The race that matters (Spec §12.6, §39.5):** expiry worker vs player submission both CAS on `AWAITING_PAYMENT` — exactly one wins. A submission that lands first flips to PAYMENT_SUBMITTED and **stops expiry entirely**: submitted deposits never auto-expire; they must end in agent/staff/system explicit resolution (PNF, confirm, or provider-failure) — money may already have moved (Spec §12.6 rule, §49.11).
- **Late payment after expiry** (player paid anyway): terminal state stands; recovery is agent-verified via Manual Deposit referencing the expired deposit (`domains/09 §7`; Spec §14.3, §39.6).


---

<a id="src045-s012"></a>

## SRC045-S012 — 5.4 `AWAITING_PAYMENT → PAYMENT_SUBMITTED`

Original source lines 74–81. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.4 `AWAITING_PAYMENT → PAYMENT_SUBMITTED`

- **Actor:** player (iframe).
- **Input:** external transaction reference (mandatory), optional proof upload (private object storage, malware-scanned, size/type-validated — `backend/09`; toggle: `domains/28 §3` key `deposit_proof_upload`, D-50.6 retrofit — OFF hides the field, never blocks submission).
- **Validation:** CAS `AWAITING_PAYMENT`; reference syntax per method rules; **registry insert** `usage_type=DEPOSIT_SUBMISSION` (`database/03 §7`) — duplicate ⇒ `EXTERNAL_REFERENCE_ALREADY_USED`, submission rejected, fraud signal (Spec §12.8); the deposit stays AWAITING_PAYMENT and the player may correct the reference until expiry.
- **Effects:** SLA timer for agent action starts (tenant-configured; breach ⇒ escalating notifications + staff alert + Health visibility — Spec §12.9; SLA breach never auto-confirms and never auto-PNFs).
- **Events:** `deposit.payment_submitted` → agent action UI activates.


---

<a id="src045-s013"></a>

## SRC045-S013 — 5.5 `PAYMENT_SUBMITTED → PROVIDER_CREDIT_PENDING → …` — confirmation (Flows 2–4)

Original source lines 82–88. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.5 `PAYMENT_SUBMITTED → PROVIDER_CREDIT_PENDING → …` — confirmation (Flows 2–4)

- **Actor:** assigned agent (portal), choosing CONFIRM EXACT / CONFIRM DIFFERENT (customized, `domains/08`); or staff resolve-on-behalf (§7).
- **Handoff summary (mechanics in `backend/04`):** exposure→hard-hold swap (+ atomic AVAILABLE re-check for upward delta), ProviderOperation intent, provider `creditPlayer`, finality CAS to CONFIRMED (exactly one `DEPOSIT_DEBIT`) / FAILED_PROVIDER (hold released) / RECOVERY_PENDING (hold retained, §4.1 recovery machinery).
- **Player messaging:** PROVIDER_CREDIT_PENDING and RECOVERY_PENDING render as generic "confirming your payment" — provider ambiguity is never surfaced raw (Spec §33.1 note).
- **Ranking/report:** confirmation timestamps feed agent response-time metrics; CONFIRMED feeds deposit KPIs (customized handled per `domains/08 §8`).


---

<a id="src045-s014"></a>

## SRC045-S014 — 5.6 `PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND` — Flow 6

Original source lines 89–94. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.6 `PAYMENT_SUBMITTED → PAYMENT_NOT_FOUND` — Flow 6

- **Actor:** assigned agent after checking their real account; or staff PNF-on-behalf (§7).
- **Effects:** exposure released; terminal; **no ledger entry, no player credit** (invariant Spec §46.4); reference stays registered with terminal-failed usage semantics (policy-gated reuse, `database/03 §7.2`); player sees "payment not found" guidance + support path.
- **Fraud surface:** repeated PNF per player/agent pair, PNF-after-real-payment disputes → signals (`domains/15`); disputes are staff-mediated (no player dispute UI in V1 — locked decision, Spec §49.12/§41).


---

<a id="src045-s015"></a>

## SRC045-S015 — 6. PSP-callback-mode deposits (capability-gated variant)

Original source lines 95–98. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. PSP-callback-mode deposits (capability-gated variant)

*Source: Spec §26.8, §33.1 note.* For integrations with `withdrawal_mode`-independent deposit PSP callbacks: the player-credit finality arrives as an inbound callback instead of a synchronous credit response. State shape is identical; Phase C is executed by the callback handler (inbox-deduped). **Gate:** `callback_ack_semantics = FINANCIAL_FINALITY` required; `RECEIVED_ONLY` without a status-lookup finality mechanism ⇒ PSP-mode deposits disabled for that integration (Spec §26.8). Our 2xx acknowledgment policy per declared semantics is owned by `api/07`. Toggle: `domains/28 §3` key `psp_callback_deposits` (CAPABILITY-GATED — the tenant choice sits inside the capability gate above; OFF ⇒ synchronous-credit mode only for new deposits, in-flight callback-mode deposits complete). Provider-initiated reversal of a CONFIRMED deposit: `domains/25 §4` (the deposit never leaves CONFIRMED).


---

<a id="src045-s016"></a>

## SRC045-S016 — 7. Resolve-on-behalf (staff)

Original source lines 99–108. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Resolve-on-behalf (staff)

*Source: Spec §12.13, §33.1; V4 addition.* For PAYMENT_SUBMITTED deposits where the agent is unavailable/BLOCKED/SUSPENDED or non-responsive:

- **Confirm-on-behalf (exact or customized):** dangerous permission + MFA + **dual control** (`dual_approval_requests`, payload-hash-bound) + mandatory evidence refs; executes Flows 2–4 with `resolved_on_behalf=true`, `cause=STAFF` in state events. The financial effect is identical — **the agent's float is debited**: staff resolution asserts the agent received the money; evidence must support that (Spec §12.13 rationale).
- **PNF-on-behalf:** single approver + evidence; executes Flow 6.
- **KPI treatment:** excluded from agent response-time metrics; counted in a distinct staff-resolution report; per-staff usage rates are a fraud signal (Spec §22.3).
- **Caps:** enforce the configured `resolve_on_behalf_max` and `resolve_on_behalf_daily_amount` policy at successful execution of the approved confirmation, with the full confirmed C on the executing staff/tenant day. Proposal/approval timestamps consume nothing. Historical time basis and the serialized tenant/staff gates are owned by `domains/24 §5–§6`; amount choices remain subject to its approved policy/decision register.
- **Disposition context:** required for BLOCKED-agent unresolved deposits — blocked agents' in-flight submitted deposits must reach explicit resolution; they never auto-expire and never silently strand (Spec §3.6 matrix; `domains/02`).


---

<a id="src045-s017"></a>

## SRC045-S017 — 8. Cross-cutting rules

Original source lines 109–115. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Cross-cutting rules

1. **Never-redirect (normative):** once an account is displayed, the deposit is bound to that agent+account snapshot forever. No reassignment exists in any code path — there is no deposit-redirect transition to guard because none is implemented; QA asserts its absence (attempted API/state fuzz). Failure handling is expiry/PNF/new-request, never rerouting (Spec §12.5, §49.3 locked).
2. **Exposure discipline:** exposure lives exactly from assignment to {conversion, release-on-expiry, release-on-PNF}; aged-exposure alarm per Spec §46.3.
3. **Amount edit prohibition:** requested amount is immutable post-creation; the player creates a new request to change it (customized confirmation is the agent-side difference mechanism, not an edit — Spec §13).
4. **Multi-tab/multi-device:** all player and agent actions are CAS-guarded; stale UIs reconcile via realtime invalidation + Manual Refresh (Spec §11A; `frontend/06`).


---

<a id="src045-s018"></a>

## SRC045-S018 — 9. Authorization

Original source lines 116–119. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Authorization

Player: session-scoped iframe endpoints only. Agent: assignee binding (no extra permission strings); lifecycle matrix gates actions (`domains/02` — e.g. SUSPENDED agents may complete already-submitted work per matrix but receive no new routing). Staff: `deposits.view*`, resolve-on-behalf permissions (dangerous class), SLA/monitoring views per `security/03`.


---

<a id="src045-s019"></a>

## SRC045-S019 — 10. Errors

Original source lines 120–123. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Errors

`NO_AGENT_AVAILABLE` (creation-path outcome), `EXTERNAL_REFERENCE_ALREADY_USED`, `INVALID_STATE_TRANSITION`, `INSUFFICIENT_AVAILABLE_FLOAT` (upward confirm), `PROVIDER_AMBIGUOUS`/`PROVIDER_UNAVAILABLE` (internal), validation errors (limits/caps/reference syntax), `DUAL_APPROVAL_REQUIRED` / `MFA_REAUTH_REQUIRED` (on-behalf). Catalog: `api/09`.


---

<a id="src045-s020"></a>

## SRC045-S020 — 11. Concurrency & idempotency

Original source lines 124–127. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Concurrency & idempotency

Named races → single-winner mechanisms: expiry vs submission (CAS pair, §5.3); duplicate submission taps (CAS + registry); confirm vs confirm (CAS); confirm vs staff-on-behalf (same CAS — first commit wins, second gets state error); duplicate provider callback vs recovery worker (inbox + ledger uniqueness); routing double-dispatch (request CAS); 100-routings-vs-one-pool (AVAILABLE under account lock — the canonical `qa/06` test). API idempotency keys on player submission and agent confirmation endpoints per `api/08`.


---

<a id="src045-s021"></a>

## SRC045-S021 — 12. Audit & observability

Original source lines 128–131. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Audit & observability

State events + audit per transition (in-commit). Metrics: funnel conversion per state, expiry rate, PNF rate (per agent/player/method), SLA breach rate, NO_AGENT_AVAILABLE rate, provider-credit latency + AMBIGUOUS dwell, RECOVERY_PENDING count/age, registry-rejection count. Alerts: SLA breach escalation, no-agent threshold, recovery-pending age, aged exposure (P1).


---

<a id="src045-s022"></a>

## SRC045-S022 — 13. Edge cases (spec-anchored)

Original source lines 132–135. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Edge cases (spec-anchored)

§39.1 duplicate confirm clicks ⇒ CAS · §39.2 account edited mid-transaction ⇒ snapshot wins · §39.3 agent deactivates account mid-transaction ⇒ snapshot wins · §39.4 agent goes offline after display ⇒ deposit remains valid; presence affects only future routing · §39.5 expiry-vs-submit race ⇒ one winner · §39.6 late real payment ⇒ manual-deposit recovery path · §39.7 duplicate reference across deposits ⇒ registry rejection · §39.8 provider timeout during credit ⇒ AMBIGUOUS machinery · §39.9 upward without float ⇒ blocked pre-provider · §39.10 manual deposit racing exposure ⇒ account-lock arbitration. Additional: player closes iframe mid-window ⇒ state persists; resume renders current state (`domains/18`); proof upload failure ⇒ submission valid without proof (proof optional), retryable attach until agent action.


---

<a id="src045-s023"></a>

## SRC045-S023 — 14. Failure modes

Original source lines 136–139. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Failure modes

Provider outage ⇒ circuit breaker blocks new sessions; in-flight follow §4.1 recovery (Spec §26.6). Redis loss ⇒ routing fails closed; assigned/awaiting deposits unaffected. Scheduler outage ⇒ expiries late but correct (CAS on wall-clock predicate); backlog alarm. Outbox lag ⇒ UI staleness only.


---

<a id="src045-s024"></a>

## SRC045-S024 — 15. Tests

Original source lines 140–143. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Tests

`qa/04`: full legal/illegal transition matrix incl. absence-of-redirect fuzz. `qa/05`: exactly-one-DEPOSIT_DEBIT property; no-credit-without-hold property; PNF-no-ledger property. `qa/06`: §11 race set. Scenario: §13 list end-to-end; resolve-on-behalf dual-control enforcement; PSP-mode callback finality with replay. E2E: create→assign→pay→confirm; expiry path; PNF path.


---

<a id="src045-s025"></a>

## SRC045-S025 — 16. Acceptance criteria

Original source lines 144–147. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Acceptance criteria

Every §4 transition bound to its flow; snapshot immutability proven (edit attempts + render checks); never-redirect asserted by fuzz; Spec §46.4 invariants (no credit without hold-committed path; PNF moves nothing) trace to tests; SLA machinery configurable and alert-verified.


---

<a id="src045-s026"></a>

## SRC045-S026 — 17. Open decisions

Original source lines 148–151. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Open decisions

ODR refs: retry-UX guidance after NO_AGENT_AVAILABLE (§50.6); on-behalf caps (§50.1.4); terminal-failed reference reuse policy default (§12.8 policy hook).


---

<a id="src045-s027"></a>

## SRC045-S027 — 18. Dependencies

Original source lines 152–155. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Dependencies

`backend/04` Flows 1–4, 6; `database/02 §5.5, §6`; `database/03`; `domains/08–09`; `domains/12`; `domains/18`; `domains/19` (PSP gates); `api/08–09`.


---

<a id="src045-s028"></a>

## SRC045-S028 — 19. Implementation notes

Original source lines 156–160. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 19. Implementation notes

One `DepositTransitionService` with a declarative transition table (same pattern as withdrawals, `domains/10 §20`). Expiry worker uses keyset scans over `ix_deposit_expiry` with per-row CAS (no bulk UPDATE — each row needs its release couple). Snapshot rendering components take snapshot DTOs only; passing a live account model to a player-facing renderer is a lint-level violation (`implementation/03`).



---

<a id="src045-s029"></a>

## SRC045-S029 — Addendum (audit P1-004/DEC-006) — FAILED_PROVIDER reachability and disposition

Original source lines 161–163. Mapping: document-level fallback. Review queue: E6.01, E6.02, E6.03, E6.04, E6.06, E6.07, E9.03, E10.05, E12.01, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U9.02, U9.03, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (audit P1-004/DEC-006) — FAILED_PROVIDER reachability and disposition

`FAILED_PROVIDER` is reachable **only** on a definitive provider rejection code **corroborated** (where `status_lookup_visibility` permits) by a status lookup; an uncorroborated definitive code on a COMPLETED_ONLY integration keeps the deposit in RECOVERY_PENDING as a contradiction-class case. On entry: hold RELEASED; registry submission row → TERMINAL_FAILED (`database/03 §12A`); mandatory support case + alert — the player's cash sits with the agent and its disposition is the case's subject. Recourse default: **manual deposit** linked to the failed deposit under the supersede policy (D-L4), or agent refund per tenant instruction; a later success artifact contradicting the definitive evidence is a P1 contradiction case (never auto-applied — the hold is gone; resolution is the staff manual-deposit path with the artifact as evidence).
