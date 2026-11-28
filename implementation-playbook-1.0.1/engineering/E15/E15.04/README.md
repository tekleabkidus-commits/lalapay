# E15.04 — Recovery runbooks and operator command boundaries

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Turn each operations runbook into executable evidence-backed procedures and scoped operator actions.

Parent stage: [E15](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E15.03](../E15.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Runbook registry covering each packaged procedure and release additions.
- [ ] Scoped diagnostic commands and owner-authorized recovery entry points.
- [ ] Incident evidence collection and escalation templates.
- [ ] Staging drill scripts with expected outcomes and abort criteria.

## Implementation procedure

1. For each runbook record trigger, prerequisites, diagnostic evidence, role, safe action, stop condition and recovery verification.
2. Cover provider/database/Redis/queue failures, frozen withdrawals, pending reversals, security events and commercial-source failures.
3. Use ProviderOperation recovery identity and known outcomes; never issue a new payment intent merely to clear a queue.
4. For uncertain capture cancellation identify the exact attempt/transaction, verify primary outcome and lock release, and suspend retries when unresolved.
5. Preserve mandatory evidence gates during storage failure while respecting optional-proof payment rules.
6. Verify recovery through invariant replay, detector state and customer-visible authoritative status.
7. Practice escalation handoffs and retain a timestamped command/outcome timeline with secrets redacted.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E15.04-AC01 | Every runbook has a staged fault and a reproducible verified recovery path. | NOT RUN |
| E15.04-AC02 | Provider success with lost response completes once without a second external intent. | NOT RUN |
| E15.04-AC03 | Uncertain database commit is not labeled rolled back solely because the client timed out. | NOT RUN |
| E15.04-AC04 | Redis or Telegram loss never produces a compensating financial entry. | NOT RUN |
| E15.04-AC05 | Frozen exit cannot be executed without exact required evidence and distinct approvals. | NOT RUN |

## UI and cross-team handoff

- U15 links health and mismatch detail to the correct versioned runbook.
- Expose command progress and verified outcome separately from operator acknowledgement.

## Boundary and prohibited shortcuts

No direct database repair scripts, arbitrary session killing or manual ledger edits as ordinary runbook steps.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| operations/04 | 1.2.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/04-RUNBOOKS.md) · [Section guide](../../../reference/source-guides/operations-04.md) |
| operations/05 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/05-PROVIDER-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-05.md) |
| operations/06 | 1.1.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/06-DATABASE-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-06.md) |
| operations/07 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/07-REDIS-OUTAGE-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-07.md) |
| operations/08 | 1.1.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/08-QUEUE-BACKLOG-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-08.md) |
| operations/09 | 1.5.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/09-FROZEN-WITHDRAWAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-09.md) |
| operations/10 | 1.1.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/10-PENDING-REVERSAL-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-10.md) |
| operations/11 | 1.0.0; OPERATIONAL | [Original](../../../reference/baseline-2.1.0/docs-engineering/operations/11-SECURITY-INCIDENT-RUNBOOK.md) · [Section guide](../../../reference/source-guides/operations-11.md) |
| security/11 | 1.0.1; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/11-INCIDENT-RESPONSE.md) · [Section guide](../../../reference/source-guides/security-11.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S023](../../../reference/source-guides/implementation-01.md) | E15 — Reconciliation, Health Center, Emergency Controls | section-level |
| [SRC139-S356](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.16 Recovery-state accumulation | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
