# E8.03 — Funding request submission and proof integrity

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Create TOPUP/CASHOUT request workflows that carry sealed evidence while leaving all float availability unchanged.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.02](../E8.02/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] float_funding_requests with one-open-per-agent/kind and immutable payload hash.
- [ ] Synchronous byte-stable proof digest persistence and tenant digest uniqueness.
- [ ] Funding proof blocklist with serialized submit/rejection checks.
- [ ] Submission lifecycle, SLA snapshot and own-request read/withdraw APIs.

## Implementation procedure

1. Require effective kind feature, funding_requests.create allowance, MFA and permitted lifecycle; SUSPENDED may submit cash-out only.
2. Enforce configured string-money bounds and feature dependencies without inventing monetary defaults.
3. Persist proof bytes/digest before request submission, permitting pending scan but never an in-progress upload.
4. Take report admission then registered proof-digest advisory gate before submission/blocklist reads and workflow locks.
5. Seal kind/amount/currency/bank-reference/proof-digest and reject a digest used by a live/executed or blocklisted request.
6. Snapshot review_sla_at from submission-time settings and emit funding_request.submitted.
7. Show AVAILABLE for cash-out as advisory only, never reserve float or refuse request solely because current AVAILABLE is low.
8. Enforce one open TOPUP and one open CASHOUT maximum per agent; requests cannot edit sealed payload.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.03-AC01 | Duplicate same-kind open requests are DB-rejected under concurrency. | NOT RUN |
| E8.03-AC02 | TOPUP and CASHOUT requests themselves never change AVAILABLE, holds, exposures or routing. | NOT RUN |
| E8.03-AC03 | Pending scan submission succeeds with a sealed authoritative digest while pending upload submission fails. | NOT RUN |
| E8.03-AC04 | Same proof across agents/live requests permits only one accepted digest use. | NOT RUN |
| E8.03-AC05 | Blocklist rejection versus new submission race cannot accept a non-resubmittable proof. | NOT RUN |
| E8.03-AC06 | SUSPENDED cash-out entry is permitted, SUSPENDED top-up refused, BLOCKED/RISK_FROZEN both refused. | NOT RUN |

## UI and cross-team handoff

- Provide kind/amount/bank-ref/proof/review/MFA wizard, upload-versus-scan states and SLA/status timeline.
- Explain that submitting cash-out is a request and no money is reserved or bank payout executed.

## Boundary and prohibited shortcuts

No OCR output is authoritative evidence; proof scan must never rewrite bytes used in the sealed digest.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/29 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/29-AGENT-FUNDING-REQUESTS.md) · [Section guide](../../../reference/source-guides/domains-29.md) |
| domains/28 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/28-TENANT-FEATURE-TOGGLES.md) · [Section guide](../../../reference/source-guides/domains-28.md) |
| backend/09 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/09-FILE-STORAGE.md) · [Section guide](../../../reference/source-guides/backend-09.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| security/13 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/13-DEFAULT-ROLE-TEMPLATES.md) · [Section guide](../../../reference/source-guides/security-13.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC029-S034](../../../reference/source-guides/database-02.md) | 5.16 `float_funding_requests` — agent top-up / cash-out requests (CHG-0005, item 10) | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
