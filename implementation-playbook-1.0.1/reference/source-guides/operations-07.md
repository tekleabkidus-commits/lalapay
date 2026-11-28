# Source guide — operations/07

Baseline version: **1.0.0**. Classification: **OPERATIONAL**.

Unmodified source: [docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md](../baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md). SHA-256: `bd7a905d31f732c5d1f51e9c8e5b8739bca9313f16cd9f925b99fc6af5f11936`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E10.02](../../engineering/E10/E10.02/README.md), [E15.04](../../engineering/E15/E15.04/README.md), [E16.05](../../engineering/E16/E16.05/README.md), [U10.03](../../ui/U10/U10.03/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC106-S001: Document preamble and metadata](#src106-s001)
- [SRC106-S002: OPERATIONS 07 — REDIS OUTAGE RUNBOOK](#src106-s002)
- [SRC106-S003: The operational layer is down: verify the designed degradation, then let it heal](#src106-s003)

<a id="src106-s001"></a>

## SRC106-S001 — Document preamble and metadata

Original source lines 1–8. Mapping: document-level fallback. Review queue: E10.02, E15.04, E16.05, U10.03, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/07
doc_version: 1.0.0
status: OPERATIONAL
changed_on: 2026-08-26
change_ref: CHG-0000 (original library 1.0.0)
---


---

<a id="src106-s002"></a>

## SRC106-S002 — OPERATIONS 07 — REDIS OUTAGE RUNBOOK

Original source lines 9–9. Mapping: document-level fallback. Review queue: E10.02, E15.04, E16.05, U10.03, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 07 — REDIS OUTAGE RUNBOOK

---

<a id="src106-s003"></a>

## SRC106-S003 — The operational layer is down: verify the designed degradation, then let it heal

Original source lines 10–36. Mapping: document-level fallback. Review queue: E10.02, E15.04, E16.05, U10.03, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The operational layer is down: verify the designed degradation, then let it heal

**Classification:** Operational. Template per `operations/04`.
**Source:** `infrastructure/05 §2` (the degradation table — this runbook verifies it), Spec §29.5/§39.20, `qa/12` Redis row.

---

**Symptoms:** Redis unavailability/latency; presence signal loss; sessions failing; queue transport errors; realtime collapse. **Alerts:** P1 Redis-unavailable; presence-signal-absence (≈ routing outage); memory/eviction precursors.

**Impact (the designed outcomes — verify, don't fight):** routing pauses (fail-closed on no-signal; existing bindings unaffected); sessions force re-login (fail-closed); realtime → degraded UI + Manual Refresh; queue transport pauses (outbox accumulates — commits unaffected); permission checks fall back to PostgreSQL (slower, correct); rate limits reset (edge tier still coarse-guards). **Zero financial impact is the design claim** — this runbook's job is confirming it, not improvising around it.

**Immediate containment:**
1. Confirm it's Redis, not DB (surfaces erroring on session vs on data distinguishes).
2. Walk the `infrastructure/05 §2` table as a checklist — each row's degradation observed? Any row degrading *differently* is the actual incident (a loss-intolerance bug) — capture it.
3. Health banner; agent-portal degraded banners render automatically.

**Diagnostics:** managed-service status (V5 contacts); memory/eviction history (an eviction-driven "outage" is a capacity failure — different PIR); if eviction counter nonzero: that's the `infrastructure/05 §3` prohibition violated — treat as config incident.

**Safe actions:** restart/failover per platform; on return: **passive healing** — heartbeats repopulate presence (routing resumes as signals return, no forced re-eligibility), sessions rebuild via logins, permission cache warms lazily, publisher drains outbox (watch lag curve), realtime reconnect storm rides the jittered backoff (`domains/13 §9`). Optionally stagger worker restart to smooth the drain.

**Forbidden:** bulk-marking agents eligible/present to "restore routing" (fail-closed is correct; forcing it routes to absent agents); replaying queue jobs from any external record (outbox is the source; consumers dedupe); persisting/restoring Redis snapshots into a live system (stale presence/session state is worse than empty); treating rate-limit reset as requiring emergency throttle changes.

**Recovery/Verification:** flush-drill assertions run live (`qa/12` Redis row = this event's verification battery): reconciliation clean, zero financial deltas attributable to the window, presence coverage curve to baseline, outbox lag drained, eviction counter zero.

**Escalation:** SEV2 (designed degradation held) → SEV1 only if a table row failed its degradation (loss-intolerance bug found).

**PIR:** if any row misbehaved: that's the finding (→ fix + `qa/12` fixture); capacity review if memory-pressure-driven; duration-vs-drain-time tuning.
