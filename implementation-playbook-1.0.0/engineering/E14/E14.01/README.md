# E14.01 — Report catalog and immutable source contracts

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Create report definitions, source lineage and permission boundaries across every documented report family.

Parent stage: [E14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8](../../E08/README.md), [E13](../../E13/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Report catalog with family, dimensions, bases, filters, view/export permissions and freshness.
- [ ] Column-by-column source lineage and snapshot contracts.
- [ ] Projection/read-model schema with rebuild and lag behavior.
- [ ] Fixture set separating requested, confirmed, manual, reversal, funding, transfer and debt amounts.

## Implementation procedure

1. Enumerate every report family and dimension in domains/20 including funding, reversals, float control, debt and transfers.
2. Trace each column to an immutable assignment/reason/parent/config snapshot or approved source contract.
3. Define creation versus finality versus posting time explicitly and preserve tenant historical windows.
4. Keep requested and confirmed amounts distinct and attach currency to each monetary measure.
5. Separate manual deposits from main KPIs, obligations from spendable float and transfers from new funding.
6. Build tenant-scoped read models with as-of/lag metadata and deterministic rebuilds.
7. Generate report-specific permission and source-parity tests from the catalog.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E14.01-AC01 | Current agent hierarchy/configuration changes cannot rewrite historical groupings. | NOT RUN |
| E14.01-AC02 | Manual activity never enters the routed-performance KPI through joins or exports. | NOT RUN |
| E14.01-AC03 | Requested 2,000 and confirmed 2,500 remain distinguishable throughout each report. | NOT RUN |
| E14.01-AC04 | Cross-currency values are not silently summed. | NOT RUN |
| E14.01-AC05 | Rebuilding projections produces equal results and exposes missing source history as unavailable. | NOT RUN |

## UI and cross-team handoff

- U14 renders catalog-owned amount/time labels, filters, freshness and source explanations.
- View and export capabilities are separate and server-authorized.

## Boundary and prohibited shortcuts

Reporting may persist its read models and artifacts but never repair source money or obligations.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-09.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../../reference/source-guides/frontend-03.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
