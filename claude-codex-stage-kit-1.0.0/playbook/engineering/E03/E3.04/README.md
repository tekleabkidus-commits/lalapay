# E3.04 — Implement account serialization, AVAILABLE and reservation primitives

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Centralize the four balance projections and reservation transitions so all future debit-direction decisions are serialized against PostgreSQL.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.03](../E3.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Account-lock and balance projection service returning ledger/exposure/hold/available values.
- [ ] Exposure and hard-hold creation/swap/release/convert primitives.
- [ ] Closed AVAILABLE-check catalog mapped to all debit-direction flow families.
- [ ] Readback/drill-down contracts and reservation hygiene detector queries.

## Implementation procedure

1. Compute AVAILABLE as ledger balance minus active exposure minus active holds under the account lock.
2. Expose one guard for every operation on backend/04's closed list, including future transfer/correction debit.
3. Implement exposure-to-hold swaps and downward partial-conversion accounting in one transaction.
4. Require account locking for releases combined with debit; use conservative lock-free releases only with a documented owner proof.
5. Keep withdrawal provider holds distinct from agent float hard holds; pending withdrawals never increase AVAILABLE.
6. Add terminal-parent/active-reservation and converted-link consistency detectors with alert metadata.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.04-AC01 | With balance 100, exposure 30 and hold 20, spendable availability is exactly 50. | NOT RUN |
| E3.04-AC02 | Two parallel 40-unit debits against 50 AVAILABLE permit at most one. | NOT RUN |
| E3.04-AC03 | Exposure 100 converted to hold 100 leaves AVAILABLE unchanged. | NOT RUN |
| E3.04-AC04 | A downward exposure split preserves exposure amount = hold amount + released amount. | NOT RUN |
| E3.04-AC05 | Releasing a reservation while another guarded debit runs never creates negative availability. | NOT RUN |
| E3.04-AC06 | A withdrawal's pending provider hold does not add agent float or create an agent deposit hold. | NOT RUN |

## UI and cross-team handoff

- Return server-computed Balance, Reserved for assigned deposits, Locked pending confirmation and Available now.
- Provide per-component source drill-down; a one-number widget must use Available now.

## Boundary and prohibited shortcuts

This stage supplies account/reservation primitives; E6–E8 own transaction state transitions and must extend tests at each actual call site.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
