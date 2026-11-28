# E14.02 — Complete capture admission and historical scopes

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement the 2.1 bounded complete-scope protocol against the actual primary database and pooler.

Parent stage: [E14](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E14.01](../E14.01/README.md), [E3](../../E03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] PROVIDER_LINEAGE, FLOAT_CONTROL and FEED normalized scope resolvers.
- [ ] Shared-writer/exclusive-capture admission and drain integration.
- [ ] Immutable capture rows/control inputs, coverage evidence and atomic checkpoints.
- [ ] Versioned row/byte policy, coalescing, cooldown, watchdog and uncertain-commit recovery.

## Implementation procedure

1. Inventory all report-affecting writers from E3/E6/E7/E8/E13 and reject any bypass path before capture is enabled.
2. Resolve authenticated scope, full query range and historical day basis before admission; tenant safe_through cannot raise a query lower bound.
3. Plan indexed capture work and check advisory estimates without treating estimates as proof of completeness.
4. Acquire bounded exclusive transaction admission after prior writers drain; establish a fresh primary snapshot and strict-before-H cutoff.
5. Copy every included canonical row/control input and verify ordinal/count/byte completeness inside the gate.
6. Commit capture and checkpoint atomically; perform serialization, RFC8785 canonicalization and hashing after gate release.
7. Enforce actual ceilings, one attempt per tenant, coalescing, fair retry/cooldown and independent cancellation across multistatement/commit time.
8. Resolve uncertain outcome by stable capture ID on the primary; suspend affected capture attempts when release cannot be proven.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E14.02-AC01 | Old-day source finality corrections remain present after another scope advanced H. | NOT RUN |
| E14.02-AC02 | Different credentials, filters and historical intervals require their own complete coverage. | NOT RUN |
| E14.02-AC03 | An event exactly at old safe_through is included in the next applicable scan; an event at H belongs later. | NOT RUN |
| E14.02-AC04 | Oversize aborts leave no partial capture/checkpoint and daily state remains CLOSING. | NOT RUN |
| E14.02-AC05 | Concurrent request floods respect cooldown and do not starve financial writers. | NOT RUN |
| E14.02-AC06 | Client crash or cancellation uncertainty cannot be reported as a proven rollback without primary evidence. | NOT RUN |

## UI and cross-team handoff

- Expose capture pending, unavailable, too-large, retry-after and prior-FINAL availability to U14/U15.
- Give safe range-narrowing guidance for feeds, never a silently truncated daily statement.

## Boundary and prohibited shortcuts

No timestamp-only delta, outside-gate live backfill, partial FINAL day or elapsed-G completeness shortcut.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/database-01.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| infrastructure/12 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/12-SCALE-TARGETS.md) · [Section guide](../../../reference/source-guides/infrastructure-12.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S007](../../../reference/source-guides/backend-04.md) | 4. The canonical financial transaction pattern | section-level |
| [SRC029-S037](../../../reference/source-guides/database-02.md) | 5.19 Report admission, durable captures and statement revisions (owner domains/20) | section-level |
| [SRC032-S021](../../../reference/source-guides/database-05.md) | Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0 | section-level |
| [SRC080-S022](../../../reference/source-guides/implementation-01.md) | E14 — Reporting, Support Lookup, Closing | section-level |
| [SRC080-S033](../../../reference/source-guides/implementation-01.md) | Release-2.1 review follow-up (CHG-0008) | section-level |
| [SRC139-S269](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 37.10 Time authority | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
