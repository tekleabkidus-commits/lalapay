---
doc_id: domains/27
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005 (gap batch B7)
---

# DOMAINS 27 — PLAYER-INITIATED WITHDRAWAL CANCEL
## Feature `player_withdrawal_cancel`: letting a player release their own held balance before any payout can have begun

**Classification:** NORMATIVE. Normative owner of the player-cancel business rules, the legality window, and the player-side abuse controls. Mechanics: `backend/04` Flow 10 (verbatim reuse — no new flow). State-machine entry: `domains/10 §5/§6.5` (the transition is added there by this batch). Reason: `domains/11 §7` (protected `PLAYER_CANCELLED_SYSTEM`). Toggle: `domains/28 §3` key `player_withdrawal_cancel`. Iframe surface: `api/06`.
**Source requirements:** Spec §16.2/§16.8 (cancel ⇒ new request; old request never edited), §16.13 (hold restored before terminal), §20.1 (player-side abuse controls), §28 (session authority); `spec/ERRATA-V4.4.md` entry 8 (addition — Spec §16 has no player-initiated cancel).

---

## 1. Purpose

Today a player who changes their mind has no button: their balance stays held until an agent acts or an SLA fires. Before any payout can have begun, cancelling is safe (the provider hold is released to proven finality, no agent has moved money) and it shortens hold dwell — the single largest source of player complaints in agent networks.

## 2. Scope / Non-goals

In scope: legality window, actor/authentication, mechanics reuse, races, abuse controls, projections, toggle semantics. Not in scope: cancellation after `PROCESSING` (never — the agent may have paid; `domains/10 §7–§8`), cancel-by-staff/agent (existing), player dispute UI (excluded, Spec §41).

## 3. Legality window (normative)

```text
Allowed:  PLAYER_BALANCE_HELD (no agent yet) · AGENT_ASSIGNED (agent has not started processing)
Never:    PROCESSING · FROZEN_FOR_REVIEW · PAYOUT_CLAIMED+ · EXCEPTION_* · CANCEL_PENDING+ · terminal states
```

The gate is the CAS predicate `status IN ('PLAYER_BALANCE_HELD','AGENT_ASSIGNED')` inside Flow 10's Phase A; a cancel that loses the race to the agent's "start processing" (`AGENT_ASSIGNED → PROCESSING`) receives `INVALID_STATE_TRANSITION` and the player sees "your withdrawal is being processed". No `assignment_version` is required from the player (players never see versions); the CAS on status is sufficient because every later state is excluded.

## 4. Mechanics (Flow 10, verbatim)

Actor: **player**, authenticated by the checkout session token (`domains/18 §2`; the session must be the one that created the withdrawal — credential lineage, `api/02 §5`). Reason: protected system reason `PLAYER_CANCELLED_SYSTEM` (action locked `CANCEL`, category `PLAYER_DETAILS`, `performance_impact NONE`, selectable only through this feature — `domains/11 §7`). Phase A writes the reason snapshot with `actor_type = PLAYER`, revokes the current assignment (`revoke_cause = PLAYER_CANCELLED`), creates the release/refund `ProviderOperation`, and moves `CANCEL_PENDING`; Phase B/C proceed to `PROVIDER_RELEASE_PENDING → CANCELLED` only on **proven** release/refund finality (Spec §16.13; `DEBIT_AND_REFUND` adapters without refund capability keep cancellation unavailable — the feature is then effectively OFF for that integration, `domains/28 §5.5`). Agent float untouched; the payout destination snapshot and registry are untouched; the player creates a new request to retry (Spec §16.2).

## 5. Races (normative single-winner outcomes; `qa/06` rows)

| Race | Outcome |
|---|---|
| R30 player cancel vs agent "start processing" | CAS on status; whichever commits first; the loser gets `INVALID_STATE_TRANSITION` (agent) / "being processed" (player) |
| R31 player cancel vs routing assignment (PLAYER_BALANCE_HELD → AGENT_ASSIGNED) | both legal for cancel; CAS decides; an assignment that lands after `CANCEL_PENDING` is impossible (status excluded) — the routing job no-ops |
| R32 player cancel vs redirect | cancel wins only at `AGENT_ASSIGNED`; the redirect closure sees `CANCEL_PENDING` and no-ops; no bounce |
| R33 player cancel vs hold-horizon scheduler cancel | same pipeline, same reason family; CAS makes one the cause; the other no-ops |
| R34 duplicate cancel taps / replay | idempotency key (session scope) + CAS |
| Player cancel vs emergency mass-cancel | both legal in the same window; CAS; cause recorded per winner |

