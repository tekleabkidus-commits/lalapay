---
doc_id: operations/04
doc_version: 1.2.0
status: OPERATIONAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---

# OPERATIONS 04 — RUNBOOKS
## Index, shared template, and the general runbooks

**Classification:** Operational (binding). This file holds the runbook index, the shared template, and the runbooks not large enough for dedicated files. Dedicated: `05` provider outage · `06` database outage · `07` Redis outage · `08` queue backlog · `09` frozen withdrawal · `10` pending reversal · `11` security incident.
**Template (every runbook, master prompt §44):** Symptoms · Alerts · Impact · Immediate containment · Diagnostics · Safe actions · Forbidden actions · Recovery · Verification · Escalation · Post-incident review. Universal forbidden action: **manual ledger edits — never, under any runbook** (`security/11 §3`).

---

## RB-A — Ledger drift / value-integrity mismatch (M1)

**Symptoms/Alerts:** reconciliation M1 (drift≠0, double/missing finality) — P1. **Impact:** book truth in question for affected accounts. **Containment:** freeze writes to affected accounts only — activate agent RISK_FROZEN or targeted emergency scope for their new work; in-flight completes (safe by design). **Diagnostics:** correlation-pull the divergent entries; replay the account; identify the writing path. **Safe actions:** none financial until facts settle. **Forbidden:** "fixing" the projection or entries; broad platform freezes for single-account drift. **Recovery:** typed compensating entries per established facts (dual-controlled); rebuild projection from ledger (sanctioned — projection is derived). **Verification:** ledger-integrity suite clean on affected accounts; full-battery pass. **Escalation:** SEV1; engineering owner of the writing path. **PIR:** mandatory; the bug becomes a `qa/05` seed.

## RB-B — Deposit credit ambiguity (persistent AMBIGUOUS / RECOVERY_PENDING)

**Symptoms/Alerts:** recovery-age tiers; ladder exhausted. **Impact:** player awaiting credit; hold locking float. **Diagnostics:** ProviderOperation journal + status-lookup history; visibility class check (`COMPLETED_ONLY` NOT_FOUND proves nothing). **Safe actions:** provider-side verification through their support with our reference; on verified SUCCESS/FAILURE, drive Phase C via the recovery worker (idempotent). **Forbidden:** blind resend without the persisted key; marking FAILED on timeout evidence alone; releasing the hold before verified failure. **Recovery/Verification:** deposit-conservation suite clean; player-facing state honest throughout. **Escalation:** provider account manager path; aged cases to tenant support policy.

## RB-C — High RECOVERY_PENDING count (either direction)

**Symptoms:** count/age alarms spiking. **Diagnostics:** cluster by integration/operation-class — a spike is usually one provider's outage tail (→ `operations/05`) or a ladder bug. **Safe actions:** confirm circuits behaved; batch-drive status lookups; verify recovery workers healthy (`operations/08`). **Forbidden:** bulk manual resolution; auto-cancel sweeps (post-payout rows are protected — Spec §16.14). **Verification:** age curve declining; conservation suites clean.

## RB-D — Webhook delivery failure (outbound)

**Symptoms:** endpoint failure rates, auto-disable events. **Impact:** tenant systems stale — informational only, zero financial impact (state to reassure by). **Safe actions:** verify signing secret currency (rotation overlap), tenant endpoint health, manual redelivery after fix (same event_id — their dedup contract). **Forbidden:** disabling signing; retrying into a failing endpoint past the breaker. **Verification:** delivery log green; tenant confirms.

## RB-E — Realtime outage

