# E4.03 — Implement hierarchy, reparenting and immutable lineage

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Model organizational relationships with cycle/depth protection while retaining independent permissions, balances and historical attribution.

Parent stage: [E4](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4.02](../E4.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Hierarchy current/history tables and single HierarchyService writer.
- [ ] Cycle, depth, same-tenant and permitted-parent validators.
- [ ] EffectiveParentAt/subtree read contracts and assignment snapshot integration.
- [ ] Reparent/transfer shared-gate concurrency fixtures and cycle detector.

## Implementation procedure

1. Represent one nullable parent per agent and enforce the configured multi-level/depth policy.
2. Require agents.reparent, reason and audit for relationship changes.
3. Acquire tenant report admission then the registered hierarchy advisory gate before agent/account/resource rows.
4. Validate the full ancestor chain under the gate and close/open history ranges atomically.
5. Provide immutable effective-parent snapshots at transaction/transfer binding moments rather than joining current hierarchy later.
6. Expose direct-child eligibility data for the later transfer package without granting money movement, on-behalf authority or sensitive visibility.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E4.03-AC01 | Self-parent, direct cycle and deep-cycle attempts fail. | NOT RUN |
| E4.03-AC02 | Cross-tenant parent and disallowed sub-agent-as-parent relationships fail. | NOT RUN |
| E4.03-AC03 | Concurrent reparents cannot both create a cycle. | NOT RUN |
| E4.03-AC04 | Reparenting leaves a prior assignment snapshot and report attribution unchanged. | NOT RUN |
| E4.03-AC05 | Historical ranges have no overlap or unexplained gap for a relationship. | NOT RUN |
| E4.03-AC06 | A reparent racing future transfer confirmation yields a stable relationship snapshot or stale-preview rejection. | NOT RUN |

## UI and cross-team handoff

- Provide tree, parent selector, history timeline and explicit reparent impact preview.
- Parent dashboards receive only permitted aggregate scopes; no inherited role editor or act-as-child control is implied.

## Boundary and prohibited shortcuts

Hierarchy alone never grants transfer permission, shares balances, establishes parent liability or changes routing weight.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/03-AGENT-HIERARCHY.md) · [Section guide](../../../reference/source-guides/domains-03.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/database-01.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC032-S008](../../../reference/source-guides/database-05.md) | 4. `withdrawal_assignments` — history discipline | section-level |
| [SRC080-S012](../../../reference/source-guides/implementation-01.md) | E4 — Agents, hierarchy, payment accounts | section-level |
| [SRC139-S010](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.6 Existing transactions preserve history | section-level |
| [SRC139-S168](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 19. Agent and Sub-Agent Hierarchy | section-level |
| [SRC139-S169](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 19.1 Structure | section-level |
| [SRC139-S170](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 19.2 Reparenting | section-level |
| [SRC139-S171](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 19.3 Cycle prevention | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S303](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.1 Snapshot-at-transaction-time rule | section-level |
| [SRC139-S329](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.18 Agent/sub-agent reparented mid-transaction | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
