# E10 — Live routing, presence and operational eligibility

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Replace deterministic test candidate ports with live Redis-backed presence and shared two-stage routing while preserving all E6/E7 in-lock financial and eligibility guards.

## Scope and sequencing

Prerequisites: [E7](../E07/README.md).

Paired workstream: [U10](../../ui/U10/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E10.01 | Presence state engine, devices and authenticated inputs | [Read](E10.01/README.md) | [Use prompt](E10.01/PROMPT.md) |
| E10.02 | Grace windows, outage posture and presence analytics | [Read](E10.02/README.md) | [Use prompt](E10.02/PROMPT.md) |
| E10.03 | Shared deposit and withdrawal eligibility gates | [Read](E10.03/README.md) | [Use prompt](E10.03/PROMPT.md) |
| E10.04 | Weighted candidate selection and stable policy evaluation | [Read](E10.04/README.md) | [Use prompt](E10.04/PROMPT.md) |
| E10.05 | Routing retries, exhaustion and assignment integration | [Read](E10.05/README.md) | [Use prompt](E10.05/PROMPT.md) |
| E10.06 | Routing/presence concurrency qualification and operational handoff | [Read](E10.06/README.md) | [Use prompt](E10.06/PROMPT.md) |

## Stage risks

- Presence Redis truth can disappear; fallback to stale PostgreSQL or client online state would misroute.
- Ranking score never overrides a hard eligibility gate.
- Multi-device/mobile grace must retain work context without falsely admitting background agents to new work.
- Withdrawal routing uses caps and horizon but no float balance/reservation.
- E12 official ranks are not available yet: any neutral rank adapter must remain explicit and subsequently replaced/qualified.

## Gates and unresolved constraints

- All hard gates are implemented once and exercised both in prefilter and in-lock commit paths.
- Redis loss rejects new routing while existing assignments and provider recovery remain unaffected.
- Production candidate selection replaces all E6/E7 deterministic test bindings.
- Routing weights/configuration are versioned and audited; no hardcoded invented rank weights or cash liquidity subsystem.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../reference/source-guides/domains-12.md) |
| domains/13 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/13-PRESENCE.md) · [Section guide](../../reference/source-guides/domains-13.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| infrastructure/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/05-REDIS-INFRASTRUCTURE.md) · [Section guide](../../reference/source-guides/infrastructure-05.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../reference/source-guides/qa-06.md) |
| qa/11 | 1.3.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) · [Section guide](../../reference/source-guides/qa-11.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../reference/source-guides/backend-07.md) |
| frontend/06 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/frontend-06.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../reference/source-guides/frontend-07.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../reference/source-guides/backend-05.md) |
| operations/07 | 1.0.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-07.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../reference/source-guides/domains-02.md) |
| domains/04 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/04-AGENT-PAYMENT-ACCOUNTS.md) · [Section guide](../../reference/source-guides/domains-04.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../reference/source-guides/domains-14.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../reference/source-guides/security-13.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../reference/source-guides/domains-10.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-07.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../reference/source-guides/backend-06.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../reference/source-guides/qa-12.md) |
| infrastructure/12 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) · [Section guide](../../reference/source-guides/infrastructure-12.md) |
| operations/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) · [Section guide](../../reference/source-guides/operations-02.md) |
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
