# E1 — Tenancy, historical settings and feature-gate infrastructure

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Make tenant context unavoidable in every execution mode and provide versioned tenant configuration with safe feature defaults before protected business workflows.

## Scope and sequencing

Prerequisites: [E0](../E00/README.md).

Paired workstream: [U1](../../ui/U01/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E1.01 | Enforce TenantContext in HTTP, jobs, schedulers and CLI | [Read](E1.01/README.md) | [Use prompt](E1.01/PROMPT.md) |
| E1.02 | Create idempotent tenant provisioning and seed verification | [Read](E1.02/README.md) | [Use prompt](E1.02/PROMPT.md) |
| E1.03 | Implement typed settings, effective history and historical day windows | [Read](E1.03/README.md) | [Use prompt](E1.03/PROMPT.md) |
| E1.04 | Provide tenant method adoption, structured branding and audited SaaS context | [Read](E1.04/README.md) | [Use prompt](E1.04/PROMPT.md) |
| E1.05 | Implement the centralized feature catalog and effective-feature projection | [Read](E1.05/README.md) | [Use prompt](E1.05/PROMPT.md) |
| E1.06 | Implement tenant lifecycle guards and isolation acceptance | [Read](E1.06/README.md) | [Use prompt](E1.06/PROMPT.md) |

## Stage risks

- Long-lived workers can retain the previous tenant unless context is cleared on all paths.
- A current timezone or setting can corrupt historical cap windows if used to recalculate old membership.
- Feature enablement can be mistaken for permission or provider capability; these remain separate gates.
- Onboarding depends on later IAM/provider/agent artifacts; an incomplete checklist must not activate a tenant.

## Gates and unresolved constraints

- Every tenant model and entry point demonstrates context derivation, missing-context rejection, composite-FK consistency and uniform foreign-resource 404 behavior.
- Tenant creation is resumable/idempotent and seeded-artifact verification is available; activation remains checklist-gated.
- Settings history and contiguous historical day-window validation preserve old windows and prevent timezone allowance resets.
- The closed 11-key feature catalog matches the baseline, including explicit ON defaults and default-OFF money-adjacent keys.
- Protected mutations use an E2 authorization integration before deployment; E1 test adapters deny by default.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../reference/source-guides/domains-01.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../reference/source-guides/backend-07.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../reference/source-guides/security-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../reference/source-guides/domains-24.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../reference/source-guides/domains-28.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../reference/source-guides/qa-07.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| backend/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md) · [Section guide](../../reference/source-guides/backend-02.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../reference/source-guides/api-03.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../reference/source-guides/backend-11.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../reference/source-guides/security-13.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../reference/source-guides/domains-11.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/database-01.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../reference/source-guides/backend-09.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../reference/source-guides/security-08.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../reference/source-guides/frontend-04.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../reference/source-guides/frontend-09.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../reference/source-guides/security-03.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../reference/source-guides/api-09.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../reference/source-guides/98.md) |
| operations/01 | 1.1.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md) · [Section guide](../../reference/source-guides/operations-01.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../reference/source-guides/domains-06.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../reference/source-guides/domains-30.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
