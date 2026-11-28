# E4.01 — Implement agent identity, onboarding and float-account provisioning

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Expand E3's minimal identity foundation into usable agent management without confusing activation, funding and routing eligibility.

Parent stage: [E4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3](../../E03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Agent profile/create/edit contracts and PENDING onboarding workflow.
- [ ] Idempotent exactly-one float-account provisioning linked to the E3 core.
- [ ] Activation checklist with distinct routability-readiness projection.
- [ ] Agent detail read model with profile, lifecycle, balances and onboarding prerequisites.

## Implementation procedure

1. Create agents as PENDING under agents.create with allowed profile fields and tenant-consistent identity.
2. Provision the one V1 operating-currency float account once; reuse existing E3 account foundations safely.
3. Issue credentials through Identity and retain optional Telegram linkage as a later integration requirement.
4. Support staff pre-funding via E3 Flow17 while rejecting PENDING agent financial self-service.
5. Implement activation under agents.activate with owner-defined identity/onboarding checks.
6. Report lack of an ACTIVE approved method account as deposit-unroutability, not an invented blanket activation ban.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E4.01-AC01 | Repeated provisioning creates one float account for the agent. | NOT RUN |
| E4.01-AC02 | Agent and account currency/tenant mismatch fails before activation. | NOT RUN |
| E4.01-AC03 | A PENDING agent can receive an authorized staff top-up but cannot create a manual deposit or route a payment. | NOT RUN |
| E4.01-AC04 | An otherwise eligible activation is not falsely blocked merely because deposit routability is absent. | NOT RUN |
| E4.01-AC05 | Agent creation/edit cannot mass-assign staff permissions, balance or lifecycle fields. | NOT RUN |

## UI and cross-team handoff

- Provide onboarding progress, profile, credentials setup and separate Activated/Ready for deposit routing indicators.
- Balance widgets use E3's four server-provided amounts; pre-funding is a staff action.

## Boundary and prohibited shortcuts

Do not infer physical cash or introduce shared parent float. Actual payment routing remains in E10.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/02 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/02-AGENTS.md) · [Section guide](../../../reference/source-guides/domains-02.md) |
| database/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/06-AGENT-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| backend/08 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/08-AUTHENTICATION-AUTHORIZATION.md) · [Section guide](../../../reference/source-guides/backend-08.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S020](../../../reference/source-guides/database-02.md) | 5.2 `agents` | section-level |
| [SRC080-S012](../../../reference/source-guides/implementation-01.md) | E4 — Agents, hierarchy, payment accounts | section-level |
| [SRC139-S011](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3. Multi-Tenant Hierarchy | section-level |
| [SRC139-S015](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 3.4 Agent and sub-agent | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S396](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.17 Agent lifecycle | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
