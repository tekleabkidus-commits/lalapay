# E15 — Reconciliation, health and operational control

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make every invariant observable and actionable through read-only detectors, governed worker recovery, emergency controls and tested runbooks.

## Scope and sequencing

Prerequisites: [E14](../E14/README.md).

Paired workstream: [U15](../../ui/U15/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E15.01 | Reconciliation detectors and mismatch evidence | [Read](E15.01/README.md) | [Use prompt](E15.01/PROMPT.md) |
| E15.02 | Health aggregation and alert routing | [Read](E15.02/README.md) | [Use prompt](E15.02/PROMPT.md) |
| E15.03 | Emergency scope resolution and state-aware containment | [Read](E15.03/README.md) | [Use prompt](E15.03/PROMPT.md) |
| E15.04 | Recovery runbooks and operator command boundaries | [Read](E15.04/README.md) | [Use prompt](E15.04/PROMPT.md) |
| E15.05 | Operational handover and sustained monitoring | [Read](E15.05/README.md) | [Use prompt](E15.05/PROMPT.md) |

## Stage risks

- Automatic reconciliation repair can conceal financial damage.
- Emergency switches can accidentally release a paid withdrawal if state-specific dispositions are bypassed.
- An apparently healthy dashboard can hide a missing detector or stale feed.

## Gates and unresolved constraints

- Detector completeness must map every relevant invariant to enforcement or a monitored suite.
- Recovery runs through owning application commands with the original guards.
- Emergency controls use exact scopes and frozen-work exemptions from domains/23.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| operations/01 | 1.1.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md) · [Section guide](../../reference/source-guides/operations-01.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../reference/source-guides/operations-02.md) |
| operations/03 | 1.6.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md) · [Section guide](../../reference/source-guides/operations-03.md) |
| operations/04 | 1.2.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) · [Section guide](../../reference/source-guides/operations-04.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../reference/source-guides/domains-23.md) |
| infrastructure/08 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md) · [Section guide](../../reference/source-guides/infrastructure-08.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../reference/source-guides/api-03.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../reference/source-guides/qa-05.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../reference/source-guides/domains-26.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../reference/source-guides/domains-19.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../reference/source-guides/backend-05.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../reference/source-guides/domains-02.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../reference/source-guides/domains-10.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../reference/source-guides/backend-06.md) |
| security/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) · [Section guide](../../reference/source-guides/security-05.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| operations/05 | 1.0.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-05.md) |
| operations/06 | 1.1.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-06.md) |
| operations/07 | 1.0.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-07.md) |
| operations/08 | 1.1.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-08.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-09.md) |
| operations/10 | 1.1.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-10.md) |
| operations/11 | 1.0.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/11-SECURITY-INCIDENT-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-11.md) |
| security/11 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/11-INCIDENT-RESPONSE.md) · [Section guide](../../reference/source-guides/security-11.md) |
| docs-external/tenant/16 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md) · [Section guide](../../reference/source-guides/docs-external-tenant-16.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-06.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
