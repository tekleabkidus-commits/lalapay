# Source guide — infrastructure/05

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md](../baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md). SHA-256: `d75185f7a95b57d9a1294cc2b382154d5ebf097409cf1242bf6c8f45a83fcee6`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.03](../../engineering/E00/E0.03/README.md), [E10.01](../../engineering/E10/E10.01/README.md), [E10.02](../../engineering/E10/E10.02/README.md), [E16.04](../../engineering/E16/E16.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC092-S001: Document preamble and metadata](#src092-s001)
- [SRC092-S002: INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE](#src092-s002)
- [SRC092-S003: The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture](#src092-s003)
- [SRC092-S004: 1. The rule above all](#src092-s004)
- [SRC092-S005: 2. Usage inventory (normative — closed list; additions amend this table)](#src092-s005)
- [SRC092-S006: 3. Persistence & eviction posture](#src092-s006)
- [SRC092-S007: 4. Topology](#src092-s007)
- [SRC092-S008: 5. Health & alerts](#src092-s008)
- [SRC092-S009: 6. Tests / acceptance criteria](#src092-s009)
- [SRC092-S010: 7. Dependencies](#src092-s010)

<a id="src092-s001"></a>

## SRC092-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src092-s002"></a>

## SRC092-S002 — INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 05 — REDIS INFRASTRUCTURE

---

<a id="src092-s003"></a>

## SRC092-S003 — The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The operational layer: usage inventory, loss-tolerance classes, persistence and eviction posture

**Classification:** NORMATIVE for the usage inventory and loss-tolerance rules; managed-service specifics V5/V6 register (`infrastructure/01 §3`).
**Source requirements:** Spec §29.4–29.5 (never financial authority), §39.20; `domains/13 §2`, `backend/05`, `security/03 §8`.

---


---

<a id="src092-s004"></a>

## SRC092-S004 — 1. The rule above all

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. The rule above all

Redis is an operational helper. Every use below must tolerate **total flush at any moment** with the documented degradation and zero financial impact (Spec §29.5). Any proposed Redis use without a flush story is rejected at review.


---

<a id="src092-s005"></a>

## SRC092-S005 — 2. Usage inventory (normative — closed list; additions amend this table)

Original source lines 22–34. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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


---

<a id="src092-s006"></a>

## SRC092-S006 — 3. Persistence & eviction posture

Original source lines 35–38. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Persistence & eviction posture

Because every use is loss-tolerant: persistence is convenience, not requirement (enable what the managed tier offers cheaply — V5 `VERIFY`); **eviction policy must be noeviction or volatile-ttl-class** (`VERIFY` configurability): allkeys-eviction is prohibited because silently evicting queue/session structures converts "loss-tolerant on flush" into "randomly lossy under memory pressure" — capacity is sized so eviction doesn't trigger (`database/10` capacity companion), with memory alarms well before ceiling.


---

<a id="src092-s007"></a>

## SRC092-S007 — 4. Topology

Original source lines 39–42. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Topology

Single logical Redis per environment with keyspace discipline (prefixes) rather than multiple instances in V1 — operational simplicity; the queue backend may be a separate instance if the platform provisions it that way (V5). Broadcast throughput needs (V6) may pull realtime onto dedicated infrastructure (Reverb-class) — the fallback design from the register.


---

<a id="src092-s008"></a>

## SRC092-S008 — 5. Health & alerts

Original source lines 43–46. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Health & alerts

Memory headroom, eviction counter (must stay zero), command latency, pub/sub delivery lag, connection counts, per-prefix cardinality telemetry (leak detection). P1: unavailability (runbook `operations/07` — expected system behavior during outage is the §2 table verbatim).


---

<a id="src092-s009"></a>

## SRC092-S009 — 6. Tests / acceptance criteria

Original source lines 47–50. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Tests / acceptance criteria

The flush drill (`qa/12`): flush staging Redis mid-load ⇒ assert each §2 degradation + zero financial deltas (reconciliation clean); eviction-policy boot validation; prefix-lint (`security/04 §3.6`); permission-fallback latency test. Acceptance: §2 is exhaustive (no Redis key patterns outside the inventory — sampled audit), noeviction confirmed or fallback documented.


---

<a id="src092-s010"></a>

## SRC092-S010 — 7. Dependencies

Original source lines 51–53. Mapping: document-level fallback. Review queue: E0.03, E10.01, E10.02, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`domains/12/13/17`, `backend/05/07/08`, `security/03/04`, `operations/07`, `qa/12`, `database/10`.
