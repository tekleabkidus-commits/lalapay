# E12.02 — Versioned ranking policy, inheritance and calculation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement configurable independent score engines and explicit INHERIT/CUSTOM effective settings.

Parent stage: [E12](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E12.01](../E12.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Versioned deposit/withdrawal ranking policy with INHERIT/CUSTOM resolution.
- [ ] Configurable windows/weights/percentiles/floors and validation schema.
- [ ] Pure component calculator with reproducible input/config snapshots.
- [ ] Authorized policy preview/change audit and effective-value projection.

## Implementation procedure

1. Model separate deposit/withdrawal domain configurations and resolved SaaS/tenant INHERIT/CUSTOM behavior.
2. Validate all weights, windows, percentile definitions, floors and probation/confidence settings before publishing config.
3. Store source configuration version and period-opening version for every computation.
4. Resolve each component through registry and Money/count-safe numeric definitions; keep arbitrary magic coefficients out of code.
5. Provide explicit behavior for missing inputs/zero activity and configured confidence decay.
6. Require configured permission/MFA for dangerous policy edits with optimistic version guard and before/after audit.
7. Bind effective values to a readable explanation for staff and simulation tools.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E12.02-AC01 | INHERIT follows the permitted parent defaults while CUSTOM remains pinned to its own version. | NOT RUN |
| E12.02-AC02 | Invalid/unbounded config produces validation error and cannot affect a live period. | NOT RUN |
| E12.02-AC03 | Same inputs/config yield identical scores and component breakdown. | NOT RUN |
| E12.02-AC04 | Config edit mid-period leaves opening config effective until next period. | NOT RUN |
| E12.02-AC05 | Zero activity uses explicit carry-forward/decay behavior without fabricated activity. | NOT RUN |
| E12.02-AC06 | Deposit config changes cannot silently mutate withdrawal score settings. | NOT RUN |

## UI and cross-team handoff

- Provide separate domain tabs, effective source labels, INHERIT/CUSTOM switches and unsaved/stale-version states.
- Label configuration as policy values, not empirically certified business outcomes.

## Boundary and prohibited shortcuts

SaaS default weights/windows require explicit product configuration; implement structure and validation without inventing hidden production constants.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| qa/02 | 1.1.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/02-UNIT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S020](../../../reference/source-guides/implementation-01.md) | E12 — Ranking | section-level |
| [SRC139-S157](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18. Performance Ranking | section-level |
| [SRC139-S160](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.3 Inheritance | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
