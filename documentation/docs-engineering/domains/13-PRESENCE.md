---
doc_id: domains/13
doc_version: 1.1.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.0.0
---

# DOMAINS 13 — PRESENCE
## Agent availability truth: states, inputs, grace, Redis semantics, synthetic-activity defense, fail-closed routing

**Classification:** NORMATIVE. Normative owner of presence states, input model, grace policy, and the operational-truth boundary (Redis-truth / durable aggregates / never-financial). Routing consumption: `domains/12`. Realtime transport: `domains/17`. UX: `frontend/02`.
**Source requirements:** Spec §18-adjacent presence sections (§17.4–17.6 inputs, §29.5, §39.4, §39.19–39.20), §22.2 synthetic-presence signal, §11A presence naming.

---

## 1. Purpose

Answer "is this agent actually here and able to work right now?" — accurately enough for routing, honestly enough for ranking-adjacent visibility, and safely enough that presence-system failure can never mis-route money.

## 2. Authority model (normative)

```text
Redis        = presence truth (TTL'd keys; low-latency; loss-tolerant)
PostgreSQL   = durable aggregates only (rollups for reports/analytics)
Presence     = NEVER financial authority; consumed only as a routing gate input
Loss of Redis ⇒ no presence signal ⇒ routing fail-closed (ineligible),
existing bindings unaffected (Spec §39.20, §29.5)
```

## 3. States (normative)

```text
ACTIVE   connected + recent activity
IDLE     connected, activity stale beyond idle threshold
AWAY     connected, page hidden / prolonged idle beyond away threshold
BUSY     agent-declared do-not-route (still connected; explicit toggle)
OFFLINE  no live connection beyond grace
LIFECYCLE_RESTRICTED (derived) lifecycle ∉ {ACTIVE} forces ineligibility and
         displays as restricted regardless of connection (naming per V4.4 §11A
         alignment; stored presence never contradicts lifecycle)
```

## 4. Inputs

1. **Realtime connection** lifecycle (connect/disconnect on the authenticated agent channel).
2. **Heartbeat** (client interval ping; server writes TTL'd key).
3. **User activity** signals (interaction beacons; throttled).
4. **Page visibility** (visible/hidden transitions).
5. **Explicit BUSY toggle** (server-persisted flag + Redis mirror).
6. **`emergency_stopped`** (derived input, CHG-0005): an ACTIVE agent-scoped emergency control (`domains/23 §3.1`) displays the agent as `LIFECYCLE_RESTRICTED`-class "stopped" and forces routing ineligibility without touching lifecycle or the stored presence state; lifts with the control.
All inputs are per-device; agent presence = best state across live devices (multi-device max rule) — a phone in pocket (AWAY) plus active desktop (ACTIVE) ⇒ ACTIVE.

## 5. Grace policy (normative)

- **Disconnect grace**: transport blips within grace keep prior state (default 30s; tenant-tunable).
- **Mobile bank-app switching grace**: a hidden/backgrounded PWA during an *in-flight own assignment* holds eligibility state for an extended grace (default 3 min) — agents must switch to banking apps to do their job; punishing that mis-routes (Spec mobile-processing-grace requirement). The extended grace applies to *retention of current work context*, not to receiving **new** routing: new-routing eligibility uses standard thresholds (interpretation fixed here: extended grace never makes a backgrounded agent look ACTIVE for new work).
- Thresholds (idle/away/grace values) are tenant policy with SaaS defaults; all changes audited.

## 6. Routing eligibility mapping

Eligible: ACTIVE, IDLE (tenant-configurable inclusion; default eligible with weight damping via `domains/14 §6` inputs). Ineligible: AWAY, BUSY, OFFLINE, LIFECYCLE_RESTRICTED, and **no-signal** (fail-closed). The mapping is tenant policy within these bounds; BUSY is always ineligible (agent consent) and lifecycle restriction always wins.

## 7. Synthetic-activity defense

Signals (Spec §22.2): metronomic heartbeats/activity (low jitter entropy), activity without correlated portal interactions, presence-high + action-rate-zero across windows, multi-agent identical patterns from one device fingerprint/IP. Response: fraud signal + optional routing-weight damping while flagged (operational, reversible) — never automatic lifecycle change (fraud workflow governs, `domains/02 §2`).

## 8. Durable aggregates

Rollup job (`backend/05 §7`) persists per-agent per-interval: state-duration splits, transition counts, eligibility ratio — feeding reports and ranking-adjacent availability views. Raw Redis keys are never archived; aggregates are the only historical record (privacy-lean by design).

## 9. Failure modes

Redis loss: §2 posture — routing pauses on no-signal (Health alert: presence-signal absence ≈ routing outage), reconnection self-heals via heartbeats; no financial impact possible. Clock skew: server-time authoritative for TTLs. Thundering reconnect after outage: jittered client backoff (`frontend/06`), server accepts idempotent state writes.

## 10. Observability

Live: state distribution per tenant, signal freshness, no-signal routing rejections, grace-window saves, BUSY usage. Alerts: tenant-wide signal loss, eligibility collapse (mass-AWAY anomaly), synthetic-signal spikes.

## 11. Tests / acceptance criteria

State machine matrix per input sequence; multi-device max rule; both grace classes (incl. the new-routing exclusion during extended grace); fail-closed on flushed Redis; BUSY consent property (never routed while BUSY); synthetic fixtures produce signals without lifecycle effects; aggregates reconcile with injected timelines. Acceptance: routing consumes presence only via the `PresenceGate` (architecture test); no PostgreSQL read in the hot path.

## 12. Dependencies / implementation notes

`domains/12`, `domains/17` (transport), `frontend/02/06/07` (client signals + PWA behavior), `infrastructure/05` (Redis), `domains/15` (signals). Implementation: Redis key schema `t:{tenant}:presence:{agent}:{device}` with per-input TTLs; state derivation is a pure function over live keys (unit-testable without Redis).
