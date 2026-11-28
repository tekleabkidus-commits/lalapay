# E7 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../SESSION-CONTRACT.md](../../SESSION-CONTRACT.md)
- [ ] [../../REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../LIVE-RECORDS-GUIDE.md](../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../CONTINUITY-REGISTER.md](../../CONTINUITY-REGISTER.md)
- [ ] [../../FINDINGS-REGISTER.md](../../FINDINGS-REGISTER.md)
- [ ] [../../SUGGESTIONS-AND-DECISIONS.md](../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../playbook/engineering/E07/README.md](../../playbook/engineering/E07/README.md)
- [ ] [../../playbook/engineering/E07/PROMPT.md](../../playbook/engineering/E07/PROMPT.md)
- [ ] [../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../playbook/governance/DELIVERY-CONTRACT.md](../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../playbook/governance/FINANCIAL-CONTRACT.md](../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../playbook/governance/UI-CONTRACT.md](../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../playbook/governance/CONTRACT-REGISTER.md](../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../playbook/governance/EVIDENCE-AND-TESTING.md](../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../E06/SESSION-HANDOFF.md](../E06/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| domains/10 | NORMATIVE / 2.0.0 | [docs-engineering/domains/10-WITHDRAWALS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) |
| domains/11 | NORMATIVE / 2.0.0 | [docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/11-WITHDRAWAL-REASON-ENGINE.md) |
| domains/24 | NORMATIVE / 2.0.0 | [docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) |
| domains/25 | NORMATIVE / 1.0.0 | [docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) |
| domains/27 | NORMATIVE / 1.0.0 | [docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/27-PLAYER-WITHDRAWAL-CANCEL.md) |
| backend/04 | NORMATIVE / 2.1.0 | [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| api/04 | NORMATIVE / 2.0.0 | [docs-engineering/api/04-AGENT-PORTAL-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) |
| api/05 | NORMATIVE / 2.0.0 | [docs-engineering/api/05-BACKOFFICE-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) |
| api/06 | NORMATIVE / 1.1.0 | [docs-engineering/api/06-IFRAME-API.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) |
| qa/04 | NORMATIVE / 2.0.0 | [docs-engineering/qa/04-STATE-MACHINE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| database/02 | NORMATIVE / 2.1.0 | [docs-engineering/database/02-FULL-DATABASE-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| domains/19 | NORMATIVE / 1.5.0 | [docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) |
| database/08 | NORMATIVE / 2.0.0 | [docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) |
| qa/08 | NORMATIVE / 2.0.0 | [docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| domains/12 | NORMATIVE / 2.0.0 | [docs-engineering/domains/12-ROUTING.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) |
| domains/28 | NORMATIVE / 2.0.0 | [docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) |
| database/03 | NORMATIVE / 2.0.0 | [docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) |
| domains/02 | NORMATIVE / 2.0.0 | [docs-engineering/domains/02-AGENTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) |
| domains/23 | NORMATIVE / 2.0.0 | [docs-engineering/domains/23-EMERGENCY-CONTROLS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) |
| operations/09 | OPERATIONAL / 1.5.0 | [docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) |
| database/07 | NORMATIVE / 2.0.0 | [docs-engineering/database/07-AUTHORIZATION-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) |
| operations/05 | OPERATIONAL / 1.0.0 | [docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) |
| qa/12 | NORMATIVE / 1.1.1 | [docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) |
| backend/06 | NORMATIVE / 1.0.0 | [docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) |
| api/07 | NORMATIVE / 2.0.0 | [docs-engineering/api/07-WEBHOOKS-CALLBACKS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/api/07-WEBHOOKS-CALLBACKS.md) |

## Child work packages

- [ ] [E7.01 context and evidence](E7.01/CONTEXT-CHECKLIST.md)
- [ ] [E7.02 context and evidence](E7.02/CONTEXT-CHECKLIST.md)
- [ ] [E7.03 context and evidence](E7.03/CONTEXT-CHECKLIST.md)
- [ ] [E7.04 context and evidence](E7.04/CONTEXT-CHECKLIST.md)
- [ ] [E7.05 context and evidence](E7.05/CONTEXT-CHECKLIST.md)
- [ ] [E7.06 context and evidence](E7.06/CONTEXT-CHECKLIST.md)
- [ ] [E7.07 context and evidence](E7.07/CONTEXT-CHECKLIST.md)
- [ ] [E7.08 context and evidence](E7.08/CONTEXT-CHECKLIST.md)
- [ ] [E7.09 context and evidence](E7.09/CONTEXT-CHECKLIST.md)
- [ ] [E7.10 context and evidence](E7.10/CONTEXT-CHECKLIST.md)

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
