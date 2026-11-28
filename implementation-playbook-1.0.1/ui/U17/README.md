# U17 — Provider certification and integration UX

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: UI/UX and frontend delivery.

Verify real integrations and embeds only against written provider evidence while preserving pending-policy states.

## Scope and sequencing

Prerequisites: [E17](../../engineering/E17/README.md).

Paired workstream: [E17](../../engineering/E17/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| U17.01 | Certification status and evidence checklist | [Read](U17.01/README.md) | [Use prompt](U17.01/PROMPT.md) |
| U17.02 | Tenant developer sandbox and embed verification | [Read](U17.02/README.md) | [Use prompt](U17.02/PROMPT.md) |
| U17.03 | Final statements and webhook/status consumer UX certification | [Read](U17.03/README.md) | [Use prompt](U17.03/PROMPT.md) |

## Stage risks

- FakeProvider mistaken for real-provider certification
- Paydrom behavior invented
- Embed success hides session/finality contract failures

## Gates and unresolved constraints

- Every real adapter capability bound to provider evidence
- Sandbox scenario evidence accepted
- Unconfirmed Paydrom remains fail-closed

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| frontend/04 | 1.2.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md) · [Section guide](../../reference/source-guides/frontend-04.md) |
| frontend/05 | 1.1.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md) · [Section guide](../../reference/source-guides/frontend-05.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../reference/source-guides/domains-19.md) |
| api/03 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/03-INTERNAL-API.md) · [Section guide](../../reference/source-guides/api-03.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../reference/source-guides/api-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../reference/source-guides/qa-08.md) |
| docs-external/integration/03 | 2.1.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-integration-03.md) |
| docs-external/integration/13 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/13-IFRAME-EMBEDDING-REFERENCE.md) · [Section guide](../../reference/source-guides/docs-external-integration-13.md) |
| docs-external/partners/05 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/partners/05-PAYDROM-PARTNER-BRIEF.md) · [Section guide](../../reference/source-guides/docs-external-partners-05.md) |
| docs-external/partners/06 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/partners/06-PAYDROM-QUESTION-LETTER.md) · [Section guide](../../reference/source-guides/docs-external-partners-06.md) |
| docs-external/integration/04 | 1.1.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md) · [Section guide](../../reference/source-guides/docs-external-integration-04.md) |
| docs-external/integration/12 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/12-SANDBOX-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-integration-12.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../reference/source-guides/domains-20.md) |
| docs-external/integration/fixtures/five-withdrawals-final-v2 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/fixtures/five-withdrawals-final-v2.json) · [Section guide](../../reference/source-guides/docs-external-integration-fixtures-five-withdrawals-final-v2.md) |
| docs-external/integration/fixtures/zero-activity-final-v2 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/fixtures/zero-activity-final-v2.json) · [Section guide](../../reference/source-guides/docs-external-integration-fixtures-zero-activity-final-v2.md) |
| docs-external/integration/fixtures/customization-exception-final-v2 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/fixtures/customization-exception-final-v2.json) · [Section guide](../../reference/source-guides/docs-external-integration-fixtures-customization-exception-final-v2.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../reference/source-guides/api-02.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
