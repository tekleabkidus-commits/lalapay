---
doc_id: backend/11
doc_version: 1.0.1
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005 (gap batch A3; R4-001 — DDL relocated to database/02, cited here)
supersedes: 1.0.0
---

# BACKEND 11 — MONEY: SCALE, ROUNDING, AND THE MONEY VALUE OBJECT
## The one arithmetic contract for every amount in the platform

**Classification:** NORMATIVE. Normative owner of: the currency scale table and its catalog (§3), the `Money` value object contract (§4), rounding rules for every derived amount (§5), wire-format exactness (§6), and adapter scale fidelity (§7). `api/01 §2` keeps ownership of the *wire shape* and now defers scale/exactness here; `database/02 §3.4` keeps the `NUMERIC` column rule.
**Source requirements:** Spec §4.2 (currency per tenant), §30.10 (decimal strings + currency), §13 (customization pct), §20 (percentage/limit interactions), §29.4; `backend/04 §4` hard rule 7 ("float/parseFloat never perform financial arithmetic"); audit MR-018, CON-011/P2-006.

---

## 1. Purpose

Remove every place where two engineers could round differently: which currencies have how many decimals, how a percentage of an amount becomes an amount, how an amount is split, what "equal" means, and what the wire accepts. Rounding disagreements are how reconciliation drifts by one cent per million transactions — and one cent of drift is a P1 here (`operations/03 §3` M1).

## 2. Scope / Non-goals

In scope: representation, scale, rounding, allocation, comparison, wire validation, adapter fidelity, display. Not in scope: which limits exist (`domains/24`), commission *formulas* (tenant policy; V1 has no automatic commission — Spec §1), FX (unsupported in V1: one currency per tenant, Spec §4.2).

## 3. Currency scale

### 3.1 Catalog (SaaS-owned)

Physical DDL: `database/02 §3.1` (`currencies (code CHAR(3) PK, minor_units SMALLINT CHECK 0–4, enabled BOOLEAN, display_name)`; `tenants.operating_currency` FK — relocated there by R4-001; this section owns the semantics). Seeded from ISO 4217 minor units; **V1 enables `ETB` (2)** only. `tenants.operating_currency` references `currencies(code)` and may only reference an enabled row. Representative values (seed, not a decision): ETB 2, USD 2, EUR 2, KES 2, NGN 2, TZS 2, GHS 2, UGX 0, RWF 0, JPY 0, KWD 3, BHD 3.

### 3.2 Column scale vs currency scale

Money columns are `NUMERIC(18,2)` (`database/02 §3.4`). A currency may be enabled only if `minor_units ≤` the column scale of every money column; enabling a 3-dp currency requires the EXPAND migration `NUMERIC(18,2) → NUMERIC(18,3)` on every money column first (a widening is non-destructive; `database/11` phases apply). Validation rejects any amount whose scale exceeds the currency's `minor_units` **or** the column scale — whichever is smaller — so a mismatch can never reach the database.

## 4. `Money` value object (normative contract)

```php
final class Money {                        // immutable; Kernel/Shared
    public static function of(string $amount, Currency $c): self;   // exact-scale string only
    public static function ofMinor(int $minor, Currency $c): self;  // integer minor units
    public function add(Money $o): Money;   // same currency or CurrencyMismatch
    public function subtract(Money $o): Money;
    public function compareTo(Money $o): int;  public function equals(Money $o): bool;
    public function isPositive(): bool; public function isZero(): bool; public function negate(): Money;
    public function multiplyByRate(Rate $r, Rounding $mode = Rounding::HALF_UP): Money;
    public function allocate(int ...$ratios): array;   // largest-remainder, sums exactly to self
    public function percentOf(Money $base): Percent;   // (this / base) * 100 at 4 dp HALF_UP
    public function toString(): string; public function toMinor(): int; public function currency(): Currency;
}
```

Rules:
1. **No float anywhere.** Constructors accept decimal strings or integer minor units only; `float` parameters are a type error; the migration/static lint that rejects float columns (`database/11 §4.1`) is extended to reject `float` in any `Money`/`Rate`/`Percent` signature.
2. **Same-currency arithmetic only**; `CurrencyMismatch` is a programming error (500-class), never a user-facing validation.
3. **Exactness of add/subtract:** results are at currency scale by construction; no rounding ever occurs in addition or subtraction.
4. **One rounding per computation:** any rate/percentage product carries **≥ scale + 4** internal digits and is rounded **once**, at the end, to currency scale with the mode named by the caller (§5).
5. **Equality is value + currency**; `"1500.00"` and `"1500.0"` are the same `Money` (normalized at construction), but the wire (§6) accepts only the exact-scale form.
6. Serialization is always `{amount: "<exact scale string>", currency: "XXX"}` (`api/01 §2`); JSON numbers are never emitted or accepted.
7. Implementation: `bcmath`-backed (or `brick/money` with the bcmath calculator); the class is the only place that touches `bc*` functions (lint: `bcadd|bcmul|…` outside `Kernel/Shared/Money` fails).

