# E5.03 — Implement durable ProviderOperation journal and separated execution phases

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Persist every provider financial intent before transport and converge request, callback and recovery outcomes through a shared finality contract.

Parent stage: [E5](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E5.02](../E5.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] ProviderOperation state/attempt/payload-reference schema and repository.
- [ ] ProviderExecutor with PENDING/IN_FLIGHT/SUCCESS/FAILED/AMBIGUOUS normalization.
- [ ] Separate Phase-A intent, Phase-B transport and Phase-C finality command boundaries.
- [ ] Journal-to-owner finality contract with admission and source-version integration requirements.

## Implementation procedure

1. Commit one PENDING operation with stable idempotency key, exact payload hash and our reference before any provider HTTP.
2. CAS the attempt to IN_FLIGHT with count/time while preserving the original persisted key.
3. Perform exactly one configured transport attempt outside every database transaction; adapters cannot retry business operations internally.
4. Normalize results to SUCCESS, DEFINITIVE_FAILURE or AMBIGUOUS; unclassifiable/transport/timeout results remain unknown.
5. Pass finality to the owning E6/E7 CAS command; a journal executor never writes ledger directly.
6. Ensure journal report-affecting finality/resource-version writes adopt E3 admission/time discipline before payment integration, retaining provider occurrence time as evidence.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E5.03-AC01 | A crash before intent commit sends no external request. | NOT RUN |
| E5.03-AC02 | A provider spy sees no open DB transaction during Phase B. | NOT RUN |
| E5.03-AC03 | Deadlock retry of Phase A/C does not send another provider request. | NOT RUN |
| E5.03-AC04 | A lost successful response leaves AMBIGUOUS with its original durable key. | NOT RUN |
| E5.03-AC05 | Original response and authenticated callback racing finality invoke one winning owned effect. | NOT RUN |
| E5.03-AC06 | A rollback cannot leave SUCCESS recorded without the corresponding owned state/ledger effect once integrated. | NOT RUN |

## UI and cross-team handoff

- Expose PENDING/IN_FLIGHT/AMBIGUOUS statuses with attempt metadata and safe support references.
- Do not label unknown outcome as Failed or offer a fresh-payment retry that creates a new intent.

## Boundary and prohibited shortcuts

E5 can exercise a synthetic finality owner independently; actual payment finality and ledger coupling are accepted only with E3/E6/E7 integrations.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/08-PROVIDER-INTEGRATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-08.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
