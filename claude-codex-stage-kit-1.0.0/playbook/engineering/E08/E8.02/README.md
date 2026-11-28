# E8.02 — Manual credit finality, supersede and provider reversals

**Planning library 1.0.0 · source baseline 2.1.0 · 2026-09-07 · status: PLANNED / NOT IMPLEMENTED.**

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
| domains/09 | 1.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md) · [Section guide](../../../reference/source-guides/domains-09.md) |
| domains/25 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/25-PROVIDER-INITIATED-REVERSALS-AND-HOLD-REVOCATIONS.md) · [Section guide](../../../reference/source-guides/domains-25.md) |
| domains/24 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/24-LIMITS-CAPS-AND-TIME-WINDOWS.md) · [Section guide](../../../reference/source-guides/domains-24.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| qa/05 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md) · [Section guide](../../../reference/source-guides/qa-05.md) |
| qa/06 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) · [Section guide](../../../reference/source-guides/qa-06.md) |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
