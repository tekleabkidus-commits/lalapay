---
doc_id: infrastructure/10
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---

# INFRASTRUCTURE 10 — SCALING & CAPACITY
## Growth tiers, hot-spot strategy, and the line that never moves

**Classification:** NORMATIVE for the tier model and the correctness-over-throughput rule. Physical sizing numbers are living capacity worksheets referenced from here; this document fixes *strategy*.
**Source requirements:** Spec §29.8 (scaling never replaces financial serialization); master prompt §43 tiers; `database/03 §3.1`, `database/02 §8`.

---

## 1. The line that never moves (normative)

Per-agent float serialization (the account row lock) is the correctness mechanism and is **never** weakened for throughput (Spec §29.8; `database/03 §3.1`). Scaling work happens *around* it: an individual agent's financial throughput ceiling is one lock's serial rate — which is fine, because one human agent's real-world transaction rate is orders below it. Platform scale = many agents in parallel, not faster single-agent serialization. Any optimization proposal touching the lock model is an architecture-review escalation, full stop.

## 2. Tier model (master prompt §43)

| Tier | Agents | What changes | What doesn't |
|---|---|---|---|
| T1 | 10–100 | baseline topology | everything below |
| T2 | 1,000 | worker pools scale out; read-model projectors mandatory for dashboards; presence key volume fine (Redis sizing) | schema, locks, flows |
| T3 | 10,000 | read replicas active (reporting/projector offload, `infrastructure/04 §3`); partitioning activates for the `database/02 §8` high-growth set; routing Stage-1 sharding (per-tenant candidate computation parallelism); realtime fan-out capacity (V6 path) | financial paths still primary-only |
| T4 | 100,000 | analytics offloading to a warehouse-class store (read-side extraction — the sanctioned extraction edge, `backend/01 §2`); tenant-cohort worker sharding; edge/regional considerations study | the monolith's financial core; PostgreSQL as sole authority |

Tier transitions are planned events with capacity worksheets + load-test evidence (`qa/11`), gated on DR-drill greenness (`infrastructure/09 §6`).

## 3. Hot-spot register & mitigations (all lock-preserving)

- **Float account rows** (busy agents): expected; mitigate contention *observation* (lock-wait metrics per account decile) and keep transactions short (pure-DB closures already are); no batching of unrelated agents' operations into shared transactions. The explicitly related two-account Flow 25 pair is the documented exception (`backend/04`); both legs and any recipient recovery commit atomically.
- **Outbox table**: SKIP LOCKED claims scale with shards (`backend/05 §3`); publish-purge keeps it small.
- **Registry/inbox uniques**: insert-arbitration is index-cheap; monitor index bloat.
- **Counters/capacity checks**: per-agent counter rows or atomic Redis advisories (advisory only; binding checks stay in-transaction).
- **Routing candidate computation**: Stage-1 is embarrassingly parallel per tenant (`domains/12 §2`); scale horizontally.
- **/sync/state**: version-projection query kept index-only; per-session rate limits (`domains/17 §6`).

## 4. Load forecasting

Per-tenant activity envelopes (deposits/withdrawals/agent/day distributions) drive worksheets; capacity dashboards track actual-vs-forecast (`infrastructure/08 §5`); growth alerts fire at 60/80% of tier ceilings with tier-transition lead time.

## 5. Tests / acceptance criteria

`qa/11` load suites per tier transition: routing contention at target agent counts (the 100-way test scaled), sync-state under session fleets, outbox throughput, presence key churn — with the pass criterion including *correctness assertions under load* (reconciliation clean post-run), not just latency numbers (master prompt §43 closing rule). Acceptance: tier worksheets exist and are refreshed per transition; zero lock-model changes in any optimization PR (review-checklist item).

## 6. Dependencies

`database/02 §8`, `database/03/10`, `backend/01/05`, `domains/12/17`, `infrastructure/04/05/06/08/09`, `qa/11`.

## 7. Statement capture and transfer capacity

Measure tenant admission wait and primary capture duration at Launch and M12 volumes, including simultaneous report callers; reuse only matching durable captures with proven scope/version coverage, bound request concurrency and apply backpressure under domains/20 §2.9.4 and infrastructure/12 §11. Financial correctness cannot be replaced by a replica or guessed cutoff to satisfy a latency budget. Capacity worksheets include paired transfer rows, correction pairs, canonical capture bytes, retained revisions and notice growth; the earlier 4% staff-operation assumption is not proof that these new workloads fit. Benchmark before feature enablement.

### 7.1 Scope qualification worksheet (CHG-0008; RW-001)

For each tier record: largest lineage/day, largest tenant-control/day, largest normalized feed query, projected row count and retained source/control bytes, policy row/byte ceilings, qualifying query plans/indexes, correction burst, backfill backlog, and concurrent caller profile. Distinguish capture cost from later serialization/download cost and from retained 24-hour feed snapshots. A tenant checkpoint is an admission floor; it does not prove all lineages or historical dates have persisted captures.

Normal closure and historical backlog use complete bounded scopes, not a whole-tenant-history copy. Many small feed requests also consume the shared per-tenant attempt budget. A complete day that cannot fit the qualified plan blocks publication enablement for that tier. Any future immutable-base/delta optimization needs an independently reviewed coverage, source-version, historical-correction, control-input and retention proof before it replaces complete captures.
