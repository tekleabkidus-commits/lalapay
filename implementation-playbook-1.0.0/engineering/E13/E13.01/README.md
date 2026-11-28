# E13.01 — Signal catalog and versioned evaluation

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement every documented fraud signal family with reproducible source windows and false-positive controls.

Parent stage: [E13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8](../../E08/README.md), [E12](../../E12/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Signal registry mapped to every row of domains/15 §3.
- [ ] Versioned tenant rule configurations and SaaS templates.
- [ ] Append-only signal evidence with source identifiers, windows and configuration versions.
- [ ] Scheduled and event-triggered evaluators with lag and error metrics.

## Implementation procedure

1. Inventory the entire source signal table, including duplicate references, customization, manual activity, concentration, circular flow and staff behavior.
2. For each signal record calculation, input owner, threshold basis, minimum sample, severity and permitted target.
3. Read immutable payment/reason snapshots and explicit read models; preserve manual and routed source separation.
4. Use bounded tenant-scoped jobs with idempotent evaluation identity and recorded window boundaries.
5. Store supporting evidence and the exact rule version so a reviewer can reproduce the result.
6. Account for provider outage and low-volume false positives before flags become actionable.
7. Instrument coverage gaps and delayed evaluators; absence of data must not look like a clean risk score.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E13.01-AC01 | A seeded example triggers each catalog signal at the expected threshold. | NOT RUN |
| E13.01-AC02 | A low-sample or documented legitimate-use counterexample does not automatically punish the agent. | NOT RUN |
| E13.01-AC03 | Replaying the same evaluation produces no duplicate effective signal. | NOT RUN |
| E13.01-AC04 | Changing current configuration does not rewrite historical signal evidence. | NOT RUN |
| E13.01-AC05 | Foreign-tenant inputs cannot be read or attached by tenant evaluators. | NOT RUN |

## UI and cross-team handoff

- Expose safe evidence summaries, rule/window versions, severity and as-of time to U13.
- Expose unavailable or stale computation explicitly instead of a zero-risk badge.

## Boundary and prohibited shortcuts

Signal computation does not post money, edit transactions or silently change lifecycle state.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/15 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md) · [Section guide](../../../reference/source-guides/domains-15.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-08.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-09.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
