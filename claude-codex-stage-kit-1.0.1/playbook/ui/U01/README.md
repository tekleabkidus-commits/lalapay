# U1 — Tenant context, branding and settings

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Keep tenant identity, history and feature settings visible and correctly scoped on every application.

## Scope and sequencing

Prerequisites: [E1](../../engineering/E01/README.md), [E2](../../engineering/E02/README.md).

Paired workstream: [E1](../../engineering/E01/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| U1.01 | Tenant identity and context transitions | [Read](U1.01/README.md) | [Use prompt](U1.01/PROMPT.md) |
| U1.02 | Branding, localization and support configuration | [Read](U1.02/README.md) | [Use prompt](U1.02/PROMPT.md) |
| U1.03 | Limits and historical time-window editors | [Read](U1.03/README.md) | [Use prompt](U1.03/PROMPT.md) |
| U1.04 | Feature settings and SaaS feature boundaries | [Read](U1.04/README.md) | [Use prompt](U1.04/PROMPT.md) |
| U1.05 | Financial configuration and snapshotted workflow policy | [Read](U1.05/README.md) | [Use prompt](U1.05/PROMPT.md) |

## Stage risks

- Tenant cache/branding bleed
- Timezone edits appear to reset allowances
- Boundary and tenant configuration confused

## Gates and unresolved constraints

- Tenant bootstrap integration passes isolation scenarios
- Historical windows and effective-feature contracts available
- SaaS-owned settings absent from tenant mutation forms
- Live bootstrap/configuration integration waits for E2 authentication/authorization; branding upload/preview/download additionally waits for the E2 Files package. Source-based design and explicitly provisional contract fixtures may proceed earlier.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../reference/source-guides/frontend-03.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../reference/source-guides/frontend-04.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../reference/source-guides/domains-01.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../reference/source-guides/domains-24.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../reference/source-guides/domains-28.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../reference/source-guides/security-04.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../reference/source-guides/backend-07.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../reference/source-guides/frontend-08.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../reference/source-guides/frontend-09.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../reference/source-guides/frontend-10.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../reference/source-guides/backend-09.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../reference/source-guides/security-08.md) |
| infrastructure/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/07-OBJECT-STORAGE.md) · [Section guide](../../reference/source-guides/infrastructure-07.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../reference/source-guides/api-09.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../reference/source-guides/api-03.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-07.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../reference/source-guides/domains-10.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../reference/source-guides/domains-29.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../reference/source-guides/security-03.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../reference/source-guides/98.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
