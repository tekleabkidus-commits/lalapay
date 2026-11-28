# E12.03 — Scheduled runs, atomic publication and run-now

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Publish interpretable immutable rank periods with safe retry and clear operator-triggered semantics.

Parent stage: [E12](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E12.02](../E12.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Tenant-timezone ranking scheduler and run metadata.
- [ ] Unique tenant/domain/period publication and restartable atomic agent batches.
- [ ] Immutable ranking snapshots carrying config_version/input counts/components.
- [ ] Audited rate-limited run-now operation with override-clearing default.

## Implementation procedure

1. Derive period keys and schedule from tenant policy/timezone with explicit UTC execution metadata.
2. Claim a unique tenant/domain/period run and record opening config version.
3. Compute only bounded source windows using registered immutable metrics.
4. Publish each documented atomic agent batch with unique snapshots and retry-resume metadata, never rewrite completed snapshots.
5. Record duration, input counts, failures and final publication status for operational visibility.
6. Expire overrides at scheduled run and apply decision-register run-now default that overrides clear.
7. Make repeated same-period run idempotent and display why an already published result is reused rather than recomputed.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E12.03-AC01 | Duplicate scheduled workers cannot publish duplicate period snapshots. | NOT RUN |
| E12.03-AC02 | Mid-batch failure rerun completes remaining work without altering prior snapshots. | NOT RUN |
| E12.03-AC03 | Reason/config/fraud changes after publication do not rewrite the period. | NOT RUN |
| E12.03-AC04 | Tenant timezone scheduler handles configured boundary/DST cases without duplicate period keys. | NOT RUN |
| E12.03-AC05 | Run-now rate limit/permission failures create no publication. | NOT RUN |
| E12.03-AC06 | Run-now and scheduled runs clear overrides according to documented default/governance. | NOT RUN |

## UI and cross-team handoff

- Provide run history, pending/running/partial failure/completed states, opening policy version and input counts.
- Run-now preview explicitly states override consequence and affected period/domain.

## Boundary and prohibited shortcuts

A rerun cannot be used as historical punishment or silent correction; amendments annotate immutable published history.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/14 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/14-RANKING.md) · [Section guide](../../../reference/source-guides/domains-14.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| 98 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/98-OPEN-DECISION-REGISTER.md) · [Section guide](../../../reference/source-guides/98.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S020](../../../reference/source-guides/implementation-01.md) | E12 — Ranking | section-level |
| [SRC139-S004](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2. Product Principles | section-level |
| [SRC139-S009](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 2.5 Real-time eligibility, scheduled performance | section-level |
| [SRC139-S157](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18. Performance Ranking | section-level |
| [SRC139-S159](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.2 Published ranking schedule | section-level |
| [SRC139-S167](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 18.10 `ranking.run_now` and Overrides | section-level |
| [SRC139-S296](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Agent | section-level |
| [SRC139-S392](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.13 Ranking | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
