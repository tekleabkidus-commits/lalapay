# Source guide — domains/24

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md](../baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md). SHA-256: `32aeba72c8e4d7cd68e6279c5ec302dab71586a02d7ecc97e6f99e7ef8396a24`.

Primary planning allocation: [E3](../../engineering/E03/README.md). Consuming work packages: [E1.03](../../engineering/E01/E1.03/README.md), [E3.08](../../engineering/E03/E3.08/README.md), [E6.02](../../engineering/E06/E6.02/README.md), [E6.05](../../engineering/E06/E6.05/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E7.04](../../engineering/E07/E7.04/README.md), [E7.05](../../engineering/E07/E7.05/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E9.04](../../engineering/E09/E9.04/README.md), [E10.03](../../engineering/E10/E10.03/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U6.01](../../ui/U06/U6.01/README.md), [U6.02](../../ui/U06/U6.02/README.md), [U6.03](../../ui/U06/U6.03/README.md), [U6.04](../../ui/U06/U6.04/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U10.02](../../ui/U10/U10.02/README.md), [U15.03](../../ui/U15/U15.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC062-S001: Document preamble and metadata](#src062-s001)
- [SRC062-S002: DOMAINS 24 — LIMITS, CAPS, AND TIME WINDOWS](#src062-s002)
- [SRC062-S003: One owner for every limit: resolution order, window boundaries, what counts and when, and how caps are serialized](#src062-s003)
- [SRC062-S004: 1. Purpose](#src062-s004)
- [SRC062-S005: 2. Scope / Non-goals](#src062-s005)
- [SRC062-S006: 3. Limit catalog and resolution (Spec §20)](#src062-s006)
- [SRC062-S007: 4. Window boundary rule (normative — `DEC-017`, interim default in force)](#src062-s007)
- [SRC062-S008: 4.1 The rule](#src062-s008)
- [SRC062-S009: 4.2 DST and timezone edits](#src062-s009)
- [SRC062-S010: 4.3 `cap_day` is snapshotted **on the consumption row** (schema addition; corrected by RV-004)](#src062-s010)
- [SRC062-S011: 5. What counts, and when (normative consumption/release table)](#src062-s011)
- [SRC062-S012: 5.1 Per-key decision and date basis (normative)](#src062-s012)
- [SRC062-S013: 5.2 Confirmation examples and refused changes](#src062-s013)
- [SRC062-S014: 6. Serialization (normative)](#src062-s014)
- [SRC062-S015: 7. Player-side caps (Spec §20.1)](#src062-s015)
- [SRC062-S016: 8. Limit changes](#src062-s016)
- [SRC062-S017: 9. Errors](#src062-s017)
- [SRC062-S018: 10. Observability](#src062-s018)
- [SRC062-S019: 11. Edge cases](#src062-s019)
- [SRC062-S020: 12. Tests / acceptance criteria](#src062-s020)
- [SRC062-S021: 13. Open decisions](#src062-s021)
- [SRC062-S022: 14. Dependencies](#src062-s022)

<a id="src062-s001"></a>

## SRC062-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/24
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.0
---


---

<a id="src062-s002"></a>

## SRC062-S002 — DOMAINS 24 — LIMITS, CAPS, AND TIME WINDOWS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 24 — LIMITS, CAPS, AND TIME WINDOWS

---

<a id="src062-s003"></a>

## SRC062-S003 — One owner for every limit: resolution order, window boundaries, what counts and when, and how caps are serialized

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## One owner for every limit: resolution order, window boundaries, what counts and when, and how caps are serialized

**Classification:** NORMATIVE. Normative owner of: the limit catalog semantics (§3), the **window boundary rule** (§4 — the day-boundary decision `DEC-017`), the consumption/release table (§5), cap serialization (§6), and player-side caps (§7). Physical columns: `database/06 §5` (`agent_limit_overrides`), `database/02 §6` (`tenant_settings`), plus the `cap_day` column this document introduces (§4.3). Enforcement points remain in the flows that cite this document (`backend/04` Flows 1, 4, 5, 8; `domains/07 §5.1`; `domains/09 §5.3`; `domains/12 §3–4`).
**Source requirements:** Spec §20 (limit levels and list), §20.1 (player-side controls), §2.6 (existing transactions preserve history), §37.10 (DB time authority), §39.10; audit finding "day boundary undefined" (gap batch A2).

---


---

<a id="src062-s004"></a>

## SRC062-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Every cap in the library was enforced somewhere but defined nowhere: nothing said whether "daily" means a calendar day or a rolling 24 hours, in which timezone, at which moment a request consumes a cap, or when it gives it back. A cap whose boundary is undefined is gameable across the boundary and untestable. This document fixes all of it in one place.


---

<a id="src062-s005"></a>

## SRC062-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: the limit catalog and its resolution; window semantics; consumption/release; serialization; player caps; resolve-on-behalf caps; limit-change semantics. Not in scope: the AVAILABLE-float check (`backend/04 §6` — a balance rule, not a cap), `max_reassignments`/expiry/SLA snapshots (owned by their flows), method min/max *as request-creation validation* (owned by `domains/07 §5.1`/`domains/10 §6.1`; the values resolve through §3 here).


---

<a id="src062-s006"></a>

## SRC062-S006 — 3. Limit catalog and resolution (Spec §20)

Original source lines 26–43. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Limit catalog and resolution (Spec §20)

Resolution order for every key: **Agent override → Tenant setting → SaaS default** (first present wins; `agent_limit_overrides.limit_key` is the closed catalog, `database/06 §5`). Keys, each with an optional `payment_method_id` variant:

| `limit_key` | Kind | Applies to |
|---|---|---|
| `deposit_min`, `deposit_max` | amount bound | request creation (method-specific variants override method-agnostic) |
| `withdrawal_min`, `withdrawal_max` | amount bound | request creation; `withdrawal_max` per agent is the liquidity lever (`domains/10 §9.4`) |
| `deposit_daily_amount`, `withdrawal_daily_amount` | daily sum | agent |
| `daily_transaction_count` | daily count | agent (deposits + withdrawals assigned) |
| `max_concurrent_requests` | live count | agent (open deposit + withdrawal assignments) |
| `unpaid_request_capacity` | live count | agent (deposits in AWAITING_PAYMENT) |
| `manual_deposit_max`, `manual_deposit_daily_amount`, `manual_deposit_daily_count` | bound / daily | agent (`domains/09 §5.3`) |
| `resolve_on_behalf_max`, `resolve_on_behalf_daily_amount` | bound / daily | tenant + staff user (D-50.1.3 mechanism) |
| Player-side (§7): `player_max_concurrent_unpaid_deposits`, `player_unpaid_deposits_per_hour`, `player_unpaid_deposits_per_day`, `player_max_concurrent_withdrawals`, `player_withdrawal_cancels_per_day` (daily count, `domains/27 §6`), `player_velocity_*` | live / daily / rolling | player (tenant-level only) |

Resolution happens **inside the deciding transaction** (under the locks of §6), never from a cached effective-limit object; the resolved values used for a decision are written to the audit row of the decision (which level supplied each value).


---

<a id="src062-s007"></a>

## SRC062-S007 — 4. Window boundary rule (normative — `DEC-017`, interim default in force)

Original source lines 44–45. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Window boundary rule (normative — `DEC-017`, interim default in force)


---

<a id="src062-s008"></a>

## SRC062-S008 — 4.1 The rule

Original source lines 46–58. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.1 The rule

```text
DAILY windows   = the calendar day in the TENANT's configured timezone
                  as effective for the consumption event in tenant_settings_history.
                  cap_day derives from the DB event_at sampled AFTER locks/admission,
                  not transaction-start now() or the request's creation timestamp.
HOURLY windows  = rolling 60 minutes ending the deciding event_at.
"VELOCITY"      = rolling windows as configured (seconds), never calendar-aligned.
```

Rationale: caps bound the tenant's working day. A UTC boundary resets an Ethiopian tenant's cap at 03:00 local time rather than local midnight; a UTC day still lasts 24 hours. Financial **timestamps** stay UTC and DB-authoritative (`database/01 §10` is unchanged for timestamps); this section is the one place where the tenant timezone is *decision-relevant* rather than rendering-only, and `database/01 §10` is amended by reference to say so (see `LIBRARY-ADDENDA`).


---

<a id="src062-s009"></a>

## SRC062-S009 — 4.2 DST and timezone edits

Original source lines 59–64. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.2 DST and timezone edits

- A local calendar day is one window even when it has 23 or 25 hours (DST transitions). No window is ever split or doubled; `cap_day` is simply the local date.
- A tenant timezone change is scheduled no earlier than the next old-timezone midnight. Before activation, persist and validate contiguous UTC reporting windows from effective `tenant_settings_history`; no overlap, duplicate day label or omitted interval is allowed. A transition requiring an ambiguous/duplicate day label is refused with validation guidance; it must be rescheduled with a reviewed boundary plan. Old windows retain their timezone/version/from/to forever.
- A timezone edit itself never replenishes daily headroom. Carry consumption still belonging to the open old-zone cap window into the transition evaluation until that window ends; enforce both the inherited bound and the new-zone window where they overlap, using the stricter remaining headroom. This conservative transition prevents switching zones to obtain another allowance. No historical consumption row is moved, split or rewritten. A repeated timezone edit while transition protection is active is rejected. Test both eastward and westward changes; a reset occurs only at the stored applicable window end, never simply when a setting changes.


---

<a id="src062-s010"></a>

## SRC062-S010 — 4.3 `cap_day` is snapshotted **on the consumption row** (schema addition; corrected by RV-004)

Original source lines 65–68. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.3 `cap_day` is snapshotted **on the consumption row** (schema addition; corrected by RV-004)

`cap_day DATE NOT NULL` lives on the row created **at the consumption moment**, computed from its after-lock `event_at` and effective historical tenant window (persist settings version and UTC bounds alongside the day): `deposit_assignments.cap_day` (one per deposit — deposits assign exactly once), **each** `withdrawal_assignments` row's `cap_day` (a redirect's new assignment is a new consumption on its own day; the previous row keeps its day, which is how the never-released `daily_transaction_count` of two assignees on two days both persist), and `manual_deposits.cap_day` (Flow 5 Phase A is both creation and consumption). The upward confirmation delta of a customized deposit (§5) is its own consumption event: `deposit_customization_metadata.delta_cap_day DATE` records the confirmation statement's day, and the delta is checked against — and attributed to — **that** day's headroom. Request rows carry no `cap_day` (a request-level date cannot represent two assignees' days, and creation is not consumption). Daily sums/counts are computed from indexed consumption rows `(tenant_id, agent_id, cap_day)` (`database/10` R17–R19), so each boundary decision is captured once, immutable, and independent of later timezone edits — the same snapshot discipline as `expiry_at` and `max_reassignments`. Releases from the §5 table land on the `cap_day` of the consumption row they undo.


---

<a id="src062-s011"></a>

## SRC062-S011 — 5. What counts, and when (normative consumption/release table)

Original source lines 69–83. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. What counts, and when (normative consumption/release table)

| Limit | Consumes at | Amount basis | Released on | Kept on |
|---|---|---|---|---|
| `deposit_daily_amount` | AGENT_ASSIGNED (Flow 1, with the exposure; consumption row = the assignment, its `cap_day`) | requested R; **re-checked at confirmation** for the upward delta (Flow 4: `C − R` must fit the remaining headroom of the **confirmation statement's day**, else `CAP_EXCEEDED` — no provider call; the delta is attributed to that day via `delta_cap_day`, §4.3) | EXPIRED, PAYMENT_NOT_FOUND, FAILED_PROVIDER, NO_AGENT_AVAILABLE (never assigned) — released on the assignment's `cap_day` | Successful exact: R on assignment day; upward: R on assignment day + (C−R) on confirmation day; downward: C on assignment day |
| `withdrawal_daily_amount` | AGENT_ASSIGNED (Flow 8) and again for the **new** assignee on redirect (Flow 9) | amount | for the **previous** assignee on redirect; CANCELLED; HOLD_FAILED (never assigned); EXCEPTION_RESOLVED_UNPAID | CONFIRMED, EXCEPTION_RESOLVED_CREDIT_AGENT |
| `daily_transaction_count` | every assignment (deposit or withdrawal) | 1 | **never** (anti-gaming: a request that expires still counted toward the agent's day) | — |
| `max_concurrent_requests` | live count of open assignments | — | any terminal or revoked assignment | — |
| `unpaid_request_capacity` | live count of AWAITING_PAYMENT deposits | — | leaving AWAITING_PAYMENT | — |
| `manual_deposit_daily_amount` / `_count` | Flow 5 Phase A | amount / 1 | FAILED_PROVIDER (amount only; count kept) | CONFIRMED |
| `manual_deposit_max`, `deposit_min/max`, `withdrawal_min/max` | validation at creation/confirmation | amount | n/a | n/a |
| `resolve_on_behalf_*` | successful on-behalf confirmation execution Phase A (Flow 2–4 variants), not proposal/approval | C | never after execution; duplicate retries do not consume again | — |

Rules: amounts compare at currency scale (`backend/11`); "daily" sums include the request being decided; a cap check that fails **rejects** (`LIMIT_EXCEEDED` / `CAP_EXCEEDED` with the limit key and the safe bound) and never queues.


---

<a id="src062-s012"></a>

## SRC062-S012 — 5.1 Per-key decision and date basis (normative)

Original source lines 84–112. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.1 Per-key decision and date basis (normative)

Every configured `player_velocity_*` key must declare its seconds window and counted creation event; an undeclared suffix cannot be enabled. Amount bounds have no daily bucket. Failed validation consumes nothing.

| Key | Consumption / validation event | Date or window basis |
|---|---|---|
| `deposit_min` | Request creation only; downward received C may be below minimum | No daily window |
| `deposit_max` | Creation R; confirmation C maximum re-check | No daily window |
| `withdrawal_min`, `withdrawal_max` | Request creation; agent routing also checks resolved agent maximum | No daily window |
| `deposit_daily_amount` | Agent assignment R; additional positive C−R at accepted confirmation | Assignment day for R; confirmation day for positive delta |
| `withdrawal_daily_amount` | Each agent assignment; prior amount released on redirect | Each assignment's own stored day |
| `daily_transaction_count` | Every deposit/withdrawal assignment, including a new assignee on redirect | Each assignment day; count never released |
| `max_concurrent_requests` | Open assignment creation/revocation/terminal transition | Current live set under account lock, no date reset |
| `unpaid_request_capacity` | Entry/exit of AWAITING_PAYMENT | Current live set, no date reset |
| `manual_deposit_max` | Flow 5 Phase A validation | No daily window |
| `manual_deposit_daily_amount`, `manual_deposit_daily_count` | Flow 5 Phase A acceptance | Execution day, not later provider finality day |
| `resolve_on_behalf_max` | Executing approved on-behalf confirmation C | No daily window; revalidate at execution |
| `resolve_on_behalf_daily_amount` | Executing approved on-behalf confirmation C | Execution day for staff+tenant; approvals consume nothing |
| `player_max_concurrent_unpaid_deposits` | Player request creation; releases when request leaves unpaid set | Current live player set |
| `player_unpaid_deposits_per_hour` | Creation of an unpaid deposit request | Rolling `[event_at−60min,event_at]`; never release for expiry |
| `player_unpaid_deposits_per_day` | Creation of an unpaid deposit request | Creation day; never release for expiry |
| `player_max_concurrent_withdrawals` | Withdrawal request creation; releases at terminal | Current live player set |
| `player_withdrawal_cancels_per_day` | Accepted player cancel CAS to CANCEL_PENDING (Flow 10 Phase A) | Cancel-acceptance day; retries/later provider release consume no extra |
| `player_velocity_*` | Configured player request-creation event | Declared rolling seconds ending event_at; not agent assignment day |
| Transfer policy `min_amount` / `max_amount` (`domains/31`) | Validate a parent transfer before POSTED | Per-transfer bound, separate policy from payment/routing cap keys |
| Transfer policy `daily_amount_cap` / `daily_count_cap` (`domains/31`) | Successful transfer POSTED consumes amount/one for the sending parent | Stored transfer cap_day at after-lock posting event; failure consumes none; correction neither consumes again nor refunds the allowance |

Player creation/cancel and staff execution events persist their `event_at`, cap day where daily, effective settings version and window bounds in append-only `cap_consumptions` (`database/02 §5.20`) linked to the accepted source state/audit event. Agent assignment/manual/delta rows remain their cap source; never sum the two sources for one key. Queries must read these consumption records, not infer dates from later terminal events. Assignment and delta storage is §4.3. For all cap checks, acquire the admission gate before existing locks; sample decision time after serialization locks, so a transaction waiting over midnight does not use its earlier transaction-start date.


---

<a id="src062-s013"></a>

## SRC062-S013 — 5.2 Confirmation examples and refused changes

Original source lines 113–118. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 5.2 Confirmation examples and refused changes

An agent is assigned **2,000 birr Monday at 23:58**, and confirms **2,500 birr Tuesday at 00:03**. Monday retains 2,000; Tuesday consumes only the extra 500. If Tuesday has 600 headroom, accept the 500 delta, leaving 100. If it has 400, return `CAP_EXCEEDED` for `deposit_daily_amount` before creating a hold/provider intent or sending a provider call. The request remains PAYMENT_SUBMITTED with its original 2,000 exposure/consumption, zero Tuesday delta, and unchanged assignment. Other legitimate actions stay available; staff may resolve the real received amount under authorized rules, never falsely describe a lower payment just to bypass a cap. An unchanged retry is a new decision only while no successful confirmation exists; after successful acceptance, idempotency replays that result.

For **2,000 → 1,500** across midnight, release 500 against Monday's assignment consumption; Tuesday receives no negative consumption or extra allowance. The daily transaction count remains on Monday. A definitive provider failure releases both the still-counted original amount and any accepted upward delta on their respective stored days; counts remain. An ambiguous provider outcome retains both until authoritative finality. When assignment and confirmation occur on the same day, R plus delta equals C within the same bucket. Historical cap releases may update operational allowance history, but never silently alter a published financial statement revision.


---

<a id="src062-s014"></a>

## SRC062-S014 — 6. Serialization (normative)

Original source lines 119–125. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Serialization (normative)

- **Agent-level caps** are decided **under the agent's float-account row lock** (canonical position 2, `backend/04 §5`) in the same closure that creates the exposure/assignment/hold — no new lock: V1 has exactly one float account per agent, so the account lock is the agent's serialization point. Withdrawal assignment (Flow 8), which today takes no account lock, takes it **for the cap check only** when any agent-level daily/live cap is configured (it remains true that withdrawals never read or reserve float — the lock is held for cap arithmetic, and Flow 8's "no float math" statement is amended to "no float math; account lock held for cap serialization").
- **Player-level caps** are decided under `pg_advisory_xact_lock(hashtext(tenant_id || ':player:' || player_ref_id))` taken after the report-admission gate and before row locks in the creation transaction.
- **Staff on-behalf caps** acquire the stable tenant-wide on-behalf advisory gate and then the stable `(tenant_id, staff_user_id)` gate, after report admission and before row locks, in the registered operation-lock order. Both tenant aggregate and actor limits are serialized, including two different staff racing tenant headroom. Keys omit cap_day: sample event_at and derive its day only after locking, avoiding a pre-midnight key with a post-midnight decision. Retry a transaction only from the boundary, never acquire a newly derived earlier-position lock while holding row locks.
- Counts and sums are **queries under the lock** in V1 (indexed by `cap_day`); denormalized counter rows are an optional optimization with the same discipline as `database/03 §5.1` (maintained under the same lock, reconciliation-cross-checked), never Redis (`infrastructure/10 §3` "advisory only").


---

<a id="src062-s015"></a>

## SRC062-S015 — 7. Player-side caps (Spec §20.1)

Original source lines 126–129. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Player-side caps (Spec §20.1)

Tenant-level only; creation keys evaluate at actual request creation, not twice at session creation and consumption; the cancel key evaluates at accepted cancellation (§5.1). Session prechecks are advisory only. Violations return `LIMIT_EXCEEDED` with player-safe copy; they are **never** agent-performance inputs (Spec §20.1 last sentence — `domains/14 §3` already excludes abandoned requests). Velocity thresholds emit fraud signals (`domains/15`) in addition to rejecting.


---

<a id="src062-s016"></a>

## SRC062-S016 — 8. Limit changes

Original source lines 130–133. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Limit changes

Edits to tenant settings or agent overrides apply to **decisions made after the edit** (Spec §2.6): open windows are not recomputed, in-flight requests keep their consumed amounts, and a lowered cap can leave an agent "over" for the rest of the window (they simply receive no further assignments). All edits are audited with before/after and the resolution level (`settings.limits.edit`, `agents.limits.override` — dangerous, MFA).


---

<a id="src062-s017"></a>

## SRC062-S017 — 9. Errors

Original source lines 134–137. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Errors

`LIMIT_EXCEEDED` (bounds, live counts, player caps), `CAP_EXCEEDED` (daily amounts/counts, on-behalf) — both existing codes (`api/09 §3.2`); payloads name the `limit_key`, the resolved bound, the window kind, and the window end (`cap_day` end instant in UTC) so UIs can render "resets at 00:00 EAT".


---

<a id="src062-s018"></a>

## SRC062-S018 — 10. Observability

Original source lines 138–141. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Observability

Per tenant/agent: cap-rejection counters by key, headroom histograms at peak hour, "over after lowering" counts, boundary-adjacent activity (assignments in the last 10 minutes of the local day — gaming signal), timezone-change events.


---

<a id="src062-s019"></a>

## SRC062-S019 — 11. Edge cases

Original source lines 142–145. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Edge cases

Request created at 23:59:58 local and assigned at 00:00:03 ⇒ the **assignment** statement's `cap_day` governs (consumption moment), and the row stores it — the creation second is irrelevant. Redirect at midnight ⇒ previous assignee's release lands on the old day, new assignee's consumption on the new day (each in its own `cap_day`). Agent override present with `payment_method_id` and a method-agnostic tenant setting ⇒ the more specific key wins at the same level, then levels resolve. Two requests racing the last unit of headroom ⇒ account-lock serialization makes exactly one exceed (`qa/06` R18 generalizes to every daily key).


---

<a id="src062-s020"></a>

## SRC062-S020 — 12. Tests / acceptance criteria

Original source lines 146–149. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests / acceptance criteria

Boundary matrix per key: same-instant requests across a local midnight, DST-gap and DST-overlap days (one window each), timezone change (old windows untouched); consumption/release table row-by-row; serialization races (R18 extended to all agent keys; a new R29 for player caps); resolution-order fixtures (agent > tenant > SaaS; method-specific > agnostic). Acceptance: every key in §3 has a boundary test, a consumption/release test, and a race test; `cap_day` present on every consumption row (every assignment row, every manual deposit, `delta_cap_day` on every upward-customized confirmation); redirect across midnight leaves the old assignment's day intact while the new assignment consumes on its own day; no cap code path reads Redis.


---

<a id="src062-s021"></a>

## SRC062-S021 — 13. Open decisions

Original source lines 150–153. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Open decisions

`DEC-017` — the window rule (interim default: tenant-local calendar day; hourly/velocity rolling). Alternative the owner may choose: rolling 24 h for all "daily" keys (simpler to reason about, worse for staff who think in days). SaaS default values per key remain product config, not ODR.


---

<a id="src062-s022"></a>

## SRC062-S022 — 14. Dependencies

Original source lines 154–156. Mapping: document-level fallback. Review queue: E1.03, E3.08, E6.02, E6.05, E6.06, E7.04, E7.05, E8.02, E8.06, E8.07, E9.04, E10.03, U1.01, U1.02, U1.03, U1.04, U1.05, U6.01, U6.02, U6.03, U6.04, U6.05, U8.05, U9.01, U10.02, U15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Dependencies

`backend/04` Flows 1/4/5/8/9 (enforcement), `backend/11` (scale comparison), `database/02 §6` (settings), `database/06 §5` (overrides), `database/10 §4` (indexes R17–R19), `domains/07/09/10/12/14/15`, `api/06/09`.
