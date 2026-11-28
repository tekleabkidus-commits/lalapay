# E18 — Production readiness, cutover and operating handover

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Execute evidence-based launch gates, controlled first-tenant opening and measured hypercare with accountable owners.

## Scope and sequencing

Prerequisites: [E16](../E16/README.md), [E17](../E17/README.md).

Paired workstream: [U18](../../ui/U18/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E18.01 | Business, policy and tenant readiness register | [Read](E18.01/README.md) | [Use prompt](E18.01/PROMPT.md) |
| E18.02 | Pre-production evidence review | [Read](E18.02/README.md) | [Use prompt](E18.02/PROMPT.md) |
| E18.03 | Cutover rehearsal and first-tenant configuration | [Read](E18.03/README.md) | [Use prompt](E18.03/PROMPT.md) |
| E18.04 | Progressive opening and live verification | [Read](E18.04/README.md) | [Use prompt](E18.04/PROMPT.md) |
| E18.05 | Hypercare, training and ongoing release governance | [Read](E18.05/README.md) | [Use prompt](E18.05/PROMPT.md) |

## Stage risks

- A comprehensive plan can be mistaken for completed business approval, runtime testing or operational staffing.
- Cutover can expose unqualified capabilities if readiness is tracked only at whole-platform level.
- External communications can promise compliance, capacity or SLA values that have not been established.

## Gates and unresolved constraints

- Every source BLOCKER requires identified evidence and the designated qualified approval.
- Feature enablement is separate for write-off, recovery, transfers, statements and commercial metrics.
- No production opening before financial/security/operational/provider and business gates are satisfied.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-06.md) |
| implementation/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-07.md) |
| docs-external/business/96 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/business/96-BUSINESS-READINESS.md) · [Section guide](../../reference/source-guides/docs-external-business-96.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-tenant-07.md) |
| docs-external/tenant/16 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md) · [Section guide](../../reference/source-guides/docs-external-tenant-16.md) |
| operations/01 | 1.1.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md) · [Section guide](../../reference/source-guides/operations-01.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../reference/source-guides/98.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../reference/source-guides/implementation-05.md) |
| implementation/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-04.md) |
| security/10 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/10-SECURITY-TESTING-PENTEST.md) · [Section guide](../../reference/source-guides/security-10.md) |
| infrastructure/12 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) · [Section guide](../../reference/source-guides/infrastructure-12.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../reference/source-guides/infrastructure-11.md) |
| infrastructure/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/09-BACKUP-DR.md) · [Section guide](../../reference/source-guides/infrastructure-09.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../reference/source-guides/security-13.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../reference/source-guides/operations-02.md) |
| operations/03 | 1.6.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md) · [Section guide](../../reference/source-guides/operations-03.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../reference/source-guides/domains-23.md) |
| docs-external/agent/10 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/agent/10-AGENT-HANDBOOK.md) · [Section guide](../../reference/source-guides/docs-external-agent-10.md) |
| docs-external/tenant/08 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-tenant-08.md) |
| implementation/08 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md) · [Section guide](../../reference/source-guides/implementation-08.md) |
| docs-external/tenant/09 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/09-SALES-ONE-PAGER.md) · [Section guide](../../reference/source-guides/docs-external-tenant-09.md) |
| docs-external/tenant/15 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/15-PRODUCT-DECK-OUTLINE.md) · [Section guide](../../reference/source-guides/docs-external-tenant-15.md) |
| docs-external/web/11 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/web/11-WEBSITE-COPY.md) · [Section guide](../../reference/source-guides/docs-external-web-11.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
