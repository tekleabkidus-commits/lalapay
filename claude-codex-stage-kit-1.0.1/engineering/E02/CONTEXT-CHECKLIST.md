# E2 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../SESSION-CONTRACT.md](../../SESSION-CONTRACT.md)
- [ ] [../../REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../LIVE-RECORDS-GUIDE.md](../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../CONTINUITY-REGISTER.md](../../CONTINUITY-REGISTER.md)
- [ ] [../../FINDINGS-REGISTER.md](../../FINDINGS-REGISTER.md)
- [ ] [../../SUGGESTIONS-AND-DECISIONS.md](../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../playbook/engineering/E02/README.md](../../playbook/engineering/E02/README.md)
- [ ] [../../playbook/engineering/E02/PROMPT.md](../../playbook/engineering/E02/PROMPT.md)
- [ ] [../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../playbook/governance/DELIVERY-CONTRACT.md](../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../playbook/governance/FINANCIAL-CONTRACT.md](../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../playbook/governance/UI-CONTRACT.md](../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../playbook/governance/CONTRACT-REGISTER.md](../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../playbook/governance/EVIDENCE-AND-TESTING.md](../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../E01/SESSION-HANDOFF.md](../E01/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| backend/08 | NORMATIVE / 1.0.0 | [docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| security/13 | NORMATIVE / 2.0.0 | [docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) |
| database/07 | NORMATIVE / 2.0.0 | [docs-engineering/database/07-AUTHORIZATION-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| qa/09 | NORMATIVE / 1.2.1 | [docs-engineering/qa/09-SECURITY-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) |
| frontend/09 | NORMATIVE / 1.0.1 | [docs-engineering/frontend/09-FRONTEND-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/09-FRONTEND-SECURITY.md) |
| backend/09 | NORMATIVE / 2.0.0 | [docs-engineering/backend/09-FILE-STORAGE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) |
| security/08 | NORMATIVE / 1.0.0 | [docs-engineering/security/08-FILE-AND-PII-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) |
| infrastructure/07 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/07-OBJECT-STORAGE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/07-OBJECT-STORAGE.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| backend/07 | NORMATIVE / 2.0.0 | [docs-engineering/backend/07-TENANT-CONTEXT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/07-TENANT-CONTEXT.md) |
| security/01 | EXPLANATORY / 1.0.0 | [docs-engineering/security/01-SECURITY-ARCHITECTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/01-SECURITY-ARCHITECTURE.md) |
| security/09 | NORMATIVE / 1.0.0 | [docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) |
| backend/03 | NORMATIVE / 2.0.0 | [docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/03-DOMAIN-SERVICES-AND-COMMANDS.md) |
| domains/01 | NORMATIVE / 2.0.0 | [docs-engineering/domains/01-TENANCY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/01-TENANCY.md) |
| api/09 | NORMATIVE / 1.4.0 | [docs-engineering/api/09-ERROR-CATALOG.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md) |
| frontend/08 | NORMATIVE / 1.2.1 | [docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/08-FRONTEND-STATE-MANAGEMENT.md) |
| api/08 | NORMATIVE / 2.0.0 | [docs-engineering/api/08-IDEMPOTENCY-STANDARD.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) |
| implementation/03 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) |
| domains/21 | NORMATIVE / 2.0.0 | [docs-engineering/domains/21-AUDIT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) |
| qa/07 | NORMATIVE / 2.0.0 | [docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) |
| frontend/01 | NORMATIVE / 1.0.1 | [docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/frontend/01-FRONTEND-ARCHITECTURE.md) |
| infrastructure/02 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/02-ENVIRONMENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/02-ENVIRONMENTS.md) |
| backend/05 | NORMATIVE / 2.0.0 | [docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) |
| domains/29 | NORMATIVE / 2.0.0 | [docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) |
| domains/30 | NORMATIVE / 1.0.0 | [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |
| qa/12 | NORMATIVE / 1.1.1 | [docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) |

## Child work packages

- [ ] [E2.01 context and evidence](E2.01/CONTEXT-CHECKLIST.md)
- [ ] [E2.02 context and evidence](E2.02/CONTEXT-CHECKLIST.md)
- [ ] [E2.03 context and evidence](E2.03/CONTEXT-CHECKLIST.md)
- [ ] [E2.04 context and evidence](E2.04/CONTEXT-CHECKLIST.md)
- [ ] [E2.05 context and evidence](E2.05/CONTEXT-CHECKLIST.md)
- [ ] [E2.06 context and evidence](E2.06/CONTEXT-CHECKLIST.md)
- [ ] [E2.07 context and evidence](E2.07/CONTEXT-CHECKLIST.md)

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
