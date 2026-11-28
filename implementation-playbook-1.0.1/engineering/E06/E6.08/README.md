# E6.08 — Deposit release evidence, operational handoff and consumer fixtures

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Close E6 with traceable invariant, race and recovery evidence and complete API/UI handoff fixtures.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.07](../E6.07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Executed legal/illegal state matrix and financial invariant evidence index.
- [ ] Deterministic recovery/crash/race fixture corpus with correlation references.
- [ ] Metrics and alert/runbook contracts for expiry, SLA, no-agent, pending recovery and reversal cases.
- [ ] Versioned agent/staff/player consumer fixture package with open-decision and stub register.

## Implementation procedure

1. Trace every domains/07 and domains/08 acceptance item to a named test and build revision.
2. Run PostgreSQL concurrency tests for expiry, duplicate reference, confirmation and headroom contention.
3. Exercise FakeProvider ambiguous/contradictory finality at every transaction crash boundary.
4. Assert report admission participation on terminal, provider-finality and post-terminal canonical field writers.
5. Verify report/KPI inputs use immutable C/customization metadata and exclude staff response times correctly.
6. Review player and agent payloads for snapshot use, masked evidence and policy-safe errors.
7. Record remaining E9 session, E10 live routing, E11 delivery and E13 full risk UI dependencies as uncompleted downstream work.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.08-AC01 | Full replay balances and one-finality uniqueness remain true across the entire seeded suite. | NOT RUN |
| E6.08-AC02 | No endpoint, command, worker or lifecycle disposition can redirect a displayed deposit. | NOT RUN |
| E6.08-AC03 | A writer blocked over midnight uses after-lock event time rather than transaction-start time. | NOT RUN |
| E6.08-AC04 | Post-terminal reversal-status mutation creates a guarded source-version correction request without replacing prior statement artifacts. | NOT RUN |
| E6.08-AC05 | Outbox/Redis/Telegram failure never changes committed deposit outcome. | NOT RUN |
| E6.08-AC06 | A test-only Routing implementation cannot be selected by production configuration. | NOT RUN |

## UI and cross-team handoff

- Deliver all loading, empty, stale, denied, validation, pending, terminal and recovery fixtures to the UI catalog.
- Provide source-linked evidence explaining which flows are operationally complete and which integrations are still gated.

## Boundary and prohibited shortcuts

Passing documentary checks alone is not runtime evidence; each exit remains unchecked until the referenced test actually runs.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-04.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../../reference/source-guides/qa-10.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-12.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S014](../../../reference/source-guides/implementation-01.md) | E6 — Deposits | section-level |
| [SRC139-S089](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12. Deposit Flow | section-level |
| [SRC139-S363](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 43. Definition of Done — Financial Transaction | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S367](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.1 Ledger | section-level |
| [SRC139-S370](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.4 Financial finality | section-level |
| [SRC139-S371](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.5 V4 Additional Financial / State Invariants | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
