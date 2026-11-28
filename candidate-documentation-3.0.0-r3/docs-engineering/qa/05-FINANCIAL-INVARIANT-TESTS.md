---
doc_id: qa/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.1
---

# QA 05 — FINANCIAL INVARIANT TESTS
## Property-based proof of the Spec §46 invariant set

**Classification:** NORMATIVE. Owns the invariant→property mapping. This suite is the library's central correctness argument: if it is green under adversarial generation, money is conserved.
**Source requirements:** Spec §46 (all), §34.1–34.3; `backend/04 §33`, `database/03 §10`, `domains/05/06/08/09`.

---

## 1. Method

Property-based generation over sequences of *legal operations* against real Postgres: the generator emits random valid command sequences (routing, confirms incl. customizations, PNFs, expiries, claims, redirects, freezes+exits, staff ledger ops, obligations, full write-offs and policy-gated external recoveries, normal/corrective parent transfers, statement captures/replacements, provider outcomes incl. AMBIGUOUS) across a population of agents/tenants; after every step (and at sequence end) the invariant battery is asserted. Failing seeds are recorded and become permanent regression cases (`qa/01 §4`). Shrinking is enabled so failures arrive minimal.

## 2. Invariant battery (Spec §46 → executable property)

**Ledger (§46.1):** append-only (no UPDATE/DELETE observable — verified by row-hash snapshots across the run); per-account sequence gapless+monotonic; `balance_after` chain equality; **full-replay equality** with the account projection (§34.1); exactly-one finality entry per (transaction_reference, finality type) — asserted by count queries, not just constraint reliance; reversal references an original; originals byte-identical after any reversal.

**Balances (§46.2):** `ledger_balance ≥ 0` always; `AVAILABLE ≥ 0` always (recomputed independently of the app's own computation — the test recomputes from raw rows, so a bug in the production formula can't hide); pending withdrawals never increase AVAILABLE.

**Holds/exposures (§46.3):** every exposure/hold terminates RELEASED or CONVERTED by sequence end; CONVERTED ⟺ exactly one matching ledger entry; **no terminal transaction holds an ACTIVE exposure/hold**; aged-active detection matches the hygiene sweep's verdict.

**Credit coupling (§46.4):** no player credit without a committed hold that becomes its debit (asserted via ProviderOperation SUCCESS ⇒ hold-then-entry lineage); PNF/expiry move nothing (zero ledger delta across those steps); credited amount = hold amount = |debit| for every confirmed deposit incl. both customization directions.

**Withdrawal/assignment (§46.5.5–7):** at most one unrevoked assignment; assignees pairwise distinct; `redirect_count ≤ max_reassignments`; every reason snapshot corresponds to an executed transition at that assignment_version.

**Reversals/obligations (§46.5.1–3):** one reversal path per original (direct XOR obligation); no partial amounts anywhere; RISK_FROZEN accounts create no new exposures/holds/assignments/manual deposits/claims; POSTED obligations follow FIFO among eligible OUTSTANDING rows, skipping separately WRITTEN_OFF cases (`domains/06 §11`); credits always post before obligation consumption.

**Provider coupling (§46.5.8):** each provider-finalized deposit/withdrawal finality entry has a SUCCESS ProviderOperation (WITHDRAWAL_EXCEPTION_CREDIT is the explicit provider-unfinalized exception); every SUCCESS financial ProviderOperation has its state+ledger effect (both directions checked).

**Idempotency (§46.5.9):** with Kind-1 cache expiry injected mid-sequence, replays produce no second effect.

**Currency (§46.5.10):** coherence across tenant↔account↔ledger↔transaction↔operation.

**Frozen (§46.5.13):** no FROZEN row ever leaves except via the three commands (transition-stream audit over the run).

