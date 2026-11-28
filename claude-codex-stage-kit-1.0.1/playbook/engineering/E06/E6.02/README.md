# E6.02 — Request creation and atomic assignment exposure

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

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
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/07 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/07-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-07.md) |
| domains/12 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/12-ROUTING.md) · [Section guide](../../../reference/source-guides/domains-12.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S012](../../../reference/source-guides/backend-04.md) | Flow 1 — Deposit routing (assignment + routing exposure) | section-level |
| [SRC029-S038](../../../reference/source-guides/database-02.md) | 5.20 Durable player and on-behalf cap consumption (owner domains/24) | section-level |
| [SRC080-S014](../../../reference/source-guides/implementation-01.md) | E6 — Deposits | section-level |
| [SRC139-S063](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 9.4 Historical account snapshot | section-level |
| [SRC139-S089](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12. Deposit Flow | section-level |
| [SRC139-S090](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.1 Deposit initiation | section-level |
| [SRC139-S091](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.2 Agent eligibility | section-level |
| [SRC139-S093](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.4 Routing exposure and assignment | section-level |
| [SRC139-S094](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.5 Deposit payment-account snapshot | section-level |
| [SRC139-S101](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 12.12 Deposit no-agent behavior | section-level |
| [SRC139-S150](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 17.2 Deposit routing | section-level |
| [SRC139-S151](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | Deposit reassignment rule | section-level |
| [SRC139-S173](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 20.1 Player-side request limits | section-level |
| [SRC139-S312](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.1 Agent float 500, deposit request 1,000 | section-level |
| [SRC139-S317](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.6 Agent changes/deactivates bank account | section-level |
| [SRC139-S346](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.6 Deposit reassignment | section-level |
| [SRC139-S353](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.13 Payment-account switching race | section-level |
| [SRC139-S382](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.3 Deposit routing is permanent | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
