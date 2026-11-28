---
doc_id: infrastructure/08
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---

# INFRASTRUCTURE 08 — OBSERVABILITY
## Logs, metrics, traces, security events: correlation, the metric catalog, alert philosophy, dashboards

**Classification:** NORMATIVE. Normative owner of: signal conventions, correlation propagation, the metric catalog structure, and alert philosophy. Per-domain metric *definitions* live in their owners and are indexed here (master prompt §39 coverage). Health Center product surface: `operations/02`.
**Source requirements:** Spec §36, §37A telemetry rules; `backend/04 §32` correlation chain; per-domain observability sections throughout the library.

---

## 1. Signals model

**Structured JSON logs** (every line: timestamp, level, tenant_id|null, module, correlation_id, event, redacted context — redaction at the logger, `implementation/03` rules: no PII/secrets/full refs); **metrics** (counters/gauges/histograms; naming `platform_{module}_{name}{unit}`; labels: tenant where cardinality-safe, module, outcome — never unbounded labels like refs); **traces** (request/job spans with correlation as trace anchor; provider calls + DB transactions as child spans); **security events** (the routed audit subclass, `domains/21 §2`, into security telemetry with its own alerting lane). Export paths: V10 register (`VERIFY`).

## 2. Correlation (normative)

One correlation_id minted at every edge (HTTP/callback/job/scheduled-run) and propagated through: HTTP request → DB transaction (log context) → ProviderOperation row → outbox event → queue job → webhook delivery → realtime event → audit rows (`backend/04 §32` chain verbatim). The forensics contract: `domains/21 §6` correlation-pull works because this propagation is complete — a component dropping correlation fails its integration test.

## 3. Metric catalog (index — definitions in owners)

Master-prompt §39 families → owning sections: **Financial** (`backend/04 §32`: CAS/AVAILABLE rejections, Phase-B outcomes, AMBIGUOUS dwell, RECOVERY age, orphan holds, PendingReversal gauges; `database/03 §9` drift=0); **Routing** (`domains/12 §9`); **Presence** (`domains/13 §10`); **Realtime** (`domains/17 §9`); **Queues/Outbox** (`backend/05 §10`, `infrastructure/06 §5`); **Providers** (`domains/19 §8`); **DB** (`infrastructure/04 §5`); **Redis** (`infrastructure/05 §5`); **Iframe** (`domains/18 §9`); **Telegram** (`domains/16 §8`); **Fraud** (`domains/15 §6`); **Security** (`security/03 §10`, S-event rates); **AuthN** (`backend/08 §9`); **Reports/exports** (`domains/20 §6`). Catalog completeness rule: every domain doc's observability section registers here (consistency-matrix row) — the index is how "did we instrument X?" stays answerable.

## 4. Alert philosophy (normative)

Three grades: **P1 pages** (money-integrity or platform-down: drift≠0, negative-AVAILABLE detection, primary DB down, financial-recovery age breach, PendingReversal creation, contradiction cases, MissingTenantContext occurrence); **P2 urgent-business-hours** (frozen entry, aging thresholds first tier, provider circuit opens, outbox lag tier-1, DEAD arrivals); **P3 ticket** (trend/hygiene: FP ratios, bloat, capacity forecasts). Rules: every P1 has a runbook link (`operations/04–11`); alert-on-absence for heartbeat metrics (scheduler tasks, reconciliation suites — silence is failure, `domains/06 §14` pattern generalized); threshold values are tunable-class config with change log; alert fatigue review monthly (firing-vs-action audit).

## 5. Dashboards

Per audience: **Ops overview** (P1/P2 surfaces, pipeline lags, provider health), **Financial integrity** (reconciliation results, drift, recovery/frozen/obligation gauges), **Per-tenant health** (the Health Center feeder, Spec §36), **Capacity** (DB/Redis/queues vs forecast, `database/10`), **Security** (S-event lanes, auth funnels). Dashboards are code (versioned definitions), not hand-built.

