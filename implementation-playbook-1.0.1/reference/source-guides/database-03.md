# Source guide — database/03

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md](../baseline-2.1.0/docs-engineering/database/03-FINANCIAL-LEDGER-SCHEMA.md). SHA-256: `d02f5ee1ff1ed4f9cfecc435a4a5814ed61c4246d8660479d53d9f1138c40ea3`.

Primary planning allocation: [E3](../../engineering/E03/README.md). Consuming work packages: [E3.02](../../engineering/E03/E3.02/README.md), [E3.04](../../engineering/E03/E3.04/README.md), [E3.05](../../engineering/E03/E3.05/README.md), [E3.06](../../engineering/E03/E3.06/README.md), [E3.07](../../engineering/E03/E3.07/README.md), [E3.09](../../engineering/E03/E3.09/README.md), [E5.03](../../engineering/E05/E5.03/README.md), [E6.01](../../engineering/E06/E6.01/README.md), [E6.02](../../engineering/E06/E6.02/README.md), [E6.03](../../engineering/E06/E6.03/README.md), [E6.04](../../engineering/E06/E6.04/README.md), [E7.06](../../engineering/E07/E7.06/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [E8.05](../../engineering/E08/E8.05/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E8.07](../../engineering/E08/E8.07/README.md), [E13.03](../../engineering/E13/E13.03/README.md), [E14.05](../../engineering/E14/E14.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC030-S001: Document preamble and metadata](#src030-s001)
- [SRC030-S002: DATABASE 03 — FINANCIAL LEDGER SCHEMA](#src030-s002)
- [SRC030-S003: Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry](#src030-s003)
- [SRC030-S004: 1. Purpose](#src030-s004)
- [SRC030-S005: 2. Scope / Non-goals](#src030-s005)
- [SRC030-S006: 3. `agent_float_accounts`](#src030-s006)
- [SRC030-S007: 4. `agent_float_ledger_entries`](#src030-s007)
- [SRC030-S008: 4.1 Immutability enforcement](#src030-s008)
- [SRC030-S009: 5. `routing_exposures` and `float_holds`](#src030-s009)
- [SRC030-S010: 6. `pending_reversals`](#src030-s010)
- [SRC030-S011: 7. `external_transaction_refs` (unified registry)](#src030-s011)
- [SRC030-S012: 8. Concurrency posture summary](#src030-s012)
- [SRC030-S013: 9. Observability](#src030-s013)
- [SRC030-S014: 10. Tests / acceptance criteria](#src030-s014)
- [SRC030-S015: 11. Open decisions](#src030-s015)
- [SRC030-S016: 12. Dependencies / implementation notes](#src030-s016)
- [SRC030-S017: 12A. External-reference registry outcome transitions (MR-017)](#src030-s017)
- [SRC030-S018: Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0](#src030-s018)
- [SRC030-S019: 12B. Transfer and debt integrity extensions (CHG-0007)](#src030-s019)

<a id="src030-s001"></a>

## SRC030-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: database/03
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.4.0
---


---

<a id="src030-s002"></a>

## SRC030-S002 — DATABASE 03 — FINANCIAL LEDGER SCHEMA

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DATABASE 03 — FINANCIAL LEDGER SCHEMA

---

<a id="src030-s003"></a>

## SRC030-S003 — Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry

Original source lines 11–17. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Physical design of the money core: float accounts, ledger, exposures, holds, PendingReversals, external-reference registry

**Classification:** NORMATIVE. Normative owner of the physical design of the six financial-core tables and their immutability enforcement. Transaction/locking behavior against these tables is owned by `backend/04-FINANCIAL-TRANSACTION-PATTERNS.md`; ledger *business semantics* by `domains/05-DIGITAL-FLOAT-LEDGER.md`; PendingReversal lifecycle by `domains/06-PENDING-REVERSALS.md`.
**Source requirements:** Spec §8, §12.3, §30.9, §34, §38.2–38.6, §46.

---


---

<a id="src030-s004"></a>

## SRC030-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give the money core a physical shape that makes the Spec §46 invariants either impossible to violate (constraints) or impossible to violate silently (detection), under the exact concurrency patterns of `backend/04`.


---

<a id="src030-s005"></a>

## SRC030-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

Six tables + their triggers, grants, and indexes. Not here: flow logic, reconciliation job design (`operations/03`), reporting projections (`domains/20`).


---

<a id="src030-s006"></a>

## SRC030-S006 — 3. `agent_float_accounts`

Original source lines 26–53. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. `agent_float_accounts`

```sql
CREATE TABLE agent_float_accounts (
  id              BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id       BIGINT NOT NULL,
  agent_id        BIGINT NOT NULL,
  currency        CHAR(3) NOT NULL,
  ledger_balance  NUMERIC(18,2) NOT NULL DEFAULT 0
                    CHECK (ledger_balance >= 0),          -- Spec §46.2: never negative
  last_sequence   BIGINT NOT NULL DEFAULT 0,             -- monotonic ledger cursor
  version         BIGINT NOT NULL DEFAULT 0,             -- optimistic guard for readers
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, id),
  CONSTRAINT ux_float_account UNIQUE (tenant_id, agent_id, currency),
  FOREIGN KEY (tenant_id, agent_id) REFERENCES agents (tenant_id, id)
);
```

Design notes:

1. **This row is the financial serialization point.** Every flow that debits, credits, holds, or exposes float takes `SELECT … FOR UPDATE` on it (lock position 2, `backend/04 §5`). All contention concentrates here deliberately — correctness over throughput (Spec §29.8: scaling never replaces financial serialization). Hot-row mitigation options (without weakening the lock) live in `database/10`.
2. **`ledger_balance` is a projection, not truth.** Truth is the ledger. The projection is updated in the same statement set that appends the entry, under the lock; equality with full replay is a standing reconciliation check (Spec §34.1) and a property test.
3. **`last_sequence`** is incremented under the lock and written into the new ledger row — this is what makes the per-account sequence gapless and monotonic (Spec §46.1.4) despite concurrent writers.
4. The `ledger_balance >= 0` CHECK is a genuine backstop: any code path that would drive the projection negative (a Flow bug bypassing the AVAILABLE/ balance guard) aborts the transaction at commit rather than persisting a negative balance.
5. One account per (tenant, agent, currency); V1 has one currency per tenant, so effectively one per agent — the constraint still protects against duplicates and is future-proof.


---

<a id="src030-s007"></a>

## SRC030-S007 — 4. `agent_float_ledger_entries`

Original source lines 54–135. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. `agent_float_ledger_entries`

```sql
CREATE TABLE agent_float_ledger_entries (
  id                    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id             BIGINT NOT NULL,
  float_account_id      BIGINT NOT NULL,
  sequence              BIGINT NOT NULL,
  entry_type            TEXT NOT NULL CHECK (entry_type IN
                          ('DEPOSIT_DEBIT','WITHDRAWAL_CREDIT','MANUAL_DEPOSIT_DEBIT',
                           'ADMIN_TOPUP','ADMIN_DEDUCTION','COMMISSION_CREDIT',
                           'ADJUSTMENT_CREDIT','ADJUSTMENT_DEBIT','REVERSAL',
                           'WITHDRAWAL_EXCEPTION_CREDIT','TRANSFER_OUT','TRANSFER_IN')),  -- exception credit is Flow24 finality-class; transfer legs are separate Flow25 non-finality types
  amount                NUMERIC(18,2) NOT NULL CHECK (amount <> 0), -- signed
  balance_after         NUMERIC(18,2) NOT NULL CHECK (balance_after >= 0),
  currency              CHAR(3) NOT NULL,
  transaction_reference TEXT,               -- DP-/WD-/MD- ref for finality entries (globally unique ULID-based, database/02 §3.1)
  operation_reference   TEXT,               -- permanent Kind-2 dedup for staff/batch entries (audit P0-003/INV-014)
  provider_operation_id BIGINT REFERENCES provider_operations(id),
  reversal_of           BIGINT REFERENCES agent_float_ledger_entries(id),
  transfer_id           BIGINT, -- composite FK added after float_transfers; transfer-only, domains/31
  actor_type            TEXT NOT NULL CHECK (actor_type IN
                          ('AGENT','TENANT_USER','SAAS_USER','SYSTEM')),
  actor_id              BIGINT,
  reason                TEXT,
  correlation_id        TEXT NOT NULL,
  created_at            TIMESTAMPTZ NOT NULL DEFAULT now(),
  FOREIGN KEY (tenant_id, float_account_id)
    REFERENCES agent_float_accounts (tenant_id, id),
  UNIQUE (tenant_id, id),
  CONSTRAINT ux_ledger_sequence UNIQUE (float_account_id, sequence)
);

-- Sign discipline: debit types negative, credit types negative/positive respectively.
ALTER TABLE agent_float_ledger_entries ADD CONSTRAINT ck_ledger_sign CHECK (
  (entry_type IN ('DEPOSIT_DEBIT','MANUAL_DEPOSIT_DEBIT','ADMIN_DEDUCTION',
                  'ADJUSTMENT_DEBIT','TRANSFER_OUT') AND amount < 0)
  OR
  (entry_type IN ('WITHDRAWAL_CREDIT','ADMIN_TOPUP','COMMISSION_CREDIT',
                  'ADJUSTMENT_CREDIT','WITHDRAWAL_EXCEPTION_CREDIT','TRANSFER_IN') AND amount > 0)  -- R2-001
  OR (entry_type = 'REVERSAL')                       -- either sign; references original
);

-- Exactly-once financial finality per transaction (Spec §46.1.6–8):
CREATE UNIQUE INDEX ux_ledger_finality
  ON agent_float_ledger_entries (tenant_id, transaction_reference, entry_type)  -- tenant-scoped (audit P0-002/INV-015)
  WHERE entry_type IN ('DEPOSIT_DEBIT','WITHDRAWAL_CREDIT','MANUAL_DEPOSIT_DEBIT','WITHDRAWAL_EXCEPTION_CREDIT');

-- Finality entries must carry their references:
ALTER TABLE agent_float_ledger_entries ADD CONSTRAINT ck_finality_refs CHECK (
  (entry_type NOT IN ('DEPOSIT_DEBIT','WITHDRAWAL_CREDIT','MANUAL_DEPOSIT_DEBIT',
                      'WITHDRAWAL_EXCEPTION_CREDIT'))
  OR (entry_type IN ('DEPOSIT_DEBIT','WITHDRAWAL_CREDIT','MANUAL_DEPOSIT_DEBIT')
      AND transaction_reference IS NOT NULL AND provider_operation_id IS NOT NULL)
  OR (entry_type = 'WITHDRAWAL_EXCEPTION_CREDIT' AND transaction_reference IS NOT NULL)
      -- provider_operation_id nullable for the LAPSED case; set to the failed confirm op where present (R2-008;
      -- NOT NULL reference keeps the row inside ux_ledger_finality — NULLs would bypass it)
);

-- Reversal integrity: REVERSAL ⟺ reversal_of set; at most one reversal per original:
ALTER TABLE agent_float_ledger_entries ADD CONSTRAINT ck_reversal_ref CHECK (
  (entry_type = 'REVERSAL') = (reversal_of IS NOT NULL)
);
CREATE UNIQUE INDEX ux_one_reversal_per_original
  ON agent_float_ledger_entries (reversal_of) WHERE reversal_of IS NOT NULL;
```

Design notes:

0. **Reference + staff-op dedup corrections (external audit, accepted):** finality uniqueness is tenant-scoped (`tenant_id` leads the index) as defense-in-depth alongside globally-unique ULID references (`database/02 §3.1` — DEC-001 option c). Staff/batch entry types gain permanent Kind-2 dedup:
```sql
CREATE UNIQUE INDEX ux_ledger_operation_ref
  ON agent_float_ledger_entries (tenant_id, operation_reference)
  WHERE operation_reference IS NOT NULL;   -- no entry_type: direction is part of the intent the key identifies (recheck R-010)   -- ADMIN_TOPUP/DEDUCTION/ADJUSTMENT_*/COMMISSION_CREDIT/REVERSAL
```
Every staff-initiated flow (17–21) supplies `operation_reference` (client UUID; commission batches use `agent:period`); replay after Kind-1 cache expiry appends nothing (INV-014). Registry outcome transitions per usage: MR-017 table to follow with the P1 batch.
1. **`ux_ledger_finality` is the last line of defense** for exactly-once money. Every duplicate-finality race in `backend/04 §30.3` (late callback vs recovery worker vs original thread) terminates here if all CAS guards were somehow passed. It is a *partial* unique index because non-finality types (top-ups, adjustments) legitimately repeat per agent and carry no transaction_reference obligation.
2. **`ck_ledger_sign`** makes entry-type/direction mismatches unrepresentable — an `ADMIN_TOPUP` with a negative amount is a bug that now cannot persist.
3. **`balance_after` chain** (`balance_after(n) = balance_after(n−1) + amount(n)`, Spec §46.1.5) cannot be a CHECK (needs the previous row); it is app-computed under the account lock and doubly verified: property tests + full-replay reconciliation. `balance_after >= 0` *is* checkable and is the row-level twin of the account projection CHECK.
4. **`provider_operation_id`** implements the provider/ledger coupling invariant (Spec §46.5.8) in the DB direction (no finality entry without a recorded provider operation); the converse direction (no SUCCESS financial provider op without its ledger entry) is a reconciliation query (`operations/03`).
5. **REVERSAL** rows reference originals; originals are never touched (Spec §46.1.9). `ux_one_reversal_per_original` pairs with `pending_reversals` uniqueness (§6) so an entry can never be reversed twice through either path — the app additionally guards "no REVERSAL where a PendingReversal is OUTSTANDING or WRITTEN_OFF for the same original" (cross-table, §10.2 class).


---

<a id="src030-s008"></a>

## SRC030-S008 — 4.1 Immutability enforcement

Original source lines 136–151. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 4.1 Immutability enforcement

```sql
REVOKE UPDATE, DELETE ON agent_float_ledger_entries FROM app_rw;

CREATE FUNCTION forbid_mutation() RETURNS trigger AS $$
BEGIN RAISE EXCEPTION 'ledger entries are append-only'; END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER tg_ledger_append_only
  BEFORE UPDATE OR DELETE ON agent_float_ledger_entries
  FOR EACH ROW EXECUTE FUNCTION forbid_mutation();
```

Grant revocation is the primary control (Spec §38.2: application role must not UPDATE/DELETE); the trigger covers superuser-adjacent mistakes and future role drift. The same pattern applies to `audit_events`, `transaction_state_events`, all `*_snapshots`, and `deposit_customization_metadata`.


---

<a id="src030-s009"></a>

## SRC030-S009 — 5. `routing_exposures` and `float_holds`

Original source lines 152–211. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. `routing_exposures` and `float_holds`

```sql
CREATE TABLE routing_exposures (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT NOT NULL,
  float_account_id BIGINT NOT NULL,
  deposit_id       BIGINT NOT NULL,
  amount           NUMERIC(18,2) NOT NULL CHECK (amount > 0),
  status           TEXT NOT NULL DEFAULT 'ACTIVE'
                     CHECK (status IN ('ACTIVE','RELEASED','CONVERTED_TO_HOLD',
                                       'PARTIALLY_CONVERTED')),
  released_amount  NUMERIC(18,2) NOT NULL DEFAULT 0 CHECK (released_amount >= 0),
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  resolved_at      TIMESTAMPTZ,
  FOREIGN KEY (tenant_id, float_account_id)
    REFERENCES agent_float_accounts (tenant_id, id),
  FOREIGN KEY (tenant_id, deposit_id) REFERENCES deposit_requests (tenant_id, id),
  CONSTRAINT ux_exposure_per_deposit UNIQUE (deposit_id)
);
CREATE INDEX ix_exposure_active
  ON routing_exposures (float_account_id, amount) WHERE status = 'ACTIVE';

CREATE TABLE float_holds (
  id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id        BIGINT NOT NULL,
  float_account_id BIGINT NOT NULL,
  source_type      TEXT NOT NULL CHECK (source_type IN ('DEPOSIT','MANUAL_DEPOSIT')),
  source_id        BIGINT NOT NULL,
  amount           NUMERIC(18,2) NOT NULL CHECK (amount > 0),
  status           TEXT NOT NULL DEFAULT 'ACTIVE'
                     CHECK (status IN ('ACTIVE','RELEASED','CONVERTED')),
  converted_ledger_entry_id BIGINT REFERENCES agent_float_ledger_entries(id),
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  resolved_at      TIMESTAMPTZ,
  FOREIGN KEY (tenant_id, float_account_id)
    REFERENCES agent_float_accounts (tenant_id, id),
  CONSTRAINT ux_hold_per_source UNIQUE (source_type, source_id),
  CONSTRAINT ck_converted_has_entry CHECK
    ((status = 'CONVERTED') = (converted_ledger_entry_id IS NOT NULL))
);
CREATE INDEX ix_hold_active
  ON float_holds (float_account_id, amount) WHERE status = 'ACTIVE';
CREATE INDEX ix_hold_aging ON float_holds (created_at) WHERE status = 'ACTIVE';
```

Design notes:

1. **AVAILABLE computation** (`backend/04 §6`) is `ledger_balance − SUM(active exposures) − SUM(active holds)` via the two partial indexes, executed inside the account-locked transaction — index-only scans keep this cheap even for busy agents. Denormalized `active_exposure_total`/`active_hold_total` columns on the account are an *optional* optimization: if enabled they are maintained in the same locked statement set and cross-checked by reconciliation; V1 starts without them.
2. **One exposure per deposit / one hold per source** — uniqueness prevents duplicate reservation of the same request under any retry pattern.
3. **`ck_converted_has_entry`** couples hold conversion to its ledger entry (invariant Spec §46.3: every hold ends RELEASED or CONVERTED, and converted maps to exactly one entry — the UNIQUE on `converted_ledger_entry_id` below completes it):

```sql
CREATE UNIQUE INDEX ux_hold_entry ON float_holds (converted_ledger_entry_id)
  WHERE converted_ledger_entry_id IS NOT NULL;
```

4. **Terminal-state hygiene** (no terminal transaction with ACTIVE exposure/hold, Spec §34.2) is cross-table ⇒ detection class: a scheduled hygiene sweep joins active exposures/holds to terminal-status parents and raises P1; `ix_hold_aging` additionally feeds the aged-hold alarm regardless of parent state (Spec §46.3).
5. **Partial-conversion accounting** (downward customization, Flow 3): `PARTIALLY_CONVERTED` + `released_amount` records the split; the hold row carries the confirmed amount; reconciliation verifies `exposure.amount = hold.amount + released_amount` for that pairing.


---

<a id="src030-s010"></a>

## SRC030-S010 — 6. `pending_reversals`

Original source lines 212–256. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. `pending_reversals`

```sql
CREATE TABLE pending_reversals (
  id                       BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id                BIGINT NOT NULL,
  float_account_id         BIGINT NOT NULL,
  original_ledger_entry_id BIGINT NOT NULL
                             REFERENCES agent_float_ledger_entries(id),
  amount                   NUMERIC(18,2) NOT NULL CHECK (amount > 0),
  reason                   TEXT NOT NULL,
  evidence_refs            JSONB,
  created_by               BIGINT NOT NULL,
  status                   TEXT NOT NULL DEFAULT 'OUTSTANDING'
                             CHECK (status IN ('OUTSTANDING','POSTED','WRITTEN_OFF')),
  posted_reversal_entry_id BIGINT REFERENCES agent_float_ledger_entries(id),
  created_at               TIMESTAMPTZ NOT NULL DEFAULT now(),
  posted_at                TIMESTAMPTZ,
  written_off_case_id      BIGINT, -- composite FK after debt_write_off_cases creation
  written_off_at           TIMESTAMPTZ,
  UNIQUE (tenant_id, id),
  FOREIGN KEY (tenant_id, float_account_id)
    REFERENCES agent_float_accounts (tenant_id, id),
  CONSTRAINT ux_pending_per_original UNIQUE (original_ledger_entry_id),
  CONSTRAINT ck_posted_has_entry CHECK
    ((status = 'POSTED') = (posted_reversal_entry_id IS NOT NULL AND posted_at IS NOT NULL)),
  CONSTRAINT ck_nonposted_no_entry CHECK (status='POSTED' OR (posted_reversal_entry_id IS NULL AND posted_at IS NULL)),
  CONSTRAINT ck_writtenoff_case CHECK (
    (status='WRITTEN_OFF' AND written_off_case_id IS NOT NULL AND written_off_at IS NOT NULL) OR
    (status<>'WRITTEN_OFF' AND written_off_case_id IS NULL AND written_off_at IS NULL))
);
CREATE INDEX ix_pending_outstanding
  ON pending_reversals (float_account_id, created_at, id) WHERE status = 'OUTSTANDING';
CREATE UNIQUE INDEX ux_pending_posted_entry
  ON pending_reversals (posted_reversal_entry_id)
  WHERE posted_reversal_entry_id IS NOT NULL;
```

Design notes:

1. `ux_pending_per_original` = Spec §38.4 rule 1. Combined with §4's `ux_one_reversal_per_original`, an original entry admits at most one reversal *path*; the app-level cross-check (no direct REVERSAL while OUTSTANDING or WRITTEN_OFF exists) closes the remaining window.
2. `ix_pending_outstanding` supports Flow 23's `(created_at,id)` oldest-first scan under the account lock, both in the shared credit-posting closure and the explicitly authorized staff evaluator (`domains/06`). The staff evaluator posts no synthetic credit and persists its permanent execution receipt (`database/02 §5.17`). All entry points acquire report admission before account/agent/obligation locks; write-off and recovery use the same account serialization. An approval endpoint must not lock an obligation/case/approval and then request its account.
3. **No partial posting is representable:** the obligation has no "remaining amount" column by design — one row, one full REVERSAL entry, one `posted_reversal_entry_id` (Spec §46.5.2). Amount mismatch between obligation and posted entry is reconciliation-checked.
4. Rows are never deleted; POSTED rows record ledger recovery; WRITTEN_OFF rows record full policy-authorized resolution without any ledger recovery (`domains/30`). Reconciliation reports OUTSTANDING separately from ledger (Spec §38.4 rule 10). Aging alerts key off `created_at` where OUTSTANDING (Spec §38.4 starvation note; recourse policy is OPEN BUSINESS DECISION, Spec §50.1.1).


---

<a id="src030-s011"></a>

## SRC030-S011 — 7. `external_transaction_refs` (unified registry)

Original source lines 257–285. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. `external_transaction_refs` (unified registry)

```sql
CREATE TABLE external_transaction_refs (
  id            BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id     BIGINT NOT NULL REFERENCES tenants(id),
  scope_key     TEXT NOT NULL,        -- payment-method/provider scope; adapter may widen
  ref_norm      TEXT NOT NULL,        -- normalized reference (trim/case/format rules)
  ref_token     TEXT,                 -- keyed-HMAC token when raw ref is sensitive (§38.6)
  usage_type    TEXT NOT NULL CHECK (usage_type IN
                  ('DEPOSIT_SUBMISSION','MANUAL_DEPOSIT','WITHDRAWAL_PAYOUT')),
  source_id     BIGINT NOT NULL,      -- owning transaction row id
  outcome       TEXT NOT NULL DEFAULT 'ACTIVE'
                  CHECK (outcome IN ('ACTIVE','SUCCESSFUL','TERMINAL_FAILED')),
  created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT ux_external_ref UNIQUE (tenant_id, scope_key, ref_norm)
);
CREATE INDEX ix_extref_lookup ON external_transaction_refs (tenant_id, ref_norm);
```

Design notes:

1. **One registry for all four usages** (normal/customized deposit submission, manual deposit, withdrawal payout — Spec §12.8, §16.5): the `ux_external_ref` insert is lock-order position 4 in every flow that consumes a reference (Flows 5, 11, 14 + deposit submission).
2. **Reuse policy** (active/successful ⇒ reject; terminal-failed ⇒ reusable only under explicit policy): the unique constraint blocks *all* reuse at insert; policy-permitted reuse of a TERMINAL_FAILED reference is implemented as an app-mediated *supersede* (update outcome trail + insert linked row with a policy-versioned scope suffix) — never by deleting the original row. Every attempted reuse, permitted or not, emits a fraud signal (Spec §12.8).
3. **Normalization** (`ref_norm`) rules are per-method adapter config (strip separators, case-fold) and versioned; collision-safety of normalization is a certification test (Spec §38.6 note).
4. **Sensitive references** store `ref_token` (keyed HMAC) with `ref_norm` replaced by the token under the same uniqueness — supported per Spec §38.6; the choice is per data-class retention policy.
5. **Permanence:** rows never expire (permanent finality dedup class, Spec §30.9); cross-tenant duplicate analytics for SaaS risk read this table through the audited SaaSContext escape hatch, flag-only (Spec §12.8, §22.4).


---

<a id="src030-s012"></a>

## SRC030-S012 — 8. Concurrency posture summary

Original source lines 286–295. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Concurrency posture summary

| Table | Lock discipline |
|---|---|
| `agent_float_accounts` | `FOR UPDATE` in every money flow (position 2); all sums/appends under it |
| `agent_float_ledger_entries` | INSERT-only under account lock; never locked itself |
| `routing_exposures` / `float_holds` | `FOR UPDATE` on the specific transaction's rows (position 3); conservative release without account lock permitted per `backend/04 §5` proof rule |
| `pending_reversals` | `FOR UPDATE` inside Flow 23's already-account-locked closure only |
| `external_transaction_refs` | no lock waits — uniqueness-violation on INSERT is the arbitration |


---

<a id="src030-s013"></a>

## SRC030-S013 — 9. Observability

Original source lines 296–299. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Observability

Emit per-account gauges from reconciliation (not from hot paths): AVAILABLE, active exposure/hold totals, outstanding PendingReversal count+age, projection-vs-replay drift (must be zero; nonzero ⇒ P1). Hot-path counters: ledger appends by entry_type, finality-unique-violation count (should be ~0; spikes indicate guard regressions), registry rejection count by usage_type.


---

<a id="src030-s014"></a>

## SRC030-S014 — 10. Tests / acceptance criteria

Original source lines 300–303. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Tests / acceptance criteria

`qa/05` property suites bound to this schema: sequence gaplessness per account under 100-way concurrency; balance_after chain equality; replay equality; sign-discipline fuzz (every entry_type × sign combination); duplicate-finality injection (two Phase-C executors racing — exactly one row); hold/exposure lifecycle exhaustiveness (every row ends RELEASED/CONVERTED); PendingReversal oldest-first ordering and stop-at-first-unfit; registry reuse matrix (ACTIVE/SUCCESSFUL/TERMINAL_FAILED × policy on/off). Constraint-violation tests for every DDL constraint above. Acceptance: all Spec §46.1–46.3 and §46.5.1–2, 5–9 invariants trace to a constraint or test here (recorded in `97-CONSISTENCY-MATRIX.md`).


---

<a id="src030-s015"></a>

## SRC030-S015 — 11. Open decisions

Original source lines 304–307. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Open decisions

PendingReversal recourse (Spec §50.1.1) — schema complete regardless of the policy. Sensitive-reference tokenization default (which methods' refs are PII-classed) — retention register (`database/02 §8`, ODR §50.8).


---

<a id="src030-s016"></a>

## SRC030-S016 — 12. Dependencies / implementation notes

Original source lines 308–312. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies / implementation notes

Deploys in the Foundation epic before any transaction tables reference it. `ledgerAppend()` (`backend/04 §36`) is the only code path allowed to INSERT ledger rows — enforced by code review checklist + a static rule (no other call sites for the insert builder). The `forbid_mutation` trigger function is shared by all append-only tables.



---

<a id="src030-s017"></a>

## SRC030-S017 — 12A. External-reference registry outcome transitions (MR-017)

Original source lines 313–323. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12A. External-reference registry outcome transitions (MR-017)

| Usage | ACTIVE → SUCCESSFUL | ACTIVE → TERMINAL_FAILED | Notes |
|---|---|---|---|
| DEPOSIT_SUBMISSION | deposit CONFIRMED (Phase C commit) | PAYMENT_NOT_FOUND · FAILED_PROVIDER | EXPIRED-after-submit is impossible (expiry is AWAITING_PAYMENT-only); supersede policy (D-L4) consults this outcome |
| MANUAL_DEPOSIT | manual deposit CONFIRMED | FAILED_PROVIDER | |
| WITHDRAWAL_PAYOUT | withdrawal CONFIRMED · EXCEPTION_RESOLVED_CREDIT_AGENT | EXCEPTION_RESOLVED_UNPAID (post-review) | row stands under review during EXCEPTION_REVIEW |

Transitions occur in the same commit as the owning state transition; a SUCCESSFUL row never reverts.



---

<a id="src030-s018"></a>

## SRC030-S018 — Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0

Original source lines 324–327. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (CHG-0005) — `operation_reference` consumers added by release 1.5.0

`ux_ledger_operation_ref (tenant_id, operation_reference)` (§4) now also carries: funding-request executions — `operation_reference = 'FFR-' || float_funding_requests.reference` written by the Flow 17/18 execution (`domains/29 §5`; a replayed approval appends nothing); and provider-reversal re-credits via Flow 21 (`domains/25 §4.3`, already covered by `ux_one_reversal_per_original`). `agent_float_ledger_entries.created_at` is the finality instant consumed by the tenant control projection (`domains/26 §3`) and the reconciliation feed (`api/02 §7`). No DDL change.


---

<a id="src030-s019"></a>

## SRC030-S019 — 12B. Transfer and debt integrity extensions (CHG-0007)

Original source lines 328–344. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E3.06, E3.07, E3.09, E5.03, E6.01, E6.02, E6.03, E6.04, E7.06, E8.02, E8.05, E8.06, E8.07, E13.03, E14.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12B. Transfer and debt integrity extensions (CHG-0007)

The ledger catalog now contains12 entries; business semantics → `domains/05`, balanced transfer flow → `backend/04` Flow25. Transfer entries require non-null transfer_id, no provider-operation or reversal link, signed amounts and exact per-leg operation references (`FT-…-OUT`, `FT-…-IN`). They are not provider finality entries and must not be included in provider-wallet reconciliation sums. `float_transfers` and paired cross-tenant constraints are in `database/02 §5.18`.

```sql
ALTER TABLE agent_float_ledger_entries ADD CONSTRAINT ck_transfer_reference CHECK (
 (entry_type IN ('TRANSFER_OUT','TRANSFER_IN') AND transfer_id IS NOT NULL
   AND operation_reference IS NOT NULL AND transaction_reference IS NULL
   AND provider_operation_id IS NULL AND reversal_of IS NULL)
 OR (entry_type NOT IN ('TRANSFER_OUT','TRANSFER_IN') AND transfer_id IS NULL));
CREATE UNIQUE INDEX ux_transfer_leg ON agent_float_ledger_entries (tenant_id,transfer_id,entry_type)
 WHERE transfer_id IS NOT NULL;
```

A transfer row and both entries are one transaction, including recipient Flow23 effects when applicable. Deferred integrity checks must verify each POSTED transfer has exactly one matching OUT/IN, correct accounts/currency, equal opposite amounts, reference suffixes and linkage. The rule is bidirectional: every TRANSFER_OUT/IN row resolves to a POSTED transfer and is exactly the entry referenced by that transfer's out_entry_id/in_entry_id. A non-POSTED transfer has no linked ledger legs, including links discovered from the ledger side. Deferred triggers evaluate affected transfers for writes to either table; reject orphan, mismatched or unposted legs at commit. These checks enforce relationships, not business approval policy. Reconciliation independently verifies pairs and no net tenant float creation. Generic Flow21/22 reversal eligibility excludes either transfer leg; only a linked full correction transfer is allowed.

WRITTEN_OFF obligations are excluded from Flow23 recovery selection but remain permanent blocking evidence against a later direct reversal of the same original. Their policy/case/evidence remains visible to authorized staff; no balance is credited by write-off. Later full external recovery is a separate evidence fact with no ledger write (`domains/30`). Original amounts remain immutable and no partial obligation column is introduced. Transfer and write-off timestamps follow the admitted publication-time discipline of `domains/20`/`database/01`, not an assertion that now() is commit time.
