# E8.09 — Auxiliary money-flow evidence and consumer integration

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Prove the three E8 domains remain separately attributable while all postings obey the same immutable financial/reporting contracts.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.08](../E8.08/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Independent manual/funding/transfer source-to-report mapping and fixture corpus.
- [ ] Transfer-pair/control-total and FFR request-entry reconciliation detector contracts.
- [ ] Complete event/audience/permissions and full twelve-ledger-type consumer tolerance evidence.
- [ ] E13 debt-race and E14 statement/report integration handoff with explicit pending downstream checks.

## Implementation procedure

1. Verify manual credits remain separate from routed KPIs, funding remains external-entry classification and transfers net zero in tenant gross totals.
2. Register canonical float_transfer.case_changed typed transitions and float_transfer.posted plus both own agent.float_changed invalidations.
3. Enforce payload parity so each transfer party sees only their own balance and permitted counterparty labels.
4. Ensure case lifecycle events do not imply float changed; provider public payment feeds exclude internal transfer/debt records.
5. Add paired-entry drift/P1 detector contract with affected-write stop and no ledger editing repair.
6. Assert admission/correction-request participation for funding execution, transfer posting/correction and post-terminal canonical field changes.
7. Produce replay/crash/proof/approval/conservation evidence and list downstream E13 write-off-versus-incoming-transfer test pending until write-off exists.
8. Keep enabled-state receipts, immutable policy/hierarchy history and operation references accessible after feature OFF.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.09-AC01 | Manual/funding/transfer activity adds zero completed-work ranking credit. | NOT RUN |
| E8.09-AC02 | Transfer gross IN equals gross OUT tenant-wide; separate legitimate recovery explains any aggregate balance reduction. | NOT RUN |
| E8.09-AC03 | All ledger consumers render/tolerate twelve entry types before transfer producer enablement. | NOT RUN |
| E8.09-AC04 | Event field scans detect attempts to include both agent balances in a parent channel. | NOT RUN |
| E8.09-AC05 | FFR executed requests and FT posted rows always match exactly their declared financial entries. | NOT RUN |
| E8.09-AC06 | Full E8 concurrency replay maintains ledger chain/AVAILABLE invariants and produces no direct financial-row edits. | NOT RUN |

## UI and cross-team handoff

- Deliver entity-specific histories, finance queues, receipts, correction and feature-disabled read states.
- All UI states distinguish request approval, committed float movement, external bank settlement and obligation recovery.

## Boundary and prohibited shortcuts

E13 completes write-off-specific races and risk signals; E14 builds final report/statement exports; neither downstream readiness is claimed from E8 fixture definitions.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../../reference/source-guides/domains-17.md) |
| qa/03 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/03-INTEGRATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-03.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../../reference/source-guides/implementation-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S112](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15. Manual Agent Deposit | section-level |
| [SRC139-S117](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.5 Performance exclusion | section-level |
| [SRC139-S348](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.8 Manual Deposit abuse | section-level |
| [SRC139-S363](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 43. Definition of Done — Financial Transaction | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S367](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.1 Ledger | section-level |
| [SRC139-S370](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.4 Financial finality | section-level |
| [SRC139-S390](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.11 Manual Deposit | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
