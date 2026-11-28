# Source guide — backend/04

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md](../baseline-2.1.0/docs-engineering/backend/04-FINANCIAL-TRANSACTION-PATTERNS.md). SHA-256: `4bae4a8805bbeec312345726326aff4b311871eee84b729003ed5c04b79becdb`.

Primary planning allocation: [E3](../../engineering/E03/README.md). Consuming work packages: [E2.05](../../engineering/E02/E2.05/README.md), [E3.03](../../engineering/E03/E3.03/README.md), [E3.04](../../engineering/E03/E3.04/README.md), [E3.05](../../engineering/E03/E3.05/README.md), [E3.06](../../engineering/E03/E3.06/README.md), [E3.07](../../engineering/E03/E3.07/README.md), [E3.08](../../engineering/E03/E3.08/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E4.02](../../engineering/E04/E4.02/README.md), [E4.03](../../engineering/E04/E4.03/README.md), [E5.02](../../engineering/E05/E5.02/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E5.05](../../engineering/E05/E5.05/README.md), [E6.01](../../engineering/E06/E6.01/README.md), [E6.02](../../engineering/E06/E6.02/README.md), [E6.04](../../engineering/E06/E6.04/README.md), [E6.05](../../engineering/E06/E6.05/README.md), [E6.06](../../engineering/E06/E6.06/README.md), [E6.07](../../engineering/E06/E6.07/README.md), [E6.08](../../engineering/E06/E6.08/README.md), [E7.01](../../engineering/E07/E7.01/README.md), [E7.02](../../engineering/E07/E7.02/README.md), [E7.04](../../engineering/E07/E7.04/README.md), [E7.05](../../engineering/E07/E7.05/README.md), [E7.06](../../engineering/E07/E7.06/README.md), [E7.07](../../engineering/E07/E7.07/README.md), [E7.08](../../engineering/E07/E7.08/README.md), [E7.09](../../engineering/E07/E7.09/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E8.08](../../engineering/E08/E8.08/README.md), [E10.03](../../engineering/E10/E10.03/README.md), [E10.05](../../engineering/E10/E10.05/README.md), [E13.04](../../engineering/E13/E13.04/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E14.02](../../engineering/E14/E14.02/README.md), [E16.03](../../engineering/E16/E16.03/README.md), [E17.02](../../engineering/E17/E17.02/README.md), [E7.10](../../engineering/E07/E7.10/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [E4.06](../../engineering/E04/E4.06/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E2.06](../../engineering/E02/E2.06/README.md), [E0.05](../../engineering/E00/E0.05/README.md), [E15.02](../../engineering/E15/E15.02/README.md), [E16.01](../../engineering/E16/E16.01/README.md), [E3.02](../../engineering/E03/E3.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC020-S001: Document preamble and metadata](#src020-s001)
- [SRC020-S002: BACKEND 04 — FINANCIAL TRANSACTION PATTERNS](#src020-s002)
- [SRC020-S003: Normative money-mutation architecture for all modules](#src020-s003)
- [SRC020-S004: 1. Purpose](#src020-s004)
- [SRC020-S005: 2. Scope](#src020-s005)
- [SRC020-S006: 3. Non-goals](#src020-s006)
- [SRC020-S007: 4. The canonical financial transaction pattern](#src020-s007)
- [SRC020-S008: 4.1 Recovery machinery (shared by all Phase-B ambiguity)](#src020-s008)
- [SRC020-S009: 5. Canonical financial lock order](#src020-s009)
- [SRC020-S010: 6. AVAILABLE float — formula and closed check list](#src020-s010)
- [SRC020-S011: THE 25 FLOWS](#src020-s011)
- [SRC020-S012: Flow 1 — Deposit routing (assignment + routing exposure)](#src020-s012)
- [SRC020-S013: Flow 2 — Exact deposit confirm](#src020-s013)
- [SRC020-S014: Flow 3 — Downward customized deposit](#src020-s014)
- [SRC020-S015: Flow 4 — Upward customized deposit](#src020-s015)
- [SRC020-S016: Flow 5 — Manual Deposit](#src020-s016)
- [SRC020-S017: Flow 6 — Payment Not Found](#src020-s017)
- [SRC020-S018: Flow 7 — Withdrawal request + provider hold](#src020-s018)
- [SRC020-S019: Flow 8 — Withdrawal assignment](#src020-s019)
- [SRC020-S020: Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason)](#src020-s020)
- [SRC020-S021: Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED)](#src020-s021)
- [SRC020-S022: Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED)](#src020-s022)
- [SRC020-S023: Flow 12 — Withdrawal provider finalization](#src020-s023)
- [SRC020-S024: Flow 13 — FROZEN_FOR_REVIEW entry](#src020-s024)
- [SRC020-S025: Flow 14 — VERIFIED PAID exit](#src020-s025)
- [SRC020-S026: Flow 15 — VERIFIED UNPAID → REDIRECT exit](#src020-s026)
- [SRC020-S027: Flow 16 — VERIFIED UNPAID → CANCEL exit](#src020-s027)
- [SRC020-S028: Flow 17 — ADMIN_TOPUP](#src020-s028)
- [SRC020-S029: Flow 18 — ADMIN_DEDUCTION](#src020-s029)
- [SRC020-S030: Flow 19 — COMMISSION_CREDIT](#src020-s030)
- [SRC020-S031: Flow 20 — ADJUSTMENT (credit / debit)](#src020-s031)
- [SRC020-S032: Flow 21 — REVERSAL (immediate, balance-sufficient)](#src020-s032)
- [SRC020-S033: Flow 22 — PendingReversal creation](#src020-s033)
- [SRC020-S034: Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery)](#src020-s034)
- [SRC020-S035: 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction](#src020-s035)
- [SRC020-S036: 30. Cross-cutting guard tables](#src020-s036)
- [SRC020-S037: 30.1 CAS predicates (complete set used above)](#src020-s037)
- [SRC020-S038: 30.2 Which flows touch which uniqueness backstops](#src020-s038)
- [SRC020-S039: 30.3 Crash-point matrix (generalized)](#src020-s039)
- [SRC020-S040: 31. Authorization](#src020-s040)
- [SRC020-S041: 32. Audit & observability](#src020-s041)
- [SRC020-S042: 33. Tests (binding acceptance criteria)](#src020-s042)
- [SRC020-S043: 34. Open decisions touching this document](#src020-s043)
- [SRC020-S044: 35. Dependencies](#src020-s044)
- [SRC020-S045: 36. Implementation notes](#src020-s045)
- [SRC020-S046: 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path)](#src020-s046)

<a id="src020-s001"></a>

## SRC020-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: backend/04
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src020-s002"></a>

## SRC020-S002 — BACKEND 04 — FINANCIAL TRANSACTION PATTERNS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# BACKEND 04 — FINANCIAL TRANSACTION PATTERNS

---

<a id="src020-s003"></a>

## SRC020-S003 — Normative money-mutation architecture for all modules

Original source lines 11–18. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Normative money-mutation architecture for all modules

**Classification:** NORMATIVE. This document is the single normative owner of: the canonical financial transaction pattern (§4), the canonical lock order (§5), the AVAILABLE-float validation rule and its closed check list (§6), and the 25 money-mutation flows (Flows 1–23, §29A Flow 24, §29B Flow 25). Every other document cross-references this file and must not restate these rules in different words.
**Source requirements:** Spec §8.5, §12.3–12.10, §13.1, §15.4, §16, §29.4, §29.12, §29.14, §30.1–30.4, §30.9, §33, §38.2–38.5, §46.
**Audience:** every backend engineer before writing any code that can create, move, hold, release, or reverse money.

---


---

<a id="src020-s004"></a>

## SRC020-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define exactly how money is mutated in this platform: which PostgreSQL transaction wraps what, which rows are locked in which order, which guards protect each transition, where provider calls sit relative to database commits, what is written to the outbox, how idempotency is enforced, where each flow can crash, and how each crash is recovered without creating, destroying, or duplicating value.


---

<a id="src020-s005"></a>

## SRC020-S005 — 2. Scope

Original source lines 23–26. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope

All 25 flows that touch the agent float ledger, routing exposure, hard holds, the external-reference registry, PendingReversals, transfers, or provider financial operations. Both HTTP-initiated and worker-initiated executions. Obligation-only write-off and external-receipt recording (`domains/30`) share the gate and account-lock discipline but create no additional money-mutation flow.


---

<a id="src020-s006"></a>

## SRC020-S006 — 3. Non-goals

Original source lines 27–33. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Non-goals

- Physical schema/DDL (→ `database/02`, `database/03`; they implement the constraints this document requires).
- Business semantics of states (→ the owning `/domains` documents).
- Provider adapter internals (→ `domains/19-PROVIDER-INTEGRATIONS.md`).
- Queue transport configuration (→ `backend/05`, `infrastructure/06`).


---

<a id="src020-s007"></a>

## SRC020-S007 — 4. The canonical financial transaction pattern

Original source lines 34–85. Mapping: section-level. Review queue: E3.03, E5.03, E14.02. Basis: The three-phase pattern requires pure-DB financial closures, persisted provider intent and complete report-admission guards.

## 4. The canonical financial transaction pattern

*Source requirement: Spec §29.12, §29.4, §30.2–30.4.*

Every financial mutation is built from at most three phases. Phase names are used throughout the flow catalog, including §§29A–29B.

```text
PHASE A — INTENT COMMIT (pure-DB transaction)
  DB::transaction(fn):
    1. Acquire tenant report-admission gate, then load + lock rows in canonical order (§5)
    2. Evaluate ALL guards (CAS predicates, AVAILABLE check, registry insert,
       limits, permissions already authorized upstream)
    3. Write: transaction-state change, exposure/hold rows, ProviderOperation
       intent (status=PENDING, idempotency key, payload hash), idempotency
       record where applicable, TransactionStateEvent, AuditEvent, Outbox rows
    4. COMMIT
  Nothing outside PostgreSQL happens inside this closure.

PHASE B — PROVIDER CALL (outside any DB transaction)
  Execute the provider operation with the idempotency key persisted in Phase A.
  Outcomes: SUCCESS | DEFINITIVE_FAILURE | AMBIGUOUS (timeout/lost response/5xx
  without definitive semantics). Timeout is AMBIGUOUS, never FAILED.

PHASE C — FINALITY COMMIT (pure-DB transaction)
  DB::transaction(fn):
    1. Reacquire tenant report-admission gate and re-lock rows in canonical order
    2. Re-evaluate CAS guards (state may have been resolved by a callback or a
       recovery worker in the meantime — this closure must be a harmless no-op
       if finality was already recorded)
    3. On SUCCESS: convert hold → exactly one ledger entry (unique constraint
       (transaction_reference, entry_type) is the last line of defense), set
       terminal/confirmed state, record provider finality reference, mark
       ProviderOperation SUCCESS, write state event + audit + outbox
    4. On DEFINITIVE_FAILURE: release hold, set failure state, mark
       ProviderOperation FAILED, write events
    5. On AMBIGUOUS: leave hold intact, keep/enter recovery state, mark
       ProviderOperation AMBIGUOUS, schedule recovery
    6. COMMIT
```

Hard rules:

1. **Pure-DB closures only.** Inside any `DB::transaction()` that touches financial rows: no provider HTTP, no Telegram, no webhooks, no mail, no ordinary `dispatch()`, no queued listener side effects, no external cache dependence. The **outbox row is the only permitted asynchronous trigger**. Non-financial queued work dispatched near a financial transaction uses after-commit semantics.
2. **Deadlock retry safety.** Laravel's `DB::transaction($fn, $attempts)` deadlock retry is permitted **only** because closures are pure-DB. A retried closure re-executes guards and inserts against the same stable idempotency/ProviderOperation identities; it can never re-fire a provider call because provider calls do not exist inside closures.
3. **`lockForUpdate()` only inside an open transaction.** A raw locking read outside a transaction is prohibited (lock releases immediately; it guards nothing).
4. **Single-writer finality.** Phase C may be executed by the original request thread, a provider callback handler, or a recovery worker — whichever arrives first. All three run the identical CAS-guarded closure; the unique ledger constraint plus the state guard guarantee at most one wins and the others no-op.
5. **PostgreSQL is the only financial authority.** Redis, queue state, realtime events, browser state never establish financial truth (Spec §29.4–29.5, §11A.3).
6. **Bounded waits and honest completeness.** Financial DB connections use bounded lock, statement, and idle timeouts (`database/01`). Per-statement/idle limits do not bound total transaction lifetime; a multi-statement transaction can exceed G while each statement is short. G is an operational target, not proof that yesterday is complete. The shared/exclusive report-admission gate in §5 is the correctness mechanism. A timeout aborts the pure-DB closure; retry reacquires gates/locks, rechecks guards and samples a fresh admitted event time. A failed closer stays CLOSING and alerts; it never assumes unseen transactions have finished. Closer acquisition, exclusive hold and aggregate retry pressure follow `domains/20 §2.9.4` and the proposed measured budgets in `infrastructure/12 §11`. A cancellation deadline is a target, not an assumed whole-transaction bound; cancellation/release failure disables further captures for the tenant and raises an incident, without weakening financial writer guards.
7. **Money types.** Fixed-precision decimals in PostgreSQL; decimal-safe value objects in PHP; decimal strings + currency on every wire contract (Spec §30.10). `float`/`parseFloat` never perform financial arithmetic.
8. **Admitted report time.** Every ledger, terminal-state, provider-finality/resource-version, obligation-resolution and transfer writer takes the shared tenant report-admission transaction advisory gate before every other lock. After admission and relevant row locks, sample one event time as `greatest(clock_timestamp(), checkpoint.safe_through)` (checkpoint protocol: `domains/20 §2.9`, `database/01`). Use that admitted time consistently for the commit's ledger/finality/report events, rather than transaction-start `now()` or a historical provider occurrence time. Preserve provider occurrence time separately as evidence. A report closer takes the exclusive gate, drains earlier writers, captures canonical content from a fresh READ COMMITTED snapshot and persists its checkpoint/capture in one transaction before release. No prepared financial transactions or writer bypass of this protocol is permitted. Migration/recovery/import paths must participate; otherwise final publication stays disabled. Statement content/revisions are immutable artifacts, not fresh projections of stored row IDs.
9. **Scoped capture is not a writer-history delta.** `domains/20 §2.9.4` limits each closer to one complete bounded lineage/day, tenant control/day or normalized feed scope. The checkpoint proves visibility strictly before H and floors later admitted events; it is not materialized coverage of other scopes. Post-terminal changes to included canonical fields still enqueue source-version correction requests in their guarded writer transaction, even though original `finalized_at` is unchanged. Replacements capture the eligible historical row's full current canonical contents, not only new finality events. For an append-only auxiliary scan the interval between horizons is `[previous_safe_through,H)`, never `(previous_safe_through,H]`; this observation does not authorize a delta-only statement algorithm or omission of mutable control facts. Capture work above its row/byte/deadline policy cannot advance a checkpoint from partial work or publish FINAL. Final canonicalization and artifact assembly remain outside financial locks.


---

<a id="src020-s008"></a>

## SRC020-S008 — 4.1 Recovery machinery (shared by all Phase-B ambiguity)

Original source lines 86–106. Mapping: section-level. Review queue: E5.05. Basis: Ambiguous operations follow status lookup, same-key retry and escalation with stale IN_FLIGHT recovery.

### 4.1 Recovery machinery (shared by all Phase-B ambiguity)

*Source: Spec §30.3, §26.7.*

A persistent `ProviderOperation` row in `AMBIGUOUS` drives recovery, preference order:

```text
1. getTransactionStatus() by our reference
     - visibility ACCEPTED_AND_COMPLETED: NOT_FOUND proves non-execution
       → treat as DEFINITIVE_FAILURE
     - visibility COMPLETED_ONLY: NOT_FOUND proves nothing → stay AMBIGUOUS
2. Safe retry with the SAME idempotency key (only if provider idempotency is
   native or certified-emulated)
3. Circuit-break + alert after policy budget
4. RECOVERY_PENDING + staff runbook (operations/04, /05) if ambiguity persists
```

Recovery workers execute Phase C with the resolved outcome. They are idempotent by construction (rule 4 above).

**Stale IN_FLIGHT rule (audit P1-001/INV-018, owner statement):** the recovery scan treats `IN_FLIGHT` journal rows older than `class_timeout + margin` as crashed-mid-B and CAS-transitions them `IN_FLIGHT → AMBIGUOUS`, after which the normal ladder applies. `ix_provop_recovery` includes IN_FLIGHT for this scan.


---

<a id="src020-s009"></a>

## SRC020-S009 — 5. Canonical financial lock order

Original source lines 107–132. Mapping: section-level. Review queue: E3.03, E3.09. Basis: The ordered gate and lock hierarchy includes multi-account transfers and account-subordinate obligation workflows.

## 5. Canonical financial lock order

*Source requirement: Spec §29.14. Normative — every flow in the catalog lists its locks as a subsequence of this order; any new flow must too.*

```text
0. Tenant report-admission advisory gate (shared writer / exclusive closer)
0a. Operation advisory gates (player/staff/proof/hierarchy, globally ordered)
1. Transaction row            (DepositRequest | ManualDeposit | WithdrawalRequest |
                              funding request | float transfer); if >1, ascending ID
2. All required AgentFloatAccount rows, ascending account primary-key order
2a. Agent lifecycle rows, ascending agent ID, when required by the flow
3. RoutingExposure / FloatHold rows belonging to this transaction
4. ExternalTransactionRefRegistry insertion (uniqueness via unique constraint —
   an INSERT, not a lock wait)
5. FloatLedgerEntry append
6. Outbox / TransactionStateEvent / AuditEvent inserts
```

Rules:

- **Never** acquire `AgentFloatAccount` before the transaction row. (One systematic exception exists and is documented in Flow 23: PendingReversal evaluation runs *inside* an already-account-locked credit posting and touches no second transaction row, so it cannot invert the order.)
- Pure exposure/hold **release** may use conservative release semantics without the account lock **only** where the implementation proves it cannot create an unsafe availability result: releasing exposure/holds strictly *increases* AVAILABLE, so a concurrent AVAILABLE check that misses the release is merely conservative (may reject, never over-grant). Any release combined with a debit in the same closure MUST take the account lock.
- Flow 25 is the deliberate multi-account extension: identify the full account set first and lock it in ascending primary-key order at position 2, independent of source/destination direction. Never take a second account after writing a ledger entry or locking obligations; single-account flows must not subsequently reach another account. Lifecycle writers needing an account acquire accounts before agent rows, never agent then account. Reparenting and Flow 25 share the hierarchy advisory gate at 0a; no operation acquires it after account locks. Within 0a, the lock-key registry in `database/01` defines one deterministic class/key ordering; all callers use that registry, not local ordering.
- PendingReversal evaluation locks the already-locked account's obligation rows in `(created_at,id)` order. The write-off path uses account → obligation → case → approval; external-recovery recording adds its recovery row after the case. These are account-subordinate workflow locks and may not lead back to a transaction row or another account. Case/approval-only UI writes acquire no financial lock afterward. Flow 23's credit-first ledger append remains the explicit account-serialized exception; the account mutex guarantees no competing obligation writer can interleave.
- Deposit routing (Flow 1) has no pre-existing transaction row for the chosen agent to lock first; it creates the assignment while holding the account lock — treated as position 2 entry with position 1 vacuously satisfied by the freshly inserted/updated request row locked by its own INSERT/UPDATE.


---

<a id="src020-s010"></a>

## SRC020-S010 — 6. AVAILABLE float — formula and closed check list

Original source lines 133–156. Mapping: section-level. Review queue: E3.04. Basis: The formula and closed debit-direction checklist define account-locked AVAILABLE validation.

## 6. AVAILABLE float — formula and closed check list

*Source requirement: Spec §12.3, §38.5, §46.2. Normative owner of the closed list.*

```text
AVAILABLE = ledger_balance
          − Σ active routing exposure
          − Σ active hard holds
```

Validated **inside the account-locked transaction that creates the debit-direction effect**, never from a cached/read-replica value. The closed list of operations that MUST run this check:

1. Deposit routing-exposure creation (Flow 1)
2. Deposit hard-hold creation or upward adjustment (Flows 2, 4)
3. Manual Deposit hard-hold creation (Flow 5)
4. `ADMIN_DEDUCTION` (Flow 18)
5. Debit-direction `ADJUSTMENT` (Flow 20)
6. Debit-direction `REVERSAL` posting (Flows 21, 23)
7. `TRANSFER_OUT`, including the full staff correction countertransfer (Flow 25; `domains/31`)

Adding any new float-debit operation requires explicitly amending this list here first (and Spec §38.5). Invariants: AVAILABLE never negative; ledger balance never negative; pending withdrawals never increase AVAILABLE (Spec §46.2).

---


---

<a id="src020-s011"></a>

## SRC020-S011 — THE 25 FLOWS

Original source lines 157–175. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# THE 25 FLOWS

Presentation format per flow:

```text
Trigger / actor / permission
LOCKS      (subsequence of §5)
GUARDS     (CAS predicates + validations)
WRITES     (Phase A / Phase C)
PROVIDER   (Phase B, if any)
OUTBOX     (events emitted)
IDEMPOTENCY
CRASH POINTS → RECOVERY
```

Pseudocode is Laravel-style and intentionally schematic; exact class names live in `backend/02`/`backend/03`.

---


---

<a id="src020-s012"></a>

## SRC020-S012 — Flow 1 — Deposit routing (assignment + routing exposure)

Original source lines 176–214. Mapping: section-level. Review queue: E6.02, E10.03. Basis: Deposit assignment and routing exposure commit together after fresh in-lock eligibility checks.

## Flow 1 — Deposit routing (assignment + routing exposure)

*Spec §12.2–12.4, §17.2.* Trigger: routing engine selects a candidate for a player deposit request. Actor: system.

**Single phase (Phase A only — no provider call).**

```php
// candidate list computed OUTSIDE the transaction (Redis presence, ranking)
foreach ($candidates as $agent) {
    $ok = DB::transaction(function () use ($request, $agent) {
        $req = DepositRequest::whereKey($request->id)
                ->lockForUpdate()->first();                       // lock 1
        if ($req->status !== 'CREATED') return abort_noop();      // CAS
        $acct = AgentFloatAccount::whereAgent($agent->id)
                ->lockForUpdate()->first();                       // lock 2
        // GUARDS re-checked under lock:
        guard($agent->status === 'ACTIVE');                       // §3.5 lifecycle
        guard(presence_eligible($agent));                         // advisory pre-check;
                                                                  // hard gate re-read
        guard(active_approved_account($agent, $req->method));
        guard(limits_and_capacity_ok($agent, $req));
        guard(available($acct) >= $req->amount);                  // §6 item 1
        // WRITES:
        DepositAssignment::create([...agent, snapshot_id]);        // + account snapshot
        RoutingExposure::create([status=>'ACTIVE', amount=>$req->amount]); // lock 3 (insert)
        $req->update(['status' => 'AGENT_ASSIGNED']);             // → AWAITING_PAYMENT
        stateEvent(); audit(); outbox('deposit.assigned');        // lock 6
        return true;
    });
    if ($ok) break;   // else: next candidate (another tx consumed capacity)
}
if (!$ok) { CAS CREATED → NO_AGENT_AVAILABLE; outbox; }           // Spec §12.12
```

- **Guards:** request CAS `CREATED`; the full eligibility set re-validated *under the account lock* — the Redis-derived candidate list is advisory only.
- **Idempotency:** the request-row CAS makes routing naturally idempotent; a duplicate routing job finds status ≠ CREATED and no-ops.
- **Crash points:** crash before commit → nothing persisted, routing job retries. Crash after commit → assignment exists; expiry timer (snapshotted duration, Spec §12.6) guarantees eventual release. No window creates money.
- **Never:** exposure without assignment, assignment without exposure — same commit.


---

<a id="src020-s013"></a>

## SRC020-S013 — Flow 2 — Exact deposit confirm

Original source lines 215–277. Mapping: section-level. Review queue: E6.04, E6.06. Basis: Exact confirmation converts exposure to a hard hold and shared provider finality also supports on-behalf confirmation.

## Flow 2 — Exact deposit confirm

*Spec §12.10.* Trigger: assigned agent clicks CONFIRM EXACT AMOUNT. Permission: agent role + status per disposition matrix (`domains/02`).

**Phase A:**

```php
DB::transaction(function () {
    $dep  = DepositRequest::lockForUpdate()->find($id);           // lock 1
    guard($dep->status === 'PAYMENT_SUBMITTED');                  // CAS
    guard($dep->assignment->agent_id === $actorAgentId);          // stale/foreign actor
    $acct = AgentFloatAccount::lockForUpdate()->…;                // lock 2
    $exp  = RoutingExposure::of($dep)->lockForUpdate()->…;        // lock 3
    guard($exp->status === 'ACTIVE');
    // exposure(amount X) → hard hold(amount X): net AVAILABLE change = 0,
    // but re-check anyway per §6 item 2 (defense in depth):
    guard(available_after_swap($acct, $exp, $dep->amount) >= 0);
    $exp->update(['status' => 'CONVERTED_TO_HOLD']);
    FloatHold::create([status=>'ACTIVE', amount=>$dep->amount]);
    ProviderOperation::create([type=>'creditPlayer', status=>'PENDING',
        idempotency_key=>$k = stableKey($dep), payload_hash=>h($payload)]);
    $dep->update(['status' => 'PROVIDER_CREDIT_PENDING']);
    stateEvent(); audit(); outbox('deposit.provider_credit_pending');
});
```

**Phase B:** `adapter->creditPlayer(player, amount, key: $k)`.

**Phase C:**

```php
DB::transaction(function () use ($outcome) {
    $dep = DepositRequest::lockForUpdate()->find($id);
    if ($dep->status !== 'PROVIDER_CREDIT_PENDING'
        && $dep->status !== 'RECOVERY_PENDING') return;           // already finalized
    $acct = AgentFloatAccount::lockForUpdate()->…;
    $hold = FloatHold::of($dep)->lockForUpdate()->…;
    switch ($outcome) {
      case SUCCESS:
        $hold->update(['status' => 'CONVERTED']);
        ledgerAppend($acct, 'DEPOSIT_DEBIT', -$dep->amount,
                     ref: $dep->reference, provider_ref: $outcome->ref);
        // UNIQUE (transaction_reference, entry_type) — exactly-once backstop
        $dep->update(['status'=>'CONFIRMED','provider_finality_ref'=>…]);
        break;
      case DEFINITIVE_FAILURE:
        $hold->update(['status' => 'RELEASED']);
        $dep->update(['status' => 'FAILED_PROVIDER']);
        break;
      case AMBIGUOUS:
        $dep->update(['status' => 'RECOVERY_PENDING']);           // hold stays ACTIVE
    }
    providerOpFinalize(); stateEvent(); audit(); outbox(...);
});
```

- **Invariant enforced:** the player is never credited while no committed hold capable of becoming the matching debit exists (Spec §12.10 final rule) — the hold commit strictly precedes the provider call.
- **Crash points:**
  - after Phase A, before Phase B → `ProviderOperation PENDING` with no attempt; recovery worker executes Phase B using the persisted key.
  - during Phase B (response lost) → AMBIGUOUS path; §4.1 machinery. Never blind-resend without the same key.
  - after Phase B success, before Phase C → provider says done, we show pending; recovery status-lookup finds SUCCESS and runs Phase C. Ledger uniqueness prevents doubles if a late callback races the worker.
- **Duplicate clicks / stale tabs:** second request fails the `PAYMENT_SUBMITTED` CAS → `INVALID_STATE_TRANSITION` (409-class), zero effect.


---

<a id="src020-s014"></a>

## SRC020-S014 — Flow 3 — Downward customized deposit

Original source lines 278–294. Mapping: section-level. Review queue: E6.05, E6.06. Basis: Downward customized confirmation releases the difference and posts only the confirmed amount, including on-behalf variants.

## Flow 3 — Downward customized deposit

*Spec §13.1 downward.* Same skeleton as Flow 2 with confirmed `C < requested R`.

Phase-A differences:

```php
guard($C > 0 && $C < $R);
$exp->update(['status' => 'PARTIALLY_CONVERTED']);   // or CONVERTED + delta release row
FloatHold::create(['amount' => $C]);                 // hold = C
// exposure delta (R − C) is RELEASED in the same commit — AVAILABLE increases
DepositCustomizationMetadata::create([type=>'DOWNWARD', requested=>$R,
    confirmed=>$C, difference=>$R-$C, pct=>…]);       // immutable
```

Phase B credits **C**. Phase C posts exactly one `DEPOSIT_DEBIT` of **C**. Customization is an attribute of CONFIRMED, not a distinct terminal state (Spec §33.1). Crash analysis identical to Flow 2; the released delta is safe because release-only effects only increase AVAILABLE.


---

<a id="src020-s015"></a>

## SRC020-S015 — Flow 4 — Upward customized deposit

Original source lines 295–319. Mapping: section-level. Review queue: E6.05, E6.06, E3.08. Basis: Upward customized confirmation requires atomic AVAILABLE and historical delta-cap checks before provider work.

## Flow 4 — Upward customized deposit

*Spec §13.1 upward, §39.9.* Confirmed `C > requested R`; exposure covers only R.

Phase-A differences:

```php
guard($C > $R);
// domains/24 §5: the upward delta must also fit the agent's remaining daily-amount headroom
// for the CONFIRMATION statement's tenant-local day (resolved under this same account lock;
// CAP_EXCEEDED, no provider call, deposit stays actionable; the delta is attributed to that
// day via deposit_customization_metadata.delta_cap_day — domains/24 §4.3, RV-004):
guard(dailyHeadroom($acct, 'deposit_daily_amount', capDay($admittedEventAt)) >= ($C - $R));
// §6 item 2: the ADDITIONAL (C − R) must fit inside AVAILABLE atomically:
guard(available($acct) >= ($C - $R));
$exp->update(['status' => 'CONVERTED_TO_HOLD']);
FloatHold::create(['amount' => $C]);
```

If the guard fails: **CONFIRMATION BLOCKED — no provider call is made, no state change beyond an audit/analytics event; the deposit remains `PAYMENT_SUBMITTED` and actionable** (Spec §13.1: "Provider call not made / Deposit remains actionable"). Response: `INSUFFICIENT_AVAILABLE_FLOAT`, retryable after float changes (or `CAP_EXCEEDED` when the daily headroom guard fails — same posture: no provider call, deposit actionable; the downward delta of Flow 3 is *released* per the `domains/24 §5` table).

Cross-day fixture: original assignment R=2,000 on Monday; confirmation C=2,500 on Tuesday. Monday retains 2,000 and Tuesday consumes only delta 500. Tuesday headroom 600 accepts (100 remains); 400 refuses `CAP_EXCEEDED` before provider intent, hold, call or delta-consumption metadata, leaving PAYMENT_SUBMITTED and the original 2,000 exposure unchanged. Downward C=1,500 releases 500 only from the original Monday assignment day, never creates negative Tuesday use. Definitive provider failure releases base R and upward delta from their respective stored days; ambiguity retains both reservations.

Phases B/C as Flow 2 with amount **C**. Crash points identical.


---

<a id="src020-s016"></a>

## SRC020-S016 — Flow 5 — Manual Deposit

Original source lines 320–347. Mapping: section-level. Review queue: E8.02. Basis: Manual deposit acceptance binds the external registry, hard hold and provider credit to one finality effect.

## Flow 5 — Manual Deposit

*Spec §15.3–15.4, §33.2.* Actor: agent with `manual_deposits.create` + tenant toggle + per-agent allowance. Dangerous permission → MFA re-auth upstream.

**Phase A** (after non-financial validations: feature on, permission, provider player lookup, limits):

```php
DB::transaction(function () {
    $md = ManualDeposit::lockForUpdate()->find($id);              // lock 1
    guard($md->status === 'DRAFT');                               // CAS
    $acct = AgentFloatAccount::lockForUpdate()->…;                // lock 2
    guard(agent_status_permits_manual_deposit($agent));           // matrix: ACTIVE only
    ExternalRef::insertOrFail($tenant, $scope, $md->external_ref);// lock 4 — unique
    guard(available($acct) >= $md->amount);                       // §6 item 3
    FloatHold::create(['amount' => $md->amount]);                 // lock 3 (insert)
    ProviderOperation::create([type=>'creditPlayer', key=>stableKey($md), …]);
    $md->update(['status' => 'PROVIDER_CREDIT_PENDING']);         // via VALIDATED/HARD_HOLD_CREATED
    stateEvent(); audit(); outbox('manual_deposit.pending');
});
```

- Registry insert failure → `EXTERNAL_REFERENCE_ALREADY_USED`, whole transaction rolls back, fraud-analyzed (Spec §12.8).
- Manual deposit competes fairly with pending exposures (Spec §39.10): the AVAILABLE check under the account lock is the mechanism.

**Phase B/C:** exactly Flow 2, with `MANUAL_DEPOSIT_DEBIT` as the single finality entry. Performance exclusion is structural (separate entity/report source — `domains/09`), not a filter.

- **Idempotency:** API-level idempotency key on submission (response cache) + the DRAFT CAS + registry uniqueness + ledger uniqueness. Double-submit at any layer yields one financial effect.


---

<a id="src020-s017"></a>

## SRC020-S017 — Flow 6 — Payment Not Found

Original source lines 348–368. Mapping: section-level. Review queue: E6.04, E6.06. Basis: Payment-not-found releases exposure without ledger or provider credit for assignee and staff actor paths.

## Flow 6 — Payment Not Found

*Spec §14.* Actor: assigned agent (or staff via PNF-on-behalf, one approver, Spec §12.13).

**Single phase (pure DB, no provider call, no ledger entry):**

```php
DB::transaction(function () {
    $dep = DepositRequest::lockForUpdate()->find($id);
    guard($dep->status === 'PAYMENT_SUBMITTED');                  // CAS
    guard(actor_is_assignee_or_pnf_on_behalf());
    $exp = RoutingExposure::of($dep)->lockForUpdate()->…;
    $exp->update(['status' => 'RELEASED']);                       // AVAILABLE increases
    $dep->update(['status' => 'PAYMENT_NOT_FOUND']);
    stateEvent(); audit(reason, evidence?); outbox('deposit.payment_not_found');
});
```

- The submitted external reference remains recorded/auditable in the registry with terminal-failed usage semantics (reuse only under explicit policy, Spec §12.8).
- No agent ledger movement, no player credit (invariant Spec §46.4). Crash-safe: single commit.


---

<a id="src020-s018"></a>

## SRC020-S018 — Flow 7 — Withdrawal request + provider hold

Original source lines 369–383. Mapping: section-level. Review queue: E7.02. Basis: Withdrawal creation journals the provider hold and forbids routing until its success is proven.

## Flow 7 — Withdrawal request + provider hold

*Spec §16.1–16.2, §33.3.* Trigger: player initiates withdrawal in iframe; provider confirms balance.

**Phase A:** create `WithdrawalRequest status=CREATED` → validate + snapshot payout destination (immutable) → `ProviderOperation(type=holdWithdrawal, key, PENDING)` → `status=HOLD_PENDING`; state event/audit/outbox. **No agent rows, no float rows** — withdrawal never touches agent float before finality (Spec §16.4).

**Phase B:** `adapter->holdWithdrawal(...)` (or DEBIT_AND_REFUND-mode debit, adapter-normalized).

**Phase C:** CAS `HOLD_PENDING` →
- SUCCESS → `PLAYER_BALANCE_HELD` (+ provider hold reference), outbox → routing;
- DEFINITIVE_FAILURE → `HOLD_FAILED` (terminal, player-facing error);
- AMBIGUOUS → hold-status recovery; **do not route** until hold is proven. A withdrawal must never reach an agent without a proven provider-side hold.

Crash between A and B → recovery executes B with the stored key. Crash after provider hold succeeded but before C → recovery status-lookup discovers the hold and completes C; if policy later cancels, the normal release path (Flow 10) reconciles — reconciliation (§40 doc) verifies exactly one hold per non-terminal withdrawal.


---

<a id="src020-s019"></a>

## SRC020-S019 — Flow 8 — Withdrawal assignment

Original source lines 384–392. Mapping: section-level. Review queue: E7.04, E10.03, E3.08. Basis: Withdrawal assignment applies fresh eligibility and account-serialized caps without reserving agent float.

## Flow 8 — Withdrawal assignment

*Spec §16.4, §17.3.* Same shape as Flow 1 but **no float math; the account lock is held for cap serialization when agent-level caps are configured** (`domains/24 §6`):

- Locks: WithdrawalRequest (1); AgentFloatAccount (2) **only** when any agent-level daily/live cap (`withdrawal_daily_amount`, `daily_transaction_count`, `max_concurrent_requests`) resolves to a value for the candidate — the lock serializes the cap arithmetic and nothing else: nothing float-related is checked or reserved (Spec §16.4: no reserve/deduct before payment). The same applies to the new assignee in Flow 9.
- Guards: CAS `PLAYER_BALANCE_HELD` (initial) — eligibility set (ACTIVE lifecycle, presence, method, limits, capacity, rank, `emergency_stopped` — `domains/12 §4`) evaluated; daily/live caps consumed per the `domains/24 §5` table and **the new assignment row stores its own `cap_day` resolved from admitted event time sampled after gate/account locks, not request creation or transaction-start now()** (each redirect assignment likewise — `domains/24 §4.3` RV-004).
- Writes: `WithdrawalAssignmentHistory` row, `assignment_version = 1`, status → `AGENT_ASSIGNED`; state event/audit/outbox (Telegram + realtime fan-out from outbox).
- Idempotency: request-row CAS. Crash-safe single commit.


---

<a id="src020-s020"></a>

## SRC020-S020 — Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason)

Original source lines 393–427. Mapping: section-level. Review queue: E7.04, E7.08, E3.08. Basis: Redirect preserves the hold, excludes all prior assignees and accounts for historical caps, including the verified-unpaid exit variant.

## Flow 9 — Withdrawal redirect (REDIRECT-type reason or system reason)

*Spec §16.9, §16.19, §17.7.* Actor: assigned agent selecting a REDIRECT-configured reason, or system (`AGENT_UNAVAILABLE_SYSTEM`), or staff VERIFIED-UNPAID exit (Flow 15).

**Single phase:**

```php
DB::transaction(function () {
    $w = WithdrawalRequest::lockForUpdate()->find($id);           // lock 1
    guard(in_array($w->status, ['AGENT_ASSIGNED','PROCESSING'])); // never PAYOUT_CLAIMED
    guard($w->status !== 'FROZEN_FOR_REVIEW');                    // only via Flow 15
    guard($submitted->assignment_version === $w->assignment_version); // stale actor
    $r = validateReasonVersion($reasonId, $reasonVersion);        // 409 on mismatch
    guard($r->action === 'REDIRECT');
    if ($w->status === 'PROCESSING') requireUnpaidConfirmation(); // §16.16 guard, snapshot
    WithdrawalReasonSnapshot::create([code,version,label,category,action,impact,
        agent_confirmed_unpaid?]);                                // immutable
    $w->assignment_version++;
    revokeCurrentAssignment(); addToExcludedAssignees($w);
    $next = pickEligibleAgentExcluding($w->all_prior_assignees);  // pairwise distinct
    if (!$next || $w->redirect_count >= $w->max_reassignments) {
        // ROUTING_EXHAUSTED → final cancel path (Flow 10) inside same decision:
        return beginCancel($w, systemReason('ROUTING_EXHAUSTED'));
    }
    WithdrawalAssignmentHistory::create([$next, version=>$w->assignment_version]);
    $w->update(['status' => 'AGENT_ASSIGNED']);                   // provider hold untouched
    stateEvent(); audit(); outbox('withdrawal.redirected');
});
```

- Cap-aware redirect enters through report admission and locks the full required prior/new account set in ascending IDs before cap arithmetic. Release the old assignment amount against its stored cap_day; consume the new assignment against the new admitted event day. Retain both agents’ assignment counts on their respective original days. No release is charged against today merely because redirect happens today (`domains/24`).
- Provider hold, payout destination, internal reference all remain unchanged (Spec §16.9).
- Exhaustion/no-candidate converts to system cancellation `ROUTING_EXHAUSTED` (Spec §16.10, §16.19) — enters Flow 10's provider-release pipeline; it must never bounce back to a prior assignee.
- Crash-safe: single commit; stale old-version agent actions are rejected forever after by the version guard.


---

<a id="src020-s021"></a>

## SRC020-S021 — Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED)

Original source lines 428–458. Mapping: section-level. Review queue: E7.05, E7.10, E15.03. Basis: Cancellation includes player, horizon, revocation and emergency actor paths with proven provider release before finality.

## Flow 10 — Withdrawal CANCEL (CANCEL-type reason, before PAYOUT_CLAIMED)

*Spec §16.8, §16.13, §33.3.*

**Phase A:**

```php
DB::transaction(function () {
    $w = WithdrawalRequest::lockForUpdate()->find($id);
    guard(in_array($w->status, ['AGENT_ASSIGNED','PROCESSING']));
    guard(version + reason-version handshake as Flow 9);
    guard($r->action === 'CANCEL');
    if ($w->status === 'PROCESSING') requireUnpaidConfirmation(); // §16.16
    WithdrawalReasonSnapshot::create([...]);
    ProviderOperation::create([type=>'releaseWithdrawal' /* or refund */, key, PENDING]);
    $w->update(['status' => 'CANCEL_PENDING']);
    stateEvent(); audit(); outbox('withdrawal.cancel_pending');
});
```

**Actor-path variants (same flow, no new flow — CHG-0005):** (a) **player** via feature `player_withdrawal_cancel` (`domains/27`) — Phase A predicate `status IN ('PLAYER_BALANCE_HELD','AGENT_ASSIGNED')`, no `assignment_version`/reason-version handshake (protected system reason `PLAYER_CANCELLED_SYSTEM`, `domains/11 §7`), actor bound to the creating checkout session, assignment (if any) revoked with `revoke_cause = PLAYER_CANCELLED`; (b) **system** for hold-horizon (`HOLD_HORIZON_SYSTEM`, `domains/10 §12A`), emergency mass-cancel policy (`domains/23 §3`), and provider hold revocation (`PROVIDER_HOLD_REVOKED_SYSTEM`, `domains/25 §5`) — same predicate; for the revocation case Phase B is **skipped** because the authenticated revocation event is the release-finality artifact (`domains/19 §6.1` stronger-artifact rule) and Phase C records the event ref as `provider_finality_ref`, landing `CANCELLED` in the same recovery step. Nothing in these variants weakens the §16.16 guard: `PROCESSING` is reachable only by the agent/staff path above.

**Phase B:** release (RESERVE_CONFIRM_RELEASE) or refund (DEBIT_AND_REFUND — requires refund idempotency or refund status lookup; otherwise cancellation is unavailable for that adapter, Spec §26.9).

**Phase C:** CAS `CANCEL_PENDING`/`PROVIDER_RELEASE_PENDING` →
- SUCCESS → `CANCELLED` (terminal). Agent float untouched. Player hold restored **before** terminal state (Spec §16.13).
- AMBIGUOUS → stay `PROVIDER_RELEASE_PENDING`, recovery machinery; never mark CANCELLED without proven release/refund finality.
- Reconciliation later proves exactly one successful release/refund per cancelled withdrawal (Spec §34.3, §26.9).

Crash points mirror Flow 2's B/C analysis with "release" in place of "credit".


---

<a id="src020-s022"></a>

## SRC020-S022 — Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED)

Original source lines 459–478. Mapping: section-level. Review queue: E7.06. Basis: Payout claim permanently registers the payout reference and creates provider-confirm intent while prohibiting normal cancellation.

## Flow 11 — Withdrawal payout claim (PAYOUT_CLAIMED)

*Spec §16.5–16.6.* Actor: assigned agent entering the mandatory payout transaction reference.

**Single phase (pure DB — provider finalization is Flow 12):**

```php
DB::transaction(function () {
    $w = WithdrawalRequest::lockForUpdate()->find($id);           // lock 1
    guard($w->status === 'PROCESSING');                           // CAS
    guard($submitted->assignment_version === $w->assignment_version);
    ExternalRef::insertOrFail($tenant, $scope, $payoutRef);       // lock 4 — shared registry
    ProviderOperation::create([type=>'confirmWithdrawal', key, PENDING]);
    $w->update(['status'=>'PAYOUT_CLAIMED','payout_ref'=>$payoutRef]);
    stateEvent(); audit(); outbox('withdrawal.payout_claimed');
});
```

From this commit onward, normal cancel/redirect are structurally prohibited (state guard everywhere) — the lock that prevents releasing the player hold after money has left the agent (Spec §16.6, §40.4). Duplicate payout reference → `EXTERNAL_REFERENCE_ALREADY_USED` + fraud signal.


---

<a id="src020-s023"></a>

## SRC020-S023 — Flow 12 — Withdrawal provider finalization

Original source lines 479–513. Mapping: section-level. Review queue: E7.06, E3.07. Basis: Withdrawal provider finality posts exactly one credit and invokes the shared credit-first obligation recovery path.

## Flow 12 — Withdrawal provider finalization

**Phase B:** `adapter->confirmWithdrawal(key)` (initiated immediately after Flow 11's commit, or by recovery).

**Phase C:**

```php
DB::transaction(function () use ($outcome) {
    $w = WithdrawalRequest::lockForUpdate()->find($id);           // lock 1
    if (!in_array($w->status, ['PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING',
                               'RECOVERY_PENDING'])) return;      // already final
    $acct = AgentFloatAccount::lockForUpdate()->…;                // lock 2 — credit side
    switch ($outcome) {
      case SUCCESS:
        ledgerAppend($acct, 'WITHDRAWAL_CREDIT', +$w->amount, ref: $w->reference,
                     provider_ref: $outcome->ref);                // exactly one (unique)
        // ledgerAppend's shared credit path invokes Flow 23 once when RISK_FROZEN;
        // no second caller-side evaluation (domains/06 section 19).
        $w->update(['status' => 'CONFIRMED']);
        break;
      case AMBIGUOUS:
        $w->update(['status' => 'RECOVERY_PENDING']);             // Spec §16.14
        // NEVER auto-cancel, NEVER auto-credit, NEVER release player hold
        break;
      case DEFINITIVE_FAILURE_VERIFIED:
        // only via provider-side verification + staff runbook (operations/05);
        // there is no automatic failure branch after payout claim
    }
    providerOpFinalize(); stateEvent(); audit(); outbox(...);
});
```

- Post-payout ambiguity is protected: retries/status checks with idempotency, ops alert, resolution only after provider verification (Spec §16.14). A post-payout exception never silently releases the player's hold.
- Credit posting to a RISK_FROZEN agent triggers PendingReversal evaluation inside the **same** account-locked closure (Spec §38.4) — see Flow 23.


---

<a id="src020-s024"></a>

## SRC020-S024 — Flow 13 — FROZEN_FOR_REVIEW entry

Original source lines 514–531. Mapping: section-level. Review queue: E7.07, E4.06. Basis: PROCESSING withdrawal freeze is entered by a staff action or lifecycle fan-out while preserving the provider hold.

## Flow 13 — FROZEN_FOR_REVIEW entry

*Spec §16.15 entry, §3.6, §39.21.* Trigger: agent lifecycle → BLOCKED/RISK_FROZEN while a withdrawal is `PROCESSING` (system-authored), or permissioned staff manual freeze of a single PROCESSING withdrawal.

**Single phase**, executed per affected withdrawal by the lifecycle-change transaction's follow-up worker (fan-out from outbox) or the staff action:

```php
DB::transaction(function () {
    $w = WithdrawalRequest::lockForUpdate()->find($id);
    guard($w->status === 'PROCESSING');                           // CAS — only PROCESSING freezes
    $w->update(['status' => 'FROZEN_FOR_REVIEW']);
    stateEvent(system_authored: true); audit(); 
    outbox('withdrawal.frozen_for_review');                       // → P2 alert, Health Center
});
```

During freeze: provider hold intact; no cancel/redirect/expiry/agent action; former-assignee actions fail assignment/status guards; player sees generic `Processing`; P2→P1 age escalation (Spec §16.15). Exempt from emergency mass-cancellation (Spec §21).


---

<a id="src020-s025"></a>

## SRC020-S025 — Flow 14 — VERIFIED PAID exit

Original source lines 532–551. Mapping: section-level. Review queue: E7.08. Basis: The verified-paid frozen exit requires evidence and distinct approval before payout registration and finalization.

## Flow 14 — VERIFIED PAID exit

*Spec §16.15.* Actor: staff, **dual control mandatory**, evidence + reason + immutable audit. Both approvals recorded (maker/checker rows) before execution.

**Phase A:**

```php
DB::transaction(function () {
    $w = WithdrawalRequest::lockForUpdate()->find($id);
    guard($w->status === 'FROZEN_FOR_REVIEW');                    // CAS
    guardDualApproval($w, 'VERIFIED_PAID');                       // two distinct approvers
    ExternalRef::insertOrFail(..., $staffEnteredPayoutRef);       // registry must accept
    ProviderOperation::create([type=>'confirmWithdrawal', key, PENDING]);
    $w->update(['status'=>'PAYOUT_CLAIMED','payout_ref'=>…,'resolved_by_staff'=>true]);
    stateEvent(); audit(evidence_refs); outbox('withdrawal.payout_claimed');
});
```

Then Flow 12 (finalization). If the agent is RISK_FROZEN, the resulting credit participates in PendingReversal evaluation (Flow 23). Crash analysis = Flow 11 + Flow 12.


---

<a id="src020-s026"></a>

## SRC020-S026 — Flow 15 — VERIFIED UNPAID → REDIRECT exit

Original source lines 552–555. Mapping: section-level. Review queue: E7.08. Basis: The verified-unpaid redirect exit fixes the protected reason and preserves pairwise-distinct assignees.

## Flow 15 — VERIFIED UNPAID → REDIRECT exit

*Spec §16.15.* Staff, dual control. Executes Flow 9's redirect body with these fixed inputs: system reason `AGENT_UNAVAILABLE_SYSTEM` (protected, action locked REDIRECT), status guard `FROZEN_FOR_REVIEW` instead of AGENT_ASSIGNED/PROCESSING, dual-approval guard, all prior assignees excluded, new assignee's performance timer starts at new assignment timestamp. This is the **only** path out of FROZEN_FOR_REVIEW into redirect (invariant Spec §46.5.13).


---

<a id="src020-s027"></a>

## SRC020-S027 — Flow 16 — VERIFIED UNPAID → CANCEL exit

Original source lines 556–559. Mapping: section-level. Review queue: E7.08. Basis: The verified-unpaid cancel exit requires dual approval and proven provider release before terminal cancellation.

## Flow 16 — VERIFIED UNPAID → CANCEL exit

*Spec §16.15.* Staff, dual control. Executes Flow 10's cancel pipeline with status guard `FROZEN_FOR_REVIEW`, dual-approval guard, mandatory evidence. `CANCEL_PENDING → PROVIDER_RELEASE_PENDING → CANCELLED`; player hold/refund must reach proven finality before terminal cancellation. There is no fourth exit; inconclusive cases remain frozen and escalate.


---

<a id="src020-s028"></a>

## SRC020-S028 — Flow 17 — ADMIN_TOPUP

Original source lines 560–576. Mapping: section-level. Review queue: E3.05, E8.05. Basis: Staff top-up uses permanent operation identity and also defines atomic funding-request approval-to-ledger execution.

## Flow 17 — ADMIN_TOPUP

*Spec §8.4.* Actor: staff with `agents.topup_balance` (dangerous → MFA). Credit-direction: **no AVAILABLE check** (§6 list is debit-only).

```php
DB::transaction(function () {
    $acct = AgentFloatAccount::lockForUpdate()->…;                // lock 2 (no txn row)
    ledgerAppend($acct, 'ADMIN_TOPUP', +$amount, actor, reason, bank_ref?);
    audit(before_balance, after_balance, ip, device); outbox('agent.float_changed');
});
```

- Idempotency: API idempotency key (Kind-1 response cache) **plus permanent Kind-2**: the client-supplied `operation_reference` (UUID; commission batches `agent:period`) is written on the ledger row and `ux_ledger_operation_ref (tenant_id, operation_reference)` makes a replayed command — even after cache expiry — append nothing (`database/03 §4`, audit P0-003/INV-014). This mechanism applies to Flows 17–21 identically; `operation_reference` is a mandatory parameter of each.
- If the agent is RISK_FROZEN: a top-up is a credit posting → PendingReversal evaluation runs in the same closure (Flow 23).
- **Funding-request actor path (CHG-0005, `domains/29 §5` — verbatim reuse, no new flow):** when the top-up executes an agent's `float_funding_requests` row, the same closure locks the funding request at position 1 BEFORE the account at position 2, then additionally (i) re-reads the request `FOR UPDATE` and CAS-guards `status = 'APPROVED'` (or `UNDER_REVIEW` with the approval recorded in this commit), (ii) verifies the row's `payload_hash`, (iii) uses `operation_reference = 'FFR-' || reference` on the ledger row, (iv) sets `status = 'EXECUTED'`, `executed_ledger_entry_id`, `executed_at`. A crash between (i) and commit leaves nothing; a replay finds `EXECUTED` or hits `ux_ledger_operation_ref`. The requesting agent is never the actor of this flow (agents hold no staff permission — `security/03 §7`).
- OPEN BUSINESS DECISION (ODR: dual-control threshold for large top-up/deduction — Spec §50.9): the code path supports an optional dual-approval guard keyed on a configurable amount threshold; the threshold value is not decided.


---

<a id="src020-s029"></a>

## SRC020-S029 — Flow 18 — ADMIN_DEDUCTION

Original source lines 577–589. Mapping: section-level. Review queue: E3.05, E8.05. Basis: Staff deduction and funding cash-out variants enforce AVAILABLE plus lifecycle, obligation and full-cash-out guards.

## Flow 18 — ADMIN_DEDUCTION

As Flow 17, debit direction, plus:

```php
guard(available($acct) >= $amount);                               // §6 item 4
ledgerAppend($acct, 'ADMIN_DEDUCTION', -$amount, …);
```

Insufficient AVAILABLE → `INSUFFICIENT_AVAILABLE_FLOAT`; the operation is rejected, never queued, never partially posted. If the business requires a forced recovery larger than AVAILABLE, that is not a deduction — it is a reversal obligation (Flow 22).

**Cash-out request actor path (CHG-0005, `domains/29 §5` — the Flow 17 funding-request steps apply identically), with these additional guards evaluated under the same account lock, in this order, all `INVALID_STATE_TRANSITION`/`LIMIT_EXCEEDED`-class rejections (never queued):** (1) agent lifecycle ∉ {`BLOCKED`,`RISK_FROZEN`} (SUSPENDED permitted for offboarding — DEC-022); (2) zero `OUTSTANDING` PendingReversals for the account (`domains/06`) — structurally implied by (1) but checked explicitly; (3) if the tenant setting `funding_full_cashout_only` is ON: zero ACTIVE routing exposures and zero ACTIVE hard holds on the account and `amount = ledger_balance`; (4) the existing `AVAILABLE ≥ amount` guard (§6 item 4). A confirm racing the cash-out on the same float is serialized by the account lock — exactly one of the two sees the AVAILABLE it needs (`qa/06` R37).


---

<a id="src020-s030"></a>

## SRC020-S030 — Flow 19 — COMMISSION_CREDIT

Original source lines 590–593. Mapping: section-level. Review queue: E3.05. Basis: Commission credit uses separately typed staff credit posting and preserves the recorded destination policy question.

## Flow 19 — COMMISSION_CREDIT

*Spec §24.* Identical mechanics to Flow 17 with entry type `COMMISSION_CREDIT` (distinctly typed so reports separate it from top-ups). Never touches performance metrics. OPEN BUSINESS DECISION (Spec §50.3): destination confirmed as agent float under the current working interpretation; a future player-destination commission would be a new transaction type, not a change to this flow.


---

<a id="src020-s031"></a>

## SRC020-S031 — Flow 20 — ADJUSTMENT (credit / debit)

Original source lines 594–597. Mapping: section-level. Review queue: E3.05. Basis: Typed credit or debit adjustments append corrective entries with evidence and debit-side AVAILABLE validation.

## Flow 20 — ADJUSTMENT (credit / debit)

Typed corrective entries (`ADJUSTMENT_CREDIT` / `ADJUSTMENT_DEBIT`) for authorized non-reversal corrections. Mechanics of Flow 17/18 respectively; debit direction runs the §6 item-5 AVAILABLE check; mandatory reason + evidence reference; always audited; always fraud-visible. Adjustments never edit or replace an existing entry (append-only, Spec §46.1).


---

<a id="src020-s032"></a>

## SRC020-S032 — Flow 21 — REVERSAL (immediate, balance-sufficient)

Original source lines 598–619. Mapping: section-level. Review queue: E3.06, E6.07, E8.02. Basis: Immediate reversal also contains dual-controlled deposit and manual-deposit provider-reversal re-credit variants.

## Flow 21 — REVERSAL (immediate, balance-sufficient)

*Spec §38.3, §46.5.1.* Compensating entry referencing an original entry (`reversal_of`).

```php
DB::transaction(function () {
    $acct = AgentFloatAccount::lockForUpdate()->…;
    $orig = FloatLedgerEntry::whereKey($origId)->first();         // immutable, read-only
    guard(!in_array($orig->entry_type, ['TRANSFER_OUT','TRANSFER_IN'])); // paired correction only, Flow 25
    guard(no_existing_reversal_or_pending_for($orig));            // any PendingReversal status blocks direct path
                                                                  // UNIQUE PendingReversal
    if (direction_is_debit($reversalAmount)) {
        guard(available($acct) >= $reversalAmount);               // full amount vs AVAILABLE — §6 item 6 (audit P0-001/INV-013: never drain balance under an in-flight hold)
        // insufficient → DO NOT POST; create PendingReversal instead (Flow 22)
    }
    ledgerAppend($acct, 'REVERSAL', ±$amount, reversal_of: $orig->id, reason, evidence);
    audit(); outbox('agent.float_changed');
});
```

No partial reversal exists anywhere in the system: one recovered obligation ⇒ one full REVERSAL entry (Spec §46.5.2). An approved write-off is an obligation-only `WRITTEN_OFF` outcome (`domains/30`), never a reversal. Transfer legs cannot be reversed independently; use Flow 25’s full paired correction. **Provider-reversal re-credit path (CHG-0005, `domains/25 §4.3`):** when the original is a `DEPOSIT_DEBIT`/`MANUAL_DEPOSIT_DEBIT` whose deposit carries `provider_reversal_status = 'REPORTED'`, the owning deposit/manual row is locked at position 1 BEFORE the account, and the credit-direction REVERSAL is **dual-controlled regardless of D-50.9** (`guardDualApproval()` with an APPROVED `dual_approval_requests` row `FOR UPDATE`, payload hash, marked EXECUTED in this commit) and the same closure CAS-moves the deposit `REPORTED → RESOLVED_AGENT_RECREDITED`; no new flow.


---

<a id="src020-s033"></a>

## SRC020-S033 — Flow 22 — PendingReversal creation

Original source lines 620–639. Mapping: section-level. Review queue: E3.06, E4.06. Basis: PendingReversal creation binds a full obligation to its original entry and drives risk freeze and lifecycle fan-out.

## Flow 22 — PendingReversal creation

*Spec §38.4.* Trigger: a required debit-direction reversal cannot post in full (Flow 21 guard failed), created by permissioned risk staff or by a system fraud workflow.

```php
DB::transaction(function () {
    $acct  = AgentFloatAccount::lockForUpdate()->…;
    $agent = Agent::lockForUpdate()->…;                           // lifecycle change
    guard(!in_array($orig->entry_type, ['TRANSFER_OUT','TRANSFER_IN'])); // no single-leg transfer obligations
    guard(no_existing_reversal_or_pending_for($orig));             // all historical obligation states
    PendingReversal::create([original_ledger_entry_id => $orig->id, // UNIQUE
        amount, reason, evidence_refs, status=>'OUTSTANDING']);
    $agent->update(['status' => 'RISK_FROZEN']);                  // rule 2
    stateEvent(); audit(); outbox('agent.status_changed');        // → P1 risk alert (rule 3)
    // → outbox fan-out also drives Flow 13 freezing of any PROCESSING withdrawals
});
```

While OUTSTANDING: no new assignments/exposures/holds/manual deposits/payout claims for that agent; in-flight provider operations still complete (Spec §46.5.3, §3.6). In-flight deposit hard holds still convert to their required debits (player may already be credited) — so obligations can outlive balance for a long time; aging alerts + tenant recourse policy required. When recovery will never be possible, the approved obligation-only write-off workflow is `domains/30`; D-50.1.1 loss-bearing/collection policy remains required and the write-off gate defaults disabled until approved.


---

<a id="src020-s034"></a>

## SRC020-S034 — Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery)

Original source lines 640–668. Mapping: section-level. Review queue: E3.07. Basis: The shared evaluator implements oldest-first full-or-stop recovery and permanent receipts for explicit staff intent.

## Flow 23 — PendingReversal evaluation (credit-triggered or explicit staff recovery)

*Spec §38.4 evaluation trigger, amended by CHG-0007 for explicit staff evaluation.* Normally runs **inside the same agent-float-account-locked transaction as every credit posting to a RISK_FROZEN agent** (withdrawal credit Flow 12, top-up Flow 17, commission Flow 19, credit adjustment Flow 20, credit reversal Flow 21, exception credit Flow 24, transfer/correction recipient Flow 25):

```php
function evaluatePendingReversals($acct /* already locked */) {
    // 1. credit-triggered path: independently-due credit has ALREADY posted.
    //    explicit staff path: no credit is created or required; evaluate existing AVAILABLE.
    $obligations = PendingReversal::whereAccount($acct)
        ->where('status','OUTSTANDING')->orderBy('created_at')->orderBy('id') // stable oldest-first; WRITTEN_OFF excluded
        ->lockForUpdate()->get();
    foreach ($obligations as $o) {
        if (available($acct) < $o->amount) break;                 // stop at first unfit — AVAILABLE basis per §6 item 6 (audit P0-001/INV-013)
        ledgerAppend($acct, 'REVERSAL', -$o->amount,
                     reversal_of: $o->original_ledger_entry_id);  // full, exactly once
        $o->update(['status'=>'POSTED','posted_reversal_entry_id'=>…]);
    }
    // RISK_FROZEN exit is NOT automatic: requires zero outstanding obligations
    // AND explicit permissioned staff release (Spec §3.5) — separate action.
}
```

- Lock-order note (§5): this runs under an already-held account lock within a credit-posting closure; it locks only PendingReversal rows of the same account and appends ledger rows — no second transaction row is ever locked, so the canonical order cannot invert.
- **Explicit staff recovery trigger (CHG-0007):** `EvaluateOutstandingObligations(agent_ref, operation_reference, reason)` through `POST /backoffice/v1/pending-reversals/evaluate`, permission `ledger.reverse` + MFA. Acquire report-admission gate → account → agent (when lifecycle read is locked) → outstanding obligations by `(created_at,id)`, then invoke this same full-or-stop evaluation. No new credit, selected-obligation bypass or new Flow 26. Evidence links to the existing obligations; staff supplies a recovery-evaluation reason. This lets released holds/exposures fund recovery even when no new credit arrives. Duplicate runs select only still-OUTSTANDING rows; permanent reversal linkage and account lock prevent a double debit. No-op is a successful audited evaluation, never false debt recovery. The command persists an immutable `obligation_evaluation_runs` receipt in the same commit, unique on `(tenant_id, operation_reference)`, binding actor/account/payload and recording posted obligation/entry IDs and the no-op result when applicable. A retry after response-cache expiry returns that original receipt and must not rescan newly created obligations. A fresh staff intent supplies a new operation_reference.
- A background sweeper only **alerts** on aged obligations; it never posts. The two authorized triggers (shared credit path and explicit staff command) use the identical account-serialized evaluator; no other caller is allowed.
- Reconciliation reports OUTSTANDING and WRITTEN_OFF separately; only POSTED has a REVERSAL entry. `domains/30` write-off/remedy never creates float. Written-off originals remain protected from a second direct reversal, and write-off wins exclude that obligation from later Flow 23 scans.

---


---

<a id="src020-s035"></a>

## SRC020-S035 — 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction

Original source lines 669–717. Mapping: section-level. Review queue: E8.06, E8.07, E8.08, E3.09. Basis: Transfer and full correction execution lock both accounts in order and append equal opposite legs with shared recipient recovery.

## 29B. Flow 25 — Parent-to-sub-agent transfer and full staff correction

**Business owner:** `domains/31`; schema `database/02 §5.18` / `database/03`. Actor: current parent agent with `agent_float.transfer_to_child`, effective `parent_subagent_transfers` feature/allowance and configured transfer policy. Full correction variant: staff `float_transfers.correct`, MFA and mandatory distinct maker/checker; it is not an agent reverse-transfer permission.

**Intent:** a permanent `float_transfers` DRAFT with immutable actor, client-intent reference, FT reference, source/destination and amount/currency. Draft creates no exposure/hold/ledger/provider work. No amount or counterparty edits in place. Staff correction references one original POSTED PARENT_TO_CHILD transfer and uses identical amount with accounts reversed. Maker/checker seals this payload; only correction uses APPROVAL_PENDING/APPROVED states.

**Single pure-DB execution, no Phase B:**

```text
0. Acquire shared tenant report-admission gate.
0a. Acquire per-tenant hierarchy gate (same namespace/key as reparent).
1. Lock transfer row; correction locks original + correction rows by ascending ID.
2. Resolve both immutable accounts and lock ALL accounts by ascending account ID.
2a. Lock agent rows by ascending ID; read current policy/allowance and obligation state.
   Normal: require DRAFT, actor = source ACTIVE parent, direct-child relation,
           source zero OUTSTANDING, recipient ACTIVE (RISK_FROZEN only approved opt-in),
           feature/allowance/permission/policy/emergency eligibility,
           same tenant+currency, positive amount within policy min/max and daily amount/count limits,
           preview versions/hash unchanged, source AVAILABLE >= amount.
   Correction: require APPROVED, original POSTED and not already corrected,
           exactly reversed accounts and full original amount, original kind PARENT_TO_CHILD,
           source zero OUTSTANDING, source AVAILABLE >= amount,
           current approval/authority/evidence and preview match; no agent lifecycle waiver
           of provider/financial-write restrictions. Feature OFF does not bar staff correction.
   Sample admitted financial event time after locks (section 4 hard rule 8).
5. Append source TRANSFER_OUT(-amount), operation_reference = FT-reference + '-OUT'.
   Append destination TRANSFER_IN(+amount), operation_reference = FT-reference + '-IN'.
   Both carry transfer_id, which resolves the shared FT receipt reference; transaction_reference,
   provider_operation_id and reversal_of stay null (not a public DP/WD/MD finality transaction).
   The shared credit branch invokes Flow 23 exactly once AFTER a RISK_FROZEN recipient credit;
   do not call it again in the transfer handler. All account locks are already held, and
   no new account/transaction lock may be acquired.
   Set transfer POSTED, out_entry_id, in_entry_id, completed_at and policy/hierarchy snapshots.
   Normal only: consume dedicated source transfer daily amount and one count; persist cap_day,
   cap_settings_history_id and cap_window_from/to containing admitted confirmed_at (domains/24).
   These are NULL for unposted intents/corrections and immutable after normal posting.
   Correction only: mark approval EXECUTED; no normal transfer-cap refund or consumption.
6. Append audit and transfer state event; outbox float_transfer.posted and account invalidations.
   COMMIT: deferred pair/coherence validation requires both valid equal/opposite legs.
```

**Conservation:** the transfer pair is zero net across the tenant. Recipient Flow 23 reversal(s) are separate legitimate debits; receipt and reconciliation show their effect explicitly. Previews bind account, obligation-set, relationship and policy versions. Changed expected recovery or available result produces `STALE_RESOURCE_VERSION` and no financial effect, requiring a new preview/approval. Generic Flow 21/22 operations on either transfer leg are rejected, including a REVERSAL/obligation disguised as a correction.

**Permanent idempotency:** `UNIQUE(tenant_id, client_intent_reference)`, unique FT reference, `ux_ledger_operation_ref` on FT-OUT/IN, each leg ID unique, POSTED pair coherence and unique posted `correction_of_transfer_id`. The client repeats its original transfer reference after response-cache expiry or rotation. Payload/actor mismatch is rejected. Two clients proposing different reference IDs are separate intents and must pass the source balance/cap guards independently.

**Failures:** insufficient source AVAILABLE/cap or stale preview posts nothing and leaves DRAFT (normal) or APPROVED (correction) usable. Staff can reject/withdraw any unposted correction; approvals expire normally. A crash after source append but before destination append rolls the entire transaction back. Crash after commit before response is resolved by the permanent FT record, with one pair only. An executed correction leaves the original POSTED and exposes correction linkage by projection. No correction-of-correction, partial correction, one-sided adjustment, queued forced debit, or provider retry is allowed. The scope of blocked corrections and disputes remains visible to staff, not hidden in a success status.

**Required lock compatibility tests:** Flow 25 vs Flows 1–5/17–23/24 on either account; two transfers whose source/destination account-ID order differs; correction vs another transfer; reparent vs confirm; agent lifecycle/release vs confirm; write-off vs incoming credit. Test opposite account-ID direction, not merely two transfers from one parent. Confirm there is no account→resource, account→hierarchy or agent→account inverse path in existing flows before enabling the feature.


---

<a id="src020-s036"></a>

## SRC020-S036 — 30. Cross-cutting guard tables

Original source lines 718–719. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 30. Cross-cutting guard tables


---

<a id="src020-s037"></a>

## SRC020-S037 — 30.1 CAS predicates (complete set used above)

Original source lines 720–745. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 30.1 CAS predicates (complete set used above)

| Flow 24 | entry: `status IN ('PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING','RECOVERY_PENDING')`; exits: `status = 'EXCEPTION_REVIEW'` + approval row `FOR UPDATE` + payload hash; Exit-A-re-confirm lands `→ CONFIRMED` |
|---|---|


| Flow | Predicate |
|---|---|
| 1 | deposit `status='CREATED'` |
| 2–4 | deposit `status='PAYMENT_SUBMITTED'` ∧ actor = current assignee |
| 2–5 Phase C | `status IN ('PROVIDER_CREDIT_PENDING','RECOVERY_PENDING')` |
| 5 | manual `status='DRAFT'` |
| 6 | deposit `status='PAYMENT_SUBMITTED'` |
| 7 Phase C | withdrawal `status='HOLD_PENDING'` |
| 8 | withdrawal `status='PLAYER_BALANCE_HELD'` |
| 9, 10 | `status IN ('AGENT_ASSIGNED','PROCESSING')` ∧ `assignment_version` match ∧ reason-version match |
| 10 — player / system actor paths (`domains/27`, `domains/10 §12A`, `domains/23 §3`, `domains/25 §5`) | `status IN ('PLAYER_BALANCE_HELD','AGENT_ASSIGNED')` (no version/reason-version handshake; protected system reason locked to CANCEL) — CHG-0005 |
| 17/18 funding-request path (`domains/29`) | `float_funding_requests.status = 'APPROVED'` ∧ `payload_hash` match ∧ agent lifecycle/obligation guards (Flow 18) — CHG-0005 |
| 21 provider-reversal re-credit (`domains/25`) | deposit `provider_reversal_status = 'REPORTED'` ∧ dual approval recorded — CHG-0005 |
| 25 normal / correction | transfer `DRAFT` / `APPROVED` respectively; payload/preview and all account/eligibility guards; correction original POSTED and no posted correction |
| 11 | `status='PROCESSING'` ∧ version match |
| 12 Phase C | `status IN ('PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING','RECOVERY_PENDING')` |
| 13 | `status='PROCESSING'` |
| 14–16 | `status='FROZEN_FOR_REVIEW'` ∧ dual-approval recorded |
| Expiry worker vs payment submit | both CAS on `status='AWAITING_PAYMENT'` — exactly one wins (Spec §12.6, §39.5) |


---

<a id="src020-s038"></a>

## SRC020-S038 — 30.2 Which flows touch which uniqueness backstops

Original source lines 746–764. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 30.2 Which flows touch which uniqueness backstops

| Flows 17–21 (staff/batch ledger ops) — incl. the funding-request path (`'FFR-'` references, `domains/29`) | `ux_ledger_operation_ref` — permanent Kind-2 (INV-014) |
| Flows 17/18 funding-request path | `float_funding_requests.executed_ledger_entry_id UNIQUE` + `ck_ffr_executed_requires_entry` (`database/02 §5.16`) — CHG-0005 |
|---|---|
| Flow 24 Exit A | `ux_ledger_finality` on `WITHDRAWAL_EXCEPTION_CREDIT` |


| Backstop (permanent — never expires) | Flows |
|---|---|
| Ledger `UNIQUE (transaction_reference, entry_type)` | 2, 3, 4, 5, 12, 14 |
| `ExternalTransactionRefRegistry` unique scope | 5, 11, 14 (+ deposit payment submission, owned by `domains/07`) |
| `PendingReversal UNIQUE (original_ledger_entry_id)` | 21, 22, 23 |
| `UNIQUE (integration_id, provider_intent_reference)` | 7 (+ session creation, owned by `api/08`) |
| Flow 25 transfer/correction | permanent tenant/client-intent ref, FT-OUT/IN operation refs, paired-entry integrity, unique posted correction per original |
| Obligation-only write-off and receipt record (`domains/30`) | one executed case per obligation; one recorded full recovery per write-off; permanent scoped external receipt ref; obligation/approval CAS |
| Inbound callback event-ref dedup (inbox) | all Phase-C-via-callback paths |
| Expiring idempotency **response cache** (convenience only; expiry can never permit a second financial effect — Spec §30.9, §46.5.9) | every mutating API endpoint |


---

<a id="src020-s039"></a>

## SRC020-S039 — 30.3 Crash-point matrix (generalized)

Original source lines 765–775. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 30.3 Crash-point matrix (generalized)

| Crash window | Detection | Recovery | Financial exposure |
|---|---|---|---|
| Before Phase A commit | none needed | client/job retry re-runs Phase A | none — nothing persisted |
| After A, before B | `ProviderOperation PENDING`, no attempt | recovery worker fires B with stored key | none — hold committed, no credit yet |
| During B (lost response) | `ProviderOperation AMBIGUOUS` | §4.1: status lookup → same-key retry → RECOVERY_PENDING | none if machinery honored; hold stays |
| After B success, before C | provider says SUCCESS, our state pending | status lookup or callback completes C; ledger unique constraint absorbs races | temporary display staleness only |
| During pure-DB commit (deadlock/timeout) | pure-DB retry | `DB::transaction` retry — safe (rule 2) | none |
| After C | terminal | — | none |


---

<a id="src020-s040"></a>

## SRC020-S040 — 31. Authorization

Original source lines 776–779. Mapping: section-level. Review queue: E2.05, E2.06. Basis: Flow authorization binds effective permissions, dangerous-action MFA and execution-time approval authority.

## 31. Authorization

Every flow's actor/permission line is enforced server-side via Policies/effective permissions (`security/03`) **before** Phase A; dangerous flows (5, 17, 18, 19, 20, 21, 22, resolve-on-behalf variants of 2/3/6, and 14–16) additionally require MFA re-authentication, and 14–16 (plus confirm-on-behalf) require recorded dual approval. Transaction closures re-verify actor↔assignment binding where relevant. Write-off, external-recovery recording and Flow 25 additionally revalidate effective PostgreSQL permissions, policy/allowance and approval authority at execution; revoked authority cannot execute a previously approved intent.


---

<a id="src020-s041"></a>

## SRC020-S041 — 32. Audit & observability

Original source lines 780–783. Mapping: section-level. Review queue: E0.05, E15.02. Basis: Every intent and finality commit appends correlated audit, state and outbox records with required operational metrics.

## 32. Audit & observability

Every Phase A and Phase C commit writes a `TransactionStateEvent` and `AuditEvent` inside the same transaction, and at least one outbox row. Correlation ID spans HTTP request → DB transaction → ProviderOperation → queue job → webhook → realtime event → audit (metric/trace naming in `infrastructure/08`). Minimum metrics per flow family: attempt count, CAS-rejection count, AVAILABLE-rejection count, Phase-B outcome distribution, AMBIGUOUS dwell time, RECOVERY_PENDING count/age, orphaned hold/exposure age (P1 at threshold, Spec §46.3), PendingReversal outstanding count/age.


---

<a id="src020-s042"></a>

## SRC020-S042 — 33. Tests (binding acceptance criteria)

Original source lines 784–787. Mapping: section-level. Review queue: E16.01, E16.03. Basis: Binding financial acceptance covers CAS and AVAILABLE refusals, duplicates, crash windows and named concurrency races.

## 33. Tests (binding acceptance criteria)

`qa/05` and `qa/06` implement, at minimum, per flow: (a) happy path; (b) every CAS rejection; (c) AVAILABLE rejection where in §6; (d) duplicate submit at API layer; (e) duplicate delivery at queue layer; (f) crash injection at each §30.3 window with recovery assertion; (g) concurrency pairs — the specification's named races: 100 routings vs one float pool, exact-vs-upward double confirm, admin deduction vs confirm, manual deposit vs exposure, redirect vs payout claim, expiry vs payment submit, duplicate provider callback, PendingReversal vs withdrawal credit; two transfers versus available funds; transfer versus correction/reparent/write-off; write-off versus credit recovery. Expected outcome of every race: exactly one valid financial effect (Spec §37A.15).


---

<a id="src020-s043"></a>

## SRC020-S043 — 34. Open decisions touching this document

Original source lines 788–793. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 34. Open decisions touching this document

ODR references (register: `98-OPEN-DECISION-REGISTER.md`): dual-control threshold for large top-up/deduction (Flow 17/18); PendingReversal recourse/loss ownership (Flow 22); resolve-on-behalf per-transaction and daily caps (Flows 2/3 on-behalf variants); DEBIT_AND_REFUND no-cancellation risk acceptance (Flow 10 adapter gating).

**Release 1.5.0 confirmation (CHG-0005):** `domains/25` (reversals/revocations), `domains/27` (player cancel), and `domains/29` (funding requests) add **no new flow** — they are actor-path variants of Flows 10, 17, 18, 21 (and Flow 24 entry), each recorded above; the 24-flow set, the §5 lock order, and the §6 closed list were unchanged in 1.5.0. CHG-0007 now adds Flow 25, the two-account lock extension/report gate, and activates §6 item 7; the current total is 25 flows. Daily-cap enforcement points (Flows 1/4/5/8/9) cite `domains/24 §5–§6`.


---

<a id="src020-s044"></a>

## SRC020-S044 — 35. Dependencies

Original source lines 794–797. Mapping: document-level fallback. Review queue: E2.05, E3.03, E3.04, E3.05, E3.06, E3.07, E3.08, E3.09, E4.02, E4.03, E5.02, E5.03, E5.05, E6.01, E6.02, E6.04, E6.05, E6.06, E6.07, E6.08, E7.01, E7.02, E7.04, E7.05, E7.06, E7.07, E7.08, E7.09, E8.02, E8.05, E8.07, E8.08, E10.03, E10.05, E13.04, E13.05, E14.02, E16.03, E17.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 35. Dependencies

Requires: `database/02–03` (constraints this document assumes: ledger uniqueness, monotonic sequence, registry uniqueness, PendingReversal uniqueness, status CHECK constraints), `backend/07` (TenantContext — every closure runs tenant-scoped), `api/08` (idempotency record semantics), `domains/19` (adapter capability gates consumed by Flows 7, 10, 12), `backend/05` (outbox publisher + recovery workers).


---

<a id="src020-s045"></a>

## SRC020-S045 — 36. Implementation notes

Original source lines 798–805. Mapping: section-level. Review queue: E3.02, E3.03, E0.05. Basis: Implementation notes require shared transaction wrappers, serialized ledger append, typed errors and prohibition of observer-driven financial writes.

## 36. Implementation notes

- Encapsulate the pattern once (`FinancialTransaction::intent()`, `::finality()`) so the 25 flows are declarative configurations of the same machinery rather than hand-rolled transactions; the code-review checklist (`implementation/04`) rejects hand-rolled variants.
- `ledgerAppend()` computes `balance_after` from the locked account projection, increments the monotonic sequence, and updates the projection in the same statement set; the projection must equal full ledger replay at all times (Spec §34.1) — property-tested.
- Guards throw typed domain exceptions mapped to the error catalog (`api/09`): `INVALID_STATE_TRANSITION`, `STALE_ASSIGNMENT_VERSION`, `REASON_CONFIGURATION_CHANGED`, `INSUFFICIENT_AVAILABLE_FLOAT`, `EXTERNAL_REFERENCE_ALREADY_USED`, `IDEMPOTENCY_PAYLOAD_MISMATCH`, `DUAL_APPROVAL_REQUIRED`, `MFA_REAUTH_REQUIRED`.
- No Eloquent model events/observers may perform financial mutation; no serialized Eloquent financial models in queue payloads (scalar IDs + tenant_id only) — enforced by `implementation/03` standards and static checks.



---

<a id="src020-s046"></a>

## SRC020-S046 — 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path)

Original source lines 806–816. Mapping: section-level. Review queue: E7.09. Basis: Post-payout exception handling preserves proven hold disposition, dual exits and credit-type exclusivity.

## 29A. Flow 24 — Post-payout definitive provider failure (EXCEPTION path)

*Source: external audit P0-004/P1-011; recheck R-004. Ownership relocated here from `domains/10 §12A` (which retains the domain narrative and defers to this flow for mechanics).*

Trigger: `confirmWithdrawal` (Flow 12 Phase B) returns DEFINITIVE_FAILURE after PAYOUT_CLAIMED.
**Entry (pure-DB):** CAS `PAYOUT_CLAIMED|PROVIDER_CONFIRM_PENDING|RECOVERY_PENDING → EXCEPTION_REVIEW`; record `hold_disposition ∈ {LAPSED_OR_NOT_FOUND, LIVE_CONFIRM_REJECTED}` from the definitive evidence + status lookup where visible (P1-011); state event + audit + outbox. No financial effect. Locks: withdrawal row (1) only.
**Exit A — EXCEPTION_RESOLVED_CREDIT_AGENT** (dual + MFA + evidence, `withdrawals.resolve_post_payout_exception`): if `hold_disposition = LIVE_CONFIRM_REJECTED`, first re-run Flow 12 confirm with evidence — a live hold is finalized, never written off. **A successful re-confirm lands the normal way: Phase C CAS `EXCEPTION_REVIEW → CONFIRMED` posting a real `WITHDRAWAL_CREDIT` (legal transition added — R2-003); the exception path simply ends.** Only on LAPSED (or re-confirm definitively failing again) post the exception credit. Phase C: withdrawal row (1) → account (2) → ledger append (5) of **`WITHDRAWAL_EXCEPTION_CREDIT`** with `transaction_reference = WD ref` (inside `ux_ledger_finality` — DEC-015; never `ADJUSTMENT_CREDIT`, which is analytics-excluded per `domains/05 §6.7` and would vanish from withdrawal volume/closing) + PendingReversal evaluation if RISK_FROZEN + dual-approval row EXECUTED in-commit. Loss ownership: DEC-003.
**Exit B — EXCEPTION_RESOLVED_UNPAID** (dual + MFA + evidence): if `hold_disposition = LIVE_CONFIRM_REJECTED`, the live hold MUST be released to proven finality via the Flow 10/16 release pipeline **before** the terminal transition (else player funds strand provider-side — P1-011); LAPSED cases terminal directly. Zero ledger effect; fraud case opened; payout registry row stands with outcome under review.
CAS row (§30.1): `EXCEPTION_REVIEW → EXCEPTION_RESOLVED_*` guarded by approval-row `FOR UPDATE` + payload hash. Backstop (§30.2): `ux_ledger_finality (WITHDRAWAL_EXCEPTION_CREDIT)`. Crash points: entry idempotent by CAS; Exit A crash between approval-EXECUTED and ledger append is impossible (same commit); Exit B crash mid-release recovers through the release operation's own AMBIGUOUS handling.
**Exit B state semantics (R2-002):** the withdrawal **stays in `EXCEPTION_REVIEW`** while the `releaseWithdrawal` ProviderOperation runs (Phase A creates the intent in the same commit that marks the approval EXECUTED; progress is carried by the ProviderOperation row, never by reusing `CANCEL_PENDING` — that would change the public projection and emergency allow-list semantics). Phase C: SUCCESS ⇒ CAS `EXCEPTION_REVIEW → EXCEPTION_RESOLVED_UNPAID`; AMBIGUOUS ⇒ remains `EXCEPTION_REVIEW` under the recovery ladder; DEFINITIVE_FAILURE of the release ⇒ remains `EXCEPTION_REVIEW`, P1 contradiction case.
**Credit-type exclusivity (R2-003):** under the account lock, Phase C of either credit path guards that no `WITHDRAWAL_CREDIT` **or** `WITHDRAWAL_EXCEPTION_CREDIT` already exists for this WD reference (the finality index keys on entry_type, so the app guard is the exclusivity mechanism); the withdrawal-conservation suite counts both types — exactly one across CONFIRMED/EXCEPTION_RESOLVED_CREDIT_AGENT, zero otherwise.
