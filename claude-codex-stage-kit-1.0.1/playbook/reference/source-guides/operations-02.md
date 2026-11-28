# Source guide — operations/02

Baseline version: **1.2.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/operations/02-HEALTH-CENTER.md](../baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md). SHA-256: `b449489de76549b990838ad6ff8ceb5350cb1436939268e1c088c040299e8717`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E4.06](../../engineering/E04/E4.06/README.md), [E10.06](../../engineering/E10/E10.06/README.md), [E15.02](../../engineering/E15/E15.02/README.md), [E15.05](../../engineering/E15/E15.05/README.md), [E18.04](../../engineering/E18/E18.04/README.md), [U5.04](../../ui/U05/U5.04/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC101-S001: Document preamble and metadata](#src101-s001)
- [SRC101-S002: OPERATIONS 02 — HEALTH CENTER](#src101-s002)
- [SRC101-S003: The operational health product: panels, thresholds, escalation, and the two audiences](#src101-s003)
- [SRC101-S004: 1. Purpose](#src101-s004)
- [SRC101-S005: 2. Tenant Health Center panels (normative content)](#src101-s005)
- [SRC101-S006: 3. SaaS/platform Health Center](#src101-s006)
- [SRC101-S007: 4. Threshold governance](#src101-s007)
- [SRC101-S008: 5. Acceptance criteria](#src101-s008)
- [SRC101-S009: 6. Dependencies](#src101-s009)
- [SRC101-S010: Addendum (CHG-0005) — panels added by release 1.5.0](#src101-s010)
- [SRC101-S011: 7. Release-2.0 panel and metric governance (CHG-0007)](#src101-s011)

<a id="src101-s001"></a>

## SRC101-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/02
doc_version: 1.2.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.2.0
---


---

<a id="src101-s002"></a>

## SRC101-S002 — OPERATIONS 02 — HEALTH CENTER

Original source lines 10–10. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 02 — HEALTH CENTER

---

<a id="src101-s003"></a>

## SRC101-S003 — The operational health product: panels, thresholds, escalation, and the two audiences

Original source lines 11–17. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The operational health product: panels, thresholds, escalation, and the two audiences

**Classification:** NORMATIVE for the Health Center's content and threshold governance. Metric definitions: owners via `infrastructure/08 §3` index; UI shells: `frontend/03` (tenant) / `frontend/04` (SaaS).
**Source requirements:** Spec §36 (all), §16.15 (frozen escalation), §46.3 (aged holds); `infrastructure/08 §4–5`.

---


---

<a id="src101-s004"></a>

## SRC101-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

One glanceable answer to "is money moving safely right now?" — for tenant staff about *their* operation, and for platform ops about *everything* — with thresholds that escalate rather than surprise.


---

<a id="src101-s005"></a>

## SRC101-S005 — 2. Tenant Health Center panels (normative content)

Original source lines 22–38. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Tenant Health Center panels (normative content)

| Panel | Content | Threshold behavior |
|---|---|---|
| Transaction flow | volumes, funnel conversion, SLA-breach count/age | SLA escalation tiers (Spec §12.9) |
| Frozen reviews | count + age histogram (`ix_withdrawal_frozen`) | P2 on entry → P1 at configured age (Spec §16.15) |
| Recovery states | RECOVERY_PENDING count/age per direction | age tiers → `operations/05` |
| Obligations | outstanding count/total/oldest; recovered and written-off totals separately; pending write-off case age and disabled-policy reason | aging tiers (`domains/06 §7`); cases and policy gates `domains/30` |
| Float hygiene | aged exposures/holds, AVAILABLE-rejection rates | aged-active P1 (Spec §46.3) |
| Routing | no-agent rate, gate-elimination histogram, exhaustion rate | no-agent threshold alert (Spec §12.12) |
| Provider health | per-integration circuits, callback lag, ambiguity dwell | circuit-open P2; contradiction P1 |
| Presence | eligibility coverage, signal freshness | tenant-wide signal-loss alarm (`domains/13 §10`) |
| Notifications | delivery success per channel, Telegram circuit | channel-failure alerts |
| Queues (tenant slice) | pending-work ages relevant to the tenant | informational |
| Emergency controls | active controls + age | long-lived-control alarm (`domains/23 §5`) |
| Approvals | pending dual-control items + age | expiry warnings |


---

<a id="src101-s006"></a>

## SRC101-S006 — 3. SaaS/platform Health Center

Original source lines 39–42. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. SaaS/platform Health Center

Everything above as per-tenant heatmap + platform layers: infra (DB/Redis/queues/outbox/realtime per `infrastructure/04–06/08`), pipeline lags (outbox headline, financial-recovery age), reconciliation suite results (`operations/03` — green/red per suite with drill-down), drift indicator (must be zero), S-event lanes, DEAD letters, capacity vs forecast, VERIFY/residual register status, active platform controls.


---

<a id="src101-s007"></a>

## SRC101-S007 — 4. Threshold governance

Original source lines 43–46. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Threshold governance

All thresholds tunable-class config (`infrastructure/02 §2`) with SaaS defaults per panel; changes logged; escalation wiring follows the P1/P2/P3 grades (`infrastructure/08 §4`) — the Health Center *displays* what alerting *pages*: same sources, no divergent computation (a panel and its alert read one metric definition). Alert-on-absence covers the feeder jobs (a silent panel is itself an alarm).


---

<a id="src101-s008"></a>

## SRC101-S008 — 5. Acceptance criteria

Original source lines 47–50. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Acceptance criteria

Every panel's metric resolves through the `infrastructure/08 §3` index (no bespoke queries); panel↔alert single-source verified; frozen/obligation/recovery age escalations demonstrably fire at configured values in staging; the tenant view exposes nothing cross-tenant; SaaS heatmap drill-downs respect the capability model (`frontend/04 §2`).


---

<a id="src101-s009"></a>

## SRC101-S009 — 6. Dependencies

Original source lines 51–55. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`infrastructure/08`, `operations/03`, `frontend/03/04`, `domains/06/10/12/13/15/23`, `security/03`.



---

<a id="src101-s010"></a>

## SRC101-S010 — Addendum (CHG-0005) — panels added by release 1.5.0

Original source lines 56–59. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — panels added by release 1.5.0

Tenant Health Center gains: **Feature gates** (effective-vs-enabled divergence per key with the missing dependency named; `FEATURE_DISABLED` rejection rate per key — a spike after an OFF is a communication failure, `domains/28 §8`); **Emergency controls by scope kind** (active controls incl. agent-scoped ones with age — "forgotten brake" alarm sooner for agent scope, `domains/23 §5`); **Cap windows** (rejections by `limit_key`, boundary-adjacent activity, timezone-change events, `domains/24 §10`); **Funding-request queue** (depth, oldest open vs `review_sla_at`, `domains/29 §7`); **Provider reversal cases** (open count/age, `domains/25 §4.5`); **Float control** (projector lag, drift incidents — target zero, evidence coverage %, `domains/26 §8`); **Reconciliation feed** (OPEN/CLOSING/FINAL counts, oldest Closing age, closure/checkpoint and capture failures, immutable artifact digest mismatches, correction-notice lag, `api/02 §8`; runbook RB-N). The three entry-blocking gates (emergency control, circuit breaker, feature toggle) are displayed distinctly per `domains/23 §3` / `domains/28 §5.6`. Thresholds follow §4 governance.


---

<a id="src101-s011"></a>

## SRC101-S011 — 7. Release-2.0 panel and metric governance (CHG-0007)

Original source lines 60–70. Mapping: document-level fallback. Review queue: E4.06, E10.06, E15.02, E15.05, E18.04, U5.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Release-2.0 panel and metric governance (CHG-0007)

**Statement completeness:** panel and alert share `api/02 §8` closure evidence. Midnight+G alone never makes a green FINAL indicator. Page ops if the writer-drain/checkpoint, primary capture, publication or digest validation cannot prove completeness; keep the day CLOSING. Show blocker and last verified checkpoint separately from age. G is an operational target, not a guaranteed whole-transaction bound. The `database/01` shared/exclusive writer-admission and drain/checkpoint contract is the correctness mechanism; per-statement/idle timeouts do not substitute for it. After crash/failover/restore the checkpoint must be re-established; suppress publication until verified. Immutable artifact tamper/digest mismatch is M1/P1; closure age is M4, escalating under configured thresholds. A missing feeder or missing completeness evidence must not look like a quiet zero-activity day.

**Float transfers:** paired-leg mismatch, wrong account/currency/amount, duplicate transfer effect or recipient recovery inconsistency ⇒ M1/P1 and RB-O; transfer age/approved-correction backlog ⇒ M4; rejection and stale-preview rates are hygiene/operational metrics. Display gross transfers separately from net recipient availability and from genuine tenant funding. A legitimate recipient recovery can reduce tenant agent liability; the transfer pair itself always nets to zero.

**Debt resolution:** outstanding/recovered/written-off amounts are separate (`domains/30`). Dual-approval/self-approval violations, a ledger delta caused by write-off, duplicate later recovery or automatic unfreeze ⇒ integrity/security escalation. Missing approved policy is shown as disabled configuration, not a request to improvise a write-off. Case age and recovery follow-up age are configurable alerts owned by tenant risk, with `operations/10`.

**Platform business dashboard:** sources/definitions `domains/20 §8`; UX `frontend/04 §2A`. Operational metrics use existing authoritative tenant/activity/health data. Commercial metrics require the approved billing/contract/receipt source and pricing policy; NOT_CONFIGURED/null is expected before activation, not zero revenue and not an outage. Once configured, stale/failed feeder health raises an ops alert and shows STALE/UNAVAILABLE as applicable, preserving its actual as-of time. Source unavailability must not trigger a false “tenant churn” or “revenue fell to zero” alert. Every feeder is monitored for absence after enablement. Read permissions/capabilities follow `api/03` and `security/03`; dashboard use never broadens tenant operational access.

Acceptance obligations: inject missing closure evidence, capture failure, tampered artifact, transfer single-leg mismatch, write-off-vs-recovery mismatch, missing billing configuration, true zero and stale source. Verify the named runbook, correct severity and no silent financial repair. No execution of those drills is claimed by this documentation release.
