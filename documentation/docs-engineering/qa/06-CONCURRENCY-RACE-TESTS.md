---
doc_id: qa/06
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---

# QA 06 — CONCURRENCY / RACE TESTS
## The named-race inventory, the harness, and crash-window recovery proof

**Classification:** NORMATIVE. Owns the race inventory and harness design. Shares fixtures with the adversarial harnesses in `security/10 §3` (same mechanics, different framing: verify vs exploit).
**Source requirements:** Spec §37A.15, §39 (edge cases), §46.5; `backend/04 §30.1/§30.3/§33`, every domain doc's Concurrency section.

---

## 1. Harness design

Barrier-synchronized parallel actors against real Postgres: N processes/connections load the target row, wait on a barrier, then fire simultaneously — maximizing genuine lock contention (thread-level `sleep` staggering is banned; it produces false greens). Variants: **contention** (many actors, one resource), **pairwise** (two specific commands racing), **replay** (duplicate delivery of the same effect through different paths: API retry vs queue redelivery vs callback). Every case asserts: exactly one financial effect, correct loser errors, zero orphan rows, invariants intact (`qa/05` battery invoked post-run).

## 2. Named-race inventory (complete — every race the library names)

| # | Race | Expected single outcome |
|---|---|---|
| R1 | 100 deposit routings vs one agent's float | reservations ≤ AVAILABLE; losers get next candidate/NO_AGENT |
| R2 | Confirm-exact vs confirm-upward (same deposit) | one confirmation, one debit |
| R3 | Admin deduction vs deposit confirm | serialized; AVAILABLE never negative; one of them may legitimately fail |
| R4 | Manual deposit vs routing exposure (same float) | account-lock arbitration; no over-reservation |
| R5 | Expiry worker vs payment submission | exactly one CAS winner; submitted deposits never expire |
| R6 | Redirect vs payout claim | version+CAS; never both |
| R7 | Freeze vs payout claim | first CAS wins; a winning claim proceeds under the system-override rule |
| R8 | Duplicate provider callback (×N) | inbox dedup; one effect |
| R9 | Recovery worker vs late callback (same operation) | one Phase C; ledger unique absorbs |
| R10 | Duplicate queue job delivery (every consumer) | idempotent no-op |
| R11 | PendingReversal creation vs withdrawal credit | either order safe; obligations consume post-credit |
| R12 | Two credits racing one obligation | exactly one POSTED |
| R13 | Direct reversal vs obligation creation (same original) | exactly one path succeeds |
| R14 | Reason config edit vs agent submission | transition under old version OR 409 — never mismatched action |
| R15 | Two staff dual-approvals / approval replay | one EXECUTED |
| R16 | Concurrent same-idempotency-key requests | serialized single execution (claim-first) |
| R17 | Payment-account activation vs ceiling boundary | ceilings hold |
| R18 | Manual-deposit daily-cap boundary (two submissions) | exactly one exceeds-and-fails |
| R19 | Registry: routed submission vs manual deposit, same reference | one wins, one rejected |
| R20 | Lifecycle change vs agent action | CAS decides; winner completes per matrix |
| R21 | Ranking run vs override edit | version guard; no lost update |
| R22 | Two publishers claiming outbox rows | SKIP LOCKED; no double publish |
| R23 | Withdrawal assignment vs capacity ceiling (many withdrawals) | capacity respected |
| R24 | Hierarchy reparent races | advisory-lock serialization; no cycle |
| R25 | Reversal posting vs in-flight hold conversion (audit INV-013, adopted `99 §6`) | AVAILABLE basis; never drains balance under a hold |
| R26 | Staff top-up double-submit across idempotency-cache expiry (INV-014) | `ux_ledger_operation_ref` ⇒ one entry |
| R27 | Emergency mass-cancel vs agent claim on PROCESSING (INV-017) | PROCESSING freezes, never cancels; claim wins ⇒ PAYOUT_CLAIMED untouched |
| R28 | Stale IN_FLIGHT recovery vs late provider response (INV-018) | CAS `IN_FLIGHT→AMBIGUOUS`; one finality |
| R29 | Player-cap race: two creations racing the last unit of a player cap (`domains/24 §6`) | advisory lock ⇒ exactly one exceeds |
| R30 | Player cancel vs agent "start processing" (`domains/27 §5`) | CAS on status; loser gets `INVALID_STATE_TRANSITION` / "being processed" |
| R31 | Player cancel vs routing assignment | both legal; CAS decides; assignment after `CANCEL_PENDING` impossible |
| R32 | Player cancel vs redirect | cancel wins only at `AGENT_ASSIGNED`; redirect closure no-ops on `CANCEL_PENDING` |
| R33 | Player cancel vs hold-horizon scheduler cancel | same pipeline; one cause wins; other no-ops |
| R34 | Duplicate player cancel taps / replay | idempotency key (session scope) + CAS |
| R35 | Funding request: two approvers approving concurrently (`domains/29 §9`) | request-row `FOR UPDATE` + CAS ⇒ one EXECUTED, one `INVALID_STATE_TRANSITION`; one ledger entry |
| R36 | Funding request: approval replay after idempotency-cache expiry | `ux_ledger_operation_ref` ('FFR-') + `executed_ledger_entry_id UNIQUE` ⇒ zero second effect |
| R37 | Cash-out execution vs deposit confirm on the same float (`backend/04` Flow 18 guards) | account lock serializes; exactly one sees the AVAILABLE it needs; AVAILABLE ≥ 0 |
| R38 | Cash-out approval vs agent → RISK_FROZEN / PendingReversal creation | lifecycle + obligation guard under the lock; whichever commits first; a frozen agent never cashes out |
| R39 | Two requests uploading the same proof object concurrently (`ux_ffr_proof_digest`) | one wins, one rejected + S22 |
| R40 | Statement generation vs new finality or changed projection (`api/02 §8`) | admitted finality belongs to its own finality day; exclusive drain/capture precedes FINAL; source changes after publication create a superseding revision and notice, while pinned old bytes/digest remain identical; provisional pages bind one captured snapshot |
| R42 | Paused financial writer across midnight vs closer and paged feed | closer drains admitted writers under exclusive gate then captures complete canonical rows; no G-based skip; failed capture stays CLOSING; pages bind immutable snapshot |
| R43 | Reject/withdraw/dual-expiry of an APPROVED funding request vs the second approval (`domains/29 §4`, RV-003) | request-row CAS + approval-row CAS in one commit ⇒ exactly one outcome; late approval finds a non-PENDING row; zero ledger effect |
| R44 | Submission with a digest racing a concurrent non-resubmittable rejection of the same digest (`domains/29 §6`, RV-005) | per-`(tenant,digest)` advisory lock in both paths ⇒ serialized; blocked digest rejected at submission |
| R41 | Daily-cap race generalized from R18 to every agent-level key (`domains/24 §11`) | account lock ⇒ exactly one exceeds |

