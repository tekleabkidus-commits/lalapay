# E15.01 — Reconciliation detectors and mismatch evidence

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement the full detector catalog, including new transfer, debt, cap and artifact checks.

Parent stage: [E15](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14](../../E14/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Detector inventory with invariant IDs, cadence, source and severity.
- [ ] Read-only financial-role connections and persisted mismatch evidence.
- [ ] Full/incremental ledger, state, provider-coupling and projection suites.
- [ ] Suite-liveness alarms and replayable investigation queries.

## Implementation procedure

1. Map every invariant and owner detector requirement to a specific suite or database constraint.
2. Implement ledger replay, available/exposure/hold hygiene, external-reference and operation-effect coupling checks.
3. Add transfer conservation, write-off/recovery integrity, cap-basis completeness and business-source health suites.
4. Distinguish immutable artifact digest corruption from legitimate later source change requiring a replacement revision.
5. Persist M1-M5 class, severity, scope, evidence rows, correlation and runbook linkage.
6. Execute through roles unable to write financial or obligation tables; findings create incidents/cases only.
7. Monitor missing schedules and stale scans as failures independent of the most recent clean result.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E15.01-AC01 | Each mismatch class injected into synthetic fixtures is detected with the expected escalation. | NOT RUN |
| E15.01-AC02 | Detector role cannot edit ledger, obligation, transfer or payment state. | NOT RUN |
| E15.01-AC03 | One missing detector run triggers a liveness alert despite previous clean results. | NOT RUN |
| E15.01-AC04 | Legitimate post-terminal finality change is a correction candidate, not a claim old bytes changed. | NOT RUN |
| E15.01-AC05 | An orphan transfer leg or changed artifact digest becomes an integrity incident. | NOT RUN |

## UI and cross-team handoff

- U15 shows detector as-of time, evidence, scope, severity and read-only investigation links.
- A clean result cannot hide an overdue suite.

## Boundary and prohibited shortcuts

Optional provider statement ingestion requires documented capability; journal reconciliation is the baseline.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| operations/03 | 1.6.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md) · [Section guide](../../../reference/source-guides/operations-03.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC032-S007](../../../reference/source-guides/database-05.md) | 3.1 Status × satellite/side-effect map (reconciliation contract) | section-level |
| [SRC080-S023](../../../reference/source-guides/implementation-01.md) | E15 — Reconciliation, Health Center, Emergency Controls | section-level |
| [SRC139-S252](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34. Reconciliation | section-level |
| [SRC139-S253](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34.1 Agent ledger identity | section-level |
| [SRC139-S254](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34.2 Hold/exposure hygiene | section-level |
| [SRC139-S255](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34.3 Provider-side reconciliation | section-level |
| [SRC139-S347](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.7 Provider timeout ambiguity | section-level |
| [SRC139-S356](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.16 Recovery-state accumulation | section-level |
| [SRC139-S369](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.3 Holds/exposures | section-level |
| [SRC139-S370](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.4 Financial finality | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
