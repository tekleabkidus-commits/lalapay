# E7.04 — Assignment, start processing and redirect chains

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/10 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/10-WITHDRAWALS.md) · [Section guide](../../../reference/source-guides/domains-10.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| api/04 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/api/04-AGENT-PORTAL-API.md) · [Section guide](../../../reference/source-guides/api-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/05-WITHDRAWAL-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-05.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S019](../../../reference/source-guides/backend-04.md) | Flow 8 — Withdrawal assignment | section-level |
| [SRC020-S020](../../../reference/source-guides/backend-04.md) | Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason) | section-level |
| [SRC029-S026](../../../reference/source-guides/database-02.md) | 5.8 `withdrawal_assignments` | section-level |
| [SRC032-S006](../../../reference/source-guides/database-05.md) | 3. `withdrawal_requests` — column semantics and write timeline | section-level |
| [SRC032-S008](../../../reference/source-guides/database-05.md) | 4. `withdrawal_assignments` — history discipline | section-level |
| [SRC032-S013](../../../reference/source-guides/database-05.md) | 8. Authorization | section-level |
| [SRC032-S015](../../../reference/source-guides/database-05.md) | 10. Audit & events | section-level |
| [SRC032-S017](../../../reference/source-guides/database-05.md) | 12. Edge cases / failure modes | section-level |
| [SRC032-S021](../../../reference/source-guides/database-05.md) | Addendum (CHG-0005) — columns and vocabulary added by release 1.5.0 | section-level |
| [SRC032-S022](../../../reference/source-guides/database-05.md) | Release 2.0 consumption and projection clarification | section-level |
| [SRC080-S015](../../../reference/source-guides/implementation-01.md) | E7 — Withdrawals | section-level |
| [SRC139-S119](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16. Withdrawal Flow | section-level |
| [SRC139-S123](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.4 Withdrawal routing | section-level |
| [SRC139-S124](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.5 Agent workflow | section-level |
| [SRC139-S128](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.9 REDIRECT-type reason behavior | section-level |
| [SRC139-S129](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.10 Maximum withdrawal reassignments | section-level |
| [SRC139-S142](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.16 PROCESSING Cancel/Redirect Safety Guard | section-level |
| [SRC139-S145](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.19 Redirect Candidate Exclusion | section-level |
| [SRC139-S146](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 16.20 Redirect Handover Context | section-level |
| [SRC139-S152](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.3 Withdrawal routing | section-level |
| [SRC139-S156](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.7 Routing concurrency and assignment version | section-level |
| [SRC139-S299](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Withdrawal | section-level |
| [SRC139-S324](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.13 Agent cannot process withdrawal | section-level |
| [SRC139-S326](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.15 Old withdrawal agent acts after redirect | section-level |
| [SRC139-S333](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.22 Agent blocked while withdrawal is only AGENT_ASSIGNED | section-level |
| [SRC139-S335](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.24 Reason configuration changes while agent acts | section-level |
| [SRC139-S345](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.5 Withdrawal liquidity intentionally unknown | section-level |
| [SRC139-S372](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 47. Withdrawal Reason Configuration — Detailed Backoffice Requirement | section-level |
| [SRC139-S383](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.4 Withdrawal can redirect | section-level |
| [SRC139-S386](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.7 Maximum reassignments | section-level |
| [SRC139-S413](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 50.1 V4 Remaining Business Decisions | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
