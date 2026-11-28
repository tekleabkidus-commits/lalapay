# E3.03 — Implement tenant writer admission and ordered financial transaction wrapper

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Apply the 2.1 admission/drain protocol to all financial/report-affecting writes and make canonical lock order mechanically testable.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.02](../E3.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Shared tenant report-admission advisory gate and registered operation-lock keys.
- [ ] Financial transaction wrapper enforcing gate/row order and bounded connection settings.
- [ ] Admitted event-time helper using greatest(clock_timestamp(), checkpoint.safe_through).
- [ ] Writer inventory and full-scope capture integration contract for E14/E16.

## Implementation procedure

1. Derive the admission key only from TenantContext and acquire it before operation advisory gates and resource locks.
2. Identify all transaction rows and all account IDs before locking; order transaction rows and accounts ascending, then lifecycle and subordinate rows.
3. Sample one admitted event time after relevant locks and reuse it for ledger/finality/obligation/report events; preserve provider occurrence time separately.
4. Wrap retryable pure-DB closures so every retry reacquires admission/locks, rechecks guards and samples fresh time.
5. Configure and verify lock/statement/idle bounds without treating them as total-transaction or completeness proof.
6. Register migration, import, admin, provider-finality, recovery, transfer and obligation writers; provide correction-request hooks for canonical-field changes and refuse unregistered publication coverage.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.03-AC01 | A multi-statement writer older than G still prevents an exclusive closer from falsely declaring completeness. | NOT RUN |
| E3.03-AC02 | A waiting writer crossing midnight receives its after-lock admitted time rather than transaction-start now(). | NOT RUN |
| E3.03-AC03 | Retry after lock timeout reacquires the gate and uses fresh guards/time. | NOT RUN |
| E3.03-AC04 | Two-account callers cannot acquire their second account after obligation or ledger writes. | NOT RUN |
| E3.03-AC05 | A writer concurrent with exclusive capture is either drained before capture or admitted after its safe_through floor. | NOT RUN |
| E3.03-AC06 | A post-terminal canonical-field update records a correction request even when finalized_at does not change. | NOT RUN |

## UI and cross-team handoff

- Provide busy/retryable and CLOSING/refused-completeness error semantics to later statement UI work.
- No end-user control can bypass writer admission or manually mark a report FINAL.

## Boundary and prohibited shortcuts

E3 implements writer participation. E14 owns complete bounded-scope capture/artifacts; E16 proves R54–R58/watchdog behavior. Timestamp-only deltas and outside-gate backfills are prohibited.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/database-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| infrastructure/12 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) · [Section guide](../../../reference/source-guides/infrastructure-12.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S007](../../../reference/source-guides/backend-04.md) | 4. The canonical financial transaction pattern | section-level |
| [SRC020-S009](../../../reference/source-guides/backend-04.md) | 5. Canonical financial lock order | section-level |
| [SRC020-S045](../../../reference/source-guides/backend-04.md) | 36. Implementation notes | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |
| [SRC139-S099](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.10 Safe financial posting order | section-level |
| [SRC139-S214](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29. Technology, Laravel, and Laravel Cloud Standards | section-level |
| [SRC139-S216](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.2 Why Laravel is acceptable for this financial platform | section-level |
| [SRC139-S218](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.4 PostgreSQL remains authoritative | section-level |
| [SRC139-S226](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.12 Pure-DB Financial Transaction Rule | section-level |
| [SRC139-S228](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 29.14 Canonical Financial Lock Order | section-level |
| [SRC139-S259](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37. Security Requirements | section-level |
| [SRC139-S263](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.4 Financial concurrency | section-level |
| [SRC139-S269](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.10 Time authority | section-level |
| [SRC139-S366](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 46. Financial Invariants | section-level |
| [SRC139-S400](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.21 PostgreSQL financial authority | section-level |
| [SRC139-S409](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.30 Laravel Financial Side-Effect Boundary | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
