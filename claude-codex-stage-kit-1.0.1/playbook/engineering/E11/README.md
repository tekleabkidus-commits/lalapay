# E11 — Realtime synchronization, notifications and tenant Telegram

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver outbox-driven private synchronization and optional notification channels with authoritative reconciliation and strict separation from financial commands.

## Scope and sequencing

Prerequisites: [E10](../E10/README.md).

Paired workstream: [U11](../../ui/U11/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E11.01 | Canonical event registry, envelopes and publisher | [Read](E11.01/README.md) | [Use prompt](E11.01/PROMPT.md) |
| E11.02 | Private channels and delivery-time authorization | [Read](E11.02/README.md) | [Use prompt](E11.02/PROMPT.md) |
| E11.03 | Authoritative sync and Manual Refresh | [Read](E11.03/README.md) | [Use prompt](E11.03/PROMPT.md) |
| E11.04 | In-app notifications, push and preference floors | [Read](E11.04/README.md) | [Use prompt](E11.04/PROMPT.md) |
| E11.05 | Tenant bot configuration and Telegram linking | [Read](E11.05/README.md) | [Use prompt](E11.05/PROMPT.md) |
| E11.06 | Telegram delivery, masking and channel isolation | [Read](E11.06/README.md) | [Use prompt](E11.06/PROMPT.md) |
| E11.07 | Realtime convergence, outage and notification release evidence | [Read](E11.07/README.md) | [Use prompt](E11.07/PROMPT.md) |

## Stage risks

- An authenticated subscription is insufficient after permission revocation; authorization must be rechecked at delivery.
- At-least-once, unordered and lossy delivery requires version-aware refetch, not local financial arithmetic.
- Shared staff channels can leak sensitive case events unless per-event permission parity is enforced.
- Telegram is tenant-specific notification-only, never authentication or financial control.
- Slow notification channels must not block outbox financial recovery or transactions.

## Gates and unresolved constraints

- Every event originates in committed outbox facts and has schema/version/audience contract coverage.
- Manual Refresh and reconnect call the same authoritative sync endpoint and never reissue commands.
- Critical in-app assignment notices remain non-disableable while optional channels fail independently.
- Canonical transfer/debt/statement wire names are tolerated before later producer enablement, with no fabricated future producer readiness.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/domains-17.md) |
| domains/16 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/16-TELEGRAM.md) · [Section guide](../../reference/source-guides/domains-16.md) |
| frontend/06 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/frontend-06.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../reference/source-guides/backend-05.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| security/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) · [Section guide](../../reference/source-guides/security-04.md) |
| qa/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) · [Section guide](../../reference/source-guides/qa-07.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../reference/source-guides/qa-10.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| backend/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) · [Section guide](../../reference/source-guides/backend-03.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../reference/source-guides/api-07.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../reference/source-guides/security-03.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../reference/source-guides/backend-07.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../reference/source-guides/qa-09.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../reference/source-guides/frontend-08.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../reference/source-guides/frontend-07.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../reference/source-guides/domains-28.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../reference/source-guides/security-09.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../reference/source-guides/frontend-02.md) |
| operations/08 | 1.1.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-08.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../reference/source-guides/security-08.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../reference/source-guides/qa-12.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../reference/source-guides/implementation-05.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
