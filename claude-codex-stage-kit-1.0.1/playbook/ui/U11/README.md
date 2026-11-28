# U11 — Realtime, Manual Refresh, notifications and Telegram

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Make every screen recover from missed events through authoritative reads and preserve critical notifications.

## Scope and sequencing

Prerequisites: [E11](../../engineering/E11/README.md).

Paired workstream: [E11](../../engineering/E11/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| U11.01 | Connection status and authoritative Manual Refresh | [Read](U11.01/README.md) | [Use prompt](U11.01/PROMPT.md) |
| U11.02 | Notification center, preferences and push | [Read](U11.02/README.md) | [Use prompt](U11.02/PROMPT.md) |
| U11.03 | Telegram linking, primary/secondary and stale recovery | [Read](U11.03/README.md) | [Use prompt](U11.03/PROMPT.md) |
| U11.04 | Tenant notification and Telegram administration | [Read](U11.04/README.md) | [Use prompt](U11.04/PROMPT.md) |
| U11.05 | Multi-device and durable correction recovery | [Read](U11.05/README.md) | [Use prompt](U11.05/PROMPT.md) |

## Stage risks

- Events treated as monetary truth
- Manual Refresh repeats command
- Notification preference disables mandatory assignments

## Gates and unresolved constraints

- Refresh network audit proves pure reads
- Dropped/out-of-order events converge
- Telegram is notification/linking only

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/06 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/frontend-06.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../reference/source-guides/frontend-07.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../reference/source-guides/frontend-08.md) |
| domains/16 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/16-TELEGRAM.md) · [Section guide](../../reference/source-guides/domains-16.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/domains-17.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../reference/source-guides/api-04.md) |
| frontend/02 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md) · [Section guide](../../reference/source-guides/frontend-02.md) |
| frontend/03 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md) · [Section guide](../../reference/source-guides/frontend-03.md) |
| security/08 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) · [Section guide](../../reference/source-guides/security-08.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../reference/source-guides/domains-28.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../reference/source-guides/api-05.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../reference/source-guides/security-09.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../reference/source-guides/domains-30.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../reference/source-guides/domains-31.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
