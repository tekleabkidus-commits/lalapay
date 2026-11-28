# Financial implementation contract

## Owner reading

Read [backend/04](../reference/baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md), [backend/11](../reference/baseline-2.1.0/docs-engineering/backend/11-MONEY-SCALE-AND-ROUNDING.md), [database/03](../reference/baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md), [qa/05](../reference/baseline-2.1.0/docs-engineering/qa/05-FINANCIAL-INVARIANT-TESTS.md), [qa/06](../reference/baseline-2.1.0/docs-engineering/qa/06-CONCURRENCY-RACE-TESTS.md) and each affected domain. Exact flow, lock, invariant and state definitions remain in those owners.

## Flow specification before implementation

For each operation record: owner module; numbered financial flow or obligation-only owner transaction; tenant credential source; actor/permissions/MFA/dual approval; original resource/version; exact currency/scale; prior and permitted next states; idempotency response identity and permanent effect identity; affected accounts/holds/exposures/obligations; lock/admission sequence; provider phases; audit/outbox; report/limit/risk classification; and recovery at every crash point.

Map all 25 flows in [FINANCIAL-FLOWS.csv](../registers/FINANCIAL-FLOWS.csv). Flows 17/18 have E8 funding consumers, Flow 21 includes the provider-initiated deposit reversal consumer, Flow 23 has all relevant credit/explicit evaluation consumers, and Flow 24 governs withdrawal post-payout exceptions only. Flow 25 is the later two-account transfer/correction extension. Flow allocation does not authorize other modules to append ledger entries: FloatLedger remains the only owner.

## Controls to preserve in every affected operation

- PostgreSQL is the financial authority. Use exact Money/currency operations and exact-scale wire strings; no binary floating-point shortcut.
- Immutable ledger entries, permanent finality/effect references, constraint/grant/trigger protections and full replay preserve history. A cache TTL never removes permanent duplicate protection.
- Tenant context is credential-derived and required across HTTP, workers, scheduler and CLI. Every lock/query/reference is tenant-scoped according to its owner.
- Financial closures follow canonical shared tenant admission, globally ordered operation advisory gates, transaction-row then account/lower-row ordering, including the owner's explicit exceptions. Funding request and float transfer rows occupy the transaction-row position before accounts. Two-account operations acquire both accounts in the documented order before lower locks; never append independent transfer legs.
- Provider calls execute outside retriable database closures through journaled Phase A/B/C machinery. Timeout/response loss is ambiguity until authoritative evidence resolves it; it is not automatic failure.
- Audit/state evidence and outbox changes commit with the owner transition. Realtime/Telegram/notification transport cannot become a financial dependency.
- Current state, resource/assignment/reason version, account eligibility, limits, AVAILABLE, current authority, sealed evidence and policy are rechecked at the execution boundary.
- Reporting/reconciliation/support roles cannot repair financial or obligation source tables. Corrections run through explicitly governed owner workflows.

## Financial vertical-slice proof

The first synthetic staff top-up must record one immutable ledger operation and audit evidence, return the exact balance and reject unauthorized/foreign-tenant activity. Retry after response-cache expiry must retain one permanent effect. Concurrent adjustment/reservation must keep the source invariants. Build this after tenancy and authority foundations; it is a development milestone, not a live-money test.

Deposits add immutable assignment/account/parent/limit snapshots, exact customized confirmed amount, expiry boundaries, reference registry, confirmation/recovery and provider reversal. Withdrawals add capability-specific hold equivalence, assignment/claim/redirect guards, cancellation horizon, frozen review, post-payout exceptions, versioned reasons and player cancellation. Read the complete domain state matrices rather than implementing only this summary.

Funding requests distinguish uploaded proof completion from scan readiness: the exact submission/review/execution gates follow domains/29. Approval does not itself authorize an unguarded ledger append. Transfers require eligible direct hierarchy, policy/limits and feature conditions, atomic equal legs, recipient obligation evaluation and a separately governed full correction. Gross transfer volume is not new tenant funding or revenue.

Debt write-off marks the eligible full obligation WRITTEN_OFF, with no ledger posting, float change or automatic unfreeze. If AVAILABLE can recover it, explicit recovery evaluation takes precedence over forgiveness. Later external recovery needs separate policy/consent/evidence and does not reopen the obligation; disputes preserve receipt history and change only its verification projection. Partial recovery and unapproved dispute replacement remain disabled.

## 2.1 writer and capture contract

Every report-affecting writer participates before financial locks and uses the admitted event-time contract. Inventory payment finality, post-terminal observations, obligations, funding/transfers, debt receipt/dispute, settings/history and any new writer affecting report facts. Missing writer coverage prevents completeness claims.

Capture is the full authenticated lineage/day, tenant-control/day or normalized feed scope under shared-writer/exclusive-closer admission, drain and a fresh primary snapshot. Tenant safe_through is not scoped materialization evidence. Preserve original finality days for eligible old-day changes; include the exact lower/upper cutoff semantics from domains/20. Persist all canonical rows/control inputs and atomic checkpoint evidence before gate release; canonicalization/hash/download work follows outside it.

Enforce actual complete-scope row/byte ceilings, fair coalescing/cooldown and independently effective cancellation through transaction completion. An estimate/page size/client timeout does not prove capture completeness, bounded hold or rollback. Uncertain commit is resolved by stable capture ID on the primary; unproven release suspends capture attempts and escalates. Oversize or incomplete daily work stays CLOSING, and prior FINAL remains available during corrections.

No timestamp-only delta, live outside-gate backfill, partial day FINAL or elapsed grace budget substitutes for the documented proof. Per-tier capacity remains disabled/unqualified until the largest supported complete scopes satisfy financial and capture budgets together under actual load. Old issued revisions remain immutable and replacements are consumed by replacement, not additive double counting.

## Required evidence

Every affected operation contributes positive/negative state tests, tenant/authorization/replay tests, exact-money and database constraint tests, race schedules and crash/recovery proof. Include invariant replay and mismatch detectors, source/report classification, metrics and runbook updates. Use all applicable named races, including R54–R58. Source fixture/hash success is documentation evidence only.
