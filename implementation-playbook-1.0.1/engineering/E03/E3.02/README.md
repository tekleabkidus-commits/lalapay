# E3.02 — Create append-only ledger, account, obligation and reference schema

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Land the financial storage constraints and required reference foundations in migration-safe order before posting code.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.01](../E3.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Float-account, ledger, exposure, hold, PendingReversal and external-reference migrations.
- [ ] The canonical twelve-entry-type CHECK catalog with sign, finality and transfer-link constraints.
- [ ] Runtime grants and immutability triggers for ledger, audit, snapshots and state events.
- [ ] Constraint mapping and minimal non-routable identity/source-reference fixtures for primitive integration tests.

## Implementation procedure

1. Create required agent identity and reference-table foundations in FK-safe order without implementing E4 lifecycle/hierarchy orchestration.
2. Add composite tenant FKs, account/sequence uniqueness, balance non-negativity and entry-type sign checks.
3. Enforce finality uniqueness, staff operation_reference uniqueness, reversal-of integrity and one obligation per original.
4. Create exposure/hold lifecycle constraints and permanent external-reference registry with scoped normalization policy metadata.
5. Add transfer/debt tolerant fields and deferred cyclic FKs only after both target tables exist; keep any writer requiring unfinished constraints disabled.
6. Revoke runtime update/delete on immutable records and prove the thin trigger backstop also rejects privileged accidental mutation.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.02-AC01 | A cross-tenant account/ledger/source link fails at the database layer. | NOT RUN |
| E3.02-AC02 | A duplicate account sequence, finality effect or staff operation reference cannot commit. | NOT RUN |
| E3.02-AC03 | Every entry-type/wrong-sign combination is rejected. | NOT RUN |
| E3.02-AC04 | A CONVERTED hold without its unique ledger link fails. | NOT RUN |
| E3.02-AC05 | Runtime UPDATE/DELETE on ledger history fails and a direct trigger test preserves append-only behavior. | NOT RUN |
| E3.02-AC06 | A transfer leg without a matching POSTED pair cannot commit once the deferred pair constraints are installed. | NOT RUN |

## UI and cross-team handoff

- Publish the four balance concepts, immutable ledger row schema and typed entry/status vocabulary.
- Unknown future entries must render as read-only history; no generic edit/delete action exists.

## Boundary and prohibited shortcuts

Foundational identity rows are test/non-routable infrastructure, not completed Agents onboarding. Payment/provider workflows and their finality constraints are enabled only when their owners land.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| database/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/06-AGENT-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-06.md) |
| database/11 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/11-MIGRATION-STANDARDS.md) · [Section guide](../../../reference/source-guides/database-11.md) |
| domains/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md) · [Section guide](../../../reference/source-guides/domains-05.md) |
| domains/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/06-PENDING-REVERSALS.md) · [Section guide](../../../reference/source-guides/domains-06.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S045](../../../reference/source-guides/backend-04.md) | 36. Implementation notes | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S004](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2. Product Principles | section-level |
| [SRC139-S006](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.2 Financial truth is immutable | section-level |
| [SRC139-S053](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8. Agent Digital Float | section-level |
| [SRC139-S054](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.1 Only one balance type | section-level |
| [SRC139-S056](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.3 Prepayment model | section-level |
| [SRC139-S097](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.8 Unified external-reference registry | section-level |
| [SRC139-S218](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.4 PostgreSQL remains authoritative | section-level |
| [SRC139-S239](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.9 Permanent Finality Dedup vs Expiring Response Cache | section-level |
| [SRC139-S240](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Expiring response/idempotency convenience | section-level |
| [SRC139-S241](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Permanent financial dedup/finality protection | section-level |
| [SRC139-S297](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Finance | section-level |
| [SRC139-S304](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.2 Agent float ledger | section-level |
| [SRC139-S305](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.3 Closed ledger entry types | section-level |
| [SRC139-S354](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.14 External reference reuse | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S367](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46.1 Ledger | section-level |
| [SRC139-S380](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.1 Only digital float | section-level |
| [SRC139-S400](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.21 PostgreSQL financial authority | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
