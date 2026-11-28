# E8.02 — Manual credit finality, supersede and provider reversals

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Implement Flow 5 using the common financial phase pattern while retaining the separate manual-credit domain.

Parent stage: [E8](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E8.01](../E8.01/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] Phase A manual hold, execution-day cap and permanent registry binding.
- [ ] Provider credit/finality/recovery implementation for MANUAL_DEPOSIT_DEBIT.
- [ ] Policy-controlled terminal-failed reference supersede with lineage and fraud signal.
- [ ] Manual provider-reversal case/resolution extension and separate metric source.

## Implementation procedure

1. At submission require MFA and recheck all allowances, lifecycle, policy and limit values under admission/account serialization.
2. Atomically validate AVAILABLE, consume execution-day manual amount/count, insert registry usage and commit full hold/provider intent.
3. Execute credit outside closures and finalize exactly one MANUAL_DEPOSIT_DEBIT for the verified amount.
4. Retain hold and accepted cap amounts under ambiguity; definitive provider failure releases amount on original cap day while retaining count.
5. Apply explicit same-payment supersede only through registry policy with immutable prior usage linkage and signal; never delete old usage.
6. Extend E6 provider reversal case handling to manual confirmed rows and original MANUAL_DEPOSIT_DEBIT full Flow 21 re-credit.
7. Keep original routed terminal state unchanged and keep all manual records out of routed KPI/ranking query sources.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E8.02-AC01 | Manual credit racing routing exposure cannot overspend AVAILABLE. | NOT RUN |
| E8.02-AC02 | Routed submission versus manual credit with the same reference cannot produce two player credits. | NOT RUN |
| E8.02-AC03 | Supersede policy OFF rejects; permitted supersede preserves old usage and produces one recovery credit. | NOT RUN |
| E8.02-AC04 | Crash after provider success recovers one manual debit. | NOT RUN |
| E8.02-AC05 | Failure releases daily amount but retains manual daily count. | NOT RUN |
| E8.02-AC06 | Adding any number of manual rows leaves routed KPI/ranking fixture results identical. | NOT RUN |
| E8.02-AC07 | Manual reversal intake writes no ledger; dual re-credit posts one full original reversal. | NOT RUN |

## UI and cross-team handoff

- Provide pending/recovery/confirmed/failed manual status timeline and linked routed receipt.
- Surface separate manual reversal/correction label without reclassifying it as routed work.

## Boundary and prohibited shortcuts

No customization, PNF or expiry is added after manual Phase A; recovery owns every committed provider intent.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S016](../../../reference/source-guides/backend-04.md) | Flow 5 — Manual Deposit | section-level |
| [SRC020-S032](../../../reference/source-guides/backend-04.md) | Flow 21 — REVERSAL (immediate, balance-sufficient) | section-level |
| [SRC029-S024](../../../reference/source-guides/database-02.md) | 5.6 `manual_deposits` | section-level |
| [SRC080-S016](../../../reference/source-guides/implementation-01.md) | E8 — Manual Deposits | section-level |
| [SRC139-S055](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 8.2 Balance movement | section-level |
| [SRC139-S112](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15. Manual Agent Deposit | section-level |
| [SRC139-S116](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 15.4 Safe posting flow | section-level |
| [SRC139-S247](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33. Transaction State Models | section-level |
| [SRC139-S249](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33.2 Manual Deposit | section-level |
| [SRC139-S251](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 33.4 Compare-and-set transition rule | section-level |
| [SRC139-S321](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 39.10 Manual deposit competes with pending deposit exposure | section-level |
| [SRC139-S348](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.8 Manual Deposit abuse | section-level |
| [SRC139-S354](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 40.14 External reference reuse | section-level |
| [SRC139-S390](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) | 49.11 Manual Deposit | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
