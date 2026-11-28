# U4 — Agents, hierarchy and payment accounts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Specify safe roster, lifecycle, hierarchy and immutable account-management surfaces.

## Scope and sequencing

Prerequisites: [E4](../../engineering/E04/README.md).

Paired workstream: [E4](../../engineering/E04/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| U4.01 | Agent roster, creation and detail workspace | [Read](U4.01/README.md) | [Use prompt](U4.01/PROMPT.md) |
| U4.02 | Lifecycle changes and disposition preview | [Read](U4.02/README.md) | [Use prompt](U4.02/PROMPT.md) |
| U4.03 | Hierarchy history and reparenting | [Read](U4.03/README.md) | [Use prompt](U4.03/PROMPT.md) |
| U4.04 | Agent payment account management | [Read](U4.04/README.md) | [Use prompt](U4.04/PROMPT.md) |
| U4.05 | Staff account approvals and method adoption | [Read](U4.05/README.md) | [Use prompt](U4.05/PROMPT.md) |

## Stage risks

- Lifecycle and emergency stop confused
- Account edits rewrite live payment details
- Hierarchy interpreted as financial visibility

## Gates and unresolved constraints

- Every lifecycle/action matrix is represented
- Account snapshot/version contract verified
- Hierarchy creates no implicit permissions

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../reference/source-guides/frontend-03.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../reference/source-guides/domains-02.md) |
| domains/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md) · [Section guide](../../reference/source-guides/domains-03.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../reference/source-guides/domains-04.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../reference/source-guides/domains-23.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../reference/source-guides/security-03.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../reference/source-guides/domains-31.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../reference/source-guides/backend-09.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../reference/source-guides/frontend-04.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
