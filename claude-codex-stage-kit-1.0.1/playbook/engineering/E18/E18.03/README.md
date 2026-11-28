# E18.03 — Cutover rehearsal and first-tenant configuration

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Practice the launch sequence, rollback decision points and first-tenant preparation.

Parent stage: [E18](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E18.02](../E18.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Timed rehearsal script with roles, checks and abort points.
- [ ] First-tenant configuration/role/limit/credential verification packet.
- [ ] Backup, rollback and operator access readiness evidence.
- [ ] Communication drafts and go-live command log template.

## Implementation procedure

1. Rehearse T-minus and T-0 steps from implementation/07 in an appropriate non-production environment.
2. Confirm named cutover lead, finance observer, integration operator, SRE and security escalation roles.
3. Verify immutable deployment artifact, migrations, backups and recovery controls before opening traffic.
4. Prepare first tenant branding, methods, agent accounts, float funding authority, limits and dual-holder access.
5. Recheck production credential/environment separation and certified capability version.
6. Define source abort signals and who can pause opening; rehearse rollback without financial history deletion.
7. Prepare factual customer/operator communications for authorized dispatch at the actual window.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E18.03-AC01 | Rehearsal follows the same deployment/worker/configuration shape as intended launch. | NOT RUN |
| E18.03-AC02 | An operator can execute pause/rollback with current permissions and retained evidence. | NOT RUN |
| E18.03-AC03 | Missing dual holders prevents tenant activation. | NOT RUN |
| E18.03-AC04 | First-tenant configuration contains no synthetic production money or fake certification flags. | NOT RUN |
| E18.03-AC05 | Every abort point leads to a known contained state and verified recovery procedure. | NOT RUN |

## UI and cross-team handoff

- U18 onboarding and readiness screens match the actual launch checklist sequence.
- Support links, branding, MFA and role-scoped navigation are checked for the first tenant.

## Boundary and prohibited shortcuts

A rehearsal does not authorize live financial traffic or external message dispatch.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| implementation/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/07-GO-LIVE-CHECKLIST.md) · [Section guide](../../../reference/source-guides/implementation-07.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../../reference/source-guides/infrastructure-11.md) |
| infrastructure/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/09-BACKUP-DR.md) · [Section guide](../../../reference/source-guides/infrastructure-09.md) |
| docs-external/tenant/07 | 2.0.0; EXTERNAL | [Original](../../../reference/baseline-2.1.0/docs-external/tenant/07-TENANT-ONBOARDING-GUIDE.md) · [Section guide](../../../reference/source-guides/docs-external-tenant-07.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S026](../../../reference/source-guides/implementation-01.md) | E18 — Production readiness & go-live | section-level |
| [SRC139-S376](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 48.3 Tenant offboarding | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
