# E17 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../SESSION-CONTRACT.md](../../SESSION-CONTRACT.md)
- [ ] [../../REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../LIVE-RECORDS-GUIDE.md](../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../CONTINUITY-REGISTER.md](../../CONTINUITY-REGISTER.md)
- [ ] [../../FINDINGS-REGISTER.md](../../FINDINGS-REGISTER.md)
- [ ] [../../SUGGESTIONS-AND-DECISIONS.md](../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../playbook/engineering/E17/README.md](../../playbook/engineering/E17/README.md)
- [ ] [../../playbook/engineering/E17/PROMPT.md](../../playbook/engineering/E17/PROMPT.md)
- [ ] [../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../playbook/governance/DELIVERY-CONTRACT.md](../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../playbook/governance/FINANCIAL-CONTRACT.md](../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../playbook/governance/UI-CONTRACT.md](../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../playbook/governance/CONTRACT-REGISTER.md](../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../playbook/governance/EVIDENCE-AND-TESTING.md](../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../E05/SESSION-HANDOFF.md](../E05/SESSION-HANDOFF.md)
- [ ] [../E07/SESSION-HANDOFF.md](../E07/SESSION-HANDOFF.md)
- [ ] [../E09/SESSION-HANDOFF.md](../E09/SESSION-HANDOFF.md)
- [ ] [../E14/SESSION-HANDOFF.md](../E14/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| domains/19 | NORMATIVE / 1.5.0 | [docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) |
| qa/08 | NORMATIVE / 2.0.0 | [docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) |
| docs-external/integration/02 | EXTERNAL / 2.1.0 | [docs-external/integration/02-INTEGRATION-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-external/integration/02-INTEGRATION-GUIDE.md) |
| docs-external/integration/03 | EXTERNAL / 2.1.0 | [docs-external/integration/03-CERTIFICATION-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-external/integration/03-CERTIFICATION-GUIDE.md) |
| docs-external/integration/04 | EXTERNAL / 1.1.0 | [docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md](../../playbook/reference/baseline-2.1.0/docs-external/integration/04-PROVIDER-CAPABILITY-QUESTIONNAIRE.md) |
| docs-external/partners/05 | EXTERNAL / 1.0.0 | [docs-external/partners/05-PAYDROM-PARTNER-BRIEF.md](../../playbook/reference/baseline-2.1.0/docs-external/partners/05-PAYDROM-PARTNER-BRIEF.md) |
| docs-external/partners/06 | EXTERNAL / 1.0.0 | [docs-external/partners/06-PAYDROM-QUESTION-LETTER.md](../../playbook/reference/baseline-2.1.0/docs-external/partners/06-PAYDROM-QUESTION-LETTER.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| 98 | NORMATIVE / 2.1.0 | [docs-engineering/98-OPEN-DECISION-REGISTER.md](../../playbook/reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| backend/11 | NORMATIVE / 1.0.1 | [docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) |
| api/07 | NORMATIVE / 2.0.0 | [docs-engineering/api/07-WEBHOOKS-CALLBACKS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) |
| api/08 | NORMATIVE / 2.0.0 | [docs-engineering/api/08-IDEMPOTENCY-STANDARD.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) |
| security/06 | NORMATIVE / 2.0.0 | [docs-engineering/security/06-API-WEBHOOK-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) |
| database/08 | NORMATIVE / 2.0.0 | [docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) |
| docs-external/integration/12 | EXTERNAL / 2.0.0 | [docs-external/integration/12-SANDBOX-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-external/integration/12-SANDBOX-GUIDE.md) |
| api/02 | NORMATIVE / 2.1.0 | [docs-engineering/api/02-PROVIDER-PUBLIC-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/02-PROVIDER-PUBLIC-API.md) |
| infrastructure/02 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/02-ENVIRONMENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) |
| security/09 | NORMATIVE / 1.0.0 | [docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) |
| docs-external/tenant/07 | EXTERNAL / 2.0.0 | [docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) |
| implementation/06 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) |

## Child work packages

- [ ] [E17.01 context and evidence](E17.01/CONTEXT-CHECKLIST.md)
- [ ] [E17.02 context and evidence](E17.02/CONTEXT-CHECKLIST.md)
- [ ] [E17.03 context and evidence](E17.03/CONTEXT-CHECKLIST.md)
- [ ] [E17.04 context and evidence](E17.04/CONTEXT-CHECKLIST.md)

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
