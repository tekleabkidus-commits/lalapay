# E13.03 — Debt policy and write-off case preparation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Model effective loss-policy versions and full-obligation proposals with sealed evidence.

Parent stage: [E13](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E13.02](../E13.02/README.md), [E3](../../E03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Debt policy versions with approved party consent and disabled defaults.
- [ ] Full-amount write-off case schema and active-case uniqueness.
- [ ] Case create/submit/reject/withdraw commands with sealed payload hashes.
- [ ] Evidence and policy version validation shared with execution.

## Implementation procedure

1. Use the exact debt policy and case fields from database/02 and domains/30; do not create another feature-catalog key.
2. Require effective policy evidence for the specified loss-bearing party, including that party's authorized consent.
3. Create cases only for an eligible same-tenant obligation with exact original linkage and currency.
4. Seal full amount, reason, evidence hashes, policy version and allocation at submission.
5. Keep material payload changes out of submitted cases; use withdrawal/reproposal with historical links.
6. Use the generic dual-control mechanism with two distinct authorized people, current MFA and the exact payload.
7. Retain retired policies, denied proposals and observations; alert on ageing even while policy approval is missing.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E13.03-AC01 | No policy, unconsented third-party liability or retired policy prevents execution eligibility. | NOT RUN |
| E13.03-AC02 | Partial, zero, excess, wrong-currency and foreign-tenant proposals fail. | NOT RUN |
| E13.03-AC03 | Two concurrent active cases for the same obligation cannot both be created. | NOT RUN |
| E13.03-AC04 | Editing evidence after sealing invalidates authority instead of changing approved meaning. | NOT RUN |
| E13.03-AC05 | Maker-as-checker and permissions revoked after approval are rejected. | NOT RUN |

## UI and cross-team handoff

- U13 receives policy-disabled explanations, full obligation basis, evidence status and case actions.
- No agent-facing write-off approval screen is introduced.

## Boundary and prohibited shortcuts

A policy description in this playbook is not consent, loss allocation or activation approval.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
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
| [SRC139-S413](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 50.1 V4 Remaining Business Decisions | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
