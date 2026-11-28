# E3 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../SESSION-CONTRACT.md](../../SESSION-CONTRACT.md)
- [ ] [../../REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../LIVE-RECORDS-GUIDE.md](../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../CONTINUITY-REGISTER.md](../../CONTINUITY-REGISTER.md)
- [ ] [../../FINDINGS-REGISTER.md](../../FINDINGS-REGISTER.md)
- [ ] [../../SUGGESTIONS-AND-DECISIONS.md](../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../playbook/engineering/E03/README.md](../../playbook/engineering/E03/README.md)
- [ ] [../../playbook/engineering/E03/PROMPT.md](../../playbook/engineering/E03/PROMPT.md)
- [ ] [../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../playbook/governance/DELIVERY-CONTRACT.md](../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../playbook/governance/FINANCIAL-CONTRACT.md](../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../playbook/governance/UI-CONTRACT.md](../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../playbook/governance/CONTRACT-REGISTER.md](../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../playbook/governance/EVIDENCE-AND-TESTING.md](../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../E02/SESSION-HANDOFF.md](../E02/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| backend/11 | NORMATIVE / 1.0.1 | [docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) |
| database/01 | NORMATIVE / 2.1.0 | [docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| database/03 | NORMATIVE / 2.0.0 | [docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) |
| domains/05 | NORMATIVE / 2.0.0 | [docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) |
| domains/06 | NORMATIVE / 2.0.0 | [docs-engineering/domains/06-PENDING-REVERSALS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) |
| domains/24 | NORMATIVE / 2.0.0 | [docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) |
| domains/26 | NORMATIVE / 2.1.0 | [docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) |
| domains/30 | NORMATIVE / 1.0.0 | [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) |
| domains/31 | NORMATIVE / 1.0.0 | [docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| api/01 | NORMATIVE / 2.0.0 | [docs-engineering/api/01-API-ARCHITECTURE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/01-API-ARCHITECTURE.md) |
| implementation/03 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/03-DEVELOPMENT-STANDARDS.md) |
| qa/02 | NORMATIVE / 1.1.1 | [docs-engineering/qa/02-UNIT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/02-UNIT-TESTS.md) |
| database/06 | NORMATIVE / 2.0.0 | [docs-engineering/database/06-AGENT-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/06-AGENT-SCHEMA.md) |
| database/11 | NORMATIVE / 2.1.0 | [docs-engineering/database/11-MIGRATION-STANDARDS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |
| infrastructure/12 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| security/13 | NORMATIVE / 2.0.0 | [docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) |
| api/08 | NORMATIVE / 2.0.0 | [docs-engineering/api/08-IDEMPOTENCY-STANDARD.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/08-IDEMPOTENCY-STANDARD.md) |
| 98 | NORMATIVE / 2.1.0 | [docs-engineering/98-OPEN-DECISION-REGISTER.md](../../playbook/reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) |
| domains/02 | NORMATIVE / 2.0.0 | [docs-engineering/domains/02-AGENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) |
| security/05 | NORMATIVE / 2.0.0 | [docs-engineering/security/05-FINANCIAL-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) |
| operations/10 | OPERATIONAL / 1.1.0 | [docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) |
| database/10 | NORMATIVE / 2.0.0 | [docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md) |
| implementation/02 | EXPLANATORY / 1.2.0 | [docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md) |

## Child work packages

- [ ] [E3.01 context and evidence](E3.01/CONTEXT-CHECKLIST.md)
- [ ] [E3.02 context and evidence](E3.02/CONTEXT-CHECKLIST.md)
- [ ] [E3.03 context and evidence](E3.03/CONTEXT-CHECKLIST.md)
- [ ] [E3.04 context and evidence](E3.04/CONTEXT-CHECKLIST.md)
- [ ] [E3.05 context and evidence](E3.05/CONTEXT-CHECKLIST.md)
- [ ] [E3.06 context and evidence](E3.06/CONTEXT-CHECKLIST.md)
- [ ] [E3.07 context and evidence](E3.07/CONTEXT-CHECKLIST.md)
- [ ] [E3.08 context and evidence](E3.08/CONTEXT-CHECKLIST.md)
- [ ] [E3.09 context and evidence](E3.09/CONTEXT-CHECKLIST.md)

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