## 3. Crash-window recovery testing

Kill-point injection at each `backend/04 §30.3` window per flow (before-A-commit, after-A/before-B, mid-B response-loss, after-B/before-C, mid-C), driven by a fault-injection hook in the ProviderExecutor + a process-kill mode for the true-crash variants. Each case asserts: recovery machinery reaches the correct terminal state, exactly one financial effect exists, and no manual intervention was required (or RECOVERY_PENDING is correctly parked where the spec says human resolution is needed).

## 4. Standards & gating

Deterministic-enough: each race runs K iterations (default 50 PR / 500 nightly) — a single green run proves little; **no retries** (`qa/01 §5`: a flaky race test is a suspected real race); runs against the real pooler mode (`infrastructure/04 §2`) so lock semantics match production; gating per `qa/01 §2`.

## 5. Acceptance criteria

Every registered race row implemented with the harness (not ad-hoc threads); crash-window matrix complete per flow; nightly high-iteration runs green for a full train before release; the `security/10 §3` exploit variants share these fixtures (verified by shared-module import).

## 6. Dependencies

`qa/01/03/05`, `backend/04/05`, `database/03`, `domains/*` concurrency sections, `security/10`, `infrastructure/04`.

## 7. New release races (CHG-0007)

| ID | Race | Required outcome |
|---|---|---|
| R45 | two source transfers / transfer vs deposit-confirm / reparent | sorted account+hierarchy serialization; valid pair or zero effects; no cap bypass |
| R46 | correction vs correction / recipient spending | at most one full correction, AVAILABLE checked; insufficient means no legs |
| R47 | writeoff approval vs Flow23 recovery | one POSTED recovery or WRITTEN_OFF case, never both; case superseded if recovery wins |
| R48 | external receipt approval/replay vs existing recorded receipt | one full external record; no ledger append |
| R49 | close vs multistatement transaction longer than G | timed budget alone never finalizes; exclusive drain/capture is evidence |
| R50 | source change vs correction capture/publication | old revision immutable; newer source dirty request retained until captured; no lost revision notice |
| R51 | simultaneous publication notices and resumed polling | per-lineage commit-serialized sequence; no late lower sequence skipped |
| R52 | cross-midnight confirmation increase/decrease vs daily cap | correct separate consumption days; refused increase adds no usage/hold/provider call |
| R53 | policy/feature/allowance/recipient-obligation change vs confirmation | locked current guard and preview revalidation; changed consequences require reconfirmation |

Every race includes deterministic barriers/kill points and independent source/conservation assertions. Merely listing the scenario does not satisfy implementation readiness; actual results are required by implementation/06.

## 8. Capture-scope and availability regression cases (CHG-0008; RW-001)

| ID | Race / boundary | Required outcome |
|---|---|---|
| R54 | Flood of same-tenant captures vs normal/recovery writers | Per-tenant attempt admission/coalescing, no queued exclusive herd or sleeping transactions, writer and hold budgets measured together; no starvation. |
| R55 | Capture oversize/deadline/client loss vs checkpoint commit | Atomic complete capture+checkpoint or rollback; uncertain completion is reconciled by capture identity, lock release is confirmed or incident/suspension follows; no partial FINAL. |
| R56 | Writer admitted exactly at previous H vs next capture | New admitted events at previous H are included in the next eligible scope; events at current H are outside the proven prefix. Any append-only optimization uses [previous_safe_through,H), never (previous_safe_through,H]. Equal cutoffs establish no additional time interval. |
| R57 | One scope advances tenant H while another lineage/day/feed first captures | Second scope obtains its own complete snapshot including eligible older rows; H is not a scope-coverage marker. |
| R58 | Old-day source correction or changing control memo vs capture/backfill | Source versions/full canonical contents and mutable control inputs are captured coherently; no timestamp-only delta loss, unapproved correction, mixed-time batch publication or mutation of prior evidence. |

These extend R40/R49/R50, not replace them. Test-case definitions are not execution evidence. The same scenarios feed `qa/11 §6` load and `implementation/06` release gates.
