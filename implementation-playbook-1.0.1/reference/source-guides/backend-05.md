# Source guide — backend/05

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md](../baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md). SHA-256: `938045fd7ed87c7ff17d6d6b5745cc92055fcf28e03ee594f3039e09a7d699aa`.

Primary planning allocation: [E5](../../engineering/E05/README.md). Consuming work packages: [E0.05](../../engineering/E00/E0.05/README.md), [E2.07](../../engineering/E02/E2.07/README.md), [E4.06](../../engineering/E04/E4.06/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E5.05](../../engineering/E05/E5.05/README.md), [E5.06](../../engineering/E05/E5.06/README.md), [E8.04](../../engineering/E08/E8.04/README.md), [E10.02](../../engineering/E10/E10.02/README.md), [E11.01](../../engineering/E11/E11.01/README.md), [E11.04](../../engineering/E11/E11.04/README.md), [E11.05](../../engineering/E11/E11.05/README.md), [E11.06](../../engineering/E11/E11.06/README.md), [E12.02](../../engineering/E12/E12.02/README.md), [E12.03](../../engineering/E12/E12.03/README.md), [E15.02](../../engineering/E15/E15.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC021-S001: Document preamble and metadata](#src021-s001)
- [SRC021-S002: BACKEND 05 — QUEUE JOBS AND OUTBOX](#src021-s002)
- [SRC021-S003: Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register](#src021-s003)
- [SRC021-S004: 1. Purpose](#src021-s004)
- [SRC021-S005: 2. Scope / Non-goals](#src021-s005)
- [SRC021-S006: 3. The outbox pipeline (normative)](#src021-s006)
- [SRC021-S007: 4. Queue topology](#src021-s007)
- [SRC021-S008: 5. Job coding standards (normative)](#src021-s008)
- [SRC021-S009: 6. Consumer dedup & fan-out examples](#src021-s009)
- [SRC021-S010: 7. Scheduler inventory (consolidated)](#src021-s010)
- [SRC021-S011: 8. Laravel hazard register (normative mitigations)](#src021-s011)
- [SRC021-S012: 9. Failure modes](#src021-s012)
- [SRC021-S013: 10. Observability](#src021-s013)
- [SRC021-S014: 11. Tests / acceptance criteria](#src021-s014)
- [SRC021-S015: 12. Open decisions](#src021-s015)
- [SRC021-S016: 13. Dependencies / implementation notes](#src021-s016)
- [SRC021-S017: Addendum (audit corrections) — new scheduled-task inventory rows](#src021-s017)
- [SRC021-S018: 14. Release 2.0 worker contracts](#src021-s018)

<a id="src021-s001"></a>

## SRC021-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.3.1
---


---

<a id="src021-s002"></a>

## SRC021-S002 — BACKEND 05 — QUEUE JOBS AND OUTBOX

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 05 — QUEUE JOBS AND OUTBOX

---

<a id="src021-s003"></a>

## SRC021-S003 — Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Asynchronous execution: the outbox pipeline, queue topology, job standards, and the Laravel hazard register

**Classification:** NORMATIVE. Normative owner of: outbox publisher design, queue topology/naming, job coding standards, retry/backoff/dead-letter policy, and the Laravel-specific hazard mitigations. Scheduler *inventory* is consolidated here; individual job semantics belong to their owning domain docs. Infrastructure sizing: `infrastructure/06`.
**Source requirements:** Spec §29.4–29.5, §29.12–29.13, §29.15.8, §30.4, §31; `backend/04 §4`; `database/02 §5.14` (outbox DDL).

---


---

<a id="src021-s004"></a>

## SRC021-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make every asynchronous effect of a financial commit reliable (at-least-once + consumer dedup), tenant-safe, and incapable of becoming a second financial authority.


---

<a id="src021-s005"></a>

## SRC021-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Outbox publishing, queue jobs, schedulers, retries, DLQ. Not: realtime transport (`domains/17`), Telegram delivery specifics (`domains/16`), worker fleet sizing (`infrastructure/06`).


---

<a id="src021-s006"></a>

## SRC021-S006 — 3. The outbox pipeline (normative)

Original source lines 26–51. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. The outbox pipeline (normative)

```text
Financial/state DB transaction
  └─ INSERT outbox_messages (…status PENDING)          # the ONLY async trigger
       (backend/04 §4 rule 1; database/02 §5.14)

Publisher workers (N per shard):
  loop:
    SELECT … FROM outbox_messages
      WHERE status IN ('PENDING','FAILED') AND available_at <= now()
      ORDER BY id  LIMIT batch
      FOR UPDATE SKIP LOCKED;                          # parallel-safe claim
    for each: dispatch consumer job(s) per event_type fan-out map
              → status PUBLISHED, published_at
    on dispatch failure: attempt_count++, backoff via available_at,
              → FAILED; attempts > max ⇒ DEAD + P2 alert
```

Rules:

1. **Ordering:** per-resource order is preserved by consumers via `resource_version` comparison, not by global queue ordering (queues don't guarantee it). Consumers ignore events older than the version they've already applied; UI consumers re-fetch authoritative state anyway (Spec §11A.3–11A.5).
2. **At-least-once everywhere:** duplicate publish is legal; every consumer dedupes on `event_id` (idempotent handlers; UI transport dedupe in `domains/17`).
3. **Purge:** PUBLISHED rows deleted after the retention window (`database/02 §8`); DEAD rows retained + alerted (runbook `operations/08`).
4. **The publisher does no business logic** — it maps event_type → consumer jobs (fan-out map is a Kernel constant next to the event registry, `backend/03 §7`).


---

<a id="src021-s007"></a>

## SRC021-S007 — 4. Queue topology

Original source lines 52–65. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Queue topology

```text
queue:financial-recovery   ProviderOperation Phase-B execution + §4.1 recovery
queue:fanout               outbox consumer jobs (freeze fan-out, notification
                           builders, realtime publish, telegram dispatch)
queue:notifications        delivery attempts (in-app persist, push)
queue:telegram             telegram sends (isolated: third-party latency)
queue:reports              exports, heavy reads
queue:maintenance          purges, hygiene sweeps, aggregates
```

Choices: financial-recovery is isolated so provider latency/backlog never starves fan-out; telegram isolated for the same reason (Spec §10.5 outage tolerance); per-tenant queues are rejected (operational sprawl) — tenant fairness is handled by batch interleaving + per-tenant rate ceilings in consumers. Priorities/concurrency per queue: `infrastructure/06`.


---

<a id="src021-s008"></a>

## SRC021-S008 — 5. Job coding standards (normative)

Original source lines 66–75. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Job coding standards (normative)

1. **Payloads:** scalar IDs + `tenant_id` + `schema_version` only. **Never serialized Eloquent models** for financial data (stale snapshots + tenant-scope hazards — Spec §29.13.3, §29.15.8). A base `PlatformJob` enforces shape.
2. **Tenant context:** job middleware binds TenantContext from payload before handle() and clears after (`backend/07 §6`); any tenant-scoped query without it throws — including in workers, where auth-derived context does not exist. Cross-tenant jobs (SaaS sweeps) must declare SaaSContext explicitly.
3. **Dispatch semantics near transactions:** consumer/side-effect jobs are *not* dispatched from inside financial closures at all (outbox is the trigger). For sanctioned non-financial dispatches adjacent to any transaction: `afterCommit()` mandatory (a plain `dispatch()` inside an open transaction can execute before commit and see nothing / act on nothing — hazard H1, §8).
4. **Idempotent handle():** every job re-checks its CAS/state predicate first; duplicate delivery is a no-op by construction (`backend/04` rule 4).
5. **Bounded retries with jittered exponential backoff**; retry only on retryable classes (infra errors); guard-rejection outcomes (state already advanced) complete successfully as no-ops, they are not failures.
6. **No provider calls in jobs that also open financial DB transactions in the same code path** — jobs follow the same Phase A/B/C separation (the job *is* Phase B or Phase C execution, `backend/04 §4`).
7. **Timeouts** set per queue class; long provider timeouts only on financial-recovery with matching worker timeout margins (`infrastructure/06`).


---

<a id="src021-s009"></a>

## SRC021-S009 — 6. Consumer dedup & fan-out examples

Original source lines 76–82. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Consumer dedup & fan-out examples

- `agent.status_changed(BLOCKED|RISK_FROZEN)` → `FreezeProcessingWithdrawalsForAgent` (per-withdrawal CAS Flow 13 — duplicate fan-out harmless), `RevokeAgentSessions`, notification builder.
- `withdrawal.payout_claimed` → `ExecuteProviderOperation(confirmWithdrawal)` on financial-recovery.
- `deposit.confirmed` → realtime publish + notification + report projector.
- `pending_reversal.created` → P1 alert job + freeze fan-out (same as status change; deduped by event_id at each consumer).


---

<a id="src021-s010"></a>

## SRC021-S010 — 7. Scheduler inventory (consolidated)

Original source lines 83–108. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Scheduler inventory (consolidated)

| Job | Cadence | Owner doc | Notes |
|---|---|---|---|
| Deposit expiry scan | 1m | domains/07 §5.3 | keyset over `ix_deposit_expiry`, per-row CAS |
| ProviderOperation recovery scan | 1m | backend/04 §4.1 | `ix_provop_recovery`; per-op backoff state |
| Outbox DEAD/aging alert | 5m | here | count+age thresholds |
| Hold/exposure hygiene sweep | 5m | database/03 §5.4 | aged-ACTIVE + terminal-parent P1 |
| PendingReversal aging alert | 15m | domains/06 §7 | never posts |
| Reconciliation suites | per-suite (15m–daily) | operations/03 | mismatch classes |
| Presence aggregate rollup | 5m | domains/13 | Redis→durable |
| Ranking scheduled runs | tenant cron | domains/14 | timezone-aware, run_now support |
| Idempotency purge | hourly | api/08 | `expires_at` |
| Outbox PUBLISHED purge | hourly | here | retention window |
| DRAFT manual-deposit purge | daily | domains/09 §4 | non-financial |
| Checkout session expiry | 5m | domains/18 | status flip only |
| SLA breach escalation scan | 1m | domains/07 §5.4 | notification tiers |
| Aggregate/report projections | 15m–daily | domains/20 | read models |
| Tenant float-control projector | 15m WINDOWED (per-day period keys) | domains/26 §5 | rebuildable read model; backfill in order — CHG-0005 |
| Funding-request review-SLA scan | 1m | domains/29 §7 | `review_sla_at` breach ⇒ finance-queue alert tier + Health entry; never auto-approves/rejects — CHG-0005 |
| Daily statement generation (reconciliation feed) | at or after end of historical day window, conditional on successful exclusive admission/drain/capture | api/02 §8; domains/20 §2.9 | Capture complete canonical rows/control inputs and checkpoint atomically; publish immutable revision afterward. Keep CLOSING on failure; corrections create new revisions and durable notices, never rewrite. G is a monitoring budget only. |
| Feature effective-vs-enabled divergence scan | nightly (config suite) | domains/28 §4/§8 | detection only — CHG-0005 |
| Emergency-control expiry / forgotten-brake alarm | 1m | domains/23 §5 | auto-deactivation at `auto_expires_at`; age alarm per scope kind — CHG-0005 |

Scheduler standards: every task idempotent + overlap-guarded (`withoutOverlapping` on a per-tenant or global mutex as appropriate); tenant-iterating tasks chunk tenants and bind TenantContext per chunk; missed-run tolerance documented per job (all above are catch-up-safe by CAS/wall-clock predicates).


---

<a id="src021-s011"></a>

## SRC021-S011 — 8. Laravel hazard register (normative mitigations)

Original source lines 109–125. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Laravel hazard register (normative mitigations)

*Source: Spec §31 risk items; each is a known framework default that is wrong for this platform.*

| # | Hazard | Mitigation (enforced by) |
|---|---|---|
| H1 | `dispatch()` inside an open transaction runs pre-commit | Outbox-only for financial triggers; `afterCommit()` for sanctioned non-financial; static scan forbids bare dispatch in closure scopes (`implementation/03`) |
| H2 | `DB::transaction($fn, attempts)` deadlock retry re-executes closures | Closures pure-DB only ⇒ retry safe (`backend/04 §4` rules 1–2); provider calls structurally outside |
| H3 | Queued listeners performing financial writes | Prohibited; financial async work = named jobs from outbox only (`backend/01 §3`) |
| H4 | Serialized Eloquent models in payloads (stale/unscoped) | §5.1 payload rule + base-class enforcement |
| H5 | Tenant global scopes silently absent in workers/CLI | TenantContext throw-on-missing everywhere incl. workers (`backend/07 §4`); no reliance on auth-derived scoping |
| H6 | Model observers/events firing side effects mid-transaction | No observers-with-writes on financial models (architecture test) |
| H7 | `lockForUpdate()` outside transactions silently useless | Kernel/Financial API only exposes locking inside `DB::transaction` (`backend/04 §4` rule 3) |
| H8 | Default queue retries duplicating effects | §5.4 idempotent-handle rule + permanent-dedup backstops (`backend/04 §30.2`) |
| H9 | `retry_after` < job runtime ⇒ concurrent duplicate execution | Per-queue `retry_after` > max timeout with margin (`infrastructure/06`); uniqueness backstops as last resort |
| H10 | Cache/Redis treated as truth (e.g., permission cache, presence) | Authority rules Spec §29.4; caches versioned + invalidation events; financial reads never from cache |


---

<a id="src021-s012"></a>

## SRC021-S012 — 9. Failure modes

Original source lines 126–129. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Failure modes

Publisher down ⇒ outbox accumulates; commits unaffected; backlog alarm (`operations/08`). Queue store down ⇒ same posture; workers resume on recovery; consumers' idempotency absorbs replays. Worker crash mid-job ⇒ retry after `retry_after`; CAS no-op if already done. Poison message ⇒ bounded retries → DEAD → runbook. Fan-out partially delivered ⇒ per-consumer event_id dedup makes re-publish safe.


---

<a id="src021-s013"></a>

## SRC021-S013 — 10. Observability

Original source lines 130–133. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Observability

Metrics: outbox lag (oldest PENDING age — the headline number), publish rate, DEAD count, per-queue depth/age/throughput/failure rate, job duration histograms, duplicate-delivery no-op counts (visibility into H8/H9 pressure). Alerts: lag thresholds, DEAD>0, financial-recovery depth, scheduler-missed-run detection (heartbeat metrics per task).


---

<a id="src021-s014"></a>

## SRC021-S014 — 11. Tests / acceptance criteria

Original source lines 134–137. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Tests / acceptance criteria

`qa/06`: duplicate job delivery per consumer (no double effects); publisher parallelism (SKIP LOCKED correctness); H1 regression test (bare dispatch in closure fails static scan); crash-mid-fanout replay. `qa/12` chaos: queue loss, worker restart mid-batch, publisher lag injection. Acceptance: every consumer in the fan-out map has an idempotency test; scheduler inventory ↔ registered tasks parity check in CI.


---

<a id="src021-s015"></a>

## SRC021-S015 — 12. Open decisions

Original source lines 138–141. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Open decisions

None (retention windows roll up to ODR §50.8 via `database/02 §8`).


---

<a id="src021-s016"></a>

## SRC021-S016 — 13. Dependencies / implementation notes

Original source lines 142–146. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Dependencies / implementation notes

Sits on `database/02 §5.14`, `backend/04`, `backend/07`; feeds `domains/16–17`, `infrastructure/06`, `operations/08`. Implementation: publisher is a long-running horizon-style worker command with shard parameter; fan-out map + event registry live together in Kernel/Events so adding an event without consumers is visible in review.



---

<a id="src021-s017"></a>

## SRC021-S017 — Addendum (audit corrections) — new scheduled-task inventory rows

Original source lines 147–150. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (audit corrections) — new scheduled-task inventory rows

Per `backend/06 §9` template (full records with their owning epics): **hold-horizon scan** (1-min CONTINUOUS; freezes PROCESSING at horizon with cause HOLD_HORIZON, system-cancels earlier states via `HOLD_HORIZON_SYSTEM` while hold provably live — INV-016) · **stale-IN_FLIGHT scan** (1-min CONTINUOUS; CAS `IN_FLIGHT→AMBIGUOUS` past class timeout + margin — INV-018) · **disposition-completeness sweep** (1-min CONTINUOUS, *repairing*: agents BLOCKED/RISK_FROZEN × withdrawals PROCESSING ⇒ Flow 13 freeze; agents BLOCKED/RISK_FROZEN × AGENT_ASSIGNED ⇒ system redirect `AGENT_UNAVAILABLE_SYSTEM` — INV-019/P1-002, the compensating control for PUBLISHED-at-dispatch fan-out loss) · **withdrawal SLA scan** (DEC-005: `withdrawal_accept_sla` breach ⇒ system redirect; `withdrawal_processing_sla` breach ⇒ escalation case, staff freeze at discretion). Freeze-cause vocabulary: `domains/10 §8.1` (owner; cited, not restated here).


---

<a id="src021-s018"></a>

## SRC021-S018 — 14. Release 2.0 worker contracts

Original source lines 151–156. Mapping: document-level fallback. Review queue: E0.05, E2.07, E4.06, E5.03, E5.05, E5.06, E8.04, E10.02, E11.01, E11.04, E11.05, E11.06, E12.02, E12.03, E15.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Release 2.0 worker contracts

Replace the 1.5.1 elapsed-G proof with `domains/20` admission/drain/capture/publish protocol for every statement, control projection and revision worker. G is an alert/budget only. A closing worker retries a failed capture without publishing FINAL; publication reads durable canonical content only. Day/revision uniqueness and the checkpoint generation prevent duplicate artifacts. Revision notices are append-only durable rows and optional outbox wakeups; client polling remains authoritative.

Debt write-off, external-recovery and transfer-correction approval-expiry jobs settle subject and approval together using owner lifecycles and `backend/04 §5` lock order; they must not claim an approval lock then request an account. Transfer posting is synchronous Flow25, never two separate debit/credit jobs. Post-commit notification failure never reexecutes money. Replay of debt and transfer workers after restart rechecks permanent constraints and exact payload; no retry retains a pre-admission timestamp or backdates finality.
