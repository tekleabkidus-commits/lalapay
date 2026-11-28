# E5.05 — Implement ambiguity recovery, stale attempts and circuit breakers

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Recover unknown execution safely using certified evidence while keeping new-entry circuit behavior separate from in-flight completion.

Parent stage: [E5](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E5.04](../E5.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Recovery ladder and per-operation retry/backoff state.
- [ ] Stale IN_FLIGHT CAS scanner and operation-class timeout/margin configuration.
- [ ] Integration/operation-class circuit breaker and safe half-open probes.
- [ ] Contradiction cases, P1 alert data and RECOVERY_PENDING staff runbook handoff.

## Implementation procedure

1. Scan PENDING/AMBIGUOUS and stale IN_FLIGHT rows with tenant-bound jobs and bounded batches.
2. CAS stale IN_FLIGHT beyond class timeout plus margin to AMBIGUOUS before normal recovery.
3. Prefer status lookup; only ACCEPTED_AND_COMPLETED NOT_FOUND proves non-execution.
4. Retry the same persisted key only for NATIVE or certified EMULATED idempotency; NONE forbids blind retry.
5. Let authenticated finality outweigh non-final NOT_FOUND, but preserve genuine finality-grade contradictions as AMBIGUOUS/P1 for verification.
6. Open circuits for new entries after budget failure, continue in-flight recovery and use status-only half-open probes.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E5.05-AC01 | COMPLETED_ONLY NOT_FOUND retains AMBIGUOUS and its protective hold contract. | NOT RUN |
| E5.05-AC02 | ACCEPTED_AND_COMPLETED NOT_FOUND can produce the declared definitive non-execution outcome. | NOT RUN |
| E5.05-AC03 | NATIVE/certified EMULATED retries reuse one key; NONE sends no blind second attempt. | NOT RUN |
| E5.05-AC04 | A crashed stale IN_FLIGHT operation eventually enters recovery instead of remaining stranded. | NOT RUN |
| E5.05-AC05 | Success callback versus non-final NOT_FOUND preserves stronger finality; success versus explicit final failure raises contradiction. | NOT RUN |
| E5.05-AC06 | Circuit OPEN blocks new sessions but does not abandon existing recovery, and half-open creates no financial intent. | NOT RUN |

## UI and cross-team handoff

- Provide recoverability state, last verified evidence, aging and authorized runbook links.
- Staff actions must distinguish look up/reconcile from initiate a new business attempt; no Force Failed shortcut exists.

## Boundary and prohibited shortcuts

No automatic choice resolves contradictory finality, and circuit state cannot delete holds or change ledger balances.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| operations/04 | 1.2.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) · [Section guide](../../../reference/source-guides/operations-04.md) |
| operations/05 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-05.md) |
| infrastructure/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
