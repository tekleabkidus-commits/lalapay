# SUP-006 — Bounded E0 source decisions

Decision date: 9 September 2026 local. Request: S1B-ESC-001; supporting reports S1B-SRC-001 and S1B-SRC-002. Authority: the user's delegated engineering supervision within frozen source release 2.1.0. Outcome: approved E0 implementation direction with explicit integration/activation gates; no stage acceptance or frozen-source amendment.

The supervisor reviewed S1B's source reports and commissioned an independent read-only cross-check. That cross-check confirmed all 17 manifest entries against saved copies, frozen originals and the current documentation. This is source verification, not application test evidence.

## Queue configuration

Use backend/05's six canonical classes: financial-recovery, fanout, notifications, telegram, reports, maintenance. Backend/05 lines 55–61 name these; infrastructure/06 lines 13 and 20 delegate naming and require independent pools. Serialize the source's queue notation explicitly; do not let notation ambiguity create a second catalog. Implement timeout inequality validation with margins as required by infrastructure/06 line 35.

Keep publishers/workers and deployment activation disabled until reviewed workload allocation, isolated process pools, reserved financial/DB capacity, timeout/deployment tests and applicable load evidence exist. Infrastructure/06's unmatched financial/webhooks/reports-exports names and two-financial-pool budget do not establish financial=fanout or another guessed equivalence. A may prepare a source-consistent derived allocation proposal and submit it for independent review; no allocation is accepted by this decision. This narrow gate does not block independent E0 health, module or configuration work.

Gate SUP-G001: workload/pool/reserved-capacity reconciliation and actual activation evidence. Owners: E0 infrastructure and E5 workers; later deployment acceptance must consume the evidence.

## Module relationships and financial invariants

Retain direct-deny imports/calls from ProviderReversals to Deposits, Withdrawals and Fraud. The normative dependency map lines 55–56 prohibits these edges while its line 98 addendum names relationships and preserves the original rules. Treat those relationships as events/capabilities for current architecture direction. Add explicit negative architecture fixtures; do not hide a forbidden dependency through DTO imports, service locators, generic Shared contracts or adapter wrappers.

The later integration design must preserve owner handlers, exact CAS/state dispositions, event payload/replay/finality checks and no automatic ledger effect. Deposit/manual resolution and full ledger re-credit in Flow21 remain in one transaction with dual approval; no asynchronous split of that financial commit is authorized. Withdrawal reversals must retain every domains/25 state-table disposition. Backend/01's outbox discipline does not waive transaction atomicity.

Gate SUP-G002: independently reviewed ProviderReversals integration design plus actual financial/state/event/race evidence. Primary implementation owner E6.07, with E8.02 manual credit, withdrawal/risk consumers and affected UI owners included in the integration review. Keep this separate from passing E0 import checks.

## Canonical scaffold and Support Lookup

Use the 30 backend/01 module rows plus the six explicit backend/02 additions: 36 modules. Do not double-count AgentDebtWriteOffs or FloatTransfers. Support Lookup remains mandatory under domains/22 and E14 despite its inventory/placement inconsistency. Its tenant-scoped search, permission-sensitive timeline/reveals and append-only notes cannot be dropped.

Gate SUP-G003: reconcile Support Lookup's owning module placement before E14.07 implementation and U14.10 integration. The current decision does not silently add or remove a module or declare all inventories consistent.

## Closure checks

Keep direct-import checking separate from financial transaction purity. Do not turn the older literal invocation whitelist into a rule that pushes required authority/limit/capacity guards outside governing locks/transactions or breaks owner-required atomicity. Sanctioned owner APIs remain subject to the dependency graph. External HTTP, Redis and notification delivery inside financial closures, foreign Eloquent writes and hidden upward dependencies remain prohibited.

## Required implementation and review records

S1A records this decision and each affected substage in its execution/history and source-gap records; implement only the approved direction and send an immutable checkpoint to S1B. S1B verifies actual positive/negative architecture and configuration checks, financial guard placement where applicable, and the continued visibility of SUP-G001–003. No application test has passed by virtue of this decision. Frozen source bytes and unresolved wording contradictions remain preserved.