`Rate` (e.g., commission rate, deviation cap) is a decimal string at up to 6 dp; `Percent` is a 4-dp decimal string; neither is money and neither is ever stored in a `NUMERIC(18,2)` column.

## 5. Rounding rules (normative)

| Derived amount | Rule |
|---|---|
| Any rate × amount (commission, fee-like calculations, threshold multipliers) | `HALF_UP` (half away from zero) to currency scale, once |
| Customization `difference_pct = (C − R) / R × 100` (`database/04 §4.4`) | `NUMERIC(9,4)`, `HALF_UP` at 4 dp; stored denormalized, never recomputed |
| Upward-deviation caps expressed as % of R (`domains/08 §4.4`) | cap amount = `R × pct`, `HALF_UP` to scale; comparison `C − R ≤ cap` |
| Ranking scores | not money — `NUMERIC(12,6)` per `domains/14`; unaffected |
| Splitting one amount into parts (future commission attribution across a hierarchy, allocation of a reversal across originals — none in V1) | `allocate()` largest-remainder; parts sum exactly; remainders assigned in ratio order |
| Averages in reports | computed in the report layer at 4 dp for display; never written back as money |
| Limits comparison (`domains/24`) | exact comparison at scale; bounds are inclusive |

Prohibited: banker's rounding anywhere money is produced (it is fine in analytics), rounding intermediate results, "round to nearest 5/10" conveniences in code (if a tenant wants cash-friendly amounts, it is a *limit configuration*, not arithmetic).

## 6. Wire exactness (amends `api/01 §2` and the OpenAPI `Money` schema)

Accepted input: `^-?\d{1,16}(\.\d{1,4})?$` **and** exactly `minor_units` fractional digits for the stated currency (`"1500.00"` for ETB; `"1500"` for UGX; `"1500.5"` for ETB is rejected). Output always emits exactly `minor_units` digits. Negative amounts are accepted only where the contract says so (ledger statements); every request contract in `api/02–06` is non-negative. Violations ⇒ `VALIDATION_FAILED` with `fields.amount = "SCALE"`. The OpenAPI `Money.amount` pattern becomes `^\d{1,16}(\.\d{1,4})?$` with the per-currency exactness stated in its description (closes P2-006/CON-011).

## 7. Adapter scale fidelity (amends `domains/19 §9` item 8)

Adapters declare the provider's numeric representation (`decimal_string` \| `minor_unit_integer` \| `float_json` — the last is a certification **warning**: the adapter must prove that provider values round-trip exactly for every amount at scale, or the integration is limited to amounts the provider represents exactly). Conversions go `Money::toMinor()` ↔ integer or `Money::toString()` ↔ string, never through PHP `float`. Certification item 8 becomes: 10,000 random amounts at scale (including `.01`, `.99`, maximum limits) round-trip byte-identically.

## 8. Display

Localization (grouping separators, symbol, RTL) is a rendering concern in `frontend/*` and Telegram templates; displayed strings are never parsed back into amounts (`frontend/08` binds submitted amounts to the `Money` string held in state, not to the rendered text).

## 9. Errors / Observability

`VALIDATION_FAILED` (scale), `CurrencyMismatch` (internal, alarmed), currency-not-enabled at tenant creation (`VALIDATION_FAILED`). Metrics: scale-rejection counts by surface (a spike after a partner change means their formatting changed), adapter round-trip failures (certification gate).

## 10. Tests / acceptance criteria

Property tests: `add`/`subtract` exactness and associativity; `allocate` sums exactly and is deterministic; `multiplyByRate` HALF_UP boundary cases (`.005`, `.015`, negative halves); no-float lint fixtures; wire-exactness matrix per enabled currency (0/2/3 dp); column-scale gate (enabling a 3-dp currency without EXPAND fails); adapter round-trip certification fixture. Acceptance: one `Money` class, zero `bc*`/`float` outside it (CI grep), OpenAPI pattern updated, `difference_pct` stored at 4 dp HALF_UP in fixtures.

## 11. Open decisions

None business-level. `DEC-018` records the technical defaults (HALF_UP, exact-scale wire) as resolved-by-default; the owner may object before E3.

## 12. Dependencies

`api/01 §2`, `api/02–06` (schemas), `database/02 §3.4`, `database/11` (widening path), `domains/08 §4.4`, `domains/19 §9`, `domains/24`, `frontend/08`, `implementation/03` (lints).
