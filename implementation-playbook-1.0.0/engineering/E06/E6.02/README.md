# E6.02 — Request creation and atomic assignment exposure

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 1 so assignment, immutable account display and float exposure become one indivisible decision.

Parent stage: [E6](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E6.01](../E6.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Creation command validating direction, method, session policy, currency and player caps.
- [ ] Candidate port and Flow 1 assignment closure with shared gate evaluators.
- [ ] Immutable assignment-day cap consumption and payment-window snapshots.
- [ ] NO_AGENT_AVAILABLE terminal outcome and gate-rejection telemetry.

## Implementation procedure

1. Evaluate actual player creation caps once under report admission and the registered player advisory lock; session prechecks consume nothing.
2. Obtain a deterministic candidate list outside the transaction through the Routing port.
3. At each attempt acquire report admission then canonical request/account locks and recheck ACTIVE lifecycle, presence input, approved method account, capacities, limits and AVAILABLE.
4. Read effective historical settings after serialization and persist admitted assignment event time, cap_day, settings version and UTC window.
5. Commit assignment, account snapshot, ACTIVE exposure and AWAITING_PAYMENT state together with their events.
6. CAS duplicate routing jobs and proceed to the next candidate on a safe eligibility failure.
7. Exhaust all candidates into NO_AGENT_AVAILABLE without a deposit queue, waitlist or reassignment.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E6.02-AC01 | One hundred contenders for a float pool never commit exposures beyond AVAILABLE. | NOT RUN |
| E6.02-AC02 | A candidate becoming suspended or changing account between prefilter and lock is rejected/re-snapshotted correctly. | NOT RUN |
| E6.02-AC03 | A request created before midnight and assigned after midnight consumes the assignment day only. | NOT RUN |
| E6.02-AC04 | Concurrent player creation at the last live/day allowance permits only the authorized number. | NOT RUN |
| E6.02-AC05 | No candidate creates zero exposure/assignment rows and one terminal no-agent outcome. | NOT RUN |
| E6.02-AC06 | Duplicate routing jobs cannot display two accounts or consume assignment count twice. | NOT RUN |

## UI and cross-team handoff

- Expose server expiry_at/server_time, requested amount and immutable payment card.
- Provide no-agent player retry-new-request copy and safe cap reset information.

## Boundary and prohibited shortcuts

Eligibility is implemented as shared flow guards; production candidate selection, presence truth and statistical weighting remain E10 work.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
