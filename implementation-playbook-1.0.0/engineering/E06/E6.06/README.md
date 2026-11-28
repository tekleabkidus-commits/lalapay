# E6.06 — Resolve-on-behalf proposals, approval and execution

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Provide evidence-backed staff resolution when the assigned agent cannot complete submitted work.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.05](../E6.05/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Staff confirm-exact/custom proposal bound to immutable payload hash and evidence.
- [ ] Mandatory distinct maker/checker plus MFA execution for confirmation.
- [ ] Single-authorized-staff PNF-on-behalf path with required evidence.
- [ ] Staff/tenant cap-consumption receipts and attribution flags.

## Implementation procedure

1. Limit resolution to submitted deposits and permitted staff with current effective permissions.
2. Build preview showing the agent float debit, confirmed cash amount, original assignment and evidence references.
3. Seal amount/verdict/evidence into dual approval; reject self-approval, expiry and changed payload.
4. At execution reacquire report admission, stable tenant on-behalf gate then staff gate, followed by canonical resource/account locks.
5. Re-evaluate full C per-transaction and daily staff/tenant caps using the execution day; proposal and approval consume no cap.
6. Execute the same Flow 2/3/4 or Flow 6 closure and settle approval with financial result in its committing transaction.
7. Persist resolved_on_behalf/cause=STAFF and timestamps for separate staff metrics, excluding agent response-time attribution.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.06-AC01 | One approver, same-person checker or expired MFA cannot execute a confirmation. | NOT RUN |
| E6.06-AC02 | Two different staff racing the last tenant daily headroom cannot over-consume it. | NOT RUN |
| E6.06-AC03 | Proposal Monday and execution Tuesday consume only Tuesday full C. | NOT RUN |
| E6.06-AC04 | Agent confirmation versus approved staff execution produces one deposit debit. | NOT RUN |
| E6.06-AC05 | Stale amount/evidence approval cannot execute; failed cap check consumes nothing. | NOT RUN |
| E6.06-AC06 | PNF-on-behalf produces no ledger debit, remains separately audited and cannot be used after provider credit begins. | NOT RUN |

## UI and cross-team handoff

- Provide maker review, checker inbox, evidence viewer, pending approval and execution-failure contracts.
- Show account debited and staff attribution prominently; visibility follows evidence permissions.

## Boundary and prohibited shortcuts

Use decision-register defaults transparently; no fabricated cap values and no staff impersonation of the agent.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| api/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/05-BACKOFFICE-API.md) · [Section guide](../../../reference/source-guides/api-05.md) |
| security/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/security/03-IAM-RBAC-SECURITY.md) · [Section guide](../../../reference/source-guides/security-03.md) |
| database/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/07-AUTHORIZATION-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-07.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
