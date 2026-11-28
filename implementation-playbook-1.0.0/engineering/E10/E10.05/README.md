# E10.05 — Routing retries, exhaustion and assignment integration

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Complete operational routing for new deposits, held withdrawals and redirected withdrawal chains.

Parent stage: [E10](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E10.04](../E10.04/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Production Routing port binding replacing test-only implementations.
- [ ] Per-candidate CAS retry and bounded withdrawal no-agent retry policy.
- [ ] Deposit terminal no-agent and withdrawal exhaustion-to-release integration.
- [ ] Duplicate job, stale candidate and redirect exclusion recovery handlers.

## Implementation procedure

1. Replace deterministic E6/E7 test adapter only after gate and selection evidence passes.
2. For each candidate call established Flow 1/8/9 closure and move on after safe CAS/eligibility loss.
3. On deposit empty/exhausted set persist NO_AGENT_AVAILABLE without queueing or changing a displayed account.
4. Keep initial withdrawal PLAYER_BALANCE_HELD within configured retry window with alert/age telemetry.
5. On expiry/exhaustion initiate ROUTING_EXHAUSTED cancellation using proven release machinery; respect hold horizon.
6. Apply all prior-assignee exclusions at candidate and commit stages for redirects.
7. Make duplicate routing jobs no-op on state/version changes and preserve caller correlation for support.
8. Test policy/agent/account changes between computation and execution against final authoritative winner.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E10.05-AC01 | Duplicate jobs cannot double-assign or consume caps twice. | NOT RUN |
| E10.05-AC02 | Deposit no-agent outcome is terminal and never auto-reassigned later. | NOT RUN |
| E10.05-AC03 | Held withdrawal with no agents reaches bounded retry/cancel behavior, not indefinite silent parking. | NOT RUN |
| E10.05-AC04 | Redirect exhaustion never bounces to a prior agent. | NOT RUN |
| E10.05-AC05 | Eligibility changes after selection safely advance to next candidate. | NOT RUN |
| E10.05-AC06 | Redis outage while retrying leaves held/assigned financial state under its prescribed recovery/horizon rules. | NOT RUN |

## UI and cross-team handoff

- Player gets safe no-agent or waiting/processing state and clear new-request semantics.
- Operations receives retry age, exhaustion count and gate bottleneck summaries with links to support timeline.

## Boundary and prohibited shortcuts

Do not create a V1 deposit waitlist or use routing retry to bypass immutable assignment/horizon protection.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| backend/06 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/06-SCHEDULERS-AND-BACKGROUND-PROCESSES.md) · [Section guide](../../../reference/source-guides/backend-06.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
