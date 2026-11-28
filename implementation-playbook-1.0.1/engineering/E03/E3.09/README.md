# E3.09 — Prepare two-account transfers, debt resolution and control-total contracts

**Planning library 1.0.1 · source baseline 2.1.0 · 2026-09-08 · status: PLANNED / NOT IMPLEMENTED.**

Workstream: engineering and delivery.

Extend the financial core for 2.0/2.1 consumers while keeping advanced orchestration gated on its later owners and policies.

Parent stage: [E3](../README.md). Dedicated implementation prompt: [PROMPT.md](PROMPT.md).

## Entry conditions and dependencies

[E3.08](../E3.08/README.md)

Read the source owners below, complete the contract worksheet and confirm predecessor evidence before dependent implementation. Source gaps do not block unrelated work; they do block inventing the affected API, policy or provider behavior.

## Deliverables

- [ ] FloatLedger two-account posting/correction contract and deferred pair-integrity checks.
- [ ] Full obligation-resolution/no-ledger primitive and exclusive recovery lock contract.
- [ ] Twelve-entry control-total/read-model projection specification and writer source-version hooks.
- [ ] Explicit later-package handoff for E8 transfer/funding and E13 debt/risk orchestration with disabled entry defaults.

## Implementation procedure

1. Identify both accounts before locking and require ascending account order independent of transfer direction.
2. Define one atomic equal/opposite TRANSFER_OUT/IN posting with permanent FT intent/leg references, recipient Flow23 and bidirectional pair constraints.
3. Exclude generic single-leg reversal and partial correction; the later correction owner invokes one full linked countertransfer.
4. Implement the account→obligation→case→approval resolution boundary with full-amount exclusivity, no ledger/float effect and no lifecycle release.
5. Publish a rebuildable owned control projection over all twelve ledger types, keeping gross transfers visible and tenant transfer net zero.
6. Preserve historical admitted-time/source-version inputs for E14 and document that complete bounded capture, policy approval, hierarchy eligibility, Files evidence and normal UI execution land later.

## Acceptance scenarios

| Test ID | Required observable outcome | Evidence status |
| --- | --- | --- |
| E3.09-AC01 | Opposite-direction two-account primitive calls serialize without lock inversion or created tenant value. | NOT RUN |
| E3.09-AC02 | A POSTED transfer with one leg, wrong account/currency, mismatched reference or orphan leg fails deferred integrity. | NOT RUN |
| E3.09-AC03 | Recipient obligation recovery shares the same commit as both transfer legs. | NOT RUN |
| E3.09-AC04 | A write-off primitive racing Flow23 has one resolution winner and creates no compensating ledger row. | NOT RUN |
| E3.09-AC05 | Transfer types are excluded from provider-wallet finality totals while remaining visible in transfer/control classifications. | NOT RUN |
| E3.09-AC06 | Read-side projection credentials cannot mutate ledger, obligation or transaction source tables. | NOT RUN |

## UI and cross-team handoff

- Provide draft transfer preview fields, changed-consequence reconfirmation and full-correction receipt schemas to later UI work.
- Debt UI distinguishes obligation resolution, ledger recovery and separately recorded external receipts; policy-unavailable state remains non-executing.

## Boundary and prohibited shortcuts

E3 has no dependency on E4 hierarchy or later Files/orchestration. Production parent transfers, debt execution, correction, commercial policy and FINAL statement publication remain disabled until the named later packages pass their own gates.

## Governing source documents

| Owner/reference | Version; classification | Source and review guide |
| --- | --- | --- |
| 00-README | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/00-README-DOCUMENTATION-INDEX.md) · [Section guide](../../../reference/source-guides/00-readme.md) |
| spec/ERRATA-V4.4 | 2.1.0; ERRATA | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/ERRATA-V4.4.md) · [Section guide](../../../reference/source-guides/spec-errata-v4-4.md) |
| spec/agent_payment_platform_authoritative_v4_4_Final | 1.0.0; SPEC | [Original](../../../reference/baseline-2.1.0/docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md) · [Section guide](../../../reference/source-guides/spec-agent-payment-platform-authoritative-v4-4-final.md) |
| domains/31 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/31-PARENT-SUBAGENT-TRANSFERS.md) · [Section guide](../../../reference/source-guides/domains-31.md) |
| domains/30 | 1.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/30-AGENT-DEBT-WRITE-OFF.md) · [Section guide](../../../reference/source-guides/domains-30.md) |
| domains/26 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md) · [Section guide](../../../reference/source-guides/domains-26.md) |
| domains/20 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/domains/20-REPORTING.md) · [Section guide](../../../reference/source-guides/domains-20.md) |
| backend/04 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md) · [Section guide](../../../reference/source-guides/backend-04.md) |
| database/02 | 2.1.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/02-FULL-DATABASE-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-02.md) |
| database/03 | 2.0.0; NORMATIVE | [Original](../../../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md) · [Section guide](../../../reference/source-guides/database-03.md) |
| implementation/02 | 1.2.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/02-MODULE-DEPENDENCY-MAP.md) · [Section guide](../../../reference/source-guides/implementation-02.md) |
| implementation/01 | 1.3.0; EXPLANATORY | [Original](../../../reference/baseline-2.1.0/docs-engineering/implementation/01-IMPLEMENTATION-ROADMAP.md) · [Section guide](../../../reference/source-guides/implementation-01.md) |

Global authority references establish precedence, not ownership of every source section. The following explicit mappings are a review queue; unresolved document-level fallbacks remain in the source registers.

## Mapped section review queue

| Section | Actual source heading | Mapping |
| --- | --- | --- |
| [SRC020-S009](../../../reference/source-guides/backend-04.md) | 5. Canonical financial lock order | section-level |
| [SRC020-S035](../../../reference/source-guides/backend-04.md) | 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction | section-level |
| [SRC080-S011](../../../reference/source-guides/implementation-01.md) | E3 — Digital Float Ledger core | section-level |

## Completion and review

Complete the [contract worksheet](../../../templates/CONTRACT-WORKSHEET.md) for exact schema/API/permission/error/event/state identifiers. Map relevant [source units](../../../registers/SOURCE-UNITS.csv) to implementation and tests. Use [the evidence record](../../../templates/WORK-PACKAGE-EVIDENCE.md) and [artifact-specific DoD](../../../governance/DELIVERY-CONTRACT.md). No unchecked requirement, unrun scenario or unresolved activation gate becomes complete through this document.