## 6. Tests / acceptance criteria

Correlation-propagation integration tests per edge type (the §2 chain asserted end-to-end on golden journeys); redaction tests (seeded secrets/PII never appear in sinks); label-cardinality lint; alert-rule syntax/link validation (every P1→runbook resolves); heartbeat-absence drill. Acceptance: catalog index complete vs domain sections (generated check); V10 dispositioned; the golden-journey trace renders as one connected picture.

## 7. Dependencies

Every domain/backend doc's observability section; `operations/02–11`; `infrastructure/01 §3` (V10); `implementation/03` (redaction rules).


**CHG-0005 metric-catalog index additions (definitions in owners):** `feature.toggle_changes`, `feature.disabled_rejections{key}`, `feature.divergence{key}` (`domains/28 §8`); `caps.rejections{limit_key}`, `caps.headroom_p{q}`, `caps.boundary_adjacent`, `caps.over_after_lowering` (`domains/24 §10`); `emergency.active{scope_kind}`, `emergency.age{scope_kind}`, `emergency.blocked_entry{scope_kind}` (`domains/23 §5`); `funding.queue_depth`, `funding.oldest_open_age`, `funding.sla_breaches`, `funding.linkage_mismatch` (`domains/29`, `operations/03`); `reversal.cases_open`, `reversal.case_age`, `reversal.rate{provider_reason}` (`domains/25`); `float_control.projector_lag`, `float_control.drift`, `float_control.evidence_coverage` (`domains/26 §8`); `feed.statement_lag`, `feed.digest_mismatch`, `feed.requests{endpoint}` (`api/02 §8`); `money.scale_rejections{surface}`, `money.currency_mismatch` (alarm-class, `backend/11 §9`); `sod.conflicts` (S-class, `security/13 §5`).

## 8. Release 2.0 metric index

Register the exact families defined in `domains/20/24/26/30/31` and `api/02`: admission wait and capture duration/failure; checkpoint freshness and Closing age; missing history, digest mismatch and correction-notice lag; per-basis cap refusal; write-off/recovery cases and evidence disputes; transfer pair/recovery linkage and correction concentration; business metric source lag/availability/coverage. Labels never contain bank references, evidence contents or unbounded identifiers. Operational versus commercial dashboard audiences follow `api/03`/`security/03`; commercial Not configured is a data-availability state, not a zero-valued gauge.

## 9. Admission and capture alerts (CHG-0008; RW-001)

The threshold source is `infrastructure/12 §11`; dashboards and alerts reference its policy keys instead of copying numeric constants. Required metric families: `report_gate_writer_wait_ms`, `report_capture_exclusive_hold_ms`, `report_capture_cancel_release_ms`, `report_capture_attempts_total` (success, contention, oversize, deadline, cancelled, release_unknown), `report_capture_rows`, `report_capture_bytes`, and `report_capture_queue_age_ms`. Capture timing spans all statements through confirmed transaction completion and lock release. Count all attempts, including refusals/timeouts, and expose missing/insufficient-sample telemetry as Unavailable.

Evaluate per-tenant and aggregate rolling five-minute p99 writer wait and exclusive hold against their named budgets; a sustained breach for five minutes raises an operational P2 and throttles new capture attempts while preserving financial recovery/writers. Any cancellation-deadline breach alerts immediately. If rollback/commit outcome or lock release cannot be confirmed, treat it as an incident: suspend new captures for that tenant, identify the exact backend/transaction, and follow `operations/03 §8`. Never report a timeout as a guaranteed rollback.

Record the normalized scope kind, policy version, captured row/byte counts, cutoff, correction version and outcome in audited diagnostic records; do not put high-cardinality source IDs or payment details into metric labels. Store the exact measurement query and policy with the deployment evidence. `CLOSING` age and retained prior FINAL revision health remain separate alerts.
