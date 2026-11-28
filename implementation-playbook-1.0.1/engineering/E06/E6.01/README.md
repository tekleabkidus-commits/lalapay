# E6.01 — Deposit schema, state machine and contract foundation

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Establish one transition authority and separate immutable assignment, payment account, submission, customization and provider-finality facts.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E4](../../E04/README.md), [E5](../../E05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] EXPAND migrations for deposit request, assignment, snapshot, submission and customization tables with tenant-qualified relationships.
- [ ] Declarative state/actor/guard matrix including recovery and definitive-failure restrictions.
- [ ] Deposit command DTOs and separate agent exact/custom public routes backed by a common service.
- [ ] Versioned player, agent and staff projection contracts with snapshot-only payment rendering.

## Implementation procedure

1. Map every domains/07 state to its database CHECK value and enumerate all legal edges.
2. Enforce one permanent assignment per deposit and forbid mutable account references in player projection construction.
3. Carry immutable R, currency, expiry policy version, public reference and resource_version.
4. Register state/audit/outbox events and correction-request hooks under the shared report-admission writer protocol.
5. Map session-bound request context through a trusted internal interface pending E9 token implementation.
6. Implement tenant isolation, assignee ownership and lifecycle disposition policy calls before command execution.
7. Document that Routing is a test-only candidate port until E10 and never claim deployed weighted routing here.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.01-AC01 | Every illegal state pair is rejected without financial or outbox side effects. | NOT RUN |
| E6.01-AC02 | A second assignment insert fails even under concurrent dispatch. | NOT RUN |
| E6.01-AC03 | Cross-tenant and unknown references have indistinguishable resource responses. | NOT RUN |
| E6.01-AC04 | Editing or deactivating the live account cannot change the stored player snapshot. | NOT RUN |
| E6.01-AC05 | Exact/custom route contracts and amount-string types match api/04 and generated client types. | NOT RUN |

## UI and cross-team handoff

- Provide field/state/action tables for agent queue/details and staff deposit views.
- Supply separate player-safe pending and terminal fixtures, with internal recovery detail only for authorized staff.

## Boundary and prohibited shortcuts

No public unauthenticated player routes or weighted routing are enabled by a test context adapter; E9/E10 replace those adapters explicitly.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| database/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/04-DEPOSIT-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-04.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S023](../../../reference/source-guides/database-02.md) | 5.5 `deposit_requests` | section-level |
| [SRC080-S014](../../../reference/source-guides/implementation-01.md) | E6 — Deposits | section-level |
| [SRC139-S089](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12. Deposit Flow | section-level |
| [SRC139-S094](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.5 Deposit payment-account snapshot | section-level |
| [SRC139-S247](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33. Transaction State Models | section-level |
| [SRC139-S248](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33.1 Deposit | section-level |
| [SRC139-S251](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33.4 Compare-and-set transition rule | section-level |
| [SRC139-S298](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Deposit | section-level |
| [SRC139-S303](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 38.1 Snapshot-at-transaction-time rule | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
