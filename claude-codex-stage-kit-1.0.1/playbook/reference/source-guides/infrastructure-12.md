# Source guide — infrastructure/12

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md). SHA-256: `92e154cd836a382ab34551dbfdce1c2c98b29db3928aba66dfe80977fa6d9f39`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E3.03](../../engineering/E03/E3.03/README.md), [E10.06](../../engineering/E10/E10.06/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E16.04](../../engineering/E16/E16.04/README.md), [E18.02](../../engineering/E18/E18.02/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U16.04](../../ui/U16/U16.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC099-S001: Document preamble and metadata](#src099-s001)
- [SRC099-S002: INFRASTRUCTURE 12 — SCALE TARGETS](#src099-s002)
- [SRC099-S003: The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against](#src099-s003)
- [SRC099-S004: 1. Purpose](#src099-s004)
- [SRC099-S005: 2. Derivation model](#src099-s005)
- [SRC099-S006: 3. Launch envelope (interim)](#src099-s006)
- [SRC099-S007: 4. M12 envelope (interim)](#src099-s007)
- [SRC099-S008: 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`)](#src099-s008)
- [SRC099-S009: 6. Hot-path implications this envelope settles](#src099-s009)
- [SRC099-S010: 7. Tests / acceptance criteria](#src099-s010)
- [SRC099-S011: 8. Open decisions](#src099-s011)
- [SRC099-S012: 9. Dependencies](#src099-s012)
- [SRC099-S013: 10. New-workload qualification](#src099-s013)
- [SRC099-S014: 11. Bounded statement-capture budgets (CHG-0008; RW-001)](#src099-s014)

<a id="src099-s001"></a>

## SRC099-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/12
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src099-s002"></a>

## SRC099-S002 — INFRASTRUCTURE 12 — SCALE TARGETS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 12 — SCALE TARGETS

---

<a id="src099-s003"></a>

## SRC099-S003 — The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against

Original source lines 11–17. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The launch and 12-month envelopes that load tests, capacity worksheets, and budgets are written against

**Classification:** NORMATIVE for the *shape* of the envelope (which quantities are targets, how each derives from tenant activity, which budgets bind). The **numbers are interim proposals** pending owner sign-off — `OPEN BUSINESS DECISION (DEC-013)`; every load test, alert threshold, and connection budget that cites a number cites it through this document so a single edit re-bases the platform.
**Source requirements:** Spec §48.5 (no numbers — "design for large tenants"), §29.8; `infrastructure/10 §2` tier model, `§4` forecasting; `database/10 §6` partition thresholds, `§9` query budgets; `database/01 §8` connection budgets; `qa/11`; audit P2-008/DEC-013.

---


---

<a id="src099-s004"></a>

## SRC099-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

`qa/11` could not be written and `infrastructure/10`'s "living worksheets" had nothing to live on. This document fixes two envelopes — **Launch** (pilot + design partner) and **M12** (twelve months after first production transaction) — with the derivation next to every number, so the owner replaces inputs, not conclusions.


---

<a id="src099-s005"></a>

## SRC099-S005 — 2. Derivation model

Original source lines 22–25. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Derivation model

Everything derives from six per-tenant inputs (activity envelopes, `infrastructure/10 §4`): registered agents, online-peak agents, daily active players (DAP), deposits/day, withdrawals/day, peak-hour share. Constants used below (change here, nowhere else): sessions per transaction **1.2** (abandonment); iframe poll cadence **3 s** for the first 2 min then **10 s** (server `Retry-After` hint, `api/06 §3`); average active checkout **12 min** ⇒ **≈100 polls/session**; events per transaction ≈ **6** (outbox), audit rows ≈ **8**, state events ≈ **7**; provider operations per deposit **1.3** (credit + lookups), per withdrawal **2.4** (hold + confirm/release + lookups); ledger rows = finality entries + **4 %** staff/batch ops; ledger row ≈ **350 B** incl. indexes; audit row ≈ **600 B**.


---

<a id="src099-s006"></a>

## SRC099-S006 — 3. Launch envelope (interim)

Original source lines 26–47. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Launch envelope (interim)

| Quantity | Value | Derivation |
|---|---|---|
| Tenants | 2 | pilot + design partner (`business/96` B-9) |
| Agents registered / online peak | 150 / 100 | owner input |
| Players registered / DAP | 25,000 / 5,000 | owner input |
| Deposits / withdrawals per day | 6,000 / 1,500 | owner input (≈1.2 deposits per DAP) |
| Transactions per day · peak hour | 7,500 · 1,125 | peak share 15 % |
| Create rate (peak) | **0.31 tx/s** | 1,125 / 3,600 |
| Checkout sessions per day | 9,000 | 7,500 × 1.2 |
| Iframe polls per day · peak | 900,000 · **38 req/s** | 9,000 × 100; 15 % / 3,600 |
| Agent portal (`/sync/state` + reads) | ≈ 2 req/s peak | 100 agents × ~1 req/min + reconnect bursts |
| Realtime events per day | 45,000 | 7,500 × 6 |
| Provider operations per day | ≈ 11,400 | 6,000 × 1.3 + 1,500 × 2.4 |
| Ledger rows per day / year | 7,800 / 2.85 M | 7,500 × 1.04 |
| Ledger storage per year | ≈ 1.0 GB | 2.85 M × 350 B |
| Audit rows per day · storage/yr | 60,000 · ≈ 13 GB | 7,500 × 8 × 600 B × 365 |
| Outbox rows per day (purged) | 45,000 | 7,500 × 6 |
| `api_logs` rows per day | ≈ 1.2 M | polls + API + provider calls (90-day partition-drop, D-50.8 interim) |
| Presence keys (Redis) | ≈ 1,000 | 100 online × ≤2 devices × 4 inputs + margin |


---

<a id="src099-s007"></a>

## SRC099-S007 — 4. M12 envelope (interim)

Original source lines 48–71. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. M12 envelope (interim)

| Quantity | Value | Derivation |
|---|---|---|
| Tenants | 10 | owner input |
| Agents registered / online peak | 3,000 / 1,500 | tier T2 (`infrastructure/10 §2`) |
| Players registered / DAP | 600,000 / 100,000 | owner input |
| Deposits / withdrawals per day | 150,000 / 40,000 | 1.5 deposits per DAP |
| Transactions per day · peak hour | 190,000 · 28,500 | 15 % |
| Create rate (peak) | **7.9 tx/s** | 28,500 / 3,600 |
| Checkout sessions per day | 228,000 | × 1.2 |
| Iframe polls per day · peak | 22.8 M · **950 req/s** | 228,000 × 100; 15 % / 3,600 — **the dominant load**; without the 10 s back-off it would be ≈ 2,300 req/s |
| Agent portal | ≈ 30 req/s peak | 1,500 online agents |
| Realtime events per day | 1.14 M | × 6 |
| Provider operations per day | ≈ 291,000 | 150,000 × 1.3 + 40,000 × 2.4 |
| Ledger rows per day / year | 197,600 / 72 M | × 1.04 |
| Ledger storage per year | ≈ 25 GB | 72 M × 350 B — below the 100 GB conversion threshold (`database/10 §6`); yearly RANGE stays *prepared* |
| Audit rows per day · storage/yr | 1.52 M · ≈ 333 GB | monthly partitions convert **at M6** by projection (12-month > 250 GB rule) |
| `transaction_state_events` per day | 1.33 M | × 7 — monthly partitions convert with audit |
| Outbox rows per day | 1.14 M | purge cadence hourly keeps the pending set < 10 K |
| `api_logs` rows per day | ≈ 30 M | partitioned at launch regardless (`database/10 §6`) |
| Presence keys | ≈ 15,000 | 1,500 × 2 × 4 + margin |
| Registry rows per year | ≈ 70 M | one per submission/claim/manual (permanent; index-cheap inserts) |


---

<a id="src099-s008"></a>

## SRC099-S008 — 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`)

Original source lines 72–90. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Budgets (bind at both envelopes; measured with invariant assertions running — `qa/11`)

| Budget | p99 | Note |
|---|---|---|
| Checkout session create (server time) | 300 ms | excludes provider intent registration wait |
| Iframe poll `GET /checkout/v1/transaction` | 60 ms | one indexed query per poll; no joins to agent tables; cacheable per `resource_version` for 1 s |
| `/sync/state` | 100 ms | version projection only (`domains/17 §6`) |
| Agent action Phase A (confirm/claim) | 400 ms | excludes Phase B; account-lock wait included |
| Routing decision (Stage-1 + first Stage-2 commit) | 1,000 ms | attempts per binding ≤ 3 at p99 |
| Provider op budgets (Phase B) | credit 8 s · hold 8 s · confirm 15 s · release/refund 15 s · lookup 5 s | timeout ⇒ AMBIGUOUS; worker `job timeout < worker timeout < retry_after` (`infrastructure/06 §2`) |
| Outbox lag (oldest PENDING) | 2 s | headline metric (`backend/05 §10`) |
| Financial-recovery pickup latency | 30 s | scales on age, not depth |
| Expiry/SLA/horizon scan lateness | 90 s | 1-min CONTINUOUS class |
| Reconciliation 15-min suites runtime | 5 min | on replica where present |

**Connection budget** (`database/01 §8`, pool of 200): web 80 · financial-recovery 20 · financial 30 · fanout/notifications/telegram/webhooks 40 · reports-exports 10 · maintenance 10 · reserve 10. Headroom rule: any pool at 80 % for 10 min = capacity alert.

**Load-test profiles:** Launch × 3 and M12 × 2 (headroom multipliers) on the seeded production-shape dataset; pass = every budget met **and** reconciliation clean post-run (`infrastructure/10 §5`, `qa/11`).


---

<a id="src099-s009"></a>

## SRC099-S009 — 6. Hot-path implications this envelope settles

Original source lines 91–97. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Hot-path implications this envelope settles

1. The iframe poll is the throughput problem, not the ledger. Server-driven back-off, `resource_version` short caching, and an index-only query are required at E9; a session-scoped push channel (revisiting D-L9) becomes worthwhile above ≈ 1,500 req/s.
2. Per-agent lock rate is trivial (M12: one busy agent ≈ 200 transactions/day); contention only appears in synthetic 100-way tests — keep them, but do not design around them.
3. Audit/state-event growth dominates storage; partition conversion for those two tables must be planned at M6, not "when thresholds hit".
4. Registry inserts (70 M/yr) are index-cheap; keep `external_transaction_refs` unpartitioned (uniqueness) and monitor bloat.


---

<a id="src099-s010"></a>

## SRC099-S010 — 7. Tests / acceptance criteria

Original source lines 98–101. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Tests / acceptance criteria

`qa/11` suites parameterized from §3–§5 (single source: this document's values exported as a fixture); alert thresholds in `infrastructure/08` reference budget names, not literals; capacity dashboards show actual-vs-envelope per quantity (`infrastructure/10 §4`). Acceptance: every §5 budget has a test; every §3/§4 quantity has a dashboard series; changing a number here changes tests and alerts without code edits.


---

<a id="src099-s011"></a>

## SRC099-S011 — 8. Open decisions

Original source lines 102–105. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Open decisions

`DEC-013` — the owner confirms or replaces the inputs (agents, DAP, per-DAP transaction rates, tenant count); the derivation and budgets stand unless engineering re-bases them with evidence.


---

<a id="src099-s012"></a>

## SRC099-S012 — 9. Dependencies

Original source lines 106–109. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies

`infrastructure/04/05/06/08/10`, `database/01/10`, `api/06`, `domains/17`, `qa/11`, `backend/05`.


---

<a id="src099-s013"></a>

## SRC099-S013 — 10. New-workload qualification

Original source lines 110–113. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. New-workload qualification

The original envelope estimates remain interim inputs, not measured certification for Flow 25 or statement capture. Extend the capacity worksheet and `qa/11` runs with `infrastructure/10 §7`: tenant admission contention, retained canonical bytes/revisions, transfer pairs and recipient Flow 23 work. Capture correctness and bounded primary load must both be demonstrated before enablement; replica query budgets do not certify primary capture.


---

<a id="src099-s014"></a>

## SRC099-S014 — 11. Bounded statement-capture budgets (CHG-0008; RW-001)

Original source lines 114–136. Mapping: document-level fallback. Review queue: E3.03, E10.06, E14.02, E16.04, E18.02, U15.02, U16.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Bounded statement-capture budgets (CHG-0008; RW-001)

This section is the single numeric owner for `domains/20 §2.9.4`. These are **proposed engineering defaults, not measured results or approved production capacity**. They add acceptance targets without changing the public v2 response shape. The deployment record pins the policy version and measured tier; business volume inputs remain DEC-013.

| Policy key | Proposed default | Measurement / behavior |
|---|---|---|
| `report_gate_writer_wait_p99_ms` | 250 ms | Wall-clock delay from a financial writer's shared admission request to acquisition, including contention caused by closers; record failed waits as well as successful samples. This is a component of, not an addition to, existing Phase-A/Phase-C latency budgets. |
| `report_capture_exclusive_hold_p99_ms` | 500 ms | From exclusive admission acquisition until its release on commit/rollback, including source copy, integrity checks and commit. |
| `report_capture_cancel_deadline_target_ms` | 1,000 ms | Operational target to cancel/roll back an overlong capture and confirm lock release. It is not a theorem bounding transaction age. A tested independent watchdog handles multiple short statements, stalled clients and commit uncertainty; failure to confirm release raises an incident and suspends further captures for that tenant. |
| `report_capture_acquire_timeout_ms` | 100 ms | Upper target for a bounded exclusive-acquisition attempt. Prefer a nonblocking try-lock, immediately ending a failed transaction; never sleep/retry while holding a transaction or queue unbounded exclusive contenders. |
| `report_capture_attempt_interval_ms` | 1,000 ms | Minimum cooldown after the previous attempt has ended and its gate release is confirmed, before the same tenant starts another attempt. Failed/no-lock attempts also complete the cooldown; retries, automated closure, feeds and backfill share it. One in-flight attempt per tenant. Queue/coalesce callers outside PostgreSQL transactions. |
| `report_capture_max_rows` | Required per tier | No universal default. Bound the entire capture, not the response page; record the largest complete supported day and feed scope used to qualify this limit. |
| `report_capture_max_bytes` | Required per tier | No universal default. Bound captured canonical source/control content before commit; independently budget retained bytes, indexes and derived artifacts in the capacity worksheet. |

**Byte-accounting basis.** Pin `report_capture_byte_accounting_version = pg-jsonb-utf8-v1` with the tier policy. The logical payload size is the sum of `octet_length(convert_to(canonical_row::text,'UTF8'))` over every captured row, plus the same PostgreSQL JSONB-text UTF-8 byte count for captured `totals` and `control_inputs` (SQL NULL contributes zero). Count the values persisted by the transaction; page size, compressed transfer bytes, estimated row widths and character counts are not substitutes. This accounting serialization is distinct from final RFC8785 canonicalization outside the gate.

The limit covers logical JSON payload; fixed relational metadata, heap/index/TOAST/WAL, work memory and final canonical artifacts have separate measured storage/working-set budgets. Record actual logical count and accounting version with each capture's audit/policy evidence. Any accounting-version or schema change that changes this basis requires tier requalification; do not silently compare a new basis with an old ceiling.

No configured row/byte ceilings, missing watchdog/lock-release proof, or missing successful largest-scope load run means capture/publication is not enabled for that tier. An implementation must not infer capacity from the 200-row response page limit or the 31-day requested-span ceiling. The largest supported indivisible daily statement must fit its measured plan; a day cannot be silently truncated or published as independently final fragments.

Acceptance uses Launch ×3 and M12 ×2 with concurrent normal writers, recovery, transfers, historical corrections and abusive/repeated report requests. Show aggregate writer p99 as well as per-tenant distributions, exclusive duration, cancellation latency, failure rate, queue fairness and checkpoint/capture consistency. Repeated short captures must not starve writers. Measurements must include refused/aborted attempts and missing-telemetry status; success-only latency does not qualify a tier.

Tune a failed plan, narrow an investigative feed query, or retain CLOSING and defer publication. Raising a ceiling requires a new measured tier qualification and recorded policy change; removing the gate, asserting completeness from elapsed time, or treating a replica as capture proof is prohibited.
