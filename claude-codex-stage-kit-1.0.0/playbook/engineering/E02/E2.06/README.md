# E2.06 — Complete security audit, sensitive-access controls and surface integration

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Wire the foundation into actual administration surfaces and prove authorization remains correct under revocation, cache loss and realm boundaries.

Parent stage: [E2](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E2.05](../E2.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Audit-category view enforcement and safe security-event records.
- [ ] Sensitive-data view/export distinction with audited access hooks.
- [ ] Authentication/bootstrap endpoints for agent, backoffice and SaaS frontends.
- [ ] E2 route/permission/MFA/dual coverage evidence and E1 authorization integration record.

## Implementation procedure

1. Ensure every grant, override, boundary, login, reset, step-up and approval action records correlation and correct actor realm.
2. Apply sensitive-view and export checks separately from ordinary resource view permissions.
3. Generate per-endpoint positive/negative tests from the permission catalog and add self-escalation cases.
4. Exercise context-derived tenant binding through the real guards and replace E1 test-only authorization adapters.
5. Test revocation and lifecycle adapter behavior under duplicate events and stale session state; leave E4 fan-out completion explicitly pending.
6. Review auth response/log redaction, enumerate unprotected routes and close any protected route lacking its Policy.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E2.06-AC01 | A report/view permission cannot export or reveal masked fields. | NOT RUN |
| E2.06-AC02 | Cross-tenant resource access remains a uniform 404 through authenticated routes. | NOT RUN |
| E2.06-AC03 | An audit-category restriction hides unrelated security/financial categories. | NOT RUN |
| E2.06-AC04 | Permission changes invalidate bootstrap affordances and the server denies stale-client actions. | NOT RUN |
| E2.06-AC05 | Duplicate session-revocation events are harmless and do not restore a session. | NOT RUN |
| E2.06-AC06 | SUSPENDED session revocation can be followed by only the lifecycle-permitted login/completion rights once E4 is integrated. | NOT RUN |

## UI and cross-team handoff

- Deliver shared permission/feature bootstrap, session-expired routing and forbidden/not-found states.
- Provide staff audit timelines and sensitive-data disclosure indicators without embedding secrets or raw evidence in generic logs.

## Boundary and prohibited shortcuts

E2 completion covers delivered routes and generic approvals; later stages must extend catalog-driven tests for each new protected endpoint and domain action.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../../reference/source-guides/domains-21.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../../reference/source-guides/security-08.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../../reference/source-guides/qa-09.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../../reference/source-guides/qa-07.md) |
| frontend/01 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/frontend-01.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../../reference/source-guides/frontend-09.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
