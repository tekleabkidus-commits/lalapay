# Source guide — backend/06

Baseline version: **1.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md](../baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md). SHA-256: `78e2ef9098da174080eae36d47a91a517c7f71f3b817f7882b155a8f0e5ba338`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E5.06](../../engineering/E05/E5.06/README.md), [E6.03](../../engineering/E06/E6.03/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E10.05](../../engineering/E10/E10.05/README.md), [E12.03](../../engineering/E12/E12.03/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [E15.03](../../engineering/E15/E15.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC022-S001: Document preamble and metadata](#src022-s001)
- [SRC022-S002: BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES](#src022-s002)
- [SRC022-S003: Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats](#src022-s003)
- [SRC022-S004: 1. Purpose](#src022-s004)
- [SRC022-S005: 2. Scope / Non-goals](#src022-s005)
- [SRC022-S006: 3. Runtime model](#src022-s006)
- [SRC022-S007: 4. Singleton and overlap guarantees](#src022-s007)
- [SRC022-S008: 5. Tenant iteration pattern](#src022-s008)
- [SRC022-S009: 6. Timezone-aware schedules](#src022-s009)
- [SRC022-S010: 7. Missed-run and catch-up semantics](#src022-s010)
- [SRC022-S011: 8. Heartbeats and watchdogs](#src022-s011)
- [SRC022-S012: 9. Per-task design template (normative)](#src022-s012)
- [SRC022-S013: 10. Interaction rules with financial state](#src022-s013)
- [SRC022-S014: 11. Tests / acceptance criteria](#src022-s014)
- [SRC022-S015: 12. Open decisions](#src022-s015)
- [SRC022-S016: 13. Dependencies / implementation notes](#src022-s016)

<a id="src022-s001"></a>

## SRC022-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/06
doc_version: 1.0.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src022-s002"></a>

## SRC022-S002 — BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES

Original source lines 9–9. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 06 — SCHEDULERS AND BACKGROUND PROCESSES

---

<a id="src022-s003"></a>

## SRC022-S003 — Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats

Original source lines 10–17. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Execution architecture for scheduled and long-running background work: runtime, singleton guarantees, tenant iteration, timezone-aware schedules, catch-up semantics, heartbeats

**Classification:** NORMATIVE for scheduled-task execution architecture and the per-task design template. The consolidated **task inventory** is owned by `backend/05 §7` and is not restated here; individual task *semantics* belong to their owning domain documents. Worker fleet sizing: `infrastructure/06`.
**Source requirements:** Spec §12.6, §18.2 (schedule/timezone), §29.6–29.7, §37.10; master prompt §8 (scheduled jobs per module).
**Depends on:** `backend/05`, `backend/07`, `database/01 §6` (timeout classes), `database/10 §6–7` (partition/purge mechanics), `infrastructure/06`.

---


---

<a id="src022-s004"></a>

## SRC022-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define *how* scheduled and background processes execute safely on Laravel Cloud: one logical scheduler, provable non-overlap, correct tenant/timezone handling, defined missed-run behavior, and heartbeat observability — so that every task in the `backend/05 §7` inventory runs under one uniform discipline instead of per-job improvisation.


---

<a id="src022-s005"></a>

## SRC022-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: scheduler runtime model, singleton/overlap guarantees, the tenant-iteration pattern, tenant-timezone schedule evaluation, catch-up/missed-run semantics, long-running process supervision (outbox publishers, realtime bridges), the per-task design template, and heartbeat monitoring. Not in scope: the task list (`backend/05 §7`), job coding standards (`backend/05 §5`), queue topology (`backend/05 §4`), business semantics of any task (owning domain docs).


---

<a id="src022-s006"></a>

## SRC022-S006 — 3. Runtime model

Original source lines 26–33. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Runtime model

*Source requirement: Spec §29.6–29.7.*

1. **One logical scheduler.** Laravel's scheduler (`schedule:run` every minute) executes on the worker tier. On Laravel Cloud the invocation mechanism (dedicated scheduler process vs cron-triggered command) is platform-managed — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` for the exact primitive; the architecture below assumes only "at least one invocation per minute, possibly concurrent."
2. **Scheduler dispatches, workers execute.** Scheduled entries are thin: they dispatch queue jobs onto the topology of `backend/05 §4` (maintenance/financial-recovery queues as appropriate). Direct in-scheduler execution is permitted only for trivial, sub-second, non-financial tasks; anything touching money, providers, or large scans is a dispatched job so it inherits retry/timeout/observability discipline.
3. **Long-running processes** (outbox publishers, realtime bridge workers) are *not* scheduler tasks: they are supervised daemon commands per `backend/05 §13`, restarted by the platform on exit. The scheduler's role for them is watchdog only (heartbeat check → alert, §8).


---

<a id="src022-s007"></a>

## SRC022-S007 — 4. Singleton and overlap guarantees

Original source lines 34–42. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Singleton and overlap guarantees

Because the scheduler invocation itself may run concurrently (multiple instances, deploy overlap), non-overlap is enforced at the task layer, never assumed from the platform:

1. **Global-singleton tasks** (outbox purge, partition pre-creation, reconciliation sweeps): `withoutOverlapping` backed by a cache mutex **plus** a PostgreSQL advisory lock taken by the job itself (`pg_try_advisory_lock` on a stable per-task key) — the DB lock is the authority; the cache mutex is fast-path politeness. A task that cannot take its advisory lock exits as a no-op with a "skipped: already running" metric, never an error.
2. **Per-tenant tasks** (ranking runs): mutex key includes tenant_id; two tenants run in parallel, one tenant never overlaps itself.
3. **Per-row work** inside any task uses `FOR UPDATE SKIP LOCKED` + CAS (`backend/05 §7` standards), so even a violated task-level guard degrades to harmless row-level contention — defense in depth, not a license to skip the guard.
4. **Deploy overlap:** during rolling deploys two code versions may schedule the same minute; the advisory-lock discipline makes this safe by construction. Tasks must therefore be version-tolerant across one release (same rule as readers of unknown statuses, Spec §29.15.3).


---

<a id="src022-s008"></a>

## SRC022-S008 — 5. Tenant iteration pattern

Original source lines 43–57. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Tenant iteration pattern

Tenant-scoped tasks (expiry scans, SLA monitors, session expiry) follow one canonical shape:

```text
dispatcher task (global singleton)
  → chunk active tenants (keyset order by id)
  → dispatch one job per tenant chunk
     job middleware binds TenantContext per tenant (backend/07 §6)
     processes rows keyset-paginated, per-row CAS
     clears context between tenants
```

Rules: no task iterates tenants inside one unbounded loop with one context; a failing tenant chunk retries independently (bulkhead — one tenant's poison data never stalls the fleet); metrics are labeled per tenant so a single-tenant stall is visible. Cross-tenant SaaS sweeps (fraud analytics, cross-tenant duplicate detection) declare SaaSContext explicitly with the audited escape hatch (`backend/07`).


---

<a id="src022-s009"></a>

## SRC022-S009 — 6. Timezone-aware schedules

Original source lines 58–65. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Timezone-aware schedules

*Source requirement: Spec §18.2, §37.10.*

1. The platform scheduler thinks in **UTC**. Tenant-local schedules (ranking runs with tenant-configured time/timezone) are implemented as: a minutely/5-minutely UTC evaluator task reads each tenant's schedule config, computes "is a run due?" against DB time, and dispatches — never as dynamically-registered per-tenant cron entries (those drift from config and multiply scheduler state).
2. **Due-run bookkeeping** is durable: each schedulable config carries `next_run_at` (computed in UTC from the tenant's timezone rules at config-write time and after each run). The evaluator's predicate is `next_run_at <= now()` + CAS-claim of the run — restart-safe and idempotent.
3. **DST and timezone edits:** `next_run_at` recomputation happens on config change (audited); historical runs retain the schedule configuration used when executed (Spec's historical-fidelity rule; ranking snapshots carry `config_version`). A DST gap/overlap resolves by the recomputation rule "next valid local instant, never twice" — property-tested.


---

<a id="src022-s010"></a>

## SRC022-S010 — 7. Missed-run and catch-up semantics

Original source lines 66–77. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Missed-run and catch-up semantics

Every task declares one of three catch-up classes in its design record (§9):

| Class | Behavior after downtime | Typical tasks |
|---|---|---|
| **CONTINUOUS** | No catch-up concept: next invocation processes everything due by predicate (wall-clock/CAS) | expiry scans, hygiene sweeps, purges, session expiry |
| **DUE-ONCE** | Exactly one run executes per due slot, however late; `next_run_at` claim makes lateness harmless | ranking scheduled runs |
| **WINDOWED** | Processes explicit period keys; missing periods are backfilled in order on recovery | presence aggregation, signal computation windows |

The inventory in `backend/05 §7` notes "catch-up-safe by CAS/wall-clock predicates" — this section is the definition of what that means; each task's class is recorded in its owning doc and checked by the parity test (§11). No task may be written such that downtime causes silent permanent skips (WINDOWED backfill) or double execution (DUE-ONCE claim).


---

<a id="src022-s011"></a>

## SRC022-S011 — 8. Heartbeats and watchdogs

Original source lines 78–83. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Heartbeats and watchdogs

1. Every scheduled task emits a **completion heartbeat metric** (`scheduler.task.completed{task=…}` + duration) and the scheduler emits an invocation heartbeat; "missed-run detection" in `backend/05 §10` alarms on heartbeat absence per task's expected cadence.
2. Long-running daemons (outbox publisher shards, realtime bridge) write a liveness timestamp (Redis) every loop; a watchdog task alerts when stale — the daemon being down never loses data (outbox accumulates, `backend/05 §9`), so the alert class is lag, not loss.
3. Task failure ⇒ job retry per queue policy; exhausted ⇒ DEAD + alert (`operations/08`). A task that must not retry blindly (e.g., a partially-completed WINDOWED backfill) makes its steps idempotent instead of suppressing retries.


---

<a id="src022-s012"></a>

## SRC022-S012 — 9. Per-task design template (normative)

Original source lines 84–99. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Per-task design template (normative)

Every new scheduled/background task lands with this record in its owning domain doc (and a row in `backend/05 §7`):

```text
Name · Cadence · Owner doc/section
Queue + timeout class (database/01 §6: batch unless justified)
Singleton scope (global / per-tenant / none) + advisory-lock key
Tenant handling (dispatcher-chunk / SaaSContext / n/a)
Catch-up class (CONTINUOUS / DUE-ONCE / WINDOWED)
Batch shape (keyset source, batch size, per-row guard)
Failure behavior (retry class, DEAD handling, partial-progress safety)
Heartbeat metric + alert threshold
Tests (overlap test, catch-up test, idempotent re-run test)
```


---

<a id="src022-s013"></a>

## SRC022-S013 — 10. Interaction rules with financial state

Original source lines 100–103. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Interaction rules with financial state

Background tasks obey every rule of `backend/04` — scheduled execution grants no exemptions: pure-DB closures, canonical lock order, CAS transitions, provider calls outside transactions via the journal. Two amplifications for the batch context: (a) never hold a financial row lock across batch-item boundaries — one item, one closure; (b) batch reads that feed financial decisions re-verify under the item's lock (the batch's earlier snapshot is advisory only). Reconciliation/repair tasks additionally observe the never-silent-repair rule (`operations/03`): sweeps detect and alert; mutations happen only through defined, audited repair policies.


---

<a id="src022-s014"></a>

## SRC022-S014 — 11. Tests / acceptance criteria

Original source lines 104–107. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Tests / acceptance criteria

Overlap test per singleton task (two forced concurrent invocations ⇒ one executes, one no-ops, metric emitted); DUE-ONCE lateness test (scheduler down across a due slot ⇒ exactly one run on recovery); WINDOWED backfill test (gap periods produced in order, idempotent re-run); DST property test for §6.3; tenant-bulkhead test (poison tenant chunk fails alone); heartbeat-absence alert test; CI parity check: registered schedule entries ↔ `backend/05 §7` inventory ↔ §9 design records all agree (extends the existing parity check in `backend/05 §11`).


---

<a id="src022-s015"></a>

## SRC022-S015 — 12. Open decisions

Original source lines 108–111. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Open decisions

None business-level. Platform verification: exact Laravel Cloud scheduler invocation primitive and daemon supervision semantics — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` (tracked with `infrastructure/01`'s verification list).


---

<a id="src022-s016"></a>

## SRC022-S016 — 13. Dependencies / implementation notes

Original source lines 112–114. Mapping: document-level fallback. Review queue: E5.06, E6.03, E7.10, E10.05, E12.03, E13.01, E15.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Dependencies / implementation notes

Advisory-lock key registry (stable ints per task) lives beside the fan-out map in Kernel (`backend/05 §13`) so collisions are visible in review. The §9 template is enforced by the Queue/Worker PR checklist (`implementation/04 §8`) — a scheduled task without its design record does not merge.
