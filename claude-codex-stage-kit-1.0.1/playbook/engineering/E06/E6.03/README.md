# E6.03 — Payment submission, proof and expiry arbitration

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Protect the expiry boundary while accepting a required real-world transaction reference and optional private proof.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.02](../E6.02/README.md), [E2.07](../../E02/E2.07/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Session-scoped submission command with permanent external-reference registry binding.
- [ ] Deposit/session integration with E2.07 Files: signed upload intent, tenant/entity key, sealed digest, scan/quarantine and authorized short-lived signed read.
- [ ] Feature-aware optional-proof association and payment-specific Files failure/hygiene qualification.
- [ ] Keyset expiry worker with per-row state/exposure coupling.
- [ ] Submission SLA escalation events and support-safe payment-not-found/late-payment guidance.

## Implementation procedure

1. Validate method reference syntax and require a nonblank external reference before registry insertion.
2. In one admitted transaction CAS AWAITING_PAYMENT to PAYMENT_SUBMITTED and bind the DEPOSIT_SUBMISSION registry row.
3. Consume E2.07 Files tenant/entity/class-scoped upload service and wire payment-session ownership, proof purpose and allowed request states; do not duplicate generic storage SDK logic.
4. Verify the Files service returns a sealed authoritative digest after image validation/re-encoding/EXIF removal and that E5 scan workers preserve the sealed bytes.
5. Add payment referencing-entity permissions to E2.07 signed read authorization, requiring AVAILABLE before viewing and auditing sensitive proof access.
6. Keep optional proof scan/upload failure separate from the valid payment declaration; enforce tenant proof feature semantics.
7. Qualify existing Files orphan/missing-object/retention and scan/storage alert hooks against deposit proof references, without inventing retention durations or reimplementing the generic subsystem.
8. Persist SLA start and snapshotted thresholds at accepted submission.
9. Expire only AWAITING_PAYMENT rows with an after-lock authoritative expiry predicate and coupled exposure release.
10. Ensure PAYMENT_SUBMITTED never auto-expires, auto-confirms or auto-PNFs when its SLA is breached.
11. Retain terminal-failed reference history for later policy-mediated supersede, and expose the expired deposit as a possible E8 recovery link.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.03-AC01 | Expiry versus submission produces exactly one winner with no leaked exposure. | NOT RUN |
| E6.03-AC02 | A submission committed before expiry remains submitted after the expiry worker reruns. | NOT RUN |
| E6.03-AC03 | The same reference submitted concurrently on two deposits credits neither twice and preserves the rejected request for correction. | NOT RUN |
| E6.03-AC04 | Proof feature OFF still permits a valid reference submission. | NOT RUN |
| E6.03-AC05 | Oversize, wrong-tenant or quarantined proof cannot be downloaded/rebound while an optional proof failure does not invalidate the payment declaration. | NOT RUN |
| E6.03-AC06 | Replayed/expired upload grant or swapped MIME/key/size is rejected and sealed proof bytes/digest remain identical through scan. | NOT RUN |
| E6.03-AC07 | A user who knows an object key but lacks entity permission cannot obtain a signed read URL; expired URLs fail. | NOT RUN |
| E6.03-AC08 | Delayed scheduler execution expires the correct rows and leaves PAYMENT_SUBMITTED untouched. | NOT RUN |

## UI and cross-team handoff

- Specify reference validation inline errors, optional-proof pending/error state and exact server countdown behavior.
- Supply submitted-and-overdue fixtures with support links; do not suggest repeating the real-world payment.

## Boundary and prohibited shortcuts

Evidence files are never public attachments and their contents never become automated proof that cash arrived.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| api/06 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/06-IFRAME-API.md) · [Section guide](../../../reference/source-guides/api-06.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC080-S014](../../../reference/source-guides/implementation-01.md) | E6 — Deposits | section-level |
| [SRC139-S089](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12. Deposit Flow | section-level |
| [SRC139-S095](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.6 Request expiry | section-level |
| [SRC139-S096](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.7 Mandatory external transaction ID | section-level |
| [SRC139-S097](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.8 Unified external-reference registry | section-level |
| [SRC139-S111](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 14. Payment Not Found | section-level |
| [SRC139-S315](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.4 Player never pays | section-level |
| [SRC139-S316](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.5 Player pays at the exact expiry boundary | section-level |
| [SRC139-S318](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.7 Deposit agent goes offline | section-level |
| [SRC139-S354](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.14 External reference reuse | section-level |
| [SRC139-S387](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.8 Deposit transaction ID | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
