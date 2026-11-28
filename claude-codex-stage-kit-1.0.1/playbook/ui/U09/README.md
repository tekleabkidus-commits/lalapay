# U9 — Complete embedded checkout journeys

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Design every player step using only the authorized session and player-safe transaction projection.

## Scope and sequencing

Prerequisites: [E9](../../engineering/E09/README.md).

Paired workstream: [E9](../../engineering/E09/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| U9.01 | Session bootstrap, method and amount selection | [Read](U9.01/README.md) | [Use prompt](U9.01/PROMPT.md) |
| U9.02 | Deposit routing and immutable payment instructions | [Read](U9.02/README.md) | [Use prompt](U9.02/PROMPT.md) |
| U9.03 | Deposit reference, proof and submitted waiting | [Read](U9.03/README.md) | [Use prompt](U9.03/PROMPT.md) |
| U9.04 | Deposit terminal outcomes and support | [Read](U9.04/README.md) | [Use prompt](U9.04/PROMPT.md) |
| U9.05 | Withdrawal destination, hold and processing | [Read](U9.05/README.md) | [Use prompt](U9.05/PROMPT.md) |
| U9.06 | Withdrawal cancel, terminal and session resume | [Read](U9.06/README.md) | [Use prompt](U9.06/PROMPT.md) |
| U9.07 | Embedding protocol and technical configuration | [Read](U9.07/README.md) | [Use prompt](U9.07/PROMPT.md) |

## Stage risks

- Parent messages become financial authority
- Expired session falls back to public-ref-only polling
- Processing/frozen or unverified funds-return language misleads player

## Gates and unresolved constraints

- All deposit/withdrawal branches and resume states covered
- Exact-origin protocol and third-party-cookie independence verified
- Fresh authorized session required for new attempt or ended-session status access

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../reference/source-guides/frontend-05.md) |
| domains/18 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/18-IFRAME.md) · [Section guide](../../reference/source-guides/domains-18.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../reference/source-guides/api-06.md) |
| security/07 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) · [Section guide](../../reference/source-guides/security-07.md) |
| frontend/07 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md) · [Section guide](../../reference/source-guides/frontend-07.md) |
| frontend/09 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) · [Section guide](../../reference/source-guides/frontend-09.md) |
| frontend/10 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md) · [Section guide](../../reference/source-guides/frontend-10.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../reference/source-guides/domains-24.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-07.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../reference/source-guides/backend-09.md) |
| domains/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-08.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../reference/source-guides/domains-09.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../reference/source-guides/domains-10.md) |
| domains/27 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) · [Section guide](../../reference/source-guides/domains-27.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../reference/source-guides/domains-25.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../reference/source-guides/frontend-04.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../reference/source-guides/api-03.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