## 6. Abuse controls (Spec §20.1)

- `player_withdrawal_cancels_per_day` (tenant-local calendar day, `domains/24 §4/§7`; interim default 3) — excess ⇒ `LIMIT_EXCEEDED` with player-safe copy; the balance remains held under the normal machinery.
- Velocity fraud signal: cancel-after-assignment rate per player and per player↔agent pair (an agent being repeatedly "cancelled on" may indicate the player probing agents — `domains/15` signal set, flag-only).
- Never an agent-performance input (`domains/14 §3.1` — the snapshot category `PLAYER_DETAILS` with impact NONE already excludes it); the agent's completion timer is anchored per `domains/10 §9.5` (cancel ends attribution).

## 7. Surfaces

- **Iframe API** (`api/06 §3`): `POST /checkout/v1/withdrawals/cancel` — session bearer; mandatory idempotency key; `resource_version` carried per `api/01 §4`; responses: 202-style pending (cancellation in progress), `INVALID_STATE_TRANSITION`, `LIMIT_EXCEEDED`, `FEATURE_DISABLED`, `SESSION_INVALID`.
- **Iframe UX** (`frontend/05` NORMATIVE lines): the button renders only while the projection is `PROCESSING`-with-substate `awaiting_agent`/`assigned` (the projection gains an explicit `cancellable: true|false` field so the UI never infers legality); a confirmation step states "your balance will be released back to your account"; after cancel the player sees the pending→cancelled sequence with the `player_cancelled` copy key.
- **Agent portal** (`frontend/02`): the card disappears via the `withdrawal.cancelled` event; no penalty badge.
- **Provider surfaces**: `withdrawal.cancelled` webhook and status carry `cancel_origin: PLAYER | AGENT | STAFF | SYSTEM` (additive envelope field, `api/07 §7`, OpenAPI).

## 8. Toggle semantics (`domains/28 §5`)

Boundary enableable; SaaS default **ON** (player-protective, moves no float); no agent allowance. OFF ⇒ endpoint answers `FEATURE_DISABLED` and the projection carries `cancellable: false`; cancels already in `CANCEL_PENDING`/`PROVIDER_RELEASE_PENDING` complete. Effectively OFF when the integration cannot release/refund (dependency rule).

## 9. Authorization / Errors / Audit

Player: session-scoped only. Errors: as §7. Audit: state event + audit row (`actor_type PLAYER`, session ref, IP) in-commit; reason snapshot links the cause; `cancel_origin` on the terminal event.

## 10. Adversarial

| Attack | Layers |
|---|---|
| Cancel racing a real payout | (1) legality window excludes PROCESSING+ structurally; (2) CAS in Flow 10; (3) FROZEN/PAYOUT_CLAIMED allow-list untouched |
| Replay / forged session | (1) idempotency claim-first; (2) session token hashing + lineage; (3) CAS |
| Cancel storms to grief agents | (1) daily cap; (2) velocity signal; (3) not a performance input |
| Cancel at the hold horizon to race a release | (1) same pipeline; (2) one proven finality per cancelled withdrawal (conservation suite) |

## 11. Tests / acceptance criteria

`qa/04`: window matrix (every state × cancel). `qa/06`: R30–R34. `qa/05`: exactly-one release/refund per CANCELLED unchanged. `qa/10`: iframe E2E incl. loser-of-race copy. Toggle matrix per `domains/28 §9`. Acceptance: no path cancels from PROCESSING+ via this feature (fuzz); `cancellable` field in the projection contract; `cancel_origin` on every cancelled event.

## 12. Open decisions

`DEC-019` — SaaS default ON and the per-day cap default (interim 3). Whether the player may cancel a *redirected* withdrawal already routed several times (interim: yes, while AGENT_ASSIGNED).

## 13. Dependencies

`backend/04` Flow 10, `domains/10/11/12/14/15/18/24/28`, `api/06/07/09`, `frontend/02/05`, `qa/04/05/06/10`, `spec/ERRATA-V4.4.md` entry 8.
