---
doc_id: infrastructure/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE
## The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture

**Classification:** NORMATIVE for the usage inventory and loss-tolerance rules; managed-service specifics V5/V6 register (`infrastructure/01 §3`).
**Source requirements:** Spec §29.4–29.5 (never financial authority), §39.20; `domains/13 §2`, `backend/05`, `security/03 §8`.

---

## 1. The rule above all

Redis is an operational helper. Every use below must tolerate **total flush at any moment** with the documented degradation and zero financial impact (Spec §29.5). Any proposed Redis use without a flush story is rejected at review.

## 2. Usage inventory (normative — closed list; additions amend this table)

| Use | Keys (tenant-prefixed, `backend/07 §7`) | On loss |
|---|---|---|
| Presence truth | `t:{t}:presence:*` TTL'd | routing fail-closed until heartbeats repopulate (`domains/13 §9`) |
| Queue transport | platform queue backend | dispatched-but-unprocessed jobs are LOST on queue loss (outbox marks PUBLISHED at dispatch — `backend/05 §3`); correctness-class consequences are repaired by the DB-driven disposition-completeness sweep (audit P1-002/INV-019); consumers idempotent (`backend/05 §9`) |
| Broadcast/pub-sub | realtime channels | UI degraded mode; Manual Refresh path (`frontend/06 §6`) |
| Permission cache | `t:{t}:perm:{user}:v{n}` | resolver falls back to PostgreSQL (`security/03 §11`) |
| Rate-limit counters | throttle keys | limits reset (brief over-allowance accepted; edge tier still coarse-guards, `infrastructure/03 §4`) |
| Routing candidate scratch | Stage-1 computation caches | recomputed; Stage-2 truth unaffected (`domains/12 §2`) |
| Idempotency claim fast-path? | **NOT USED** — claims are PostgreSQL-only (`api/08 §4`; Redis expiry could permit a second effect — prohibited) |
| Session store | staff/agent sessions | forced re-login (accepted; fail-closed per `backend/08 §10`) |

## 3. Persistence & eviction posture

Because every use is loss-tolerant: persistence is convenience, not requirement (enable what the managed tier offers cheaply — V5 `VERIFY`); **eviction policy must be noeviction or volatile-ttl-class** (`VERIFY` configurability): allkeys-eviction is prohibited because silently evicting queue/session structures converts "loss-tolerant on flush" into "randomly lossy under memory pressure" — capacity is sized so eviction doesn't trigger (`database/10` capacity companion), with memory alarms well before ceiling.

## 4. Topology

Single logical Redis per environment with keyspace discipline (prefixes) rather than multiple instances in V1 — operational simplicity; the queue backend may be a separate instance if the platform provisions it that way (V5). Broadcast throughput needs (V6) may pull realtime onto dedicated infrastructure (Reverb-class) — the fallback design from the register.

## 5. Health & alerts

Memory headroom, eviction counter (must stay zero), command latency, pub/sub delivery lag, connection counts, per-prefix cardinality telemetry (leak detection). P1: unavailability (runbook `operations/07` — expected system behavior during outage is the §2 table verbatim).

## 6. Tests / acceptance criteria

The flush drill (`qa/12`): flush staging Redis mid-load ⇒ assert each §2 degradation + zero financial deltas (reconciliation clean); eviction-policy boot validation; prefix-lint (`security/04 §3.6`); permission-fallback latency test. Acceptance: §2 is exhaustive (no Redis key patterns outside the inventory — sampled audit), noeviction confirmed or fallback documented.

## 7. Dependencies

`domains/12/13/17`, `backend/05/07/08`, `security/03/04`, `operations/07`, `qa/12`, `database/10`.
