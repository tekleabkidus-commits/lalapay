# E7.01 — Withdrawal schema, immutable destination and state authority

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Create the complete state machine and versioned assignment model before introducing hold or payout commands.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6](../../E06/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] EXPAND withdrawal, assignment, destination snapshot, reason snapshot and claim structures.
- [ ] Full state machine including all EXCEPTION states and EXCEPTION_REVIEW to CONFIRMED.
- [ ] Agent/staff/player projection allowlists and action eligibility DTOs.
- [ ] Immutable request policy snapshots for max redirects, payout proof threshold and hold horizon.

## Implementation procedure

1. Map every state/transition including cancellation pipeline and exclude REDIRECT as a stored state.
2. Enforce one unrevoked assignment and never-repeat-assignee constraints with tenant-qualified relations.
3. Snapshot method-validated holder/destination and prohibit amount or account edits on the request.
4. Carry resource_version and assignment_version as separate contracts; player never supplies an assignment version.
5. Register terminal/finality/report canonical field writers with admission and correction hooks.
6. Bind destination reveal to current authorized assignee or explicitly permitted staff with audited access.
7. Map internal frozen/recovery/exception detail to the player-safe processing projection.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.01-AC01 | An unsupported transition is rejected for every state pair. | NOT RUN |
| E7.01-AC02 | Duplicate live assignment insert fails at the DB boundary. | NOT RUN |
| E7.01-AC03 | A previously revoked assignee can never regain the same withdrawal. | NOT RUN |
| E7.01-AC04 | Destination edits and foreign-tenant destination links are rejected. | NOT RUN |
| E7.01-AC05 | Players never receive numeric IDs, staff investigation data or assignment versions. | NOT RUN |
| E7.01-AC06 | Amount policy/proof threshold edits affect future requests only. | NOT RUN |

## UI and cross-team handoff

- Provide state/action tables for agent cards, reason workflow and staff freeze/exception workbench.
- Expose immutable destination confirmation and masked/unmasked policy distinctions.

## Boundary and prohibited shortcuts

Do not create an agent cash-liquidity balance; withdrawal eligibility uses method/max/capacity controls and provider hold proof.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
