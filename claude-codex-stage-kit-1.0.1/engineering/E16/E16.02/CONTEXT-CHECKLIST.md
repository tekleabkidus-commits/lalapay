# E16.02 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../../SESSION-CONTRACT.md](../../../SESSION-CONTRACT.md)
- [ ] [../../../REVIEW-AND-FIX-WORKFLOW.md](../../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../../LIVE-RECORDS-GUIDE.md](../../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../../CONTINUITY-REGISTER.md](../../../CONTINUITY-REGISTER.md)
- [ ] [../../../FINDINGS-REGISTER.md](../../../FINDINGS-REGISTER.md)
- [ ] [../../../SUGGESTIONS-AND-DECISIONS.md](../../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../../playbook/engineering/E16/E16.02/README.md](../../../playbook/engineering/E16/E16.02/README.md)
- [ ] [../../../playbook/engineering/E16/E16.02/PROMPT.md](../../../playbook/engineering/E16/E16.02/PROMPT.md)
- [ ] [../SESSION-HANDOFF.md](../SESSION-HANDOFF.md)
- [ ] [../../../playbook/engineering/E16/README.md](../../../playbook/engineering/E16/README.md)
- [ ] [../../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../../playbook/governance/DELIVERY-CONTRACT.md](../../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../../playbook/governance/FINANCIAL-CONTRACT.md](../../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../../playbook/governance/UI-CONTRACT.md](../../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../../playbook/governance/CONTRACT-REGISTER.md](../../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../../playbook/governance/EVIDENCE-AND-TESTING.md](../../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../../E15/SESSION-HANDOFF.md](../../E15/SESSION-HANDOFF.md)
- [ ] [../E16.01/SESSION-HANDOFF.md](../E16.01/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| qa/01 | NORMATIVE / 1.0.1 | [docs-engineering/qa/01-QA-STRATEGY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/01-QA-STRATEGY.md) |
| qa/04 | NORMATIVE / 2.0.0 | [docs-engineering/qa/04-STATE-MACHINE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/04-STATE-MACHINE-TESTS.md) |
| qa/05 | NORMATIVE / 2.0.0 | [docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) |
| qa/06 | NORMATIVE / 2.1.0 | [docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) |
| qa/07 | NORMATIVE / 2.0.0 | [docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/07-TENANT-ISOLATION-TESTS.md) |
| qa/08 | NORMATIVE / 2.0.0 | [docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) |
| qa/09 | NORMATIVE / 1.2.1 | [docs-engineering/qa/09-SECURITY-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/09-SECURITY-TESTS.md) |
| qa/10 | NORMATIVE / 1.2.1 | [docs-engineering/qa/10-FRONTEND-E2E-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/10-FRONTEND-E2E-TESTS.md) |
| qa/11 | NORMATIVE / 1.3.0 | [docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/11-LOAD-PERFORMANCE-TESTS.md) |
| qa/12 | NORMATIVE / 1.1.1 | [docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/qa/12-CHAOS-FAILURE-TESTS.md) |
| security/10 | NORMATIVE / 1.0.1 | [docs-engineering/security/10-SECURITY-TESTING-PENTEST.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/10-SECURITY-TESTING-PENTEST.md) |
| infrastructure/12 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| security/01 | EXPLANATORY / 1.0.0 | [docs-engineering/security/01-SECURITY-ARCHITECTURE.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/01-SECURITY-ARCHITECTURE.md) |
| security/02 | NORMATIVE / 1.0.1 | [docs-engineering/security/02-THREAT-MODEL.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/02-THREAT-MODEL.md) |
| security/03 | NORMATIVE / 2.0.0 | [docs-engineering/security/03-IAM-RBAC-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) |
| security/04 | NORMATIVE / 2.0.0 | [docs-engineering/security/04-MULTI-TENANT-ISOLATION.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/04-MULTI-TENANT-ISOLATION.md) |
| security/05 | NORMATIVE / 2.0.0 | [docs-engineering/security/05-FINANCIAL-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md) |
| security/06 | NORMATIVE / 2.0.0 | [docs-engineering/security/06-API-WEBHOOK-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/06-API-WEBHOOK-SECURITY.md) |
| security/07 | NORMATIVE / 1.0.0 | [docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/07-IFRAME-BROWSER-SECURITY.md) |
| security/08 | NORMATIVE / 1.0.0 | [docs-engineering/security/08-FILE-AND-PII-SECURITY.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/08-FILE-AND-PII-SECURITY.md) |
| security/09 | NORMATIVE / 1.0.0 | [docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md) |
| security/12 | NORMATIVE / 1.1.1 | [docs-engineering/security/12-SECURE-SDLC.md](../../../playbook/reference/baseline-2.1.0/docs-engineering/security/12-SECURE-SDLC.md) |

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
