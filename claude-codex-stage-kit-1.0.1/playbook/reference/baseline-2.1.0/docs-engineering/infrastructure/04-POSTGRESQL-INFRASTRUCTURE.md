---
doc_id: infrastructure/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# INFRASTRUCTURE 04 — POSTGRESQL INFRASTRUCTURE
## The financial database: session settings, pooling, replicas, maintenance, health

**Classification:** NORMATIVE for connection/session policy and replica usage rules; managed-service specifics carry V4 register verification (`infrastructure/01 §3`).
**Source requirements:** `backend/04 §4.6` (bounded waits), `database/01–03/10–11`, Spec §29.8, §37.4.

---

## 1. Session settings (normative values — the `backend/04 §4.6` contract)

Financial connection class:

```text
lock_timeout                     3s      (locked-row waits bounded; aborted
                                          pure-DB closures retry safely)
statement_timeout                10s     (financial statements; report class
                                          uses a separate 60s profile)
idle_in_transaction_session_timeout 15s  (abandoned transactions can't pin locks)
```

Values are tunable-class config (`infrastructure/02 §2`) with these as reviewed defaults; changes require noting the `backend/04` retry-safety rationale. Connection profiles are `financial` (above), `reporting` (longer statements, read-only role) and the bounded primary `report-capture` writer role (`database/01`, restricted to capture/publication/checkpoint tables) — profile selection is repository-level, not per-query improvisation.

## 2. Pooling

Managed pooling per platform (V4 — `VERIFY` mode: transaction-pooling vs session-pooling matters: **transaction pooling is incompatible with session-level advisory locks and session settings unless configured per-transaction** — the hierarchy advisory lock (`domains/03 §3`) and profile settings must be validated under the actual pooler mode; fallback: `pg_advisory_xact_lock` variants + per-transaction SETs, both compatible with transaction pooling — adopt these forms from the start to be pooler-agnostic (normative implementation rule). Pool sizes per compute role sized in `database/10` capacity work.

## 3. Replicas

Read replicas (when V4 confirms offering) serve **only**: reporting profile queries, read-model projectors, reconciliation *readers* (verdicts re-checked on primary before any alert-classed conclusion where lag could mislead). Authoritative statement capture and closure-checkpoint advancement run on primary under the dedicated admission protocol; replicas may serve only already-committed frozen artifacts with their availability/version checks. **Never**: anything in a financial flow, AVAILABLE computation, guard reads, `/sync/state` (agent-facing truth stays primary — staleness there undermines the trust anchor, `frontend/06 §4`). Replica lag is a first-class metric with report-surface "data as of" propagation (`domains/20 §4`).

## 4. Maintenance & hygiene

Autovacuum tuned for the hot tables (float accounts, transaction tables — small, update-heavy: aggressive settings; append-only giants: default+partition strategy); INVALID-index detection (`database/11 §9.1`); bloat monitoring on the update-heavy set; `pg_stat_statements`-class query telemetry feeding the slow-query review; partition pre-creation job when `database/02 §8` candidates activate (`database/11 §9.4`).

## 5. Health & alerts

Connection saturation per profile, lock-wait/deadlock rates (deadlock spikes = lock-order regression signal → `backend/04 §5` review), statement-timeout rates, replication lag, txid wraparound headroom, storage growth vs forecast. P1: primary unavailability (runbook `operations/06`), sustained lock-timeout spike on financial profile.

## 6. Tests / acceptance criteria

Session-setting presence tests per profile (boot-time validation); pooler-mode compatibility suite (advisory-xact-lock + per-txn SET forms under the verified mode); replica-usage audit (no financial-path query on replica — repository-profile static check); timeout-behavior chaos entries (`qa/12`: lock-timeout injection ⇒ clean retry). Acceptance: V4 fully dispositioned; the pooler-agnostic forms adopted repo-wide.

## 7. Dependencies

`backend/04`, `database/01–03/10–11`, `infrastructure/01/08`, `operations/06`, `qa/12`.

## 9. Statement admission deployment gate (CHG-0007)

Provision the transaction advisory admission protocol of `database/01`/`domains/20` on every writer connection class, including workers, callbacks, imports, administrative commands and recovery. No prepared financial transactions or bypass writers are permitted. Verify shared/exclusive transaction-lock behavior through the actual pooler; no session-affinity assumption. Statement/idle timeouts are liveness controls, not a mathematical commit cutoff. Where transaction_timeout is available on the selected PostgreSQL version it is additional whole-transaction protection, with version/effectiveness tested; closure correctness still relies on drain/capture and durable watermark.

Publication uses primary committed data. Failover, missing policy/history or capture-integrity failure disables FINAL publication and emits an operational alert until reconciled. Establish measured capture duration and writer admission wait budgets before production; do not weaken the protocol to meet a latency target.

