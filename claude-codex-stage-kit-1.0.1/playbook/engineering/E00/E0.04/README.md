# E0.04 — Establish PostgreSQL roles and migration safety

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement the database delivery contract before domain migrations, with role separation and rolling-deployment tolerance.

Parent stage: [E0](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E0.03](../E0.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Baseline PostgreSQL role/grant migrations for app_rw, app_migrate and app_ro and documented specialized-role extension points.
- [ ] Migration classification template for EXPAND, TOLERATE, ENABLE and CONTRACT.
- [ ] Migration lint for money types, state CHECK catalogs and protected financial history.
- [ ] Forward deployment/rollback rehearsal procedure and migration evidence template.

## Implementation procedure

1. Create separate runtime and migration identities with minimum required schema privileges.
2. Standardize bigint/composite tenant identifiers, UTC TIMESTAMPTZ fields and TEXT plus CHECK state columns from schema owners.
3. Implement lint rejecting floating money columns, native ENUM state machines and destructive changes to protected financial or dedup tables.
4. Require each change to name its compatibility phase, old-reader tolerance and enablement condition.
5. Provide concurrent-index and backfill patterns with bounded batches and no invented historical data.
6. Rehearse fresh install, repeated migration invocation and application rollback against the expanded schema.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E0.04-AC01 | app_rw cannot CREATE, ALTER or DROP schema objects. | NOT RUN |
| E0.04-AC02 | app_ro cannot insert, update or delete a runtime-owned test record. | NOT RUN |
| E0.04-AC03 | A REAL amount, native ENUM state machine or financial-table destructive migration fails lint. | NOT RUN |
| E0.04-AC04 | Old application code remains operational against a harmless EXPAND fixture. | NOT RUN |
| E0.04-AC05 | A failed migration leaves a recoverable state and is not falsely recorded as successful. | NOT RUN |

## UI and cross-team handoff

- Document that unfamiliar states are rendered safely without offered mutations during mixed-version rollout.
- No end-user database administration screen is required.

## Boundary and prohibited shortcuts

Apply only foundation migrations here; domain tables follow their owning substages and destructive financial-history rollback is prohibited.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/database-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md) · [Section guide](../../../reference/source-guides/database-10.md) |
| database/11 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) · [Section guide](../../../reference/source-guides/database-11.md) |
| infrastructure/11 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md) · [Section guide](../../../reference/source-guides/infrastructure-11.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S042](../../../reference/source-guides/database-02.md) | 9. Authorization at the database layer | section-level |
| [SRC080-S008](../../../reference/source-guides/implementation-01.md) | E0 — Foundation & CI skeleton | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S218](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.4 PostgreSQL remains authoritative | section-level |
| [SRC139-S229](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.15 Deployment / Migration Safety | section-level |
| [SRC139-S275](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37A.5 SQL injection | section-level |
| [SRC139-S292](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38. Data Model — Core Entities | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
