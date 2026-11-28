# E7.04 — Assignment, start processing and redirect chains

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flows 8 and 9 with proven hold, unique assignees and immutable destination/hold continuity.

Parent stage: [E7](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E7.02](../E7.02/README.md), [E7.03](../E7.03/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Initial assignment command with cap-aware account serialization and no float reservation.
- [ ] Versioned start-processing command and performance attribution timestamps.
- [ ] Redirect command with reason snapshots, prior-assignee exclusion and handover projection.
- [ ] Exhaustion-to-cancellation contract and per-assignment historical cap entries.

## Implementation procedure

1. Obtain candidates through the deterministic test Routing port and recheck ACTIVE/presence/method/capacity/max/horizon gates at commit.
2. Commit initial assignment only from PLAYER_BALANCE_HELD and record assignment_version=1.
3. Serialize configured agent cap arithmetic under the required account lock while never reading/reserving withdrawal float.
4. Accept start-processing only from current assignee with matching assignment_version.
5. For redirect validate reason and unpaid acknowledgement from PROCESSING before revoking the current assignment.
6. Determine all required old/new cap account locks in ascending order before arithmetic; release old amount against old cap_day and consume new amount on its admitted assignment day.
7. Increment assignment_version, exclude all prior assignees and keep hold, payout destination and public reference unchanged.
8. Exhausted candidates or max_reassignments convert through ROUTING_EXHAUSTED cancellation, never reuse an earlier assignee.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E7.04-AC01 | Stale assignee/version cannot start, claim or issue a reason action. | NOT RUN |
| E7.04-AC02 | Redirect versus payout claim permits only one commit and never reroutes a claimed payout. | NOT RUN |
| E7.04-AC03 | Midnight redirect preserves both assignment counts, releases prior amount on its stored day and consumes new amount on the new day. | NOT RUN |
| E7.04-AC04 | Maximum two reassignments permits at most three distinct agents under the documented default. | NOT RUN |
| E7.04-AC05 | A SUSPENDED candidate never receives initial or redirected work. | NOT RUN |
| E7.04-AC06 | Old/new account lock order is stable for either numeric ID ordering. | NOT RUN |

## UI and cross-team handoff

- Provide safe high-level handover count/categories based on policy, never full prior staff detail.
- Old agent cards disappear on reconciliation; new agent receives a fresh assignment timer and version.

## Boundary and prohibited shortcuts

Initial no-agent withdrawal retry window is distinct from terminal deposit no-agent behavior; live retry scheduling/candidate policy is finalized in E10.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
