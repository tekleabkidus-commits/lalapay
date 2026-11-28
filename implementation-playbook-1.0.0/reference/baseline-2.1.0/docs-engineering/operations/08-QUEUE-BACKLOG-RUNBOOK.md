---
doc_id: operations/08
doc_version: 1.1.0
status: OPERATIONAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# OPERATIONS 08 — QUEUE BACKLOG / OUTBOX RUNBOOK
## Workers, the outbox publisher, and DEAD letters

**Classification:** Operational. Template per `operations/04`.
**Source:** `backend/05 §9–10`, `infrastructure/06 §5`, `qa/12` queue rows.

---

**Symptoms:** outbox lag (oldest-PENDING age — the headline), per-pool depth/age climbing, DEAD arrivals, process-timeout-kill spikes. **Alerts:** outbox-lag tiers, financial-recovery-age P1, DEAD>0 P2, publisher-lag.

**Impact by pool (triage order):**
1. **financial-recovery** — highest priority: backlog here means money in limbo (deposits/withdrawals awaiting Phase-B/C or recovery). Depth/age here is a near-SEV1 posture.
2. **fanout** — UI/notification freshness + freeze fan-out delay (a delayed freeze consumer means a blocked agent's PROCESSING withdrawal isn't frozen yet — bounded but watch it).
3. notifications/telegram/reports/maintenance — prioritize blocked statement capture/publication and durable correction notices when reporting deadlines are affected; ordinary notification delay is degraded convenience. Report workers never repair financial truth.

**Immediate containment:** identify the stuck pool; for financial-recovery, confirm it's throughput (scale workers within provider rate ceilings) vs a poison pattern (one op-class failing repeatedly → DEAD path + targeted diagnosis) vs an upstream provider outage tail (→ `operations/05`, scaling won't help — patience will).

**Diagnostics:** oldest-item age per pool; failure-class breakdown; the H9 check — any process-timeout kills mean a `retry_after`/timeout budget misfit (`infrastructure/06 §2`), which manufactures duplicates that idempotency absorbs but shouldn't be routine; publisher health (SKIP-LOCKED contention, DB latency on the outbox scan); DEAD-letter contents (poison message shape).

**Safe actions:** scale the bottleneck pool (except financial-recovery past provider ceilings); republish specific outbox rows via the `api/03 §3` audited action (idempotent — consumers dedupe); retry specific DEAD items after fixing their cause (never bulk-retry poison without the fix); tune budgets if a kill-spike is diagnosed (tunable, logged).

**Forbidden:** deleting outbox/DEAD rows to clear backlog (loses events; DEAD is retained for a reason); bulk-retrying poison messages (re-poisons); dispatching financial work outside the outbox to "go faster"; raising retry_after below job runtime to "speed retries" (manufactures concurrent duplicates — the H9 hazard).

**Recovery/Verification:** lag curves to baseline per pool; DEAD backlog dispositioned (fixed+retried or documented); conservation suites clean (a financial-recovery backlog that drained correctly leaves invariants intact — verify, don't assume); kill-rate back to ~zero.

**Escalation:** financial-recovery sustained age → SEV1 + engineering; poison-message root cause → owning module team; if backlog traces to provider outage → `operations/05` owns it.

**PIR:** budget misfits → config fix + `qa/06` H9 regression; poison patterns → handler idempotency/validation hardening.

## Statement publisher and new-case recovery (CHG-0007)

A publisher backlog keeps unproven days CLOSING, never implicitly FINAL. Retry capture only with the current safe checkpoint; retry publication by its original identity so one complete revision/notice publishes once. Re-publishing an event cannot alter the saved rows of a FINAL statement. Transfer and write-off commands retry from persisted intent/case through their current guards; no queue consumer writes a ledger leg or obligation status directly to clear a backlog. Run transfer and write-off reconciliation after a relevant recovery backlog drains.
