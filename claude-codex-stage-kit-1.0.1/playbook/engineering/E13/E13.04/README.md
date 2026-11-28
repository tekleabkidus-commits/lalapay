# E13.04 — Atomic write-off execution and recovery races

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Resolve an eligible full obligation as written off without a ledger entry or lifecycle release.

Parent stage: [E13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E13.03](../E13.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] One execution command using FloatLedger-owned obligation mutation primitives.
- [ ] Atomic case, obligation, approval, audit and outbox outcome.
- [ ] Permanent replay and active-case supersession behavior.
- [ ] Write-off versus credit/recovery concurrency harness.

## Implementation procedure

1. Acquire tenant reporting admission and account serialization before obligation, case and approval locks in canonical order.
2. Revalidate policy effectiveness, payload, current permissions, MFA and distinct approvers at execution.
3. Refuse write-off if AVAILABLE can now recover the full obligation; route staff to explicit Flow-23 evaluation.
4. Atomically mark the outstanding obligation WRITTEN_OFF and consume its approval with the case outcome.
5. Leave posted reversal linkage null and all float numbers unchanged; emit only documented case/obligation evidence.
6. If recovery won first, supersede the proposal and invalidate unused approval without another financial effect.
7. On uncertain outcomes, reread the permanent case identity and committed state before retrying.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E13.04-AC01 | A full 10,000-birr write-off changes no ledger row or float number. | NOT RUN |
| E13.04-AC02 | Recovery-first and write-off-first schedules each produce one coherent obligation outcome. | NOT RUN |
| E13.04-AC03 | Duplicate execution after cache expiry cannot write off or recover twice. | NOT RUN |
| E13.04-AC04 | Crash at each write rolls back or commits the entire outcome and evidence together. | NOT RUN |
| E13.04-AC05 | The agent remains frozen and unrelated restrictions remain present. | NOT RUN |
| E13.04-AC06 | An older written-off obligation does not prevent eligible recovery of newer outstanding obligations. | NOT RUN |

## UI and cross-team handoff

- Return authoritative resolution state and an explicit no-float-change explanation to U13/U3.
- Display superseded cases and the operation that won the race.

## Boundary and prohibited shortcuts

No fabricated top-up, balancing adjustment, automatic unblock or reporting-owned source mutation.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC011-S012](../../../reference/source-guides/api-05.md) | 9. Debt resolution and transfer corrections (CHG-0007) | section-level |
| [SRC029-S035](../../../reference/source-guides/database-02.md) | 5.17 Debt resolution (owners: domains/30, database/03) | section-level |
| [SRC080-S021](../../../reference/source-guides/implementation-01.md) | E13 — Fraud & Risk Center | section-level |
| [SRC139-S306](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.4 PendingReversal | section-level |
| [SRC139-S307](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Evaluation trigger | section-level |
| [SRC139-S308](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Starvation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
