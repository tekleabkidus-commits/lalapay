---
doc_id: frontend/06
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---

# FRONTEND 06 — REALTIME UI AND NOTIFICATIONS
## Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX

**Classification:** NORMATIVE. Normative owner of client realtime behavior and the Manual Refresh UX contract. Server contract: `domains/17` (envelope, channels, /sync/state). State plumbing: `frontend/08`. Applies fully to agent-portal; backoffice adopts §2–3, §6–7; iframe uses session polling (`domains/17 §4` decision).
**Source requirements:** Spec §11A (all); master prompt §7.4–7.7.

---

## 1. Purpose

Make the portal feel live without ever letting liveness become authority: every pixel that matters is server truth, every event is an invalidation hint, and the agent always has a trustworthy manual path to certainty.

## 2. Connection states (normative display)

```text
Live ●            connected, stream healthy
Reconnecting ◐    transport retrying (jittered backoff); data may be stale
Offline ○         realtime unavailable; Manual Refresh + slow poll active
Refreshing…       manual/auto reconciliation in flight
Updated {n}s ago  last successful sync timestamp — always visible near [Refresh]
```

The indicator + timestamp are permanent header fixtures in the agent portal. Transitions never modal-block work; stale data remains visible, marked stale after threshold.

## 3. Event handling (normative client model)

```text
event received → dedupe on event_id (session-scoped LRU)
→ compare resource_version vs cached
   older/equal → drop
   newer       → invalidate that resource in the server-state cache → re-fetch
                 (or apply projection ONLY for whitelisted non-decision fields:
                  counters, badges — never amounts/status driving actions)
unknown event_type → ignore silently (TOLERATE posture)
```

Decision-relevant renders (action buttons, amounts, statuses) come exclusively from re-fetched authority (Spec §11A.3/§11A.5). Bursts coalesce invalidations (micro-debounce) to avoid fetch storms.

## 4. Manual Refresh (normative UX contract)

```text
[⟳ Refresh]   Updated 8s ago   Live ●
```

Behavior (master prompt §7.4, all mandatory): does **not** reload the app; performs authoritative reconciliation via `/sync/state` (`domains/17 §6`) then re-fetches stale scopes — assigned deposits, assigned withdrawals, statuses, Digital Float + AVAILABLE (all four numbers, `domains/05 §3`), counters, alerts, payment accounts, presence, lifecycle; **never repeats a financial command** (pure reads; mutation replay is only ever user-initiated with its original idempotency key); shows `Refreshing…`; updates the timestamp on success; on failure shows non-blocking error with retry, keeps last-good data marked stale; client-side rate-limited (min interval ~5s; server limits back it, `domains/17 §6`); always available in every connection state — it is the agent's trust anchor.

## 5. Multi-tab / multi-device (normative)

Each tab/device holds its own connection + cache; an action on one propagates to others via events (stale action buttons disappear on the invalidation re-fetch); backend CAS remains final: an action from a stale tab gets 409 (`STALE_ASSIGNMENT_VERSION`/`INVALID_STATE_TRANSITION`) → auto-refetch → UI converges. No cross-tab leader election or shared workers in V1 (complexity without correctness benefit — CAS is the arbiter); duplicate notifications across devices are acceptable and deduped visually per device.

## 6. Degraded modes

Reconnecting: continue on cache, mark staleness. Offline (realtime): fallback slow poll of /sync/state (interval ~30s, jittered) + Manual Refresh prominence; banner explains reduced liveness. Full API unreachable: read-only shell with cached data clearly stamped, actions disabled, retry loop. Recovery always runs the reconnect protocol (never trust resumed stream without sync — Spec §11A gap rule).

## 7. Notification UX

- **In-app center:** persistent list (read/unread, filters by class), badge counts; **critical assignment class**: non-dismissible-until-seen styling, cannot be disabled in preferences (`domains/17 §7` hierarchy enforced server-side; UI hides the toggle).
- **Push (browser/PWA):** permission-requested contextually; deep-links into the portal resource; content mirrors Telegram minimal-PII discipline.
- **Sound/vibration:** client renderings of notification classes; per-user toggles except where tenant policy pins critical-class sound on; respects platform silent modes; `frontend/07` covers PWA specifics.
- Preference screen renders the server hierarchy (floor > tenant > user) with locked rows visibly locked.

## 8. Failure modes

Event flood after outage: dedupe + coalescing + /sync/state-first ordering. Clock skew: "updated Ns ago" uses client-monotonic since last success, not server-time deltas. Push permission denied: in-app remains complete (push is additive).

## 9. Tests / acceptance criteria

Client contract fixtures from `domains/17 §10`: duplicate/out-of-order/gap streams ⇒ converged UI; Manual Refresh behavior matrix (each mandatory behavior asserted, incl. no-command-replay via network-mock spies); multi-tab convergence (stale-tab 409 → auto-heal); degraded-mode transitions; non-disablable class UI enforcement; coalescing under burst fixtures. E2E: kill transport mid-assignment ⇒ agent still completes via Manual Refresh path.

## 10. Dependencies / implementation notes

`domains/17`, `frontend/01/08`, `qa/10`. Implementation: `realtime-client` package owns connection mgr + protocol; server-state cache integration via invalidation adapter; the whitelisted-projection field list is a reviewed constant (defaults to counters only).

## 11. Transfer, debt-case and statement updates (CHG-0007)

New owner events in `domains/17/30/31` invalidate own-party transfer history/receipts, float numbers and authorized staff debt-case/approval lists. Amounts always refetch; transfer-recovery can affect both parties in one commit, so success invalidates all permitted affected resources. `/sync/state` or the owning read endpoints must recover these scopes after a dropped event. A pending network response never causes automatic replay with a new intent.

Statement revision notices are durable read-side facts (`api/02 §8`); realtime is an optional invalidation hint. Fetch the notice feed/history on reconnect and normal review so a missed push cannot hide a correction. Do not patch a pinned FINAL revision from live events: flag a newer revision and let the user open it with its correction notice. Operators' queue alerts carry no unmasked financial evidence in notification bodies.
