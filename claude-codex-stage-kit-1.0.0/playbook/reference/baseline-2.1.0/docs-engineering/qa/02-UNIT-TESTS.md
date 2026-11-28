---
doc_id: qa/02
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---

# QA 02 — UNIT TESTS
## Pure-logic coverage: value objects, guards, gates, derivations

**Classification:** NORMATIVE inventory of unit-test obligations. Deeper suites test the same logic in context; this suite proves the pure functions in isolation, fast.
**Source requirements:** `qa/01 §2`; the domain docs' logic surfaces.

---

## 1. Scope

Framework-free (or thin) tests of deterministic logic: no DB, no Redis, no HTTP. Anything needing those belongs to `qa/03+`.

## 2. Inventory (representative-complete)

- **Money VO** (`backend/03 §2.3`): decimal arithmetic exactness, scale validation per currency, string round-trip, no-float property, comparison/rounding rules.
- **AVAILABLE computation** (`backend/04 §6`): the formula as a pure function over (balance, exposures, holds) — every debit-check list item's boundary (equal, over, under).
- **State-machine transition tables** (`domains/07/10 §20`): the declarative tables as data — legal-pair membership, illegal-pair rejection, version/reason-version predicate logic (the CAS predicate expressions unit-tested before their DB use).
- **Gate functions**: `AgentCapabilityGate` (the `domains/02 §3` matrix literally as fixture), `Deposit/WithdrawalEligibility` evaluators (`domains/12 §11`), `PresenceGate` derivation (`domains/13 §11` — pure over live-key snapshots), `CapabilityGate` (`domains/19 §5`).
- **Ledger derivations**: entry-type sign discipline (`database/03 §4.2` as a predicate), balance_after arithmetic, customization type derivation from R/C.
- **Reason resolver** version-handshake logic (`domains/11 §6` pure part).
- **PendingReversal evaluation** ordering logic (oldest-first stop-at-first-unfit as a pure function over an obligation list + balance — `domains/06 §6`).
- **Idempotency key lifecycle** state (`frontend/08 §5` `useIntent` reducer — client unit).
- **Masking/formatting utils**, envelope builders, error-mapping tables (`backend/03 §8`).
- **Ranking component math** (`domains/14 §4` — pure over inputs; formula/config injected).

## 3. Standards

Table-driven where the domain provides a table (the gate matrices *are* the fixtures — a divergence between code and doc-table fails here first); property-style for arithmetic (money, balance chains) even at unit level; no mocking of pure collaborators (only inject config/clock); fast (<ms each) so they run on every save.

## 4. Acceptance criteria

Every pure gate/derivation named in a domain doc has a unit test whose fixture is the doc's table (matrix-linked); Money VO and AVAILABLE have property-grade unit coverage; zero unit test touches DB/Redis/HTTP (lint on test imports).

## 5. Dependencies

`qa/01`, `backend/03/04`, `domains/02/06/07/10/11/12/13/14/19`.

## Release 2.0 conformance obligations (CHG-0007)

Money and pure-rule additions: all12 type labels/signs, policy predicates, exact normal/correction payload hashing, immutable preview tuple, full writeoff/full recovery equality, per-limit date-basis resolution, source/currency-safe metric arithmetic and null availability. Fixture examples are in qa/08 and domains24/30/31; no mocked DB unit test substitutes for concurrency/constraint integration.

Business metric scope fixture: one tenant with both SANDBOX and PRODUCTION integrations contributes only PRODUCTION traffic; historical certified/inactive tenant handling follows domains/20 §8.1; missing lifecycle/classification evidence returns UNAVAILABLE rather than guessed zero.

