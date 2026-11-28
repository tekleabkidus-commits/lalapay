# E13 — Fraud, risk and governed debt resolution

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver evidence-based risk operations and the separately governed write-off/recovery workflows without granting the risk system financial authority.

## Scope and sequencing

Prerequisites: [E8](../E08/README.md), [E12](../E12/README.md).

Paired workstream: [U13](../../ui/U13/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E13.01 | Signal catalog and versioned evaluation | [Read](E13.01/README.md) | [Use prompt](E13.01/PROMPT.md) |
| E13.02 | Risk cases and governed consequences | [Read](E13.02/README.md) | [Use prompt](E13.02/PROMPT.md) |
| E13.03 | Debt policy and write-off case preparation | [Read](E13.03/README.md) | [Use prompt](E13.03/PROMPT.md) |
| E13.04 | Atomic write-off execution and recovery races | [Read](E13.04/README.md) | [Use prompt](E13.04/PROMPT.md) |
| E13.05 | Later external recovery, disputes and debt reporting facts | [Read](E13.05/README.md) | [Use prompt](E13.05/PROMPT.md) |

## Stage risks

- False positives can harm legitimate agents; preserve baseline, evidence and review history.
- An approval made against obsolete policy, changed evidence or revoked authority must not execute.
- Write-off and external recovery can be falsely presented as a float posting; keep their accounting bases distinct.

## Gates and unresolved constraints

- Fraud consequences use only the documented Agents API and allowed lifecycle outcomes.
- DEC-025 loss allocation and recovery consent remain open; both execution policies default disabled.
- Partial collection and dispute-resolution replacement mechanics remain disabled until separately specified.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/15 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md) · [Section guide](../../reference/source-guides/domains-15.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../reference/source-guides/domains-30.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../reference/source-guides/domains-06.md) |
| security/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) · [Section guide](../../reference/source-guides/security-05.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../reference/source-guides/security-13.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../reference/source-guides/database-09.md) |
| operations/10 | 1.1.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-10.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-08.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-09.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../reference/source-guides/domains-14.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../reference/source-guides/backend-06.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../reference/source-guides/domains-02.md) |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../reference/source-guides/domains-21.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../reference/source-guides/database-03.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../reference/source-guides/qa-06.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../reference/source-guides/domains-26.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/domains-17.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
