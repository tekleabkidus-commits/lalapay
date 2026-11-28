# E3.08 — Implement Limits resolution, consumption windows and serialization

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Provide the canonical per-key cap engine before deposit, withdrawal, manual, on-behalf and transfer orchestration calls it.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.07](../E3.07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Closed limit-key catalog and agent→tenant→SaaS resolver with method specificity.
- [ ] Historical window resolver and source-specific cap-consumption contracts.
- [ ] Agent/player/staff serialization helpers using the registered gate order.
- [ ] Per-key boundary/release/race matrix and safe LIMIT_EXCEEDED/CAP_EXCEEDED result schema.

## Implementation procedure

1. Resolve the first present level and method specificity under deciding locks, recording value and provenance.
2. Use account locks for agent caps and registered player/tenant-staff advisory gates before rows; never use Redis counters as authority.
3. Sample event_at after admission/locks and preserve cap_day, history version and UTC bounds on the consumption source.
4. Keep assignment/manual/customization rows as agent sources and cap_consumptions as player/staff sources without double counting.
5. Implement the owner consumption/release table, including never-released assignment counts and confirmation-day positive customized deltas.
6. Provide a separate transfer-policy min/max/daily amount/count contract, with correction neither consuming again nor refunding allowance.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.08-AC01 | Agent method-specific override beats the correct tenant/SaaS fallback and records its source. | NOT RUN |
| E3.08-AC02 | A 2000 Monday assignment increased to 2500 Tuesday consumes only 500 Tuesday. | NOT RUN |
| E3.08-AC03 | With Tuesday headroom 400, that increase rejects before hold/provider intent and retains the original 2000 exposure. | NOT RUN |
| E3.08-AC04 | A decrease to 1500 releases 500 on the original assignment day and creates no new-day allowance. | NOT RUN |
| E3.08-AC05 | Two staff users racing tenant on-behalf headroom cannot both consume its final unit. | NOT RUN |
| E3.08-AC06 | Timezone transition, DST and midnight wait tests preserve the stored windows and never reset headroom merely on edit. | NOT RUN |

## UI and cross-team handoff

- Return limit key, safe bound, window kind/end and timezone/version for reset messaging.
- UI explains cap rejection while preserving original submitted amount/state; it must not suggest understating real received money to pass a cap.

## Boundary and prohibited shortcuts

Each later transaction stage must connect actual source rows and prove every key's consumption/release/race scenario; this primitive stage is not full payment-cap acceptance.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/06-AGENT-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-06.md) |
| database/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/10-INDEXING-PARTITIONING-PERFORMANCE.md) · [Section guide](../../../reference/source-guides/database-10.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md) · [Section guide](../../../reference/source-guides/backend-11.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S015](../../../reference/source-guides/backend-04.md) | Flow 4 — Upward customized deposit | section-level |
| [SRC020-S019](../../../reference/source-guides/backend-04.md) | Flow 8 — Withdrawal assignment | section-level |
| [SRC020-S020](../../../reference/source-guides/backend-04.md) | Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason) | section-level |
| [SRC029-S024](../../../reference/source-guides/database-02.md) | 5.6 `manual_deposits` | section-level |
| [SRC029-S026](../../../reference/source-guides/database-02.md) | 5.8 `withdrawal_assignments` | section-level |
| [SRC029-S038](../../../reference/source-guides/database-02.md) | 5.20 Durable player and on-behalf cap consumption (owner domains/24) | section-level |
| [SRC032-S021](../../../reference/source-guides/database-05.md) | Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0 | section-level |
| [SRC032-S022](../../../reference/source-guides/database-05.md) | Release 2.0 consumption and projection clarification | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S114](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.2 Tenant and agent control | section-level |
| [SRC139-S172](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 20. Transaction Limits | section-level |
| [SRC139-S173](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 20.1 Player-side request limits | section-level |
| [SRC139-S345](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.5 Withdrawal liquidity intentionally unknown | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
