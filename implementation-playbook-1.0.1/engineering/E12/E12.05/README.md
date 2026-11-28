# E12.05 — Overrides, simulation and audit-safe staff controls

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Let authorized staff inspect proposed policies and temporary overrides without corrupting official automatic values.

Parent stage: [E12](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E12.04](../E12.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Version-guarded override/create/remove history with mandatory reason.
- [ ] Separate automatic/override/effective projection and next-run expiry.
- [ ] Read-only policy simulation result/report contract.
- [ ] Operator permissions/MFA/audit and simulation-versus-publication UI data model.

## Implementation procedure

1. Require current ranking.override_agent/remove authority and dangerous-action MFA with reason.
2. Persist immutable automatic/override/effective history and optimistic override version.
3. Bind override expiry to the next scheduled run and handle run-now default explicitly.
4. Race publication and override updates through version guard; stale edit requires refetch.
5. Implement simulation against immutable selected inputs and proposed versioned policy without ledger, assignment, rank publication or override mutation.
6. Show sample size, current/proposed differences and excluded inputs; qualify results as simulated.
7. Use documented API paths for published commands; if simulation transport is unspecified, record a proposed internal DTO/route contract for governed approval before public API change.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E12.05-AC01 | Override cannot survive next scheduled run unless explicitly renewed under a new approved action. | NOT RUN |
| E12.05-AC02 | Override versus run race yields one version-consistent result or 409. | NOT RUN |
| E12.05-AC03 | Removing override restores automatic effective value with retained history. | NOT RUN |
| E12.05-AC04 | Unauthorized/MFA-expired override creates no row. | NOT RUN |
| E12.05-AC05 | Simulation changes zero ranking snapshot, override, routing assignment or money rows. | NOT RUN |
| E12.05-AC06 | Agent-facing adjusted badge follows explicit tenant visibility policy rather than guessed default. | NOT RUN |

## UI and cross-team handoff

- Provide reason-required override modal, automatic/effective comparison, expires-at-next-run notice and stale edit state.
- Simulation has a clear read-only badge and separate deliberate publication/configuration action.

## Boundary and prohibited shortcuts

Roadmap requests simulation but baseline transport detail may be incomplete; do not fabricate a public endpoint or treat simulation approval as production policy authorization.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S020](../../../reference/source-guides/implementation-01.md) | E12 — Ranking | section-level |
| [SRC139-S147](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.21 Cherry-Picking Detection Without Historical Reclassification | section-level |
| [SRC139-S157](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18. Performance Ranking | section-level |
| [SRC139-S162](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.5 Manual override | section-level |
| [SRC139-S166](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.9 Ranking simulation | section-level |
| [SRC139-S167](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.10 `ranking.run_now` and Overrides | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S392](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.13 Ranking | section-level |
| [SRC139-S408](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.29 Historical Fraud Classification | section-level |
| [SRC139-S413](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 50.1 V4 Remaining Business Decisions | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
