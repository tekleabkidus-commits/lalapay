---
doc_id: qa/11
doc_version: 1.3.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---

# QA 11 — LOAD / PERFORMANCE TESTS
## Per-tier load suites — with correctness asserted under load, not just latency

**Classification:** NORMATIVE. Owns the load-suite inventory and the correctness-under-load rule. Gates tier transitions + release. Tier model: `infrastructure/10 §2`.
**Source requirements:** `infrastructure/10` (all), Spec §29.8, §43 (master prompt); `qa/05/06`.

---

## 1. The rule that separates this from a benchmark (normative)

Every load scenario asserts **correctness under load** alongside latency/throughput: after each run, the `qa/05` invariant battery and reconciliation (`operations/03`) must be clean. A scenario that hits its latency target but leaves drift, orphan holds, or a doubled effect is a **failure** (master prompt §43 closing rule; `infrastructure/10 §5`). Throughput is never bought by weakening the float lock (`infrastructure/10 §1`) — load results that would tempt that are escalations, not optimizations.

## 2. Scenario inventory (per tier target, `infrastructure/10 §2`)

**Routing contention at scale:** the 100-way float race (`qa/06 R1`) scaled to tier agent counts across many tenants concurrently — assert reservations never exceed AVAILABLE at volume, latency within SLO, fairness dispersion bounded (`domains/12 §9`).

**Confirmation/claim throughput:** sustained deposit-confirm and withdrawal-claim rates per tenant — Phase A/C latency histograms, lock-wait on float rows per decile (`infrastructure/04 §5`), no timeout-kill spikes (`infrastructure/06 §5`).

**Sync-state under session fleets:** many concurrent agent sessions polling `/sync/state` + reconnect storms — the version-projection query stays index-only and within its rate-limit budget (`domains/17 §6`).

**Outbox/fanout throughput:** high event-emission load — publisher SKIP-LOCKED scaling, outbox lag headline metric within budget, no consumer double-effects at volume.

**Presence heartbeat load:** tier-count agents heartbeating — Redis command latency/memory headroom, no eviction (`infrastructure/05 §3`), aggregate rollup keeps up.

**Provider-recovery backlog:** induced ambiguity wave — financial-recovery pool drains within age SLO without new-intent storms (circuit interplay).

**Report/export load:** ordinary report/export reads may use eligible replicas with correct "data as of" labeling. Proven statement/checkpoint capture uses the primary and admission protocol (`domains/20`); measure bounded gate wait, capture duration and primary contention under concurrent financial writes. Serve persisted artifacts for repeated downloads. A stale replica or primary-load budget cannot justify premature FINAL or bypassing the capture gate.

## 3. Method & data

Production-shaped generators (distribution + volume, `infrastructure/02 §4`); ramp + soak profiles; run in staging at the target tier's shape; the concurrency harness (`qa/06 §1`) reused for the contention scenarios so lock semantics are real (right pooler mode). Baselines tracked per release; regressions (latency or correctness) block tier sign-off.

## 4. Acceptance criteria

Each tier transition gated on its scenario set green **including the post-run invariant/reconciliation check**; capacity worksheets (`infrastructure/10 §4`) validated against measured results; no scenario passes on latency alone with correctness red; four-consecutive-green DR-drill coupling for scale growth (`infrastructure/09 §6`).

## 5. Dependencies

`infrastructure/04/05/06/09/10`, `qa/05/06`, `operations/03`, `domains/12/17`.


## Addendum (CHG-0005) — parameterization

All scenario targets in §2 are parameterized from `infrastructure/12 §3–§5` (Launch and M12 envelopes, p99 budgets) — DEC-013 interim numbers; a change there re-bases every scenario. New scenarios: reconciliation feed listing under the `provider` profile at the M12 transaction envelope (keyset pagination, R21 index) and daily statement generation for the largest tenant within the nightly window (`api/02 §8`); cap arithmetic under the account lock at peak routing rate (`domains/24 §6`) with the AVAILABLE ≥ 0 invariant asserted.

## Release 2.0 conformance obligations (CHG-0007)

Measure normal/corrective two-account transfers under hot parents, concurrent reparent/credit/recovery, and statement exclusive admission capture under peak report volume. Record p99 admission wait/capture duration, pages/artifact size, notice backlog and fairness; lock contention fails publication to CLOSING with alert, never unsafe finality. Bound snapshot sizes/date windows and 24h feed snapshot expiry per api02. No throughput target is a reason to bypass gate/account locks.

## 6. Bounded capture qualification (CHG-0008; RW-001)

Run against the actual PostgreSQL/pooler/worker configuration with the policy from `infrastructure/12 §11`. These are required future application tests; this documentation release supplies no performance or runtime PASS.

1. At Launch ×3 and M12 ×2, capture the largest supported complete lineage/day, tenant-control/day and normalized feed query during active financial writes. Assert row/byte ceilings, p99 admission/hold budgets, existing financial action budgets and post-run reconciliation simultaneously.
2. Flood same-tenant callers across credentials, days, feed filters and backfill. Assert one in-flight attempt, minimum attempt interval including failures, queue/coalescing outside transactions, bounded retries and no writer starvation; a response page limit is never a materialization limit.
3. Exceed rows/bytes and inject an overlong multistatement capture, client crash and uncertain commit/cancellation. Verify atomic evidence/checkpoint outcome, confirmed release or incident/suspension, no partial FINAL, and continued serving of a prior FINAL revision. Measure aborted and failed attempts.
4. Queue a correction to an old finalized day, request a different lineage and earlier feed interval after another scope advanced H, and seed an event exactly at the previous cutoff. Require complete scoped contents; a new-event delta or tenant H alone cannot satisfy these cases.
5. Bootstrap/backfill many historical days with live guarded writers. Each published scope must have its own complete capture and version evidence; no mixed-time batch reconstruction, silent truncation, or checkpoint initialized to wall time. An outside-gate optimization must separately prove an immutable baseline and catch-up handoff.

Save policy, plans, dataset shape, histograms, row/byte measurements and outcomes in the tier's release evidence. An untested ceiling or a failed largest indivisible day leaves that tier unqualified; do not solve the failure by skipping invariants.
