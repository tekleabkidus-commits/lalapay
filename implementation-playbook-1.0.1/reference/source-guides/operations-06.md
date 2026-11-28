# Source guide — operations/06

Baseline version: **1.1.0**. Classification: **OPERATIONAL**.

Unmodified source: [docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md](../baseline-2.1.0/docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md). SHA-256: `5384321c95b45d3f2b82298150a268d6aba217bdfae9b24394e18cc545de5bd7`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E15.04](../../engineering/E15/E15.04/README.md), [E16.05](../../engineering/E16/E16.05/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC105-S001: Document preamble and metadata](#src105-s001)
- [SRC105-S002: OPERATIONS 06 — DATABASE OUTAGE RUNBOOK](#src105-s002)
- [SRC105-S003: PostgreSQL (the financial authority) is unavailable or degraded toward it](#src105-s003)
- [SRC105-S004: Statement and new financial-flow recovery (CHG-0007)](#src105-s004)

<a id="src105-s001"></a>

## SRC105-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E15.04, E16.05, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/06
doc_version: 1.1.0
status: OPERATIONAL
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src105-s002"></a>

## SRC105-S002 — OPERATIONS 06 — DATABASE OUTAGE RUNBOOK

Original source lines 10–10. Mapping: document-level fallback. Review queue: E15.04, E16.05, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 06 — DATABASE OUTAGE RUNBOOK

---

<a id="src105-s003"></a>

## SRC105-S003 — PostgreSQL (the financial authority) is unavailable or degraded toward it

Original source lines 11–40. Mapping: document-level fallback. Review queue: E15.04, E16.05, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## PostgreSQL (the financial authority) is unavailable or degraded toward it

**Classification:** Operational. Template per `operations/04`.
**Source:** `infrastructure/04 §5`, `infrastructure/09 §1/§3`, `backend/04 §4`, `qa/12` DB row.

---

**Symptoms:** connection failures/saturation, replication broken, platform errors across all surfaces. **Alerts:** P1 primary-unavailable; sustained lock-timeout spike (degradation precursor — see `operations/04` RB-K first).

**Impact:** total: nothing financial can proceed (correct — the authority is down; there is no degraded-write mode and must never be one). In-flight closures aborted cleanly (pure-DB transactions leave no partial state); Phase-B calls that completed provider-side without Phase C will reconcile on recovery (the after-B crash window at scale — machinery exists for exactly this).

**Immediate containment:**
1. Confirm scope (primary vs replica vs pooler — pooler failure mimics DB failure; check `infrastructure/04 §2` layer first).
2. Surfaces fail closed automatically; post the platform-status banner (edge-served static, not DB-dependent).
3. **Freeze deploys/trains**; note wall-clock outage window for the recovery sweep.

**Diagnostics:** platform provider status (managed service — V4 register contacts); if data-loss event vs availability event determines the path: availability → restart/failover per platform; loss → PITR (`infrastructure/09`).

**Safe actions (availability path):** managed failover/restart; on return, **before reopening traffic**: run the reconciliation quick battery + the provider-coupling suite over the outage window (Phase-B completions without Phase-C get driven by recovery workers — let them, don't hand-resolve); then reopen web, then workers (workers first would race the verification).

**Safe actions (loss path):** PITR restore per `infrastructure/09 §3` decision rules verbatim — provider-truth-wins for the RPO gap via status lookups + callback replay; outbox republish for the window; RECOVERY_PENDING as honest parking; full reconciliation battery before any reopen.

**Forbidden:** any manual ledger/state edits during or after (the rule holds hardest here); reopening before reconciliation; "replaying" user actions from logs (client retries + idempotency handle legitimate replays — synthetic replay creates unowned intents); enabling any cache/queue-based write fallback (nothing else is financial authority — Spec §29.4, absolute).

**Recovery/Verification:** full `operations/03` battery clean; drift zero; RTO measured vs target (`infrastructure/09 §1`); spot-audit transactions spanning the window through support-lookup timelines.

**Escalation:** SEV1 always; platform provider escalation; tenant notification per `security/11 §4` for extended outages.

**PIR:** mandatory; RPO-gap case count and resolution quality reviewed; drill-vs-real deltas fed back into the quarterly drill design.


---

<a id="src105-s004"></a>

## SRC105-S004 — Statement and new financial-flow recovery (CHG-0007)

Original source lines 41–45. Mapping: document-level fallback. Review queue: E15.04, E16.05, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Statement and new financial-flow recovery (CHG-0007)

An outage/failover invalidates any unproven statement-closing checkpoint. Keep the affected day CLOSING while the `database/01` writer admission/drain and fresh primary capture contract are re-established. Existing FINAL revisions remain preserved; discovered reporting gaps use versioned correction, never silent regeneration. Financial retry transactions use current safe timestamps and fresh admission under the owner rule, not an old transaction-start timestamp supplied from a job payload.

Extend post-restore reconciliation to transfer pair/recipient recovery/correction uniqueness and write-off-vs-reversal exclusivity. A crash cannot leave one transfer leg or an executed write-off with an OUTSTANDING obligation. Resolve any actual mismatch through the incident and owner flow; do not mark tests as successful solely because the database restarted. Verify writer-gate participation and configured timeout settings on all writer pools, including workers, recovery, scheduler and administrative paths; per-statement and idle timeouts are not a total lifetime bound.
