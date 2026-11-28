---
doc_id: qa/12
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---

# QA 12 — CHAOS / FAILURE TESTS
## Dependency-loss and crash injection with defined safe outcomes

**Classification:** NORMATIVE. Owns the failure-injection inventory and each failure's expected safe outcome. Runs nightly + pre-release in staging. This is `backend/04 §30.3`'s crash matrix at *system* scale plus infrastructure-loss scenarios.
**Source requirements:** master prompt §42; `backend/04 §30.3`, `infrastructure/04–09` failure sections, every domain doc's Failure-modes section.

---

## 1. Method

Deliberately break dependencies mid-load (reusing `qa/11` traffic) and assert the **documented safe outcome** — never data loss, never a doubled/lost effect, correct degradation. Every scenario ends with the `qa/05` invariant battery + reconciliation clean (recovery leaves money conserved). Injection tooling: dependency kill/pause switches in staging, the ProviderExecutor fault hook, process-kill mode for true crashes.

## 2. Failure inventory → expected safe outcome (master prompt §42)

| Failure | Expected outcome (owner) |
|---|---|
| PostgreSQL interruption (primary) | in-flight closures abort+retry or park; no partial commits; on recovery reconciliation clean; RTO measured (`infrastructure/04 §5`, `operations/06`) |
| Redis loss (flush) | the `infrastructure/05 §2` table verbatim per use; routing fail-closed; zero financial delta |
| Queue failure/loss | outbox accumulates; jobs re-derive from committed state; consumers idempotent (`backend/05 §9`) |
| Provider timeout | AMBIGUOUS machinery; hold retained; no FAILED misclassification (`domains/19 §6`) |
| Provider success-response lost | recovery status-lookup/callback completes Phase C; ledger-unique absorbs (`backend/04 §30.3` after-B window) |
| App crash **after** provider success, before C | recovery reaches CONFIRMED once; no double credit |
| App crash **before** provider call, after A | recovery fires Phase B with persisted key; one effect |
| Worker restart mid-job | drain-or-retry; CAS no-op if done (`infrastructure/06 §4`) |
| Duplicate job delivery | idempotent no-op (every consumer, `qa/06 R10`) |
| Out-of-order callback | earlier-state no-ops (SUPERSEDED); later-state legitimate Phase C (`api/07 §3`) |
| Telegram outage | queue drains later; zero financial/state impact (`domains/16 §6`) |
| Realtime transport outage | UI degraded mode; Manual Refresh path; commits unaffected (`frontend/06 §6`) |
| Object storage outage | Optional-proof payment submissions preserve their existing behavior; mandatory funding/debt/correction evidence gates fail closed until verified objects are accessible. Signed-URL errors degrade gracefully without relaxing access. Missing/unverifiable statement artifact bytes cannot be advertised as a complete download or newly published FINAL (`infrastructure/07`, `domains/20/30/31`) |
| Rolling deployment mid-load | N/N+1 coexistence safe (`database/11 §10`, `infrastructure/11 §2`); no dropped/doubled effects across the window |
| Scheduler missed window | catch-up-safe via wall-clock CAS predicates; backlog alarms (`backend/05 §7`) |
| Publisher lag/backlog | UI notifications may be stale; committed financial effects remain authoritative. Statement capture/publication work stays CLOSING until its independent completeness requirements succeed. Already committed replacement notices remain durably pollable even if realtime is delayed; drain idempotently without repeat publication or financial effect (`backend/05 §14`, `domains/20`) |

## 3. DR-scale scenario

The annual DR scenario (`infrastructure/09 §4`) runs here as a chaos exercise: restore to isolated env with seeded crash-window transactions across the restore point (the §30.3 matrix at DR scale), apply the recovery decision rules (provider-truth-wins, no manual ledger edits), assert conservation + correct RECOVERY_PENDING parking.

## 4. Standards & gating

Nightly subset (Redis flush, duplicate delivery, provider timeout, worker restart); pre-release full set; every scenario asserts its named outcome *and* post-recovery invariants (a "recovered but drifted" result is a failure); no scenario is considered passing without the reconciliation check.

## 5. Acceptance criteria

Every §2 row implemented with injection tooling and its owner-documented outcome asserted; the crash-window matrix (`backend/04 §30.3`) fully covered at system scale; DR chaos exercised annually with conservation proven; nightly subset green as a release-readiness signal.

## 6. Dependencies

`backend/04/05`, `infrastructure/04–09/11`, `domains/16/17/19`, `qa/05/06/11`, `operations/03/06/07/08`.

## Release 2.0 conformance obligations (CHG-0007)

Inject crash before/after transfer commit, writeoff and recovery approval, capture commit, artifact+notice publication and cursor advance. Restore backup with earlier checkpoint/revision; verify forward reconciliation before serving FINAL. Lose Redis/notifications or use lagging replica: no new money and durable notices remain discoverable from primary. Fail/interrupt each individual statement while a multistatement transaction exceeds G: closure must be gated/drained, not decided by elapsed timeout. Deny statement publication when bypass-writer or missing history detected.
