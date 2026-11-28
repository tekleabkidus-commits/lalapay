# E2 — Identity, permissions, approvals and secure evidence

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Establish separated actor realms and server-enforced authorization, then deliver exact-payload two-person approval before any protected financial command is exposed. Deliver the shared Files/evidence lifecycle under tenant authority, with secure upload completion, scanning, quarantine, authorized access and retention.

## Scope and sequencing

Prerequisites: [E1](../E01/README.md).

Paired workstream: [U2](../../ui/U02/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E2.01 | Implement realm-separated authentication and revocable sessions | [Read](E2.01/README.md) | [Use prompt](E2.01/PROMPT.md) |
| E2.02 | Build the canonical permission catalog and effective resolver | [Read](E2.02/README.md) | [Use prompt](E2.02/PROMPT.md) |
| E2.03 | Seed role templates and enforce administration safeguards | [Read](E2.03/README.md) | [Use prompt](E2.03/PROMPT.md) |
| E2.04 | Implement MFA enrollment, recovery and intent-preserving step-up | [Read](E2.04/README.md) | [Use prompt](E2.04/PROMPT.md) |
| E2.05 | Implement exact-payload dual approval and atomic execution | [Read](E2.05/README.md) | [Use prompt](E2.05/PROMPT.md) |
| E2.06 | Complete security audit, sensitive-access controls and surface integration | [Read](E2.06/README.md) | [Use prompt](E2.06/PROMPT.md) |
| E2.07 | Implement private Files service, immutable evidence and scanned availability | [Read](E2.07/README.md) | [Use prompt](E2.07/PROMPT.md) |

## Stage risks

- Role names can be mistaken for permission grants, or an Owner can accidentally self-approve.
- Cached permission results can remain active after boundary removal unless dangerous actions re-resolve from PostgreSQL.
- Shared approval statuses can drift into subject-specific names; only the canonical five-state catalog is valid.
- Agent suspension session revocation must not remove the documented ability to reauthenticate and complete permitted in-flight work.

## Gates and unresolved constraints

- Agent, tenant staff and SaaS guards, tables, sessions and permissions remain separate.
- Deny overrides and platform boundaries prevail on every protected endpoint; no undocumented permission string is seeded.
- Dangerous actions demand fresh session-bound MFA and mandatory-dual actions reject self-approval, stale payload and revoked authority.
- The shared approval state set is PENDING/APPROVED/REJECTED/EXPIRED/EXECUTED and execution consumes approval atomically.
- Core tenant activation checks require two eligible ACTIVE MFA-enrolled holders for every mandatory-dual core action and an emergency operator.
- E1 FeatureGate/SaaS adapters are replaced by real authorization before any protected administration is enabled.
- Files uploads remain private and entity-authorized; authoritative immutable-byte digests exist at completion, PENDING/quarantined files are never served, and required-evidence decisions wait for AVAILABLE status.
- Real file scan/cleanup completion requires E5 worker integration; missing retention/scanning-platform decisions do not permit evidence deletion or unsafe upload enablement.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../reference/source-guides/backend-08.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../reference/source-guides/security-03.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../reference/source-guides/security-13.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../reference/source-guides/database-07.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../reference/source-guides/qa-09.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../reference/source-guides/frontend-09.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../reference/source-guides/backend-09.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../reference/source-guides/security-08.md) |
| infrastructure/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/07-OBJECT-STORAGE.md) · [Section guide](../../reference/source-guides/infrastructure-07.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../reference/source-guides/database-05.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../reference/source-guides/backend-07.md) |
| security/01 | 1.0.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/security/01-SECURITY-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/security-01.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../reference/source-guides/security-09.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../reference/source-guides/backend-03.md) |
| domains/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) · [Section guide](../../reference/source-guides/domains-01.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../reference/source-guides/api-09.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../reference/source-guides/frontend-08.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../reference/source-guides/api-08.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../reference/source-guides/implementation-03.md) |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../reference/source-guides/domains-21.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../reference/source-guides/qa-07.md) |
| frontend/01 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/frontend-01.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../reference/source-guides/infrastructure-02.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../reference/source-guides/backend-05.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../reference/source-guides/domains-29.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../reference/source-guides/domains-30.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../reference/source-guides/qa-12.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
