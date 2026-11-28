# E3.02 — Create append-only ledger, account, obligation and reference schema

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Land the financial storage constraints and required reference foundations in migration-safe order before posting code.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.01](../E3.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Float-account, ledger, exposure, hold, PendingReversal and external-reference migrations.
- [ ] The canonical twelve-entry-type CHECK catalog with sign, finality and transfer-link constraints.
- [ ] Runtime grants and immutability triggers for ledger, audit, snapshots and state events.
- [ ] Constraint mapping and minimal non-routable identity/source-reference fixtures for primitive integration tests.

## Implementation procedure

1. Create required agent identity and reference-table foundations in FK-safe order without implementing E4 lifecycle/hierarchy orchestration.
2. Add composite tenant FKs, account/sequence uniqueness, balance non-negativity and entry-type sign checks.
3. Enforce finality uniqueness, staff operation_reference uniqueness, reversal-of integrity and one obligation per original.
4. Create exposure/hold lifecycle constraints and permanent external-reference registry with scoped normalization policy metadata.
5. Add transfer/debt tolerant fields and deferred cyclic FKs only after both target tables exist; keep any writer requiring unfinished constraints disabled.
6. Revoke runtime update/delete on immutable records and prove the thin trigger backstop also rejects privileged accidental mutation.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.02-AC01 | A cross-tenant account/ledger/source link fails at the database layer. | NOT RUN |
| E3.02-AC02 | A duplicate account sequence, finality effect or staff operation reference cannot commit. | NOT RUN |
| E3.02-AC03 | Every entry-type/wrong-sign combination is rejected. | NOT RUN |
| E3.02-AC04 | A CONVERTED hold without its unique ledger link fails. | NOT RUN |
| E3.02-AC05 | Runtime UPDATE/DELETE on ledger history fails and a direct trigger test preserves append-only behavior. | NOT RUN |
| E3.02-AC06 | A transfer leg without a matching POSTED pair cannot commit once the deferred pair constraints are installed. | NOT RUN |

## UI and cross-team handoff

- Publish the four balance concepts, immutable ledger row schema and typed entry/status vocabulary.
- Unknown future entries must render as read-only history; no generic edit/delete action exists.

## Boundary and prohibited shortcuts

Foundational identity rows are test/non-routable infrastructure, not completed Agents onboarding. Payment/provider workflows and their finality constraints are enabled only when their owners land.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| database/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/06-AGENT-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-06.md) |
| database/11 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) · [Section guide](../../../reference/source-guides/database-11.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
