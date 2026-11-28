# E16.01 — Traceable release test inventory and fixtures

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Close the mapping from every source requirement and named test to an executable test and owned release evidence.

Parent stage: [E16](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E15](../../E15/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Executable test inventory with source-section IDs and implementation owners.
- [ ] Production-shaped synthetic factories and deterministic seed scenarios.
- [ ] Coverage matrix for state transitions, financial invariants and tenant boundaries.
- [ ] Release result manifest with build/configuration identity and unresolved tests.

## Implementation procedure

1. Import the complete qa/01–12 scenario inventories, including all addenda, into a tracked test register.
2. Map valid and invalid state edges, approval replay, money precision, caps and writer admission to owning implementation tests.
3. Create deterministic data shapes for empty, single, boundary, high-volume and historic correction cases.
4. Run real PostgreSQL constraint/lock tests under the selected pooler mode; retain seeds and race barriers.
5. Keep documentation-verifier results separate from runtime, security, browser and load result categories.
6. Record actual command, environment, commit, configuration and result for each scenario.
7. Route missing tests and ambiguous expected outcomes back to the source owner before any release claim.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E16.01-AC01 | A skipped or absent mandatory scenario makes the release inventory incomplete. | NOT RUN |
| E16.01-AC02 | Each financial invariant links to either an enforced constraint and test or a detector and test. | NOT RUN |
| E16.01-AC03 | Test fixtures do not contain production data or secrets. | NOT RUN |
| E16.01-AC04 | Changing the implementation commit invalidates unsupported inherited result claims. | NOT RUN |
| E16.01-AC05 | All R54–R58 follow-up cases appear in the runtime qualification inventory. | NOT RUN |

## UI and cross-team handoff

- U16 receives the UI/browser matrix and traceable scenario IDs rather than an undifferentiated pass label.
- Release dashboards distinguish planned, running, passed, failed and blocked evidence.

## Boundary and prohibited shortcuts

Coverage allocation is not test execution or proof that every requirement has been correctly implemented.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| qa/01 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/01-QA-STRATEGY.md) · [Section guide](../../../reference/source-guides/qa-01.md) |
| qa/02 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/02-UNIT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-02.md) |
| qa/03 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/03-INTEGRATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-03.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| 97 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/97-CONSISTENCY-MATRIX.md) · [Section guide](../../../reference/source-guides/97.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
