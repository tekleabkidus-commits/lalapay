# E3.06 — Implement direct reversal and atomic PendingReversal creation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver Flows 21–22 with full-amount eligibility, exclusive reversal paths and a committed risk restriction when immediate recovery cannot fit.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.05](../E3.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Full direct-reversal command and original-entry eligibility validator.
- [ ] PendingReversal creation primitive with immutable original/reason/evidence.
- [ ] Minimal lower-layer agent risk-state contract needed for atomic freeze persistence.
- [ ] P1 creation event, audit/outbox payload and later E4 disposition integration contract.

## Implementation procedure

1. Validate risk permission, MFA, original ownership and absence of any existing reversal or obligation path.
2. Exclude REVERSAL originals and either TRANSFER leg from generic reversal eligibility.
3. For debit reversal, compare the full original amount against AVAILABLE under account serialization.
4. If insufficient, create one OUTSTANDING obligation and persist RISK_FROZEN through the same-transaction lower-layer agent contract, with audit and P1 outbox.
5. Keep original ledger entries immutable and retain all started provider operation completion rights.
6. Record the account/lifecycle dependency as a minimal substrate contract; E4 later provides full lifecycle API and fan-out without making E3 depend on its hierarchy.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.06-AC01 | Two simultaneous reversal/obligation attempts against one original produce exactly one valid path. | NOT RUN |
| E3.06-AC02 | Book balance sufficient but AVAILABLE insufficient creates an obligation rather than an unsafe debit. | NOT RUN |
| E3.06-AC03 | An obligation creation rollback also rolls back risk-state persistence and its events. | NOT RUN |
| E3.06-AC04 | A reversal or transfer leg cannot be reversed through the generic command. | NOT RUN |
| E3.06-AC05 | OUTSTANDING or WRITTEN_OFF history prevents a later direct reversal of the same original. | NOT RUN |
| E3.06-AC06 | A committed risk freeze prevents new reservation creation through the primitive guard. | NOT RUN |

## UI and cross-team handoff

- Provide original-entry picker eligibility, fixed full amount, evidence requirements and freeze-consequence preview.
- Outstanding obligations appear separately from spendable balance, with no edit/delete/partial-post action.

## Boundary and prohibited shortcuts

An event alone is not the atomic risk freeze. E4 owns session/disposition fan-out; E13 owns approved debt case orchestration, and no loss policy is inferred here.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| security/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) · [Section guide](../../../reference/source-guides/security-05.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S032](../../../reference/source-guides/backend-04.md) | Flow 21 — REVERSAL (immediate, balance-sufficient) | section-level |
| [SRC020-S033](../../../reference/source-guides/backend-04.md) | Flow 22 — PendingReversal creation | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S016](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.5 Authoritative Agent Lifecycle — V4 | section-level |
| [SRC139-S017](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | PENDING | section-level |
| [SRC139-S018](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | ACTIVE | section-level |
| [SRC139-S019](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | SUSPENDED | section-level |
| [SRC139-S020](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | BLOCKED | section-level |
| [SRC139-S021](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | RISK_FROZEN | section-level |
| [SRC139-S022](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Status transition permissions | section-level |
| [SRC139-S058](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.5 Negative balance | section-level |
| [SRC139-S297](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Finance | section-level |
| [SRC139-S306](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.4 PendingReversal | section-level |
| [SRC139-S307](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Evaluation trigger | section-level |
| [SRC139-S308](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Starvation | section-level |
| [SRC139-S309](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.5 Closed List of AVAILABLE-Float Checks | section-level |
| [SRC139-S336](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.25 Pending reversal larger than current balance | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S371](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.5 V4 Additional Financial / State Invariants | section-level |
| [SRC139-S407](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.28 PendingReversal | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
