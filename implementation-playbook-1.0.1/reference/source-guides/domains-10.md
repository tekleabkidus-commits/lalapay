# Source guide — domains/10

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/10-WITHDRAWALS.md](../baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md). SHA-256: `9810969bb4e8576eb2e906f3c25ec9ec6a02f657dc4fd614dc16a0daf7f05536`.

Primary planning allocation: [E7](../../engineering/E07/README.md). Consuming work packages: [E4.06](../../engineering/E04/E4.06/README.md), [E7.01](../../engineering/E07/E7.01/README.md), [E7.02](../../engineering/E07/E7.02/README.md), [E7.04](../../engineering/E07/E7.04/README.md), [E7.05](../../engineering/E07/E7.05/README.md), [E7.06](../../engineering/E07/E7.06/README.md), [E7.07](../../engineering/E07/E7.07/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E7.09](../../engineering/E07/E7.09/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E9.04](../../engineering/E09/E9.04/README.md), [E10.05](../../engineering/E10/E10.05/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U7.01](../../ui/U07/U7.01/README.md), [U7.02](../../ui/U07/U7.02/README.md), [U7.03](../../ui/U07/U7.03/README.md), [U7.04](../../ui/U07/U7.04/README.md), [U7.05](../../ui/U07/U7.05/README.md), [U7.06](../../ui/U07/U7.06/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U14.02](../../ui/U14/U14.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC048-S001: Document preamble and metadata](#src048-s001)
- [SRC048-S002: DOMAINS 10 — WITHDRAWALS](#src048-s002)
- [SRC048-S003: Full engineering design of the withdrawal lifecycle, including FROZEN_FOR_REVIEW](#src048-s003)
- [SRC048-S004: 1. Purpose](#src048-s004)
- [SRC048-S005: 2. Scope / Non-goals](#src048-s005)
- [SRC048-S006: 3. Definitions](#src048-s006)
- [SRC048-S007: 4. Architecture — the three money truths](#src048-s007)
- [SRC048-S008: 5. State machine (normative)](#src048-s008)
- [SRC048-S009: 6. Transition catalog](#src048-s009)
- [SRC048-S010: 6.1 `CREATED → HOLD_PENDING → PLAYER_BALANCE_HELD | HOLD_FAILED`](#src048-s010)
- [SRC048-S011: 6.2 `PLAYER_BALANCE_HELD → AGENT_ASSIGNED`](#src048-s011)
- [SRC048-S012: 6.3 `AGENT_ASSIGNED → PROCESSING`](#src048-s012)
- [SRC048-S013: 6.4 Redirect from `AGENT_ASSIGNED` / `PROCESSING`](#src048-s013)
- [SRC048-S014: 6.5 Cancel from `AGENT_ASSIGNED` / `PROCESSING` (CANCEL-type reason)](#src048-s014)
- [SRC048-S015: 6.6 `PROCESSING → PAYOUT_CLAIMED`](#src048-s015)
- [SRC048-S016: 6.7 `PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → CONFIRMED | RECOVERY_PENDING`](#src048-s016)
- [SRC048-S017: 6.8 Freeze and staff exits](#src048-s017)
- [SRC048-S018: 7. The §16.16 unpaid-confirmation guard (PROCESSING cancel/redirect)](#src048-s018)
- [SRC048-S019: 8. FROZEN_FOR_REVIEW — normative regime](#src048-s019)
- [SRC048-S020: 8.1 Entry](#src048-s020)
- [SRC048-S021: 8.2 During freeze (all normative)](#src048-s021)
- [SRC048-S022: 8.3 Exit 1 — VERIFIED PAID](#src048-s022)
- [SRC048-S023: 8.4 Exit 2 — VERIFIED UNPAID → REDIRECT](#src048-s023)
- [SRC048-S024: 8.5 Exit 3 — VERIFIED UNPAID → CANCEL](#src048-s024)
- [SRC048-S025: 8.6 No fourth exit](#src048-s025)
- [SRC048-S026: 8.7 Wrong-verdict risk](#src048-s026)
- [SRC048-S027: 9. Cross-cutting rules](#src048-s027)
- [SRC048-S028: 9.1 Payout destination immutability](#src048-s028)
- [SRC048-S029: 9.2 Name/account matching](#src048-s029)
- [SRC048-S030: 9.3 Double-payout prevention (defense stack)](#src048-s030)
- [SRC048-S031: 9.4 Float relationship](#src048-s031)
- [SRC048-S032: 9.5 Performance attribution anchors](#src048-s032)
- [SRC048-S033: 10. Authorization](#src048-s033)
- [SRC048-S034: 11. Errors (catalog refs → `api/09`)](#src048-s034)
- [SRC048-S035: 12. Concurrency & idempotency](#src048-s035)
- [SRC048-S036: 13. Audit & observability](#src048-s036)
- [SRC048-S037: 14. Edge cases (spec-anchored)](#src048-s037)
- [SRC048-S038: 15. Failure modes](#src048-s038)
- [SRC048-S039: 16. Tests (binding)](#src048-s039)
- [SRC048-S040: 17. Acceptance criteria](#src048-s040)
- [SRC048-S041: 18. Open decisions](#src048-s041)
- [SRC048-S042: 19. Dependencies](#src048-s042)
- [SRC048-S043: 20. Implementation notes](#src048-s043)
- [SRC048-S044: 12A. Hold horizon & post-payout exception (external audit P0-004 — accepted corrections)](#src048-s044)

<a id="src048-s001"></a>

## SRC048-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/10
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.4.0
---


---

<a id="src048-s002"></a>

## SRC048-S002 — DOMAINS 10 — WITHDRAWALS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 10 — WITHDRAWALS

---

<a id="src048-s003"></a>

## SRC048-S003 — Full engineering design of the withdrawal lifecycle, including FROZEN_FOR_REVIEW

Original source lines 11–17. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Full engineering design of the withdrawal lifecycle, including FROZEN_FOR_REVIEW

**Classification:** NORMATIVE. Normative owner of: the withdrawal state machine (state names, transitions, guards), the FROZEN_FOR_REVIEW regime (entry, freeze semantics, the three exits), payout-destination snapshot rules, assignment-version semantics as experienced by actors, and double-payout prevention. Money mechanics (locks/phases/crash recovery) are owned by `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md` Flows 7–16 and are cited, not restated. Physical tables: `database/02 §5.7–5.8`, `database/03`. Reason configuration: `domains/11`. Routing candidate selection: `domains/12`.
**Source requirements:** Spec §16 (all), §17.3, §17.7, §21, §33.3–33.4, §39.11–39.24, §40.2–40.5, §46.4–46.5, §49.4–49.7, §49.9, §49.24–49.25.

---


---

<a id="src048-s004"></a>

## SRC048-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Specify every withdrawal state and transition precisely enough that backend, frontend, QA, and operations teams implement identical behavior — in particular the three safety regimes that make withdrawals dangerous: money leaves the agent *outside* the platform, the player's funds are held *inside* the provider, and the platform intentionally does not know agent cash liquidity (Spec §40.5, locked decision).


---

<a id="src048-s005"></a>

## SRC048-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: lifecycle from player initiation to terminal CONFIRMED/CANCELLED/HOLD_FAILED, including redirects, freezes, staff exits, and recovery states. Not in scope: routing weight computation (`domains/12`), reason configuration UI (`domains/11`, `frontend/03`), provider adapter internals (`domains/19`), ledger semantics (`domains/05`).


---

<a id="src048-s006"></a>

## SRC048-S006 — 3. Definitions

Original source lines 26–32. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions

- **Payout**: the external money movement the agent performs (bank/mobile-money) to the player's destination. Invisible to the platform except through the agent's claim + reference.
- **Payout reference**: mandatory external transaction ID entered at claim time; registered in the unified external-reference registry (`database/03 §7`).
- **Assignment version**: `withdrawal_requests.assignment_version`; increments on every redirect; every agent action carries the version it was issued under.
- **Freeze**: FROZEN_FOR_REVIEW — money-in-flight ambiguity state; not a terminal state, not cancellable, not expirable.


---

<a id="src048-s007"></a>

## SRC048-S007 — 4. Architecture — the three money truths

Original source lines 33–42. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Architecture — the three money truths

```text
Player funds:   provider-side hold (provider is authority; we never invent balances)
Agent payout:   external world (bank/mobile money; platform sees only the claim)
Agent float:    normal credit at provider finality (Flow 12); explicit exception below
```

Everything in this document exists to keep these three truths from diverging: the provider hold must never be released after money left the agent (Spec §16.6, §40.4), and normal `WITHDRAWAL_CREDIT` requires provider finality (Spec §46.4). The sole post-payout exception is the evidence-backed, dual-approved Flow 24 `WITHDRAWAL_EXCEPTION_CREDIT` for its permitted hold disposition (`backend/04 §29A`); it remains explicitly provider-unfinalized and never pretends to be normal completion.


---

<a id="src048-s008"></a>

## SRC048-S008 — 5. State machine (normative)

Original source lines 43–67. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. State machine (normative)

```text
CREATED
→ HOLD_PENDING ──────────────→ HOLD_FAILED                    [terminal]
→ PLAYER_BALANCE_HELD
→ AGENT_ASSIGNED ⟲ REDIRECT (assignment_version++)
→ PROCESSING
    ├→ REDIRECT               [guarded §16.16; before PAYOUT_CLAIMED]
    ├→ CANCEL_PENDING         [guarded §16.16; before PAYOUT_CLAIMED]
    └→ FROZEN_FOR_REVIEW      [agent BLOCKED/RISK_FROZEN, or staff freeze]
FROZEN_FOR_REVIEW
    ├→ PAYOUT_CLAIMED         [VERIFIED PAID — dual-controlled staff exit]
    ├→ REDIRECT               [VERIFIED UNPAID — dual-controlled staff exit]
    └→ CANCEL_PENDING         [VERIFIED UNPAID — dual-controlled staff exit]
→ PAYOUT_CLAIMED
→ PROVIDER_CONFIRM_PENDING
    └→ RECOVERY_PENDING       [ambiguity after payout — protected]
→ CONFIRMED                                                   [terminal]

CANCEL_PENDING → PROVIDER_RELEASE_PENDING → CANCELLED         [terminal]
```

Notes: **Player cancel (CHG-0005, feature `player_withdrawal_cancel` — `domains/27`):** `PLAYER_BALANCE_HELD | AGENT_ASSIGNED → CANCEL_PENDING` with actor **PLAYER** (session-authenticated) and protected reason `PLAYER_CANCELLED_SYSTEM` is a legal transition of this diagram (Flow 10 player actor path, `backend/04 §30.1`); it is feature-gated at entry (`domains/28 §5`) and never legal from `PROCESSING+`. The same `PLAYER_BALANCE_HELD | AGENT_ASSIGNED → CANCEL_PENDING` edge is used by the system for the hold horizon (§12), emergency policy (`domains/23 §3`), and provider hold revocation (`PROVIDER_HOLD_REVOKED_SYSTEM`, `domains/25 §5` — Phase B skipped, event = release finality). **EXCEPTION family (audit P0-004):** `PAYOUT_CLAIMED|PROVIDER_CONFIRM_PENDING|RECOVERY_PENDING → EXCEPTION_REVIEW`, `EXCEPTION_REVIEW → EXCEPTION_RESOLVED_CREDIT_AGENT | EXCEPTION_RESOLVED_UNPAID`, **and `EXCEPTION_REVIEW → CONFIRMED`** (successful live-hold re-confirm — R2-003) are legal transitions of this diagram (Flow 24, `backend/04 §29A`); during Exit B's live-hold release the withdrawal remains in `EXCEPTION_REVIEW` (R2-002). The transition-legality detector includes all of these. REDIRECT is not a state — it is a transition that revokes the current assignment, increments the version, and lands back in AGENT_ASSIGNED (Spec §33.3). Exact stored strings: `database/02 §5.7` CHECK list. Any from→to pair not drawn above is illegal; the transition-legality detector (`database/02 §10.2`) audits the event stream against this diagram.


---

<a id="src048-s009"></a>

## SRC048-S009 — 6. Transition catalog

Original source lines 68–71. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Transition catalog

Format per transition: actor · trigger/input · validation · CAS predicate · financial effect · flow reference · events/notifications · errors · downstream effects (report/ranking).


---

<a id="src048-s010"></a>

## SRC048-S010 — 6.1 `CREATED → HOLD_PENDING → PLAYER_BALANCE_HELD | HOLD_FAILED`

Original source lines 72–82. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.1 `CREATED → HOLD_PENDING → PLAYER_BALANCE_HELD | HOLD_FAILED`

- **Actor:** system, on player initiation via iframe checkout session.
- **Input:** amount (within limits), method, payout destination (provider-supplied or player-entered — OPEN BUSINESS DECISION ODR/Spec §50.4 on the default source; both are supported), holder name.
- **Validation:** tenant active; session valid/unexpired; currency = tenant currency; method withdrawal-enabled; amount within tenant/player limits (§20.1 player-side caps); destination validated per method rules and **snapshotted immutably** (`withdrawal_payout_destination_snapshots`, PII-vaulted). Provider withdrawal path operational (circuit not OPEN — else new sessions blocked, Spec §26.6).
- **Mechanics:** Flow 7. CAS `CREATED`→`HOLD_PENDING` with ProviderOperation intent; provider hold (or DEBIT_AND_REFUND debit, adapter-normalized); finality CAS to `PLAYER_BALANCE_HELD` (+`provider_hold_ref`) or `HOLD_FAILED`.
- **Hard rule:** no routing until the hold is *proven*. AMBIGUOUS hold outcomes stay in HOLD_PENDING recovery; a withdrawal must never reach an agent on an unproven hold.
- **Events:** `withdrawal.created`, `withdrawal.hold_pending`, then `withdrawal.player_balance_held` or terminal `withdrawal.hold_failed` (player-facing error; iframe shows retry guidance).
- **Errors:** `PROVIDER_UNAVAILABLE` (session refused), limit violations (validation errors), `PROVIDER_AMBIGUOUS` (internal; player sees pending).
- **Report/ranking:** none yet; HOLD_FAILED is provider-health telemetry, never agent-attributed.


---

<a id="src048-s011"></a>

## SRC048-S011 — 6.2 `PLAYER_BALANCE_HELD → AGENT_ASSIGNED`

Original source lines 83–89. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.2 `PLAYER_BALANCE_HELD → AGENT_ASSIGNED`

- **Actor:** system (routing engine, `domains/12` eligibility: ACTIVE lifecycle, presence, method, limits, capacity, rank — **no float check, no float reservation**; Spec §16.4).
- **Mechanics:** Flow 8. CAS on `PLAYER_BALANCE_HELD`; insert `withdrawal_assignments` row `assignment_version=1` (the `ux_one_unrevoked_assignment` partial index makes a second live assignment impossible).
- **Events:** `withdrawal.assigned` → outbox fan-out: agent realtime channel, Telegram notification (Spec §10.3), portal counter updates.
- **No-candidate case:** remains PLAYER_BALANCE_HELD under a routing-retry policy window; if policy exhausts with zero candidates, system cancels via `ROUTING_EXHAUSTED` (§6.6 pipeline). Never silently parked without an alert (no-agent routing rate is a Health metric).


---

<a id="src048-s012"></a>

## SRC048-S012 — 6.3 `AGENT_ASSIGNED → PROCESSING`

Original source lines 90–97. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.3 `AGENT_ASSIGNED → PROCESSING`

- **Actor:** assigned agent opens/accepts the request (explicit "Start processing" action in the portal — an auditable intent marker; UI in `frontend/02`).
- **Validation:** actor = current assignee; submitted `assignment_version` matches.
- **CAS:** `AGENT_ASSIGNED` + version. Pure state transition; no financial effect; state event + realtime.
- **Errors:** `STALE_ASSIGNMENT_VERSION` (agent acting on a revoked assignment — UI auto-refreshes the record), `INVALID_STATE_TRANSITION`.
- **Performance:** the agent-attributed completion timer runs from assignment (redirect re-anchors it; freeze ends it — §9.5).


---

<a id="src048-s013"></a>

## SRC048-S013 — 6.4 Redirect from `AGENT_ASSIGNED` / `PROCESSING`

Original source lines 98–106. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.4 Redirect from `AGENT_ASSIGNED` / `PROCESSING`

- **Actor:** assigned agent selecting a tenant reason whose configured action is REDIRECT (agent never chooses cancel-vs-redirect directly — Spec §16.7); or system (`AGENT_UNAVAILABLE_SYSTEM` on lifecycle change while only AGENT_ASSIGNED — Spec §3.6, §39.22); or staff via VERIFIED-UNPAID exit (§8.3).
- **Input:** `reason_id + reason_version` (+ mandatory unpaid confirmation when status is PROCESSING — §7).
- **Validation & mechanics:** Flow 9. Reason-version handshake (`409 REASON_CONFIGURATION_CHANGED` on mismatch — `domains/11 §6`); assignment-version guard; reason snapshot written; version++; prior assignee added to exclusion set (`ux_assignee_once` enforces pairwise distinctness); next eligible agent excluding **all** prior assignees; provider hold, destination, and internal reference unchanged (Spec §16.9).
- **Exhaustion:** `redirect_count ≥ max_reassignments` (snapshotted at creation; SaaS default 2 ⇒ max 3 distinct assignees) or no eligible replacement ⇒ system converts to `ROUTING_EXHAUSTED → CANCEL` inside the same decision (Flow 9 tail; Spec §16.10, §16.19). Never bounced to a prior agent.
- **Events:** `withdrawal.redirected` (old agent's UI removes the card; new agent notified). Handover context: new assignee may see redirect count and, if tenant policy permits, high-level prior reason categories; full detail staff-only (Spec §16.20 — visibility default is OPEN BUSINESS DECISION ODR/Spec §50.1.5).
- **Ranking:** per the snapshot's `performance_impact` (AGENT_CAUSED reasons may penalize the *redirecting* agent; the new assignee's timer starts at the new assignment timestamp).


---

<a id="src048-s014"></a>

## SRC048-S014 — 6.5 Cancel from `AGENT_ASSIGNED` / `PROCESSING` (CANCEL-type reason)

Original source lines 107–114. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.5 Cancel from `AGENT_ASSIGNED` / `PROCESSING` (CANCEL-type reason)

- **Actor:** assigned agent via CANCEL-configured reason (including the protected destination-safety reasons `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT`, `INVALID_ACCOUNT_NUMBER`, `ACCOUNT_NOT_FOUND` — actions SaaS-locked, `domains/11 §7`); or staff with `withdrawals.cancel` under the same guards; or system (`ROUTING_EXHAUSTED`, `HOLD_HORIZON_SYSTEM`, `PROVIDER_HOLD_REVOKED_SYSTEM` — the latter two from `PLAYER_BALANCE_HELD`/`AGENT_ASSIGNED` only); or **player** (feature `player_withdrawal_cancel`, `domains/27` — `PLAYER_BALANCE_HELD`/`AGENT_ASSIGNED` only, reason `PLAYER_CANCELLED_SYSTEM`); or staff VERIFIED-UNPAID exit (§8.4). Emergency-policy cancellation before payout follows configured policy (Spec §21) but **never** touches FROZEN_FOR_REVIEW (§8.6).
- **Mechanics:** Flow 10. Reason handshake + version guard + §7 unpaid confirmation from PROCESSING; `CANCEL_PENDING` → provider release/refund → `PROVIDER_RELEASE_PENDING` → `CANCELLED` only on **proven** release/refund finality (Spec §16.13). DEBIT_AND_REFUND adapters without refund idempotency or refund status lookup have cancellation unavailable — withdrawals disabled for that adapter by default posture (Spec §26.9; exception governance is OPEN BUSINESS DECISION ODR/Spec §50.1.6).
- **Effects:** agent float unchanged; player hold restored; reason snapshot preserved; player creates a new request if they want to retry — the old withdrawal is never edited/reused (Spec §16.8, §16.2).
- **Events:** `withdrawal.cancel_pending` → `withdrawal.cancelled` (iframe status; agent card resolves).
- **Report/ranking:** cancellation classified by the snapshot's category/impact (player-caused ⇒ no penalty; Spec §16.12).


---

<a id="src048-s015"></a>

## SRC048-S015 — 6.6 `PROCESSING → PAYOUT_CLAIMED`

Original source lines 115–122. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.6 `PROCESSING → PAYOUT_CLAIMED`

- **Actor:** assigned agent, after sending money externally, entering the **mandatory** payout transaction reference (optional proof per tenant config later — toggle: `domains/28 §3` key `withdrawal_payout_proof_required`, with the amount threshold snapshotted on the withdrawal at creation per `domains/28 §5.2`).
- **Validation:** version guard; reference passes the unified registry insert (`EXTERNAL_REFERENCE_ALREADY_USED` on duplicate ⇒ rejection + fraud signal — a reused payout reference is a primary false-claim indicator, Spec §40.2).
- **Mechanics:** Flow 11. Single pure-DB commit; ProviderOperation `confirmWithdrawal` intent created.
- **From this commit:** normal cancellation and reassignment are prohibited; a stale previously-assigned agent cannot act; only provider finalization or the tightly controlled staff exception/recovery resolves it (Spec §16.6). Every cancel/redirect handler's CAS excludes this state — the lock is structural, not advisory.
- **Events:** `withdrawal.payout_claimed` (player still sees "Processing"; staff dashboards update).


---

<a id="src048-s016"></a>

## SRC048-S016 — 6.7 `PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → CONFIRMED | RECOVERY_PENDING`

Original source lines 123–130. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.7 `PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING → CONFIRMED | RECOVERY_PENDING`

- **Actor:** system (Flow 12).
- **SUCCESS:** exactly one `WITHDRAWAL_CREDIT` posts under the account lock (`ux_ledger_finality` backstop); player-held amount permanently finalized provider-side; `CONFIRMED` + `provider_finality_ref`. If the agent is RISK_FROZEN, the credit triggers PendingReversal evaluation in the same closure (`domains/06 §6`).
- **AMBIGUOUS:** `RECOVERY_PENDING` — protected regime: no auto-cancel, no auto-credit, **never** release the player hold; idempotent retries/status checks; ops alert; resolution only after provider-side verification (Spec §16.14, §39.17; runbook `operations/05`).
- **Events:** `withdrawal.confirmed` (agent float realtime update; iframe success) or recovery telemetry.
- **Report/ranking:** completion time/rate credited to the current assignee per §9.5 anchoring.


---

<a id="src048-s017"></a>

## SRC048-S017 — 6.8 Freeze and staff exits

Original source lines 131–134. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.8 Freeze and staff exits

See §8 — normative FROZEN_FOR_REVIEW section.


---

<a id="src048-s018"></a>

## SRC048-S018 — 7. The §16.16 unpaid-confirmation guard (PROCESSING cancel/redirect)

Original source lines 135–144. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. The §16.16 unpaid-confirmation guard (PROCESSING cancel/redirect)

*Source requirement: Spec §16.16. Normative UI + data rule.*

Before any destructive transition from PROCESSING selected by an ACTIVE/SUSPENDED assigned agent, the UI must display verbatim-equivalent copy:

> Have you already sent money for this withdrawal? If yes, do not cancel or redirect. Enter the payout transaction reference instead.

Proceeding requires explicit confirmation that no payout was sent; the confirmation is snapshotted as `agent_confirmed_unpaid = true` on the request and in the reason snapshot. This is **evidence, not proof** — it does not eliminate double-payout risk; it creates an audit fact for later dispute/fraud analysis. The backend rejects PROCESSING cancel/redirect submissions lacking the confirmation flag (`DUAL_APPROVAL_REQUIRED` is *not* the right error here; it is a validation error `UNPAID_CONFIRMATION_REQUIRED`, catalogued in `api/09`). Frontend spec: `frontend/02`.


---

<a id="src048-s019"></a>

## SRC048-S019 — 8. FROZEN_FOR_REVIEW — normative regime

Original source lines 145–148. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. FROZEN_FOR_REVIEW — normative regime

*Source requirement: Spec §16.15, §3.6, §21, §39.21, §46.5.13, §49.24–49.25. Operations companion: `operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md`.*


---

<a id="src048-s020"></a>

## SRC048-S020 — 8.1 Entry

Original source lines 149–174. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.1 Entry

```text
PROCESSING + assigned agent → BLOCKED or RISK_FROZEN   ⇒ FROZEN_FOR_REVIEW  (automatic,
                                                          system-authored, audited)
PROCESSING + permissioned staff manual freeze          ⇒ FROZEN_FOR_REVIEW  (single
                                                          withdrawal, audited)
```

**Freeze-cause registry (normative closed list — this section is the only owner; consumers cite a value, never restate the list):**

| Cause | Triggered by |
|---|---|
| `AGENT_BLOCKED` | assigned agent → BLOCKED (disposition matrix, `domains/02 §3`) |
| `AGENT_RISK_FROZEN` | assigned agent → RISK_FROZEN (PendingReversal creation, `domains/06`) |
| `STAFF` | permissioned manual freeze (`withdrawals.freeze`) |
| `EMERGENCY` | cancellation-type emergency policy hitting a PROCESSING row (`domains/23 §3`) |
| `HOLD_HORIZON` | horizon scheduler, PROCESSING approaching `hold_expires_at` (§12) |
| `PROVIDER_HOLD_REVOKED` | authenticated `withdrawal_hold.revoked` event on a PROCESSING row (`domains/25 §5`) — CHG-0005 |

The cause is stored on the freeze state event and audit row; `qa/04` exercises every row. Any new cause = a row here first.

Mechanics: Flow 13 (per-withdrawal CAS on PROCESSING, fanned out from the lifecycle-change outbox). Only PROCESSING freezes: AGENT_ASSIGNED redirects safely instead (payout has not begun — Spec §39.22, §3.6 row), and PAYOUT_CLAIMED+ continues through system completion (§3.6 override: status changes never interrupt started provider operations). `frozen_at` is set for age escalation.

**Why this state exists:** the agent may already have sent external money before entering the reference. Redirect could double-pay the player; cancel could release the hold after payment. When paid-vs-unpaid cannot be proven, neither action is safe without human evidence review (Spec §49.24–49.25). A blocked agent must never cause a PROCESSING withdrawal to auto-redirect (Spec §3.6 closing rule).


---

<a id="src048-s021"></a>

## SRC048-S021 — 8.2 During freeze (all normative)

Original source lines 175–182. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.2 During freeze (all normative)

- Provider hold remains intact. No cancellation, no redirect, no expiry, no agent actions.
- Former-assignee submissions fail assignment/status guards (stale UI shows the card as locked/removed after refresh).
- Player sees generic `Processing` — never investigation detail.
- **Exempt from emergency mass-cancellation** (Spec §21): emergency tooling's cancel paths must exclude this status by allowlist; only the three exits resolve it.
- Health Center: frozen count + age histogram (`ix_withdrawal_frozen`); P2 alert on entry, escalating to P1 after tenant-configured age (Spec §16.15; thresholds in `operations/02`).


---

<a id="src048-s022"></a>

## SRC048-S022 — 8.3 Exit 1 — VERIFIED PAID

Original source lines 183–188. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.3 Exit 1 — VERIFIED PAID

Staff verifies the agent actually paid (external statement, player confirmation, provider evidence). **Dual control mandatory** (two distinct approvers on the exact payload — `dual_approval_requests`, `database/02 §5.13`), MFA re-auth, mandatory evidence refs + reason, immutable audit.

Mechanics: Flow 14 — staff records the payout reference *on behalf of the agent*; the registry must accept it (duplicate ⇒ the claim itself is suspect ⇒ remains frozen, fraud case); `FROZEN_FOR_REVIEW → PAYOUT_CLAIMED → PROVIDER_CONFIRM_PENDING`; provider finalizes; exactly one `WITHDRAWAL_CREDIT`. RISK_FROZEN agent ⇒ credit enters PendingReversal evaluation (`domains/06`). `resolved_by_staff = true`.


---

<a id="src048-s023"></a>

## SRC048-S023 — 8.4 Exit 2 — VERIFIED UNPAID → REDIRECT

Original source lines 189–192. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.4 Exit 2 — VERIFIED UNPAID → REDIRECT

Staff verifies money was **not** sent. Dual control mandatory. Mechanics: Flow 15 — protected system reason `AGENT_UNAVAILABLE_SYSTEM` (action locked REDIRECT), version++, all prior assignees excluded, new assignee's performance timer starts at the new assignment timestamp. This is the **only** path from FROZEN_FOR_REVIEW into redirect (invariant Spec §46.5.13); routing exhaustion here converts to Exit-3 cancellation, not a bounce-back.


---

<a id="src048-s024"></a>

## SRC048-S024 — 8.5 Exit 3 — VERIFIED UNPAID → CANCEL

Original source lines 193–196. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.5 Exit 3 — VERIFIED UNPAID → CANCEL

Staff verifies unpaid and chooses final cancellation. Dual control mandatory. Mechanics: Flow 16 — `CANCEL_PENDING → PROVIDER_RELEASE_PENDING → CANCELLED`; player hold/refund must reach proven finality before terminal cancellation.


---

<a id="src048-s025"></a>

## SRC048-S025 — 8.6 No fourth exit

Original source lines 197–200. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.6 No fourth exit

Inconclusive cases remain frozen and escalate (P1 aging). There is no timeout-to-cancel, no timeout-to-redirect, no emergency override. The commercial default posture for *disputed* claims (agent insists paid, evidence inconclusive) is OPEN BUSINESS DECISION (ODR/Spec §50.1.2) — technically the case simply stays frozen until evidence resolves it.


---

<a id="src048-s026"></a>

## SRC048-S026 — 8.7 Wrong-verdict risk

Original source lines 201–204. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 8.7 Wrong-verdict risk

A wrong UNPAID verdict double-pays the player (agent paid + redirect/refund). Controls: dual approval on exact payload; mandatory evidence; registry check on any later surfaced reference (the agent's real payout reference, if it appears, collides in the registry and opens a fraud case with the audit trail identifying the approving staff — Spec §22.3 staff-risk signals). A wrong PAID verdict credits float for unpaid work: mitigated by evidence requirements, per-staff resolve-usage fraud analytics, and reconciliation of provider finality vs claims.


---

<a id="src048-s027"></a>

## SRC048-S027 — 9. Cross-cutting rules

Original source lines 205–206. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Cross-cutting rules


---

<a id="src048-s028"></a>

## SRC048-S028 — 9.1 Payout destination immutability

Original source lines 207–209. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 9.1 Payout destination immutability
The destination snapshot is written before routing and never edited. Wrong destination ⇒ CANCEL-type reason ⇒ new request by the player (Spec §16.2, §40.3). Only the assigned agent and permissioned support/risk staff see the unmasked destination; all other surfaces render the masked form (PII vault, `database/02 §3.10`).


---

<a id="src048-s029"></a>

## SRC048-S029 — 9.2 Name/account matching

Original source lines 210–212. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 9.2 Name/account matching
Where the tenant enforces holder matching and the data exists, the agent identifies `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT` (protected, CANCEL-locked, default no penalty). The platform never pretends automated verification exists where the payment rail exposes no name data (Spec §16.3); what evidence the agent uses where rails expose nothing is OPEN BUSINESS DECISION (ODR/Spec §50.11).


---

<a id="src048-s030"></a>

## SRC048-S030 — 9.3 Double-payout prevention (defense stack)

Original source lines 213–222. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 9.3 Double-payout prevention (defense stack)
1. One unrevoked assignment (DB partial unique index).
2. Pairwise-distinct assignees (DB unique).
3. Assignment-version guard on every agent action.
4. PAYOUT_CLAIMED structural lock (CAS exclusion in every cancel/redirect handler).
5. Payout-reference registry uniqueness.
6. FROZEN_FOR_REVIEW for unprovable in-flight cases.
7. §7 unpaid confirmation as audit evidence.
8. Reconciliation: exactly one WITHDRAWAL_CREDIT per CONFIRMED, exactly one release/refund per CANCELLED (Spec §34.3).


---

<a id="src048-s031"></a>

## SRC048-S031 — 9.4 Float relationship

Original source lines 223–225. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 9.4 Float relationship
No reservation, no AVAILABLE participation, and no normal ledger effect until Flow 12 SUCCESS. Flow 24 is the separately governed `WITHDRAWAL_EXCEPTION_CREDIT` exception described in §4 and `backend/04 §29A`; it cannot be triggered merely by an agent claiming payout. Pending withdrawals never increase AVAILABLE (Spec §46.2). Liquidity risk is intentionally managed operationally: per-agent/method withdrawal maxima, capacity, Busy/Offline, cancellation metrics, ranking, fraud signals, emergency controls (Spec §16.4, §40.5 — locked decision; do not add a liquidity balance).


---

<a id="src048-s032"></a>

## SRC048-S032 — 9.5 Performance attribution anchors

Original source lines 226–231. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 9.5 Performance attribution anchors
- Assignment → redirect/freeze/terminal: attributed to that assignee.
- Freeze entry ends the old assignee's attributed time; frozen time is request-level operations time only.
- Any later assignee gets a fresh assignment-anchored timer.
- Classification always reads `withdrawal_reason_snapshots` (never current config — Spec §16.17.11); player-caused and provider/external categories don't penalize agents (Spec §16.12); cherry-picking is detected analytically without rewriting history (`domains/11 §9`).


---

<a id="src048-s033"></a>

## SRC048-S033 — 10. Authorization

Original source lines 232–235. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Authorization

Agent actions: portal auth + assignee binding + version guard; no extra permission strings (being the assignee is the grant). Staff: `withdrawals.view*`, `withdrawals.cancel`, `withdrawals.reassign` (dangerous class: cancellation/reassignment administration — Spec §5.6), manual freeze permission, and the dual-controlled exit actions (Flows 14–16) requiring MFA + recorded dual approval. Post-payout exception resolution is a dangerous permission (Spec §5.6). Full catalog: `security/03`.


---

<a id="src048-s034"></a>

## SRC048-S034 — 11. Errors (catalog refs → `api/09`)

Original source lines 236–239. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Errors (catalog refs → `api/09`)

`INVALID_STATE_TRANSITION`, `STALE_ASSIGNMENT_VERSION`, `REASON_CONFIGURATION_CHANGED` (409), `UNPAID_CONFIRMATION_REQUIRED`, `EXTERNAL_REFERENCE_ALREADY_USED`, `ROUTING_EXHAUSTED` (system reason surfaced as cancellation cause, not an API error), `DUAL_APPROVAL_REQUIRED`, `MFA_REAUTH_REQUIRED`, `PROVIDER_AMBIGUOUS`, `PROVIDER_UNAVAILABLE`.


---

<a id="src048-s035"></a>

## SRC048-S035 — 12. Concurrency & idempotency

Original source lines 240–243. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Concurrency & idempotency

All arbitration is CAS + version + DB uniqueness per `backend/04 §30.1–30.2`. Named races and their single-winner outcomes: redirect vs payout claim (version+CAS — claim under old version rejected after redirect commits; redirect rejected once PAYOUT_CLAIMED committed); duplicate claim submissions (registry + CAS); duplicate provider confirm callbacks (inbox + ledger uniqueness); cancel racing provider finalization (CAS exclusion once PAYOUT_CLAIMED; before that, CANCEL_PENDING CAS wins or loses atomically); freeze racing claim (whichever CAS commits first; a claim that wins proceeds to §6.7 under the §3.6 system-override rule — provider completion is never interrupted by agent status).


---

<a id="src048-s036"></a>

## SRC048-S036 — 13. Audit & observability

Original source lines 244–247. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Audit & observability

Every transition: `transaction_state_events` + `audit_events` in-commit; correlation ID end-to-end. Metrics: state dwell-time histograms (esp. PROCESSING, FROZEN, RECOVERY_PENDING), redirect count distribution, exhaustion rate, claim-rejection (stale/duplicate-ref) counts, staff-exit counts by type, hold-release finality latency. Alerts: frozen entry P2→P1 aging; RECOVERY_PENDING count/age; release-finality overdue; no-candidate routing spikes.


---

<a id="src048-s037"></a>

## SRC048-S037 — 14. Edge cases (spec-anchored)

Original source lines 248–251. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Edge cases (spec-anchored)

§39.11 wrong account ⇒ CANCEL reason pipeline · §39.12 name mismatch ⇒ protected CANCEL · §39.13 agent unable ⇒ REDIRECT reason pipeline · §39.14 exhaustion ⇒ ROUTING_EXHAUSTED cancel · §39.15 stale agent after redirect ⇒ version rejection · §39.16 cancel after payout ⇒ prohibited · §39.17 confirm timeout after payout ⇒ RECOVERY_PENDING, hold untouched · §39.21 blocked during PROCESSING ⇒ freeze · §39.22 blocked at AGENT_ASSIGNED ⇒ system redirect · §39.24 reason changed mid-action ⇒ 409 handshake. Additional: player parent-page reload mid-flow ⇒ server-side state resumes (`domains/18`); multi-device agent ⇒ realtime + CAS make stale buttons harmless (`frontend/06`).


---

<a id="src048-s038"></a>

## SRC048-S038 — 15. Failure modes

Original source lines 252–255. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Failure modes

Provider release/confirm outage ⇒ the pending/recovery states absorb it; nothing terminalizes without finality. Redis/presence outage ⇒ existing assignments unaffected; new routing fails closed (Spec §39.20). Outbox lag ⇒ UI staleness only; Manual Refresh reconciles (Spec §11A); financial guards unaffected. Notification failures never alter state (Spec §11A.7).


---

<a id="src048-s039"></a>

## SRC048-S039 — 16. Tests (binding)

Original source lines 256–259. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Tests (binding)

`qa/04`: every legal transition + every illegal from→to pair rejected — including the EXCEPTION family and the P1-011 hold-disposition branches (Exit B with LIVE ⇒ release-to-finality precedes terminal). `qa/06`: the §12 race set. `qa/05`: exactly-one-credit and exactly-one-release properties. Scenario suite: full §14 edge-case list; freeze lifecycle with all three exits incl. dual-approval enforcement (single approver rejected; same-user second approval rejected; payload-hash mismatch rejected); emergency-cancel exclusion of frozen rows. E2E (`qa/10`): happy path, redirect chain to exhaustion, freeze→VERIFIED PAID.


---

<a id="src048-s040"></a>

## SRC048-S040 — 17. Acceptance criteria

Original source lines 260–263. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Acceptance criteria

All §5 transitions implemented via the referenced flows; state-event stream matches the diagram under the legality detector; all §9.3 defense layers present and individually tested; FROZEN rows untouchable by every cancel/redirect/emergency path except Flows 14–16; Spec §46.5.5–7 and §46.5.13 invariants demonstrably enforced.


---

<a id="src048-s041"></a>

## SRC048-S041 — 18. Open decisions

Original source lines 264–267. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Open decisions

ODR refs: payout-destination default source (§50.4); disputed-claim commercial posture (§50.1.2); redirect handover visibility (§50.1.5); DEBIT_AND_REFUND no-cancellation exception governance (§50.1.6); name-match evidence definition (§50.11).


---

<a id="src048-s042"></a>

## SRC048-S042 — 19. Dependencies

Original source lines 268–271. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 19. Dependencies

`backend/04` Flows 7–16; `database/02 §5.7–5.8, §5.13`; `database/03` (registry, ledger); `domains/11` (reasons); `domains/12` (candidates); `domains/19` (withdrawal_mode gating); `domains/06` (RISK_FROZEN credits); `operations/05`, `operations/09`.


---

<a id="src048-s043"></a>

## SRC048-S043 — 20. Implementation notes

Original source lines 272–278. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 20. Implementation notes

Implement one `WithdrawalTransitionService` with a declarative transition table mirroring §5 (state pair → guard set → flow binding) so the legality detector and the code share one source; hand-rolled per-endpoint transitions are rejected in review (`implementation/04`). Frontend receives `status + assignment_version + resource_version` on every payload and includes them on every action (`frontend/08`).


---


---

<a id="src048-s044"></a>

## SRC048-S044 — 12A. Hold horizon & post-payout exception (external audit P0-004 — accepted corrections)

Original source lines 279–288. Mapping: document-level fallback. Review queue: E4.06, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E7.10, E9.04, E10.05, E12.01, E15.03, U1.05, U7.01, U7.02, U7.03, U7.04, U7.05, U7.06, U9.05, U14.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12A. Hold horizon & post-payout exception (external audit P0-004 — accepted corrections)

**Hold horizon (INV-016).** `hold_expires_at` is snapshotted at PLAYER_BALANCE_HELD from the integration's `hold_lifetime_seconds` capability (`domains/19 §5`). Routing and redirect refuse candidates when remaining horizon < `tenant_min_hold_headroom` (tenant setting, default = agent-processing SLA). The horizon scheduler (`backend/06` CONTINUOUS class): withdrawals in PLAYER_BALANCE_HELD/AGENT_ASSIGNED approaching horizon ⇒ system cancel-with-release while the hold is provably live; PROCESSING approaching horizon ⇒ FROZEN_FOR_REVIEW (cause HOLD_HORIZON). Renewal used where `hold_renewal_supported`.

**Post-payout definitive failure (Flow 24 — mechanics owned by `backend/04 §29A`; narrative here).** Entry records `hold_disposition ∈ {LAPSED_OR_NOT_FOUND, LIVE_CONFIRM_REJECTED}`; exits branch on it (live holds are released-to-finality before UNPAID terminal, re-confirmed before any CREDIT_AGENT write-off — P1-011). All mechanics — entry evidence, both exits, the exception credit type (`WITHDRAWAL_EXCEPTION_CREDIT`, never `ADJUSTMENT_CREDIT` — R2-007), locks, CAS, and crash points — are owned by `backend/04 §29A`. Domain facts that remain here: exits are dual + MFA + evidence under `withdrawals.resolve_post_payout_exception` (same regime as the FROZEN exits); cancel/redirect remain impossible; the payout registry row stands; loss ownership is DEC-003 (ties to D-50.1.1); player recourse is a risk-process fact; EXCEPTION_REVIEW age is a P1 gauge; E2E journey in `qa/10`.

**Withdrawal inactivity (P1-003 — scheduled with the P1 batch; interim rule):** `withdrawals.reassign` = staff redirect from **AGENT_ASSIGNED only** (system reason `AGENT_UNAVAILABLE_SYSTEM`); from PROCESSING, staff action is freeze (Flow 13). Tenant SLAs `withdrawal_accept_sla`/`withdrawal_processing_sla` to be specified per DEC-005.


**Provider-initiated hold revocation (CHG-0005):** dispositions by state for `withdrawal_hold.revoked` events are owned by `domains/25 §5` (cancel-with-event-as-finality before PROCESSING; freeze cause `PROVIDER_HOLD_REVOKED` at PROCESSING; Flow 24 with `hold_disposition = LAPSED_OR_NOT_FOUND` at PAYOUT_CLAIMED+).
