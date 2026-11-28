# E13.05 — Later external recovery, disputes and debt reporting facts

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
