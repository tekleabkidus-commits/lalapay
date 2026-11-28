# E5.05 — Implement ambiguity recovery, stale attempts and circuit breakers

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/19 | 1.5.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/19-PROVIDER-INTEGRATIONS.md) · [Section guide](../../../reference/source-guides/domains-19.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| operations/04 | 1.2.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) · [Section guide](../../../reference/source-guides/operations-04.md) |
| operations/05 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-05.md) |
| infrastructure/06 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/infrastructure/06-WORKER-QUEUE-INFRASTRUCTURE.md) · [Section guide](../../../reference/source-guides/infrastructure-06.md) |
| qa/08 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/08-PROVIDER-CONTRACT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-08.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S008](../../../reference/source-guides/backend-04.md) | 4.1 Recovery machinery (shared by all Phase-B ambiguity) | section-level |
| [SRC029-S027](../../../reference/source-guides/database-02.md) | 5.9 `provider_operations` | section-level |
| [SRC080-S013](../../../reference/source-guides/implementation-01.md) | E5 — Provider abstraction, FakeProvider, idempotency & journal | section-level |
| [SRC139-S133](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.14 Provider confirmation ambiguity after agent has paid | section-level |
| [SRC139-S185](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26. Provider Integration Architecture | section-level |
| [SRC139-S197](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.6 Provider degradation policy | section-level |
| [SRC139-S198](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 26.7 Status Lookup Visibility | section-level |
| [SRC139-S230](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30. API Reliability | section-level |
| [SRC139-S233](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.3 Pending/recovery states | section-level |
| [SRC139-S235](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 30.5 Circuit breaker | section-level |
| [SRC139-S246](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 32. Provider/Integration Backoffice | section-level |
| [SRC139-S255](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 34.3 Provider-side reconciliation | section-level |
| [SRC139-S319](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.8 Provider credit times out | section-level |
| [SRC139-S328](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.17 Provider confirm times out after payout | section-level |
| [SRC139-S347](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.7 Provider timeout ambiguity | section-level |
| [SRC139-S356](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.16 Recovery-state accumulation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
