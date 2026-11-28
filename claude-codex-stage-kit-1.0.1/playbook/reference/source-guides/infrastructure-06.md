# Source guide — infrastructure/06

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md](../baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md). SHA-256: `94dd58d5371a31a123281bbbdb7a8c4412d66b647ddf4ae89aa568cffc4ad3a3`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E0.03](../../engineering/E00/E0.03/README.md), [E5.05](../../engineering/E05/E5.05/README.md), [E5.06](../../engineering/E05/E5.06/README.md), [E16.04](../../engineering/E16/E16.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC093-S001: Document preamble and metadata](#src093-s001)
- [SRC093-S002: INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE](#src093-s002)
- [SRC093-S003: Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set](#src093-s003)
- [SRC093-S004: 1. Pool topology (normative)](#src093-s004)
- [SRC093-S005: 2. Timeout pairing (normative)](#src093-s005)
- [SRC093-S006: 3. Daemon set](#src093-s006)
- [SRC093-S007: 4. Deploy behavior](#src093-s007)
- [SRC093-S008: 5. Scaling](#src093-s008)
- [SRC093-S009: 6. Failure isolation](#src093-s009)
- [SRC093-S010: 7. Tests / acceptance criteria](#src093-s010)
- [SRC093-S011: 8. Dependencies](#src093-s011)

<a id="src093-s001"></a>

## SRC093-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/06
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src093-s002"></a>

## SRC093-S002 — INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 06 — WORKER & QUEUE INFRASTRUCTURE

---

<a id="src093-s003"></a>

## SRC093-S003 — Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Worker fleets per queue class: pools, sizing, timeouts, isolation, deploy behavior, and the daemon set

**Classification:** NORMATIVE for pool topology, isolation rules, and timeout pairing. Queue *semantics* (topology naming, job standards, retry policy, outbox pipeline): `backend/05` (owner). Scheduler/daemon execution architecture: `backend/06`. Capacity tiers: `infrastructure/10`.
**Source requirements:** Spec §29.6 (Laravel queues/Laravel Cloud workers), §29.7; `backend/05 §4–5`, `infrastructure/01 §3` (V1, V2, V9).

---


---

<a id="src093-s004"></a>

## SRC093-S004 — 1. Pool topology (normative)

Original source lines 18–32. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Pool topology (normative)

One worker pool per queue class from `backend/05 §4`, independently scaled (V2):

| Pool | Queues | Priority posture | Notes |
|---|---|---|---|
| `financial-recovery` | provider recovery, PendingReversal-adjacent jobs | isolated, guaranteed capacity — never starved by anything | smallest latency budget for pickup; longest job timeouts (provider waits) |
| `financial` | outbox-fed financial jobs, hold/expiry-adjacent work | isolated from bulk | |
| `notifications` | Telegram, push, in-app fan-out | bulk-tolerant | outage here never backpressures financial pools |
| `webhooks` | outbound delivery attempts | bulk-tolerant, retry-heavy | |
| `reports-exports` | report generation, exports | lowest priority, bounded concurrency | protects DB from report storms (`database/01 §8`) |
| `maintenance` | purges, sweeps, aggregates, hygiene | lowest priority | |

Rules: pools never share processes across classes (a slow export can never occupy a financial worker); per-pool concurrency caps are the primary DB-connection budget instrument (`database/01 §8.1`); the two financial pools have reserved DB-connection headroom.


---

<a id="src093-s005"></a>

## SRC093-S005 — 2. Timeout pairing (normative)

Original source lines 33–36. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Timeout pairing (normative)

For every pool: `job timeout < worker process timeout < queue retry_after`, with margins, so a job is never re-delivered while its first execution still runs (the classic double-execution amplifier — consumers are idempotent anyway per `backend/05 §5`, but the pairing keeps duplicates exceptional rather than routine). Financial-recovery jobs that wait on provider timeouts get the longest chain; the values live with the queue config and are asserted by a CI check (pairing-inequality test per pool). HTTP client timeouts inside jobs are strictly shorter than the job timeout.


---

<a id="src093-s006"></a>

## SRC093-S006 — 3. Daemon set

Original source lines 37–40. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Daemon set

Long-running non-queue processes (V1): outbox publisher shards (`backend/05 §3`), realtime bridge if self-managed under the V6 fallback, and the scheduler runner (single leader, V9 — with the advisory-lock discipline of `backend/06 §4` making accidental duplication safe regardless). Platform supervision restarts on exit; liveness via the watchdog heartbeats (`backend/06 §8`). Daemons deploy-drain like workers (§4).


---

<a id="src093-s007"></a>

## SRC093-S007 — 4. Deploy behavior

Original source lines 41–44. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Deploy behavior

On release: workers finish the current job, then restart on the new code (graceful stop window ≥ the longest financial job timeout — otherwise long provider-recovery jobs are killed mid-flight into their own retry path, which is safe but noisy). During the rolling window, mixed-version workers coexist: jobs and events are one-release tolerant (`backend/06 §4.4`, `domains/17` schema_version rules). Queue backlog during deploys is expected and bounded; the deploy-verification step (`infrastructure/11 §3`) includes post-deploy backlog drain confirmation.


---

<a id="src093-s008"></a>

## SRC093-S008 — 5. Scaling

Original source lines 45–48. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Scaling

Autoscaling per pool on depth+age (not depth alone — a deep-but-draining queue differs from a stuck one); financial-recovery scales on *age* primarily (its depth should be near zero; age growth is the alarm). Scale-up limits respect the DB connection budget; beyond that, throughput problems are capacity-tier work (`infrastructure/10`), never lock-discipline changes. `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for per-pool autoscaling triggers and graceful-stop configuration (extends V2 in the register).


---

<a id="src093-s009"></a>

## SRC093-S009 — 6. Failure isolation

Original source lines 49–52. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Failure isolation

Poison messages: bounded retries → DEAD → alert (`backend/05 §8` policy) — a poison job consumes one worker slot transiently, never a pool. Pool saturation alarms per pool with distinct severities (financial-recovery age = page; reports depth = ticket). Queue-store outage posture is inherited from `backend/05 §9`: commits unaffected (outbox), workers resume, idempotency absorbs replays.


---

<a id="src093-s010"></a>

## SRC093-S010 — 7. Tests / acceptance criteria

Original source lines 53–56. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

Pairing-inequality CI check per pool; graceful-stop test (long job survives a deploy or retries cleanly, single financial effect — `qa/12` rolling-deploy case); pool-isolation test (saturate reports pool; financial pickup latency unaffected); autoscale-on-age simulation for financial-recovery; DB-connection budget test (all pools at max concurrency stay within budget). Acceptance: pool list here ↔ `backend/05 §4` queue classes parity-checked in CI (extends the existing parity check).


---

<a id="src093-s011"></a>

## SRC093-S011 — 8. Dependencies

Original source lines 57–59. Mapping: document-level fallback. Review queue: E0.03, E5.05, E5.06, E16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Dependencies

`backend/05` (semantics owner), `backend/06` (daemons/scheduler), `database/01 §8` (connection budgets), `infrastructure/01 §3` (V1/V2/V9), `infrastructure/10–11`, `operations/08` (backlog runbook).
