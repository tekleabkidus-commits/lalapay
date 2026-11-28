# E13 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../SESSION-CONTRACT.md](../../SESSION-CONTRACT.md)
- [ ] [../../REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../LIVE-RECORDS-GUIDE.md](../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../CONTINUITY-REGISTER.md](../../CONTINUITY-REGISTER.md)
- [ ] [../../FINDINGS-REGISTER.md](../../FINDINGS-REGISTER.md)
- [ ] [../../SUGGESTIONS-AND-DECISIONS.md](../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../playbook/engineering/E13/README.md](../../playbook/engineering/E13/README.md)
- [ ] [../../playbook/engineering/E13/PROMPT.md](../../playbook/engineering/E13/PROMPT.md)
- [ ] [../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../playbook/governance/DELIVERY-CONTRACT.md](../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../playbook/governance/FINANCIAL-CONTRACT.md](../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../playbook/governance/UI-CONTRACT.md](../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../playbook/governance/CONTRACT-REGISTER.md](../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../playbook/governance/EVIDENCE-AND-TESTING.md](../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../E08/SESSION-HANDOFF.md](../E08/SESSION-HANDOFF.md)
- [ ] [../E12/SESSION-HANDOFF.md](../E12/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| domains/15 | NORMATIVE / 2.0.0 | [docs-engineering/domains/15-FRAUD-RISK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md) |
| domains/30 | NORMATIVE / 1.0.0 | [docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) |
| domains/06 | NORMATIVE / 2.0.0 | [docs-engineering/domains/06-PENDING-REVERSALS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) |
| security/05 | NORMATIVE / 2.0.0 | [docs-engineering/security/05-FINANCIAL-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) |
| security/13 | NORMATIVE / 2.0.0 | [docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) |
| database/09 | NORMATIVE / 2.0.0 | [docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/09-AUDIT-FRAUD-REPORTING-SCHEMA.md) |
| operations/10 | OPERATIONAL / 1.1.0 | [docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| domains/08 | NORMATIVE / 2.0.0 | [docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md) |
| domains/09 | NORMATIVE / 1.1.0 | [docs-engineering/domains/09-MANUAL-DEPOSITS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) |
| domains/14 | NORMATIVE / 2.0.0 | [docs-engineering/domains/14-RANKING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) |
| backend/06 | NORMATIVE / 1.0.0 | [docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) |
| domains/02 | NORMATIVE / 2.0.0 | [docs-engineering/domains/02-AGENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) |
| domains/21 | NORMATIVE / 2.0.0 | [docs-engineering/domains/21-AUDIT.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/21-AUDIT.md) |
| database/03 | NORMATIVE / 2.0.0 | [docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| domains/20 | NORMATIVE / 2.1.0 | [docs-engineering/domains/20-REPORTING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) |
| domains/26 | NORMATIVE / 2.1.0 | [docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) |
| domains/17 | NORMATIVE / 2.0.0 | [docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/17-REALTIME-NOTIFICATIONS.md) |

## Child work packages

- [ ] [E13.01 context and evidence](E13.01/CONTEXT-CHECKLIST.md)
- [ ] [E13.02 context and evidence](E13.02/CONTEXT-CHECKLIST.md)
- [ ] [E13.03 context and evidence](E13.03/CONTEXT-CHECKLIST.md)
- [ ] [E13.04 context and evidence](E13.04/CONTEXT-CHECKLIST.md)
- [ ] [E13.05 context and evidence](E13.05/CONTEXT-CHECKLIST.md)

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
