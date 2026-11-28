# Source guide — operations/01

Baseline version: **1.1.0**. Classification: **EXPLANATORY**.

Unmodified source: [docs-engineering/operations/01-OPERATIONS-GUIDE.md](../baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md). SHA-256: `72d4c9c8b33fa3379a5020a5d8ce925abd2d50878622f7d34aaeb9df3994dbdd`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E1.06](../../engineering/E01/E1.06/README.md), [E15.05](../../engineering/E15/E15.05/README.md), [E18.04](../../engineering/E18/E18.04/README.md), [E18.05](../../engineering/E18/E18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC100-S001: Document preamble and metadata](#src100-s001)
- [SRC100-S002: OPERATIONS 01 — OPERATIONS GUIDE](#src100-s002)
- [SRC100-S003: The operating rhythm: roles, on-call, standing procedures](#src100-s003)
- [SRC100-S004: 1. Roles & on-call](#src100-s004)
- [SRC100-S005: 2. Operating rhythm](#src100-s005)
- [SRC100-S006: 3. Standing procedures (the non-incident operator actions)](#src100-s006)
- [SRC100-S007: 4. Operator training hooks](#src100-s007)
- [SRC100-S008: 5. Acceptance criteria](#src100-s008)
- [SRC100-S009: 6. Release-2.0 operating responsibilities (CHG-0007)](#src100-s009)

<a id="src100-s001"></a>

## SRC100-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/01
doc_version: 1.1.0
status: EXPLANATORY
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src100-s002"></a>

## SRC100-S002 — OPERATIONS 01 — OPERATIONS GUIDE

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 01 — OPERATIONS GUIDE

---

<a id="src100-s003"></a>

## SRC100-S003 — The operating rhythm: roles, on-call, standing procedures

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The operating rhythm: roles, on-call, standing procedures

**Classification:** Operational (binding on operators). The frame the runbooks (`operations/04–11`) plug into; IR framework above it: `security/11`.
**Source requirements:** Spec §36; `infrastructure/08 §4`, `security/11 §6`, procedures referenced across the library.

---


---

<a id="src100-s004"></a>

## SRC100-S004 — 1. Roles & on-call

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Roles & on-call

**Platform ops (SaaS):** owns P1/P2 response, infra health, cross-tenant incidents, the VERIFY/residual registers. **Tenant ops (staff):** owns their queues (frozen reviews, approvals, obligations, SLA breaches), tenant-scope alerts. On-call: platform rotation with IC assignment per `security/11 §2`; escalation ladder maintained with quarterly contact verification. Every P1 alert names its runbook (`infrastructure/08 §4`); an alert without one is itself a defect ticket.


---

<a id="src100-s005"></a>

## SRC100-S005 — 2. Operating rhythm

Original source lines 22–25. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Operating rhythm

**Continuous:** alert response per grade; Health Center watch (`operations/02`). **Daily:** reconciliation results review (`operations/03` — all suites green or ticketed); queue/outbox lag check; statement Closing age/revision notices and transfer-pair reconciliation; frozen/recovery/obligation age review (tenant + platform rollup). **Weekly:** alert-fatigue triage (firing-vs-action), capacity vs forecast, DEAD-letter review, fraud-case SLA check. **Monthly:** alert-rule review (`infrastructure/08 §4`), tunable-config change-log review. **Quarterly:** DR drill (`infrastructure/09 §4`), pentest cadence (`security/10 §4`), residual-risk review (`security/01 §5`), contact-ladder verification. **Per release train:** the `implementation/06` checklist, rollback drill, rotation exercise (`security/09 §4`).


---

<a id="src100-s006"></a>

## SRC100-S006 — 3. Standing procedures (the non-incident operator actions)

Original source lines 26–36. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Standing procedures (the non-incident operator actions)

- **Tenant onboarding support:** walk the `domains/01 §3` pipeline; verify seeding response; certification gate before production integration.
- **Tenant offboarding:** the `domains/01 §6` checklist execution incl. obligation disposition documentation.
- **Agent MFA reset:** identity-verification procedure (documented challenge set + tenant-admin confirmation), dangerous-classed, audited (`backend/08 §10`).
- **Crypto-erasure execution:** SaaS-governed checklist per `security/08 §2.5` — legal trigger verification, class/tenant scoping, drill-tested procedure, audit record.
- **Credential rotations (routine):** per the `security/09 §2` inventory cadences with the dual-window mechanics.
- **Manual redelivery / republish:** the `api/03 §3` ops endpoints — each use audited, each tied to a runbook context. Replaying a report publisher cannot rewrite a published revision or replay a financial command.
- **Tunable config changes:** change-log discipline (`infrastructure/02 §2`); threshold changes reference their alert-philosophy rationale.
- **VERIFY register disposition:** work the `infrastructure/01 §3` rows to closure before production (pre-prod checklist ownership).


---

<a id="src100-s007"></a>

## SRC100-S007 — 4. Operator training hooks

Original source lines 37–40. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Operator training hooks

Onboarding curriculum: the reading path (`00-INDEX §5` DevOps/SRE row) + runbook walkthroughs + a staged-incident exercise (one `qa/12` scenario driven live with the trainee as IC-shadow); social-engineering awareness (the `security/01 §5` residual) with verification-procedure drilling; the **no-manual-ledger-edits** rule taught as the first financial-ops principle (`security/11 §3`).


---

<a id="src100-s008"></a>

## SRC100-S008 — 5. Acceptance criteria

Original source lines 41–44. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Acceptance criteria

Rotation + ladder live before production; every P1→runbook link resolves (`infrastructure/08 §6` validation); the standing procedures each have their checklist artifact; training curriculum executed for every operator before solo on-call.


---

<a id="src100-s009"></a>

## SRC100-S009 — 6. Release-2.0 operating responsibilities (CHG-0007)

Original source lines 45–51. Mapping: document-level fallback. Review queue: E1.06, E15.05, E18.04, E18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Release-2.0 operating responsibilities (CHG-0007)

Tenant finance owns Closing/Final statement review and correction notices, full transfer-correction evidence, and debt-case evidence. Tenant risk owns recovery attempts, write-off proposals and separate lifecycle decisions. Independent approvers review the sealed payload, not just a colleague's recommendation. SaaS ops owns closure-checkpoint health, transaction-writer configuration and platform metric feeder health. The business owner/counsel must resolve loss policy and separately approve later recovery policy before those actions are enabled; partial collection remains disabled.

Daily reconcile transfer debit/credit pairs and any recipient recovery, keeping transfers out of new-funding/revenue totals. Record write-offs separately from recoveries; check that zero outstanding did not silently restore access. Review statement revision notices even when the earlier statement was already reconciled. Commercial metrics remain “Not configured” while pricing/billing records are absent; monitor operational activity independently.

Training includes the Monday 23:58/Tuesday 00:03 assignment, 2,000→2,500 confirmation, the four-completed/one-cancelled fixture, a written-off 10,000-birr obligation, a 5,000-birr parent transfer and a recipient-recovery example. Existing agent cash-out stays manual: deduction reports plus the bank transfer receipt; no new settlement tracking procedure is added.
