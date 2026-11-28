# E0 — Foundation, documentation baseline and delivery pipeline

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Create an executable modular-monolith foundation and a repeatable evidence pipeline before tenant or financial behavior is exposed.

## Scope and sequencing

Prerequisites: No predecessor work package; start after baseline and workspace checks..

Paired workstream: [U0](../../ui/U00/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E0.01 | Pin and verify the authoritative documentation baseline | [Read](E0.01/README.md) | [Use prompt](E0.01/PROMPT.md) |
| E0.02 | Scaffold the modular Laravel application and dependency rules | [Read](E0.02/README.md) | [Use prompt](E0.02/PROMPT.md) |
| E0.03 | Configure local, CI and non-production environments | [Read](E0.03/README.md) | [Use prompt](E0.03/PROMPT.md) |
| E0.04 | Establish PostgreSQL roles and migration safety | [Read](E0.04/README.md) | [Use prompt](E0.04/PROMPT.md) |
| E0.05 | Create shared errors, correlation, audit and transactional outbox append contracts | [Read](E0.05/README.md) | [Use prompt](E0.05/PROMPT.md) |
| E0.06 | Complete continuous integration and the first deployment rehearsal | [Read](E0.06/README.md) | [Use prompt](E0.06/PROMPT.md) |

## Stage risks

- A documentation integrity PASS can be mistaken for application correctness; evidence must record documentary, static, model and runtime classes separately.
- Framework defaults can dispatch side effects before commit or omit tenant context in workers.
- An unreviewed dependency or destructive migration can establish an unsafe baseline before financial code exists.

## Gates and unresolved constraints

- Root live documentation manifest is pinned to library 2.1.0 and package integrity is verified without modifying historical evidence.
- Module, migration, secret, dependency and documentation checks reject their intentional negative fixtures.
- A health vertical slice runs through build, deployment and rollback rehearsal in a non-production environment; runtime credentials cannot migrate schema.
- No tenant financial functionality is represented as complete by this stage.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| implementation/02 | 1.2.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md) · [Section guide](../../reference/source-guides/implementation-02.md) |
| implementation/03 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) · [Section guide](../../reference/source-guides/implementation-03.md) |
| implementation/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-04.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../reference/source-guides/implementation-05.md) |
| implementation/08 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md) · [Section guide](../../reference/source-guides/implementation-08.md) |
| backend/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/01-BACKEND-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/backend-01.md) |
| backend/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/02-LARAVEL-MODULE-STRUCTURE.md) · [Section guide](../../reference/source-guides/backend-02.md) |
| database/11 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) · [Section guide](../../reference/source-guides/database-11.md) |
| security/12 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/12-SECURE-SDLC.md) · [Section guide](../../reference/source-guides/security-12.md) |
| infrastructure/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/01-LARAVEL-CLOUD-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/infrastructure-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../reference/source-guides/database-05.md) |
| 97 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/97-CONSISTENCY-MATRIX.md) · [Section guide](../../reference/source-guides/97.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../reference/source-guides/98.md) |
| CHANGELOG | 2.1.0; AUDIT | [Original](../../reference/baseline-2.1.0/CHANGELOG.md) · [Section guide](../../reference/source-guides/changelog.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../reference/source-guides/backend-03.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../reference/source-guides/infrastructure-02.md) |
| infrastructure/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/03-NETWORK-AND-EDGE.md) · [Section guide](../../reference/source-guides/infrastructure-03.md) |
| infrastructure/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/04-POSTGRESQL-INFRASTRUCTURE.md) · [Section guide](../../reference/source-guides/infrastructure-04.md) |
| infrastructure/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) · [Section guide](../../reference/source-guides/infrastructure-05.md) |
| infrastructure/06 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md) · [Section guide](../../reference/source-guides/infrastructure-06.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../reference/source-guides/security-09.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/database-01.md) |
| database/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md) · [Section guide](../../reference/source-guides/database-10.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../reference/source-guides/infrastructure-11.md) |
| api/01 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/01-API-ARCHITECTURE.md) · [Section guide](../../reference/source-guides/api-01.md) |
| api/09 | 1.4.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) · [Section guide](../../reference/source-guides/api-09.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../reference/source-guides/backend-05.md) |
| backend/10 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/10-ERROR-HANDLING.md) · [Section guide](../../reference/source-guides/backend-10.md) |
| domains/21 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) · [Section guide](../../reference/source-guides/domains-21.md) |
| database/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) · [Section guide](../../reference/source-guides/database-09.md) |
| infrastructure/08 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/08-OBSERVABILITY.md) · [Section guide](../../reference/source-guides/infrastructure-08.md) |
| qa/01 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/01-QA-STRATEGY.md) · [Section guide](../../reference/source-guides/qa-01.md) |
| qa/03 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/03-INTEGRATION-TESTS.md) · [Section guide](../../reference/source-guides/qa-03.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
