# E8.04 — Funding review, rejection, withdrawal and approval lifecycle

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Build the finance queue and all exits from APPROVED so unexecuted requests never become stranded or replayable.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.03](../E8.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Claim-for-review queue ordered by snapshotted review_sla_at.
- [ ] Proof-AVAILABLE review guard and quarantine auto-rejection.
- [ ] Atomic request/dual-approval settlement for reject, withdraw and expiry return.
- [ ] Resubmission permission/blocklist logic and proof-match reviewer history.

## Implementation procedure

1. Claim SUBMITTED via CAS to UNDER_REVIEW and persist reviewer identity.
2. Permit review only with AVAILABLE supplied proof or permitted proofless request.
3. Auto-reject quarantined proof as non-resubmittable with the digest blocklist and security signal.
4. Require decision reason and explicit rejection_resubmittable flag; enforce false with blocklist rather than display text.
5. Allow own withdraw and staff reject from SUBMITTED/UNDER_REVIEW/APPROVED; settle linked approval in the same commit.
6. On approval expiry settle EXPIRED and return APPROVED to UNDER_REVIEW while preserving original SLA.
7. Create APPROVED only for a dual-pending request; single-approver execution transitions through UNDER_REVIEW directly to EXECUTED.
8. Display every prior digest match/outcome, including cross-agent reuse of resubmittable rejected proof, without copying unrelated PII.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.04-AC01 | R43 late second approval after withdraw/reject/expiry cannot execute. | NOT RUN |
| E8.04-AC02 | Quarantine rejects and blocklists exactly once even if scan callback repeats. | NOT RUN |
| E8.04-AC03 | Timing rejection with resubmittable=true permits later submission while executed-proof reuse never does. | NOT RUN |
| E8.04-AC04 | Queue SLA breach alerts but changes no request state. | NOT RUN |
| E8.04-AC05 | Cash-out reviewer cannot become its approver. | NOT RUN |
| E8.04-AC06 | Competing claim-review commands choose one reviewer and preserve audit attribution. | NOT RUN |

## UI and cross-team handoff

- Provide finance queue, evidence viewer, scan blocked state, reviewer identity and distinct approve/reject/withdraw consequences.
- Show APPROVED as awaiting final control/execution, never as already funded.

## Boundary and prohibited shortcuts

Feature OFF blocks new agent entry but existing requests remain finance-reviewable, approvable or rejectable under their own permissions.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| backend/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/05-QUEUE-JOBS-AND-OUTBOX.md) · [Section guide](../../../reference/source-guides/backend-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC010-S011](../../../reference/source-guides/api-04.md) | 8. Direct-child transfer contract (CHG-0007) | section-level |
| [SRC029-S034](../../../reference/source-guides/database-02.md) | 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10) | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
