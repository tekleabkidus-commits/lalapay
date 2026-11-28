# E12.01 — Ranking metric contracts and attributable source queries

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Define each score input with immutable time, actor, amount basis and exclusion before computing ranks.

Parent stage: [E12](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10](../../E10/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Component registry with source query, period/window basis, weight and floor references.
- [ ] Separate deposit and withdrawal source views with immutable attribution.
- [ ] Structural exclusion suite for manual/funding/transfers/debt and abandoned requests.
- [ ] Reviewed fraud/cherry-picking input contract with prospective-only application.

## Implementation procedure

1. Enumerate routed deposit completion/speed/unique-player/negative-event components with requested-versus-confirmed basis.
2. Read withdrawal reason category/action/impact only from use-time snapshots.
3. Anchor withdrawal performance to current assignment, redirect reset and freeze end per domains/10.
4. Exclude staff on-behalf/staff frozen-resolution time from agent response-time metrics while preserving permitted completion counts.
5. Keep manual deposits, funding, internal transfers/corrections, write-offs/external debt receipts and player-abandoned requests out of performance inputs.
6. Require reviewed-and-confirmed cases for explicit fraud/cherry-picking score component; raw signals cannot enter penalty arithmetic.
7. Count unique players with repeat-pair weighting and identify low-sample inputs without inventing precision.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E12.01-AC01 | Changing current reason impact leaves historical input classification unchanged. | NOT RUN |
| E12.01-AC02 | Adding manual/funding/transfer/debt fixtures changes no payment volume/completion score. | NOT RUN |
| E12.01-AC03 | Player cancel/abandoned unpaid requests never reduce agent rank. | NOT RUN |
| E12.01-AC04 | Redirected work attributes correct assignee period and freeze stops prior timer. | NOT RUN |
| E12.01-AC05 | Staff resolution time is excluded from response-speed calculation. | NOT RUN |
| E12.01-AC06 | Raw anomaly without confirmed review creates no score penalty. | NOT RUN |

## UI and cross-team handoff

- Expose per-component source/basis, inclusion/exclusion reason and staff attribution labels.
- Agent performance views distinguish legitimate customized completion from reviewed fraud consequence.

## Boundary and prohibited shortcuts

Do not read mutable reason configuration or historical reclassified fraud data into old published periods.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../../reference/source-guides/domains-11.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
