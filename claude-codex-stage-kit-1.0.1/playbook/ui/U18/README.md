# U18 — Onboarding, training and production UI readiness

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Deliver role-specific operational guidance and evidence-gated launch rather than unchecked readiness claims.

## Scope and sequencing

Prerequisites: [E18](../../engineering/E18/README.md).

Paired workstream: [E18](../../engineering/E18/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| U18.01 | SaaS tenant onboarding and activation checklist | [Read](U18.01/README.md) | [Use prompt](U18.01/PROMPT.md) |
| U18.02 | Tenant suspension, reactivation and offboarding review | [Read](U18.02/README.md) | [Use prompt](U18.02/PROMPT.md) |
| U18.03 | Agent operating handbook and contextual help | [Read](U18.03/README.md) | [Use prompt](U18.03/PROMPT.md) |
| U18.04 | Staff and SaaS operational training | [Read](U18.04/README.md) | [Use prompt](U18.04/PROMPT.md) |
| U18.05 | UI launch acceptance and support handover | [Read](U18.05/README.md) | [Use prompt](U18.05/PROMPT.md) |

## Stage risks

- Onboarding UI marks optional policy ready by default
- Training contradicts real financial state
- Offboarding hides unresolved obligations/history

## Gates and unresolved constraints

- Core onboarding and independent optional gates evidenced
- Role-specific training includes failure/recovery paths
- Production launch checklist remains unchecked until real evidence

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../reference/source-guides/frontend-04.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-06.md) |
| implementation/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-07.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-tenant-07.md) |
| docs-external/tenant/08 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-tenant-08.md) |
| docs-external/agent/10 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/agent/10-AGENT-HANDBOOK.md) · [Section guide](../../reference/source-guides/docs-external-agent-10.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../reference/source-guides/domains-01.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../reference/source-guides/security-13.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../reference/source-guides/domains-06.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../reference/source-guides/domains-30.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-08.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../reference/source-guides/domains-29.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../reference/source-guides/domains-31.md) |
| docs-external/tenant/16 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md) · [Section guide](../../reference/source-guides/docs-external-tenant-16.md) |
| operations/04 | 1.2.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) · [Section guide](../../reference/source-guides/operations-04.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../reference/source-guides/98.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../reference/source-guides/infrastructure-11.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
