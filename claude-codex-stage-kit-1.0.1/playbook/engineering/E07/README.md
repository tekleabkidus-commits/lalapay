# E7 — Withdrawals, reason engine, payout protection and exceptions

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Deliver provider-held withdrawals from creation through assignment, payout, cancellation, redirect, frozen review and post-payout exception, including player cancel and provider hold revocation.

## Scope and sequencing

Prerequisites: [E6](../E06/README.md).

Paired workstream: [U7](../../ui/U07/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E7.01 | Withdrawal schema, immutable destination and state authority | [Read](E7.01/README.md) | [Use prompt](E7.01/PROMPT.md) |
| E7.02 | Provider hold orchestration and capability modes | [Read](E7.02/README.md) | [Use prompt](E7.02/PROMPT.md) |
| E7.03 | Reason catalog governance, protected seeds and handshake | [Read](E7.03/README.md) | [Use prompt](E7.03/PROMPT.md) |
| E7.04 | Assignment, start processing and redirect chains | [Read](E7.04/README.md) | [Use prompt](E7.04/PROMPT.md) |
| E7.05 | Pre-payout cancellation and player cancellation | [Read](E7.05/README.md) | [Use prompt](E7.05/PROMPT.md) |
| E7.06 | Payout claim and provider confirmation finality | [Read](E7.06/README.md) | [Use prompt](E7.06/PROMPT.md) |
| E7.07 | Freeze entry and protected review state | [Read](E7.07/README.md) | [Use prompt](E7.07/PROMPT.md) |
| E7.08 | Dual-controlled frozen exits | [Read](E7.08/README.md) | [Use prompt](E7.08/PROMPT.md) |
| E7.09 | Post-payout exceptions and credit exclusivity | [Read](E7.09/README.md) | [Use prompt](E7.09/PROMPT.md) |
| E7.10 | Hold horizon, renewal, revocation and release evidence | [Read](E7.10/README.md) | [Use prompt](E7.10/PROMPT.md) |

## Stage risks

- External payout is not observable: PROCESSING must be treated as possibly paid.
- A provider hold must never release after a payout claim; post-payout definitive failure requires Flow 24.
- Separate normal/exception credit entry types require an explicit cross-type exclusivity guard.
- An expired reason or assignment version must never execute an action different from the one displayed.
- Live routing is still E10; E7 uses the deterministic Routing port with all in-lock hard gates.

## Gates and unresolved constraints

- All three FakeProvider withdrawal modes prove hold/confirm/release capability semantics before the relevant path can run.
- Full state-by-actor and state-by-revocation matrices, R30–R34 player-cancel races and freeze/exception approval tests pass.
- Every financial/state/finality writer enters the 2.1 report-admission protocol; no provider calls occur in its DB closures.
- Destination-source, handover visibility, unsafe refund-mode exceptions and post-payout loss ownership follow documented decision-register defaults/gates.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../reference/source-guides/domains-10.md) |
| domains/11 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) · [Section guide](../../reference/source-guides/domains-11.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../reference/source-guides/domains-24.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../reference/source-guides/domains-25.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../reference/source-guides/domains-27.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../reference/source-guides/database-05.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../reference/source-guides/api-04.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../reference/source-guides/api-06.md) |
| qa/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) · [Section guide](../../reference/source-guides/qa-04.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../reference/source-guides/domains-19.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../reference/source-guides/database-08.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../reference/source-guides/qa-08.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../reference/source-guides/security-03.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../reference/source-guides/domains-12.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../reference/source-guides/domains-28.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../reference/source-guides/database-03.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../reference/source-guides/domains-02.md) |
| domains/23 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) · [Section guide](../../reference/source-guides/domains-23.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-09.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../reference/source-guides/database-07.md) |
| operations/05 | 1.0.0; OPERATIONAL | [Original](../../reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) · [Section guide](../../reference/source-guides/operations-05.md) |
| qa/12 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) · [Section guide](../../reference/source-guides/qa-12.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../reference/source-guides/backend-06.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../reference/source-guides/api-07.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
