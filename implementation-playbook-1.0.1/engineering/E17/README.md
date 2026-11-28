# E17 — Evidence-based provider integration and certification

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement real adapters only from confirmed contracts and certify capabilities in sandbox before production enablement.

## Scope and sequencing

Prerequisites: [E5](../E05/README.md), [E7](../E07/README.md), [E9](../E09/README.md), [E14](../E14/README.md).

Paired workstream: [U17](../../ui/U17/README.md). Dedicated kickoff prompt: [PROMPT.md](PROMPT.md).

These E/U nodes describe workstream checkpoints. The original epic is accepted only when its engineering work, matching integrated UI, source obligations and applicable evidence gates are all satisfied. UI design may begin from stable source contracts; live integration waits for verified backend contracts and behavior. A backend-ready checkpoint is not full epic completion.

## Substages

| ID | Work package | Description | Development prompt |
| --- | --- | --- | --- |
| E17.01 | Provider questionnaire and written capability evidence | [Read](E17.01/README.md) | [Use prompt](E17.01/PROMPT.md) |
| E17.02 | Adapter implementation and signature/scale fidelity | [Read](E17.02/README.md) | [Use prompt](E17.02/PROMPT.md) |
| E17.03 | Sandbox contract and financial certification | [Read](E17.03/README.md) | [Use prompt](E17.03/PROMPT.md) |
| E17.04 | Production configuration and controlled integration enablement | [Read](E17.04/README.md) | [Use prompt](E17.04/PROMPT.md) |

## Stage risks

- Invented provider semantics can release held funds or repeat a completed external operation.
- Transport acknowledgement can be confused with wallet finality.
- Sandbox success does not establish commercial agreement or production credentials.

## Gates and unresolved constraints

- Paydrom-specific behavior requires written provider documentation (D-50.10); interface/harness preparation may start after E5.
- Capability evidence must establish withdrawal mode, status visibility, callback acknowledgement and safe cancellation.
- Certification and production enablement are separate per-integration gates.

## Detailed source coverage

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../reference/source-guides/domains-19.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../reference/source-guides/qa-08.md) |
| docs-external/integration/02 | 2.1.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/02-INTEGRATION-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-integration-02.md) |
| docs-external/integration/03 | 2.1.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-integration-03.md) |
| docs-external/integration/04 | 1.1.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md) · [Section guide](../../reference/source-guides/docs-external-integration-04.md) |
| docs-external/partners/05 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/partners/05-PAYDROM-PARTNER-BRIEF.md) · [Section guide](../../reference/source-guides/docs-external-partners-05.md) |
| docs-external/partners/06 | 1.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/partners/06-PAYDROM-QUESTION-LETTER.md) · [Section guide](../../reference/source-guides/docs-external-partners-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../reference/source-guides/implementation-01.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../reference/source-guides/98.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../reference/source-guides/backend-04.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../reference/source-guides/backend-11.md) |
| api/07 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) · [Section guide](../../reference/source-guides/api-07.md) |
| api/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) · [Section guide](../../reference/source-guides/api-08.md) |
| security/06 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) · [Section guide](../../reference/source-guides/security-06.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../reference/source-guides/database-08.md) |
| docs-external/integration/12 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/integration/12-SANDBOX-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-integration-12.md) |
| api/02 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) · [Section guide](../../reference/source-guides/api-02.md) |
| infrastructure/02 | 2.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) · [Section guide](../../reference/source-guides/infrastructure-02.md) |
| security/09 | 1.0.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) · [Section guide](../../reference/source-guides/security-09.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../reference/source-guides/docs-external-tenant-07.md) |
| implementation/06 | 2.1.0; NORMATIVE | [Original](../../reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) · [Section guide](../../reference/source-guides/implementation-06.md) |

The [stage source reading list](SOURCE-READING-LIST.md) distinguishes mapped sections from unreviewed document fallbacks. Review exact source units in [SOURCE-UNITS.csv](../../registers/SOURCE-UNITS.csv) before closing coverage. These allocations are a review queue, not a claim of semantic completeness.

## Stage exit record

- [ ] Every substage has implemented artifacts and actual acceptance evidence; no mandatory item is silently deferred.
- [ ] All allocated source sections/units are reviewed, with controlling requirements linked to implementation and tests or a justified reference-only disposition.
- [ ] Matching UI work is integrated and verified on the required role, state, browser, responsive and accessibility matrix.
- [ ] Schema, permissions, errors, events, reports, audit, monitoring and runbooks agree with their source owners.
- [ ] Independent review and source-defined enablement gates have evidence; pending business/external decisions stay explicit.
- [ ] The release record distinguishes design complete, backend ready, integrated, verified and enabled.

Use [the delivery contract](../../governance/DELIVERY-CONTRACT.md), [the evidence standard](../../governance/EVIDENCE-AND-TESTING.md) and [the work-package evidence template](../../templates/WORK-PACKAGE-EVIDENCE.md).
