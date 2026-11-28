# E16.03 — Concurrency and crash-window proof

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Exercise named races with actual concurrent transactions and process interruptions.

Parent stage: [E16](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E16.01](../E16.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Deterministic multiprocess race harness and barrier schedules.
- [ ] Complete named-race results including release 2.0 and R54–R58.
- [ ] Crash injection around provider phases, approval consumption and capture/publication.
- [ ] Post-run full ledger replay, obligation and artifact consistency evidence.

## Implementation procedure

1. Implement every named race in qa/06 using independent database sessions and controlled barriers.
2. Run both winner orders for confirmation/expiry, redirect/claim, credit/reversal, write-off/recovery and transfer/correction races.
3. Exercise canonical two-account ordering with concurrent hierarchy changes and recipient debt evaluation.
4. Inject crashes before/after financial commit, provider success, outbox publish, capture commit and notice publication.
5. Prove one-effect identity survives request-cache expiry, retry and duplicate job/callback delivery.
6. Include historical corrections, new lineage/filter requests and exact cutoff equality from R54–R58.
7. After each schedule replay ledgers, validate state/coupling/approvals and inspect complete capture/checkpoint outcomes.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E16.03-AC01 | 100-way routing cannot reserve more than AVAILABLE. | NOT RUN |
| E16.03-AC02 | Redirect versus payout claim cannot produce two valid payers. | NOT RUN |
| E16.03-AC03 | Transfer and full correction always have equal opposite atomic legs. | NOT RUN |
| E16.03-AC04 | Write-off and Flow-23 recovery never both resolve one obligation. | NOT RUN |
| E16.03-AC05 | Interrupted capture cannot advance a partial checkpoint or publish partial FINAL. | NOT RUN |
| E16.03-AC06 | Passing a race requires expected end state plus zero invariant drift, not absence of exceptions. | NOT RUN |

## UI and cross-team handoff

- U16 receives retry/conflict/recovery-state scenarios driven by actual backend race outcomes.
- Browser confirmation never substitutes for database one-effect proof.

## Boundary and prohibited shortcuts

Do not replace concurrency tests with sequential mocks or loosen locks to make test timing pass.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/01 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md) · [Section guide](../../../reference/source-guides/database-01.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
