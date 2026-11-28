# E13.05 — Later external recovery, disputes and debt reporting facts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Record a separately approved full external receipt and immutable dispute facts without reopening the obligation.

Parent stage: [E13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E13.04](../E13.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Policy-gated external recovery proposal/approval/record commands.
- [ ] Permanent receipt identity and normalized external-reference deduplication.
- [ ] Immutable dispute evidence and current verification projection.
- [ ] Separate report events for gross write-off, verified recovery and net unrecovered loss.

## Implementation procedure

1. Require approved full-recovery policy, actual receipt evidence and the authorized recipient's identity.
2. Seal original case, full amount/currency, policy, receipt date, external scope/token and clean evidence hashes.
3. Record one receipt under tenant admission and canonical account/obligation/case/recovery/approval locking.
4. Keep the obligation WRITTEN_OFF and agent float unchanged; later normal credits retain their usual meaning.
5. Treat partial receipts as observations and escalations while structured partial recovery stays disabled.
6. Implement dispute append with current version, fresh authorization/MFA and durable replay backstop.
7. Preserve original RECORDED receipt while its verification projection becomes DISPUTED; publish correction candidates through report source events.
8. Leave receipt replacement or restoration of verified status disabled pending an explicit policy contract.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E13.05-AC01 | One verified full external receipt is recognized once after duplicate requests and cache expiry. | NOT RUN |
| E13.05-AC02 | A later float credit does not become external recovery of written-off debt. | NOT RUN |
| E13.05-AC03 | Partial, wrong-recipient and duplicate-reference receipts produce no recognition or float change. | NOT RUN |
| E13.05-AC04 | A disputed receipt remains historically recorded and drops out of verified-recovery totals. | NOT RUN |
| E13.05-AC05 | Replay of the same dispute produces one fact and cannot restore verification. | NOT RUN |
| E13.05-AC06 | Concurrent statement capture sees a consistent admitted receipt/dispute outcome. | NOT RUN |

## UI and cross-team handoff

- Expose gross write-off, verified external recovery and net unrecovered amounts as separate measures.
- U13 shows disabled recovery policy, evidence-only observations and immutable disputed receipts.

## Boundary and prohibited shortcuts

This workflow records external evidence; it does not move money or authorize external cash refunds.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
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