**Symptoms:** connection collapse, publish-deliver latency. **Impact:** UI staleness only; Manual Refresh carries (`frontend/06 §6`). **Safe actions:** V6-path infrastructure checks; verify /sync/state healthy (it's the fallback backbone — protect it first); jittered-reconnect behavior observed not fought. **Forbidden:** treating as financial incident; disabling channel auth to "fix" subscriptions. **Verification:** reconnect storm drains; sync rates normalize.

## RB-F — Telegram failure

Per `domains/16 §6`: circuit + in-app/push carry criticals; drain later; re-link stale connections. **Forbidden:** blocking anything on Telegram; token changes outside `security/09` rotation.

## RB-G — Suspicious staff activity (S14–S17 signals / anomaly alerts)

**Containment:** step-up forced re-auth or session revocation for the actor; **do not** tip off pre-review beyond containment necessity. **Diagnostics:** correlation-pull their action history; dual-approval partners review; registry-collision check for verdict cases (`domains/10 §8.7`). **Safe actions:** open fraud case; scope reduction via role edit (audited). **Forbidden:** deleting/altering their audit trail (impossible by design — also don't try); punitive lifecycle actions on agents without case review. **Escalation:** SEV per scope; tenant leadership notification per contract; `security/11 §4` comms.

## RB-H — Compromised API credential

**Containment:** revoke/rotate immediately (dual-window skipped for compromise — hard cut), sessions/intents review. **Diagnostics:** per-credential anomaly telemetry window; what did it create (sessions/transactions lineage)? **Safe actions:** targeted emergency control on the integration while assessing; created-transaction review through normal machinery. **Forbidden:** deleting created records (they're evidence + player-real); trusting payload tenant claims during review. **Verification:** new credential clean baseline; lineage dispositioned. **Escalation:** SEV1–2; provider notified; `security/11 §4`.

## RB-I — Cross-tenant security alert (TenantMismatch / isolation probe hits)

**Containment:** identify vector row (`security/04 §3`); if code-path suspected, targeted feature flag/control. **Diagnostics:** canary-probe run; correlation-pull the S-events. **Safe actions:** the four-layer check (which layer caught it — if layer 2+ caught, layers held). **Forbidden:** dismissing as noise (zero-tolerance class). **Escalation:** SEV1 if any read succeeded; disclosure per `security/11 §4`.

## RB-J — Bad deployment

Per `infrastructure/11 §4`: freeze trains → roll back to N−1 → post-deploy verification → forward-fix. **Forbidden:** schema down-migrations; hotfix stage-skipping (`infrastructure/11 §5`); data deletion to "undo" ENABLE-phase writes (TOLERATE makes them safe). **Verification:** smoke + reconciliation quick-suite.

## RB-K — Database high latency (non-outage)

**Diagnostics:** lock-wait profile (deadlock spike ⇒ lock-order regression, escalate to `backend/04 §5` review), slow-query telemetry, autovacuum/bloat on hot tables, pool saturation per profile. **Safe actions:** tunable relief (throttle tightening, report-load shedding to replicas); **Forbidden:** raising `lock_timeout`/weakening locks for relief (`infrastructure/10 §1`); killing financial sessions blind. **Escalation:** → `operations/06` if degrading toward outage.

---

**Index acceptance:** every P1 alert maps here or to `05–11` (`infrastructure/08 §6` link validation); each runbook drilled per the `security/11 §6` / `operations/01 §2` cadences; PIRs feed findings→tests.


## RB-L — Provider-initiated reversal / hold revocation case (CHG-0005)

**Trigger:** `deposit.provider_reversal_reported` or a `withdrawal_hold.revoked` disposition (`domains/25`). **Containment:** none automatic — the event has already been recorded with zero ledger effect; verify the inbox row's content-validation result (MISMATCH ⇒ treat as contradiction case, P1). **Diagnostics:** the original credit/hold operation and finality ref; player and agent history (S20 concentration); provider reason code; for withdrawals, the state at arrival and the disposition row (`domains/25 §5`). **Safe actions:** open/advance the risk case; for deposits decide `RESOLVED_AGENT_RECREDITED` (dual-controlled Flow 21, evidence refs mandatory) or `RESOLVED_NO_RECREDIT` (fraud case outcome + lifecycle action via `domains/02`); for PROCESSING withdrawals frozen with cause `PROVIDER_HOLD_REVOKED` follow `operations/09` — a VERIFIED PAID exit leads to Flow 24. **Forbidden:** any direct ledger write outside Flow 21/24; re-opening a CONFIRMED deposit; releasing a PAYOUT_CLAIMED+ withdrawal. **Escalation:** DEC-020 loss ownership questions to the tenant owner; provider-side dispute per contract.

## RB-M — Funding-request queue breach or execution mismatch (CHG-0005)

**Trigger:** review-SLA breach alert (`backend/05 §7`) or the funding-request linkage suite (`operations/03 §2`) raising M1. **Containment:** for a linkage mismatch (EXECUTED without entry, or entry without EXECUTED row) treat as ledger drift — freeze approvals for the tenant (`settings.features.edit` OFF on the two funding keys stops *new* requests only; existing reviews continue) and page per M1. **Diagnostics:** the request's `payload_hash`, proof digest and scan status, `dual_approval_requests` row, the `FFR-` ledger row, actor history (S22). **Safe actions:** a missing EXECUTED mark with a present entry is repaired by the worker-layer reconciliation of the request row (never the ledger); a missing entry with an EXECUTED mark is impossible by constraint — investigate the migration. **Forbidden:** manual ledger corrections to "match" a request; approving from the runbook. **Escalation:** M1 severity path.

## RB-N — Statement remains Closing or needs correction (CHG-0007)

**Symptoms/alerts:** excessive CLOSING age, closure/checkpoint failure, writer-admission/drain guarantee lost, capture/publish failure, digest mismatch, or a post-publication fact requiring correction. **Impact:** final reporting unavailable or a previously published revision requires explicit replacement; this does not itself authorize a payment change. **Containment:** keep affected days CLOSING, stop publication where its proof is missing; stored-byte mismatch escalates M1/P1. Preserve all issued revisions and evidence.

**Diagnostics:** inspect persisted day/timezone from historical settings, writer-admission/drain and configured timeout contract in `database/01`, admitted writer drain/checkpoint, primary capture visibility, recovery epoch, artifact header/rows/totals/digest and publication/notice history. A succession of statements each shorter than G can still make an overlong transaction if only statement/idle timeouts are set. Do not assume those settings bound the whole transaction.

**Safe actions:** restore verified writer-admission/closure configuration, re-establish checkpoint after outage, retry the capture/publisher with the same candidate identity while unpublished. For changed facts after FINAL, open the authorized correction process in `api/03` with evidence/reason; publish a complete new revision, supersedes pointer and durable notice together. **Forbidden:** force-final because time passed, edit old rows/totals, use a lagging replica without proven visibility, synthesize an empty day, backdate recovery, replay a wallet credit from a statement or silently replace a previously downloaded artifact.

**Recovery:** publish only after completeness and canonical-byte digest checks pass. Consumers retrieve the notice and pinned replacement, replace prior report contribution, and retain both versions. **Verification:** repeated pages/downloads for one revision have identical contents; the old revision remains accessible; zero-day has valid zero artifact; interrupted publisher creates no double notice/revision. **Escalation:** reporting + database owners, tenant finance for publication delays; integrity failures SEV1. **PIR:** add the actual closure/revision failure to `qa/12` and update the writer-path inventory.

## RB-O — Float transfer uncertainty, mismatch or correction (CHG-0007)

**Symptoms/alerts:** agent reports uncertain transfer result; unpaired ledger effect; insufficient-funds correction; duplicate intent or deadlock spike. **Impact:** potentially incorrect float on two linked accounts; a response timeout alone is not evidence of a failed transfer. **Containment:** feature OFF stops new transfers; preserve existing POSTED records and governed corrections. Integrity mismatch follows RB-A on both affected accounts. **Diagnostics:** shared FT reference/intent, both ledger refs, account balances/commit, hierarchy snapshot, recipient recovery, canonical ascending-account lock order and approval evidence.

**Safe actions:** read the existing receipt first; retry the original command/key only per idempotency policy. A proven mistake uses full correction under `domains/31`, with evidence and two approvers, same accounts opposite direction. If original recipient lacks AVAILABLE, keep the approved case unresolved/reviewable and notify authorized finance; the platform must not create negative float. **Forbidden:** single-leg reversal, changing a POSTED transfer, issuing a replacement transfer on an uncertain result, partial correction, bypassing debt recovery or reducing lock protection.

**Recovery:** the normal transaction or full approved correction posts atomically; after crash retry under its original intent and all current gates. **Verification:** both linked legs once, pair sums zero, recovery separately reconciles, no new funding/revenue classification, both parties see accurate gross/net receipts; correction preserves original. **Escalation:** M1/P1 for a broken pair; engineering for lock-order regression; tenant finance/risk for correction funding or disputes. **PIR:** record race/crash fixture and ledger-consumer coverage.

## RB-P — Business dashboard data missing or stale (CHG-0007)

**Symptoms/alerts:** unavailable/stale metric cards or configured feeder absence. **Impact:** management information unreliable; transactional balances remain owned by ledger/reporting flows. **Containment:** preserve last known timestamp and availability, disable misleading derived comparisons. **Diagnostics:** metric source contract, date/currency filters, pricing approval, billing/receipt configuration and feeder watermarks. **Safe actions:** restore configured source and rerun its idempotent ingestion/read projection. NOT_CONFIGURED commercial values are expected while the business dependency is unresolved. **Forbidden:** substitute transaction volume for revenue, infer collected cash from invoices, show unavailable as zero, or change billing records from a read dashboard. **Recovery/verification:** source complete, fixture totals tie, stale flag clears only with a verified fresh watermark. **Escalation:** source owner/business owner for missing policy; platform ops for failed active feeder. **PIR:** recurrence updates feeder monitoring and the canonical metric source map.
