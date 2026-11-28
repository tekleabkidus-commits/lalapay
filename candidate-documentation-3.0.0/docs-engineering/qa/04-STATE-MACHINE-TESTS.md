---
doc_id: qa/04
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.1
---

# QA 04 — STATE MACHINE TESTS
## Exhaustive transition coverage: every legal path proven, every illegal path rejected

**Classification:** NORMATIVE. Owns the exhaustiveness method for every registered state machine and its guard matrix, including publication, debt/recovery and transfers.
**Source requirements:** `domains/07 §4/§15`, `domains/10 §5/§16`, `domains/09 §4`, `domains/13 §3`; `backend/04 §30.1`; `domains/02 §3`.

---

## 1. Method (normative)

For each machine, the transition table is **data** (`domains/10 §20`, `domains/07 §19`) and the suite is generated from it:

```text
For every ordered pair (from, to) in states × states:
  if (from,to) ∈ legal table  → drive it via its bound command with valid inputs
                                 ⇒ succeeds; asserts write-set + events + versions
  else                        → attempt via EVERY command that could plausibly
                                 target `to` ⇒ rejected with INVALID_STATE_TRANSITION
                                 and ZERO side effects (row-count deltas asserted)
```

The illegal half is the point: a machine with 14 states has ~180 illegal pairs, and the historically dangerous bugs (cancel-after-payout, redirect-from-frozen, freeze-from-non-processing) all live there. Generation prevents "we tested the happy paths" drift.

## 2. Per-machine additions

**Deposits:** expiry-vs-submit both orders; snapshot immutability across account edits; **absence-of-redirect fuzz** (`domains/07 §8.1` — attempt reassignment through every conceivable route/command shape; all must 404/405/reject); customization type derivation; resolve-on-behalf variants as alternate actors on the same transitions.

**Withdrawals:** version-guard matrix (stale/current × each command); reason-handshake matrix (`domains/11 §16`: version match/stale/deactivated/protected-system-code × each source state); PAYOUT_CLAIMED exclusion proven against *every* cancel/redirect entry point including staff and emergency paths; FROZEN entry only from PROCESSING; the three exits only via their dual-controlled commands; §16.16 confirmation requirement.

**Manual deposits:** DRAFT CAS; lifecycle re-check at Phase A; no-expiry/no-PNF/no-customization assertions (those commands must not exist for this entity).

**Presence:** input-sequence → state derivation matrix (`domains/13 §11`), multi-device max rule, both grace classes incl. the new-routing exclusion.

**Agent lifecycle × capability:** the `domains/02 §3` matrix cell-by-cell (the complete current capability × status product, generated from the owner matrix), each cell exercised through its real entry point.

**Release 1.5.0 additions (CHG-0005):**
- **Player cancel window matrix** (`domains/27 §3`): every withdrawal state × the player cancel command — legal only from `PLAYER_BALANCE_HELD`/`AGENT_ASSIGNED`; every other state asserts `INVALID_STATE_TRANSITION` *and zero side effects*; feature OFF ⇒ `FEATURE_DISABLED` from every state; toggle flipped mid-`CANCEL_PENDING` ⇒ completes.
- **Hold-revocation state table** (`domains/25 §5`): every withdrawal state × `withdrawal_hold.revoked` — the disposition row per state (HOLD_FAILED / cancel-with-event-finality / freeze cause `PROVIDER_HOLD_REVOKED` / Flow 24 entry / evidence-only), never a release call at PAYOUT_CLAIMED+.
- **Deposit reversal attribute machine** (`domains/25 §4.1`): `provider_reversal_status` pair coverage; deposit `status` never changes; before-finality event ⇒ contradiction case, attribute untouched.
- **Freeze causes**: every row of the `domains/10 §8.1` registry reached through its real trigger.
- **Emergency scopes** (`domains/23 §3.1–3.3`): agent-scope fixture (assigned agent still confirms a submitted deposit and still claims an assigned withdrawal; receives no new assignment; manual deposit + funding request + normal transfer refused; test stopped source and stopped recipient separately, pre-stop draft confirmation and approved correction retry); threshold scope evaluated at creation only (in-flight upward customization unaffected); rail vs tenant-method precedence.
- **Funding requests** (`domains/29 §4`, RV-003): status pair coverage incl. the `APPROVED` exits (`→ EXECUTED | REJECTED | WITHDRAWN | UNDER_REVIEW` on dual expiry) with the linked approval row asserted settled in the same commit for every non-execute exit; `EXECUTED` reachable only through the Flow 17/18 closure; every illegal pair asserts zero ledger effect and an untouched approval row.

## 3. Cross-machine coupling tests

Agent status change → withdrawal disposition fan-out completeness (block an agent holding one of every in-flight type; assert each lands in its specified disposition, none stranded); PendingReversal creation → freeze fan-out; emergency control → entry-blocked/flight-continuing per family (`domains/23 §5`); tenant suspension → same shape at tenant scale (`domains/01 §8`).

## 4. Acceptance criteria

Generated pair-coverage is 100% for every registered machine (uncovered pair = build failure); the illegal half asserts zero side effects, not just error codes; the absence-of-redirect and PAYOUT_CLAIMED-exclusion suites exist as named, permanently-retained cases; matrix rows link each machine's diagram to its generated suite.

## 5. Dependencies

`qa/01/03/06`, `domains/02/07/09/10/11/13/23`, `backend/03/04`.

## Release 2.0 conformance obligations (CHG-0007)

Generate legal/illegal pairs directly from domains30/31 and domains20 publication states, alongside the core payment/funding machines. Audit/annotation-only transitions remain distinguished from financial effects; disputed receipt evidence does not reopen or duplicate a recovery. Verify every unexecuted approval subject has rejection/withdrawal/expiry or retry path, while terminal writeoff/receipt/transfer/artifact cannot reopen. Credit recovery winning a debt race yields SUPERSEDED case without writeoff. FINAL publication remains served while replacement pending; new revision never mutates old one. Funding regression: APPROVED withdrawal/rejection uses actual dual-table PENDING/APPROVED→REJECTED, expiry PENDING→EXPIRED; optional proofless submission does not require a nonexistent AVAILABLE file.
