# Source guide — frontend/06

Baseline version: **1.1.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md](../baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md). SHA-256: `9b7cabf4cc6c96f2ac1bbbae3f9aa927646b705e9249b51b6a171b865aacde8c`.

Primary planning allocation: [U11](../../ui/U11/README.md). Consuming work packages: [E10.01](../../engineering/E10/E10.01/README.md), [E11.03](../../engineering/E11/E11.03/README.md), [E11.04](../../engineering/E11/E11.04/README.md), [E11.07](../../engineering/E11/E11.07/README.md), [U10.03](../../ui/U10/U10.03/README.md), [U11.01](../../ui/U11/U11.01/README.md), [U11.02](../../ui/U11/U11.02/README.md), [U11.03](../../ui/U11/U11.03/README.md), [U11.04](../../ui/U11/U11.04/README.md), [U11.05](../../ui/U11/U11.05/README.md), [U16.01](../../ui/U16/U16.01/README.md), [U16.02](../../ui/U16/U16.02/README.md), [U16.03](../../ui/U16/U16.03/README.md), [U16.04](../../ui/U16/U16.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC075-S001: Document preamble and metadata](#src075-s001)
- [SRC075-S002: FRONTEND 06 — REALTIME UI AND NOTIFICATIONS](#src075-s002)
- [SRC075-S003: Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX](#src075-s003)
- [SRC075-S004: 1. Purpose](#src075-s004)
- [SRC075-S005: 2. Connection states (normative display)](#src075-s005)
- [SRC075-S006: 3. Event handling (normative client model)](#src075-s006)
- [SRC075-S007: 4. Manual Refresh (normative UX contract)](#src075-s007)
- [SRC075-S008: 5. Multi-tab / multi-device (normative)](#src075-s008)
- [SRC075-S009: 6. Degraded modes](#src075-s009)
- [SRC075-S010: 7. Notification UX](#src075-s010)
- [SRC075-S011: 8. Failure modes](#src075-s011)
- [SRC075-S012: 9. Tests / acceptance criteria](#src075-s012)
- [SRC075-S013: 10. Dependencies / implementation notes](#src075-s013)
- [SRC075-S014: 11. Transfer, debt-case and statement updates (CHG-0007)](#src075-s014)

<a id="src075-s001"></a>

## SRC075-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/06
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---


---

<a id="src075-s002"></a>

## SRC075-S002 — FRONTEND 06 — REALTIME UI AND NOTIFICATIONS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 06 — REALTIME UI AND NOTIFICATIONS

---

<a id="src075-s003"></a>

## SRC075-S003 — Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX

Original source lines 11–17. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Client-side realtime: connection lifecycle, event handling, Manual Refresh, multi-device, degraded modes, notification UX

**Classification:** NORMATIVE. Normative owner of client realtime behavior and the Manual Refresh UX contract. Server contract: `domains/17` (envelope, channels, /sync/state). State plumbing: `frontend/08`. Applies fully to agent-portal; backoffice adopts §2–3, §6–7; iframe uses session polling (`domains/17 §4` decision).
**Source requirements:** Spec §11A (all); master prompt §7.4–7.7.

---


---

<a id="src075-s004"></a>

## SRC075-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make the portal feel live without ever letting liveness become authority: every pixel that matters is server truth, every event is an invalidation hint, and the agent always has a trustworthy manual path to certainty.


---

<a id="src075-s005"></a>

## SRC075-S005 — 2. Connection states (normative display)

Original source lines 22–33. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Connection states (normative display)

```text
Live ●            connected, stream healthy
Reconnecting ◐    transport retrying (jittered backoff); data may be stale
Offline ○         realtime unavailable; Manual Refresh + slow poll active
Refreshing…       manual/auto reconciliation in flight
Updated {n}s ago  last successful sync timestamp — always visible near [Refresh]
```

The indicator + timestamp are permanent header fixtures in the agent portal. Transitions never modal-block work; stale data remains visible, marked stale after threshold.


---

<a id="src075-s006"></a>

## SRC075-S006 — 3. Event handling (normative client model)

Original source lines 34–47. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src075-s007"></a>

## SRC075-S007 — 4. Manual Refresh (normative UX contract)

Original source lines 48–55. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Manual Refresh (normative UX contract)

```text
[⟳ Refresh]   Updated 8s ago   Live ●
```

Behavior (master prompt §7.4, all mandatory): does **not** reload the app; performs authoritative reconciliation via `/sync/state` (`domains/17 §6`) then re-fetches stale scopes — assigned deposits, assigned withdrawals, statuses, Digital Float + AVAILABLE (all four numbers, `domains/05 §3`), counters, alerts, payment accounts, presence, lifecycle; **never repeats a financial command** (pure reads; mutation replay is only ever user-initiated with its original idempotency key); shows `Refreshing…`; updates the timestamp on success; on failure shows non-blocking error with retry, keeps last-good data marked stale; client-side rate-limited (min interval ~5s; server limits back it, `domains/17 §6`); always available in every connection state — it is the agent's trust anchor.


---

<a id="src075-s008"></a>

## SRC075-S008 — 5. Multi-tab / multi-device (normative)

Original source lines 56–59. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Multi-tab / multi-device (normative)

Each tab/device holds its own connection + cache; an action on one propagates to others via events (stale action buttons disappear on the invalidation re-fetch); backend CAS remains final: an action from a stale tab gets 409 (`STALE_ASSIGNMENT_VERSION`/`INVALID_STATE_TRANSITION`) → auto-refetch → UI converges. No cross-tab leader election or shared workers in V1 (complexity without correctness benefit — CAS is the arbiter); duplicate notifications across devices are acceptable and deduped visually per device.


---

<a id="src075-s009"></a>

## SRC075-S009 — 6. Degraded modes

Original source lines 60–63. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Degraded modes

Reconnecting: continue on cache, mark staleness. Offline (realtime): fallback slow poll of /sync/state (interval ~30s, jittered) + Manual Refresh prominence; banner explains reduced liveness. Full API unreachable: read-only shell with cached data clearly stamped, actions disabled, retry loop. Recovery always runs the reconnect protocol (never trust resumed stream without sync — Spec §11A gap rule).


---

<a id="src075-s010"></a>

## SRC075-S010 — 7. Notification UX

Original source lines 64–70. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Notification UX

- **In-app center:** persistent list (read/unread, filters by class), badge counts; **critical assignment class**: non-dismissible-until-seen styling, cannot be disabled in preferences (`domains/17 §7` hierarchy enforced server-side; UI hides the toggle).
- **Push (browser/PWA):** permission-requested contextually; deep-links into the portal resource; content mirrors Telegram minimal-PII discipline.
- **Sound/vibration:** client renderings of notification classes; per-user toggles except where tenant policy pins critical-class sound on; respects platform silent modes; `frontend/07` covers PWA specifics.
- Preference screen renders the server hierarchy (floor > tenant > user) with locked rows visibly locked.


---

<a id="src075-s011"></a>

## SRC075-S011 — 8. Failure modes

Original source lines 71–74. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Failure modes

Event flood after outage: dedupe + coalescing + /sync/state-first ordering. Clock skew: "updated Ns ago" uses client-monotonic since last success, not server-time deltas. Push permission denied: in-app remains complete (push is additive).


---

<a id="src075-s012"></a>

## SRC075-S012 — 9. Tests / acceptance criteria

Original source lines 75–78. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

Client contract fixtures from `domains/17 §10`: duplicate/out-of-order/gap streams ⇒ converged UI; Manual Refresh behavior matrix (each mandatory behavior asserted, incl. no-command-replay via network-mock spies); multi-tab convergence (stale-tab 409 → auto-heal); degraded-mode transitions; non-disablable class UI enforcement; coalescing under burst fixtures. E2E: kill transport mid-assignment ⇒ agent still completes via Manual Refresh path.


---

<a id="src075-s013"></a>

## SRC075-S013 — 10. Dependencies / implementation notes

Original source lines 79–82. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies / implementation notes

`domains/17`, `frontend/01/08`, `qa/10`. Implementation: `realtime-client` package owns connection mgr + protocol; server-state cache integration via invalidation adapter; the whitelisted-projection field list is a reviewed constant (defaults to counters only).


---

<a id="src075-s014"></a>

## SRC075-S014 — 11. Transfer, debt-case and statement updates (CHG-0007)

Original source lines 83–87. Mapping: document-level fallback. Review queue: E10.01, E11.03, E11.04, E11.07, U10.03, U11.01, U11.02, U11.03, U11.04, U11.05, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Transfer, debt-case and statement updates (CHG-0007)

New owner events in `domains/17/30/31` invalidate own-party transfer history/receipts, float numbers and authorized staff debt-case/approval lists. Amounts always refetch; transfer-recovery can affect both parties in one commit, so success invalidates all permitted affected resources. `/sync/state` or the owning read endpoints must recover these scopes after a dropped event. A pending network response never causes automatic replay with a new intent.

Statement revision notices are durable read-side facts (`api/02 §8`); realtime is an optional invalidation hint. Fetch the notice feed/history on reconnect and normal review so a missed push cannot hide a correction. Do not patch a pinned FINAL revision from live events: flag a newer revision and let the user open it with its correction notice. Operators' queue alerts carry no unmasked financial evidence in notification bodies.
