# E18 — fresh-session context checklist

This is the explicit file list for a new chat. Check what was actually supplied and read; relative links do not grant access. Use the full kit in a repository-capable session. In a chat-only session attach the selected prompt, handoff and the files required for the chosen review batch. Send additional source files in labeled batches when necessary; record the unread scope and never claim a complete review from an incomplete upload.

## Shared, live and work-specific files

- [ ] [../../SESSION-CONTRACT.md](../../SESSION-CONTRACT.md)
- [ ] [../../REVIEW-AND-FIX-WORKFLOW.md](../../REVIEW-AND-FIX-WORKFLOW.md)
- [ ] [../../LIVE-RECORDS-GUIDE.md](../../LIVE-RECORDS-GUIDE.md)
- [ ] [../../CONTINUITY-REGISTER.md](../../CONTINUITY-REGISTER.md)
- [ ] [../../FINDINGS-REGISTER.md](../../FINDINGS-REGISTER.md)
- [ ] [../../SUGGESTIONS-AND-DECISIONS.md](../../SUGGESTIONS-AND-DECISIONS.md)
- [ ] [SESSION-HANDOFF.md](SESSION-HANDOFF.md)
- [ ] [../../playbook/engineering/E18/README.md](../../playbook/engineering/E18/README.md)
- [ ] [../../playbook/engineering/E18/PROMPT.md](../../playbook/engineering/E18/PROMPT.md)
- [ ] [../../playbook/governance/SCOPE-AND-AUTHORITY.md](../../playbook/governance/SCOPE-AND-AUTHORITY.md)
- [ ] [../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md](../../playbook/governance/SOURCE-GAPS-AND-DECISIONS.md)
- [ ] [../../playbook/governance/DELIVERY-CONTRACT.md](../../playbook/governance/DELIVERY-CONTRACT.md)
- [ ] [../../playbook/governance/FINANCIAL-CONTRACT.md](../../playbook/governance/FINANCIAL-CONTRACT.md)
- [ ] [../../playbook/governance/UI-CONTRACT.md](../../playbook/governance/UI-CONTRACT.md)
- [ ] [../../playbook/governance/CONTRACT-REGISTER.md](../../playbook/governance/CONTRACT-REGISTER.md)
- [ ] [../../playbook/governance/EVIDENCE-AND-TESTING.md](../../playbook/governance/EVIDENCE-AND-TESTING.md)
- [ ] [../E16/SESSION-HANDOFF.md](../E16/SESSION-HANDOFF.md)
- [ ] [../E17/SESSION-HANDOFF.md](../E17/SESSION-HANDOFF.md)

## Authoritative source reading

Read the master index authority rule and ownership registry, the errata affecting this scope, and the applicable authoritative-specification sections before resolving requirements. These controlling files are required context for every session, even when the stage catalog originally cited only a domain owner. Record exactly which sections were inspected; request any missing linked requirement before concluding on its behavior.

