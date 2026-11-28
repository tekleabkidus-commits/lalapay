# E9 — Secure checkout sessions, iframe APIs and player journeys

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Expose deposit and withdrawal capabilities through a single-session/single-transaction player surface with server-owned authority, strict embedding policy and safe reload/status behavior.

## Scope and sequencing

Prerequisites: [E7](../E07/README.md).

Paired workstream: [U9](../../ui/U09/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E9.01 | Server-created session and permanent intent binding | [Read](E9.01/README.md) | [Use prompt](E9.01/PROMPT.md) |
| E9.02 | Iframe authentication, origin policy and parent protocol | [Read](E9.02/README.md) | [Use prompt](E9.02/PROMPT.md) |
| E9.03 | Deposit checkout, immutable instructions and submission | [Read](E9.03/README.md) | [Use prompt](E9.03/PROMPT.md) |
| E9.04 | Withdrawal checkout, destination confirmation and cancel | [Read](E9.04/README.md) | [Use prompt](E9.04/PROMPT.md) |
| E9.05 | Resume, polling, support and session end-of-life | [Read](E9.05/README.md) | [Use prompt](E9.05/PROMPT.md) |
| E9.06 | Checkout browser, accessibility and security evidence | [Read](E9.06/README.md) | [Use prompt](E9.06/PROMPT.md) |

## Stage risks

- A bearer session token is financial context authority; URL, parent message, browser storage and Origin never replace it.
- Session expiry and transaction expiry are different and must not accidentally expose ref-only status.
- Iframe V1 uses session polling, not staff/agent broadcast channels.
- User-facing pending/frozen/exception mappings must not leak operations detail or suggest payment repetition.

## Gates and unresolved constraints

- Creation is credential-authenticated and all browser action context derives from its stored session and current bound transaction.
- Origin/CSP/postMessage/no-sensitive-storage and browser compatibility evidence is complete.
- Source tension over frontend/05 expired-session resume is reconciled to domains/18/api/06 secure owner; expired bearer remains invalid.
- Checkout feature/capability gates reuse E1 infrastructure; no duplicated FeatureGate implementation.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/18 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../reference/source-guides/domains-18.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../reference/source-guides/api-02.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../reference/source-guides/api-06.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../reference/source-guides/frontend-05.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../reference/source-guides/frontend-09.md) |
| security/07 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) · [Section guide](../../reference/source-guides/security-07.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../reference/source-guides/domains-28.md) |
| qa/09 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) · [Section guide](../../reference/source-guides/qa-09.md) |
| qa/10 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) · [Section guide](../../reference/source-guides/qa-10.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../reference/source-guides/api-08.md) |
| backend/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) · [Section guide](../../reference/source-guides/backend-07.md) |
| security/06 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) · [Section guide](../../reference/source-guides/security-06.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-07.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-08.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../reference/source-guides/backend-09.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../reference/source-guides/domains-10.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../reference/source-guides/domains-27.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../reference/source-guides/domains-24.md) |
| frontend/08 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) · [Section guide](../../reference/source-guides/frontend-08.md) |
| domains/17 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) · [Section guide](../../reference/source-guides/domains-17.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../reference/source-guides/frontend-10.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../reference/source-guides/frontend-07.md) |
| implementation/05 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) · [Section guide](../../reference/source-guides/implementation-05.md) |
| docs-external/integration/01 | 2.1.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/01-lalapay-openapi.yaml) · [Section guide](../../reference/source-guides/docs-external-integration-01.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