**Release 1.5.0 additions (CHG-0005):**
- **Tenant control identity** (`domains/26 §3/§10`): for random legal sequences over all twelve entry types (incl. `WITHDRAWAL_EXCEPTION_CREDIT`, both REVERSAL signs), projection `closing_liability(day)` = Σ balances = independent recomputation; closed-day stability under late finality; projector rebuild equality; memo lines never netted.
- **Money** (`backend/11 §10`): `add`/`subtract` exactness and associativity; `allocate` sums exactly; `multiplyByRate` HALF_UP boundaries (`.005`, `.015`, negative halves); wire-exactness matrix per enabled currency; no-float / no-`bc*`-outside-Money lint fixtures.
- **Caps** (`domains/24 §12`): every key — boundary (same-instant across local midnight, DST gap/overlap days, timezone change leaves old windows untouched), consumption/release table row-by-row, `cap_day` present on every consumption row (assignments, manual deposits, `delta_cap_day` on upward-customized confirmations — RV-004); redirect across midnight preserves both assignees' days.
- **Provider reversals** (`domains/25 §8`): zero automatic ledger writes from either event class (static + runtime assertion); re-credit exactly once (`ux_one_reversal_per_original`); conservation accepts revocation refs.
- **Funding requests** (`domains/29 §10`): exactly one ledger entry per `EXECUTED` request and zero for every other status; entry amount/type/agent match the request; `operation_reference = 'FFR-'‖reference`; replayed approval (cache expired) appends nothing; cash-out never posts when AVAILABLE < amount or obligations OUTSTANDING; proof-digest property: at most one row per `(tenant, digest)` in a live/executed status at any time; a digest carried only by WITHDRAWN or resubmittable-REJECTED rows is accepted again, while a blocklisted digest (`rejection_resubmittable = false`) is rejected at submission under the advisory-lock check (R4-002/RV-005); every non-execute exit from APPROVED leaves the linked approval row settled (RV-003).
- **Feed** (`api/02 §9`): every row served has `finalized_at IS NOT NULL` and belongs to the credential's lineage; statement totals = Σ rows in the same immutable full artifact; serving a pinned FINAL revision retains its canonical bytes/digest despite later source changes; superseding revision and notice replace rather than double-count the prior contribution.

## 3. Standards

The battery recomputes truth from raw rows (never through production query helpers) — independence is what makes it a proof rather than a tautology; run at PR scale (bounded sequences) and nightly at long-sequence scale; every property names its Spec §46 clause in its test name for matrix traceability.

## 4. Acceptance criteria

Every Spec §46 clause maps to ≥1 property here or a `database/02 §10.1` constraint test (matrix column complete — no orphan invariants); recorded failing seeds retained permanently; nightly long-run green before each release train.

## 5. Dependencies

`qa/01/03/06`, `backend/04`, `database/03`, `domains/05–11`, `operations/03` (shares the reconciliation queries' logic, independently implemented).

## Release 2.0 conformance obligations (CHG-0007)

Transfer invariant: each POSTED transfer has exactly2 opposite same-currency entries linked to distinct correct accounts; total tenant transfer contribution is zero. Recipient Flow23 recovery is separately accounted and can reduce the recipient net displayed increase. Correction has one original, full amount, opposite parties and no independent leg REVERSAL. Rejects/crashes post zero or both legs, never one.

Debt invariant: WRITTEN_OFF iff one executed full-amount case, no posted reversal entry and zero balance effect; POSTED denotes actual ledger recovery only. External later receipt is full independently evidenced amount, never a float credit; at most one RECORDED receipt and no partial. Direct reversal cannot bypass WRITTEN_OFF. FIFO evaluation skips writtenoff entries while preserving ordering among outstanding entries; account restrictions remain until separately authorized release.

Closure/caps: financial publication uses admitted event timestamps, source-type-qualified stable captures, complete cutoff, immutable content/revision and exactly-once replacement notice. Scope totals equal rows and all12 ledger types explain tenant closing; memo lines reflect captured state, not reconstructed present state. Per-limit midnight fixtures charge each consumption day with no phantom reservation/delta after refused increase.