| Source ID | Classification / version | Required reading |
| --- | --- | --- |
| 00-README | NORMATIVE / 2.1.0 | [docs-engineering/00-README-DOCUMENTATION-INDEX.md](../../playbook/reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) |
| spec/ERRATA-V4.4 | ERRATA / 2.1.0 | [docs-engineering/spec/ERRATA-V4.4.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | SPEC / 1.0.0 | [docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md](../../playbook/reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) |
| implementation/06 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md) |
| implementation/07 | NORMATIVE / 2.0.0 | [docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) |
| docs-external/business/96 | EXTERNAL / 2.0.0 | [docs-external/business/96-BUSINESS-READINESS.md](../../playbook/reference/baseline-2.1.0/docs-external/business/96-BUSINESS-READINESS.md) |
| docs-external/tenant/07 | EXTERNAL / 2.0.0 | [docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) |
| docs-external/tenant/16 | EXTERNAL / 1.0.0 | [docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md](../../playbook/reference/baseline-2.1.0/docs-external/tenant/16-SLA-AND-INCIDENT-COMMUNICATIONS.md) |
| operations/01 | EXPLANATORY / 1.1.0 | [docs-engineering/operations/01-OPERATIONS-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/01-OPERATIONS-GUIDE.md) |
| database/05 | NORMATIVE / 2.0.0 | [docs-engineering/database/05-WITHDRAWAL-SCHEMA.md](../../playbook/reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) |
| implementation/01 | EXPLANATORY / 1.3.0 | [docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) |
| 98 | NORMATIVE / 2.1.0 | [docs-engineering/98-OPEN-DECISION-REGISTER.md](../../playbook/reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) |
| implementation/05 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/05-DEFINITION-OF-DONE.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/05-DEFINITION-OF-DONE.md) |
| implementation/04 | NORMATIVE / 2.0.0 | [docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/04-CODE-REVIEW-CHECKLIST.md) |
| security/10 | NORMATIVE / 1.0.1 | [docs-engineering/security/10-SECURITY-TESTING-PENTEST.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/10-SECURITY-TESTING-PENTEST.md) |
| infrastructure/12 | NORMATIVE / 2.1.0 | [docs-engineering/infrastructure/12-SCALE-TARGETS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) |
| infrastructure/11 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) |
| infrastructure/09 | NORMATIVE / 2.0.0 | [docs-engineering/infrastructure/09-BACKUP-DR.md](../../playbook/reference/baseline-2.1.0/docs-engineering/infrastructure/09-BACKUP-DR.md) |
| security/13 | NORMATIVE / 2.0.0 | [docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md](../../playbook/reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) |
| operations/02 | NORMATIVE / 1.2.1 | [docs-engineering/operations/02-HEALTH-CENTER.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/02-HEALTH-CENTER.md) |
| operations/03 | NORMATIVE / 1.6.0 | [docs-engineering/operations/03-RECONCILIATION.md](../../playbook/reference/baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md) |
| domains/23 | NORMATIVE / 2.0.0 | [docs-engineering/domains/23-EMERGENCY-CONTROLS.md](../../playbook/reference/baseline-2.1.0/docs-engineering/domains/23-EMERGENCY-CONTROLS.md) |
| docs-external/agent/10 | EXTERNAL / 2.0.0 | [docs-external/agent/10-AGENT-HANDBOOK.md](../../playbook/reference/baseline-2.1.0/docs-external/agent/10-AGENT-HANDBOOK.md) |
| docs-external/tenant/08 | EXTERNAL / 2.0.0 | [docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md](../../playbook/reference/baseline-2.1.0/docs-external/tenant/08-BACKOFFICE-USER-GUIDE.md) |
| implementation/08 | NORMATIVE / 2.1.0 | [docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md](../../playbook/reference/baseline-2.1.0/docs-engineering/implementation/08-DOCUMENT-VERSIONING-AND-CHANGE-CONTROL.md) |
| docs-external/tenant/09 | EXTERNAL / 1.0.0 | [docs-external/tenant/09-SALES-ONE-PAGER.md](../../playbook/reference/baseline-2.1.0/docs-external/tenant/09-SALES-ONE-PAGER.md) |
| docs-external/tenant/15 | EXTERNAL / 1.0.0 | [docs-external/tenant/15-PRODUCT-DECK-OUTLINE.md](../../playbook/reference/baseline-2.1.0/docs-external/tenant/15-PRODUCT-DECK-OUTLINE.md) |
| docs-external/web/11 | EXTERNAL / 1.0.0 | [docs-external/web/11-WEBSITE-COPY.md](../../playbook/reference/baseline-2.1.0/docs-external/web/11-WEBSITE-COPY.md) |

## Child work packages

- [ ] [E18.01 context and evidence](E18.01/CONTEXT-CHECKLIST.md)
- [ ] [E18.02 context and evidence](E18.02/CONTEXT-CHECKLIST.md)
- [ ] [E18.03 context and evidence](E18.03/CONTEXT-CHECKLIST.md)
- [ ] [E18.04 context and evidence](E18.04/CONTEXT-CHECKLIST.md)
- [ ] [E18.05 context and evidence](E18.05/CONTEXT-CHECKLIST.md)

## Runtime evidence to supply separately

- [ ] Actual application repository location, checkout/branch/commit, dirty diff and active writer ownership, or an exact uploaded source snapshot.
- [ ] Current selected-scope source code, API/schema/configuration artifacts, fixtures and relevant dependency integration code.
- [ ] Actual test commands and logs tied to a revision; failed and unrun cases must remain visible.
- [ ] UI designs/screenshots/browser evidence with actor, tenant, viewport and state for applicable screens; identify mock data.
- [ ] Prior review findings, authorized decisions, pending questions and evidence that predecessor readiness is still valid.

Do not include real credentials, raw sensitive customer evidence or the rejected demo. Include safe reproducible fixtures and redacted logs sufficient to understand the result.

## Access reconciliation to save in the live handoff

Record each required artifact as READ, PROVIDED_NOT_READ, NOT_PROVIDED or INACCESSIBLE, with its version/hash and affected conclusion. Missing evidence is not proof of missing implementation. Continue useful inspection of available material; request the minimum absent file/input only for the dependent work.
