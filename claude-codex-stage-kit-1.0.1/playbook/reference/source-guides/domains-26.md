# Source guide — domains/26

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md](../baseline-2.1.0/docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md). SHA-256: `af8292c2982d849560d096a7d5b43cd03327d7c846ed193ec1b1bcb3e93620e9`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E3.09](../../engineering/E03/E3.09/README.md), [E8.09](../../engineering/E08/E8.09/README.md), [E13.05](../../engineering/E13/E13.05/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [E15.01](../../engineering/E15/E15.01/README.md), [U14.01](../../ui/U14/U14.01/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U14.03](../../ui/U14/U14.03/README.md), [U14.04](../../ui/U14/U14.04/README.md), [U14.05](../../ui/U14/U14.05/README.md), [U14.06](../../ui/U14/U14.06/README.md), [U14.07](../../ui/U14/U14.07/README.md), [U14.08](../../ui/U14/U14.08/README.md), [U14.09](../../ui/U14/U14.09/README.md), [U14.10](../../ui/U14/U14.10/README.md), [U14.11](../../ui/U14/U14.11/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U14.13](../../ui/U14/U14.13/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC064-S001: Document preamble and metadata](#src064-s001)
- [SRC064-S002: DOMAINS 26 — TENANT FLOAT CONTROL TOTALS AND CLOSING](#src064-s002)
- [SRC064-S003: The identity that ties every agent ledger to the tenant's own books — as a projection, not a second ledger](#src064-s003)
- [SRC064-S004: 1. Purpose](#src064-s004)
- [SRC064-S005: 2. Scope / Non-goals](#src064-s005)
- [SRC064-S006: 3. The control identity (normative)](#src064-s006)
- [SRC064-S007: 4. Closing statement (Spec §34.4, §23.2)](#src064-s007)
- [SRC064-S008: 5. Projection (read model — `domains/20 §4` discipline)](#src064-s008)
- [SRC064-S009: 6. Reconciliation (`operations/03 §2` — new row "Tenant control totals", nightly + on demand)](#src064-s009)
- [SRC064-S010: 7. Surfaces](#src064-s010)
- [SRC064-S011: 8. Errors / Observability](#src064-s011)
- [SRC064-S012: 9. Edge cases](#src064-s012)
- [SRC064-S013: 10. Tests / acceptance criteria](#src064-s013)
- [SRC064-S014: 11. Open decisions](#src064-s014)
- [SRC064-S015: 12. Dependencies](#src064-s015)
- [SRC064-S016: 13. Bounded daily capture and period assembly (CHG-0008; RW-001)](#src064-s016)

<a id="src064-s001"></a>

## SRC064-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/26
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src064-s002"></a>

## SRC064-S002 — DOMAINS 26 — TENANT FLOAT CONTROL TOTALS AND CLOSING

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 26 — TENANT FLOAT CONTROL TOTALS AND CLOSING

---

<a id="src064-s003"></a>

## SRC064-S003 — The identity that ties every agent ledger to the tenant's own books — as a projection, not a second ledger

Original source lines 11–17. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The identity that ties every agent ledger to the tenant's own books — as a projection, not a second ledger

**Classification:** NORMATIVE. Normative owner of: the tenant control identity (§3), the closing statement definition (§4), the control-total projection and its reconciliation row (§5–§6), and the tenant-facing surfaces (§7). Ledger semantics stay with `domains/05`; reporting integrity rules with `domains/20`; reconciliation principles with `operations/03`. Resolves `DEC-010` at the technical level: **no double-entry ledger, no settlement engine, no money movement** (Spec §1 exclusions, §8.1–8.2, §49.16–49.17).
**Source requirements:** Spec §8 (float model), §23.2 (closing computation), §34.1 (replay equality), §34.4 (closing report), §38.4 rule 10 (obligations reported separately); `domains/05 §3` (four numbers), `domains/06 §7`, `domains/20 §2` (basis labels incl. time basis).

---


---

<a id="src064-s004"></a>

## SRC064-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Each agent ledger remains single-entry; most counter-effects are external. Flow 25 now links two equal and opposite agent entries for an internal transfer without creating a tenant ledger. Nothing in the library let a tenant answer "how much do I owe my agents right now, and does that match what my bank statements say I collected and paid?" This document defines that number, how it is produced, how it is proven, and how it is shown — without adding accounts to the ledger.


---

<a id="src064-s005"></a>

## SRC064-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: identity, period closing, projection, reconciliation, surfaces, exports. Not in scope: SaaS fees/pricing (unmodeled — `business/96` B-5), FX, provider-wallet reconciliation (journal-based, `operations/03` addendum), agent statements (`domains/05 §7`), funding-request workflow (`domains/29`).


---

<a id="src064-s006"></a>

## SRC064-S006 — 3. The control identity (normative)

Original source lines 26–50. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. The control identity (normative)

For tenant *t*, period *P* on the **finality time basis** (`domains/20` time-basis rule; the entry's `created_at` is the finality instant for finality-class types):

```text
closing_liability(t,P) = opening_liability(t,P)
   + Σ ADMIN_TOPUP
   − Σ ADMIN_DEDUCTION
   − Σ DEPOSIT_DEBIT
   − Σ MANUAL_DEPOSIT_DEBIT
   + Σ WITHDRAWAL_CREDIT
   + Σ WITHDRAWAL_EXCEPTION_CREDIT
   + Σ COMMISSION_CREDIT
   + Σ ADJUSTMENT_CREDIT
   − Σ ADJUSTMENT_DEBIT
   ± Σ REVERSAL  (signed as posted)
   + Σ TRANSFER_IN
   − Σ TRANSFER_OUT  (tenant-wide transfer net is zero)
 = Σ ledger_balance over every agent_float_accounts row of the tenant at the same period-end snapshot
```

All **twelve** entry types appear (`00-README §7`); the identity is exact by construction because every entry moves exactly one balance; it is *verified*, not assumed (§6). **Memo lines, never netted** (`domains/06 §7`, Spec §38.4 rule 10): Σ ACTIVE routing exposures, Σ ACTIVE hard holds, Σ AVAILABLE, Σ OUTSTANDING PendingReversal amounts (tenant claims on agents), count/age of RECOVERY_PENDING, FROZEN_FOR_REVIEW, EXCEPTION_REVIEW; written-off obligation count/amount during period and cumulative, separately from recovered amounts (`domains/30`).

**Meaning:** `closing_liability` is what the tenant owes its agents in prepaid float at the same period-end snapshot (agents prepaid it; the tenant consumes it by crediting players; the tenant replenishes it by agents paying players). It is a liability of the tenant to its agents *in the tenant's books*; the platform holds nothing (`business/96` B-1 model).


---

<a id="src064-s007"></a>

## SRC064-S007 — 4. Closing statement (Spec §34.4, §23.2)

Original source lines 51–54. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Closing statement (Spec §34.4, §23.2)

Per tenant per period (day, month; tenant-local calendar day per `domains/24 §4`), columns: opening liability · each of the twelve type sums (count + amount) · closing liability · memo lines · **external tie inputs**: Σ ADMIN_TOPUP and Σ ADMIN_DEDUCTION split by *with `bank_ref` / without* (evidence coverage — the number the tenant's finance team reconciles against its bank/cash records) · Σ DEPOSIT_DEBIT + Σ MANUAL_DEPOSIT_DEBIT (matched by transaction reference and C to provider `creditPlayer` SUCCESS evidence; the provider-coupling suite must prove this population) · Σ WITHDRAWAL_CREDIT (matched by reference to ordinary provider `confirmWithdrawal` SUCCESS evidence) · Σ WITHDRAWAL_EXCEPTION_CREDIT (tenant-borne, `provider_finality NONE` — DEC-003). Provider tie checks use the same scoped transaction population; raw bank/provider posting dates may differ. A later Flow-24 confirmation of an exception has no new agent credit, so it requires an explicit exception-to-provider-finalized bridge and must not be forced into ordinary WITHDRAWAL_CREDIT totals. Time-basis and amount-basis labels rendered per `domains/20 §2`. Publication follows `domains/20 §2.9`: OPEN/CLOSING/FINAL, a drained capture with complete serialized content, and immutable revisions. A later posting uses its own admitted event day; a correction creates a replacement revision and notice, never edits the old one.


---

<a id="src064-s008"></a>

## SRC064-S008 — 5. Projection (read model — `domains/20 §4` discipline)

Original source lines 55–58. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Projection (read model — `domains/20 §4` discipline)

`rpt_tenant_float_control_daily (tenant_id, day, opening_liability, sums per type ×12 as amount + count, closing_liability, memo columns, funding_with_ref, funding_without_ref, computed_at, source_max_ledger_id)` — monetary type sums/liability rebuild from the ledger; memo lines additionally require exposure/hold/obligation state history captured at the same checkpoint (never truth); refreshed by the projector task (`backend/05 §7`, 15-min WINDOWED class with per-day period keys; backfill in order on recovery); labeled "data as of" on screens; money as decimal strings in exports (`domains/20 §2.8`). **Period-end reconstruction:** closing liability is summed ledger activity through the stored period cutoff, not current account balances at a later capture time. Memo lines use exposure/hold/obligation state history as of that same cutoff (created, consumed, released, posted or written-off events); current mutable status at H is insufficient when H is after midnight. Captures persist these reconstructed values and source evidence. Missing state history keeps the period CLOSING with an alert. `source_max_ledger_id` is an audit high-water identifier, not proof of commit visibility or a sufficient snapshot selector (IDs can be allocated before commit). Persist capture/checkpoint ID and exact source membership/content. Rebuild mutable projections from committed captures/source history; preserve published full artifacts and revisions separately.


---

<a id="src064-s009"></a>

## SRC064-S009 — 6. Reconciliation (`operations/03 §2` — new row "Tenant control totals", nightly + on demand)

Original source lines 59–62. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Reconciliation (`operations/03 §2` — new row "Tenant control totals", nightly + on demand)

Independent recomputation (never through the projector's code): (a) Σ ledger_balance over accounts = Σ all entries (replay identity already M1-class); (b) projection closing_liability(day) = independently summed captured ledger membership for its checkpoint (not an ID upper-bound alone) — drift = M1 P1 (a projector bug is a P1 because tenants reconcile books against it); (c) memo lines = hygiene-suite totals; (d) evidence coverage below tenant threshold = M5 hygiene ticket. Repairs: rebuild the projection (disposable) — never the ledger.


---

<a id="src064-s010"></a>

## SRC064-S010 — 7. Surfaces

Original source lines 63–69. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Surfaces

- **Backoffice** (`frontend/03` NORMATIVE): "Float control" screen — closing statement per day/month, drill-down per type to entries, memo lines with links to the outstanding-obligations list (`domains/06 §8`), evidence-coverage gauge, export (`reports.<float_control>.export`, dangerous class; audited; masked).
- **Permissions:** `reports.float_control.view` (FIN, OWN, RPT, RSK) / `.export` (FIN, OWN, RPT) — registered in `security/13 §7` via the generated per-report pattern.
- **Agent-facing:** none (agents see their own statement, `domains/05 §7`).
- **Tenant machine access:** `api/02 §8` exposes the provider/player-side statement; it does not expose this all-agent float-control statement. Compare only a clearly matched entitlement/source subset; a single credential lineage omits manual credits and other lineages. This control artifact remains the permissioned tenant report/export.


---

<a id="src064-s011"></a>

## SRC064-S011 — 8. Errors / Observability

Original source lines 70–73. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Errors / Observability

Standard catalog/permission errors. Metrics: projector lag per tenant, drift incidents (target zero), evidence coverage %, closing-liability trend (a sustained rise with flat deposits = float parking signal for `domains/15`).


---

<a id="src064-s012"></a>

## SRC064-S012 — 9. Edge cases

Original source lines 74–77. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Edge cases

Tenant timezone change ⇒ day boundaries follow `domains/24 §4.2`; prior rows never recomputed. Currency: one per tenant (V1); the projection carries `currency` and refuses to sum across currencies. Obligation posted (Flow 23) ⇒ REVERSAL entry appears in the type sums and the memo line drops — both on the same finality day. Exception credit ⇒ counted in liability and flagged separately. Later provider reconfirmation produces a separate explained tie reconciliation and, where its projection changes, a versioned replacement; never another agent credit. Write-off ⇒ no ledger entry and no change to closing liability; outstanding memo falls while written-off memo rises. Transfer ⇒ equal IN/OUT in the same atomic posting day and tenant; any recipient Flow-23 REVERSAL is separately counted and can legitimately reduce aggregate liability by the recovered debt amount.


---

<a id="src064-s013"></a>

## SRC064-S013 — 10. Tests / acceptance criteria

Original source lines 78–81. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Tests / acceptance criteria

`qa/05`: identity property (random legal sequences ⇒ projection closing = Σ balances, every entry type exercised incl. `WITHDRAWAL_EXCEPTION_CREDIT` and both REVERSAL signs, both transfer legs and recipient recovery); projector rebuild equality; stable-revision property (full canonical content unchanged after live provider-finality updates, replacement revisions explicitly linked). `operations/03` drill: seeded projector drift ⇒ M1 detection. Export string-money round-trip. Acceptance: statement reproduces seeded histories to the cent (the `implementation/01 E14` acceptance line now has its definition); no write path to the ledger from this module (`implementation/02 §3.6`).


---

<a id="src064-s014"></a>

## SRC064-S014 — 11. Open decisions

Original source lines 82–85. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Open decisions

`DEC-010` resolved technically (projection, no double-entry). Evidence-coverage alert threshold and whether closing runs on tenant-local month vs calendar month (interim: tenant-local, consistent with `domains/24`) — owner may set per tenant.


---

<a id="src064-s015"></a>

## SRC064-S015 — 12. Dependencies

Original source lines 86–90. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies

`domains/05/06/20/24`, `database/03`, `backend/05 §7`, `operations/03`, `security/13`, `frontend/03`, `implementation/01` E14.



---

<a id="src064-s016"></a>

## SRC064-S016 — 13. Bounded daily capture and period assembly (CHG-0008; RW-001)

Original source lines 91–97. Mapping: document-level fallback. Review queue: E3.09, E8.09, E13.05, E14.05, E15.01, U14.01, U14.02, U14.03, U14.04, U14.05, U14.06, U14.07, U14.08, U14.09, U14.10, U14.11, U14.12, U14.13. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Bounded daily capture and period assembly (CHG-0008; RW-001)

Each primary capture is one complete tenant-control/day under `domains/20 §2.9.4` and the qualified `infrastructure/12 §11` policy. Include period-end state-history evidence and mutable memo inputs in the scoped captured contents. A tenant horizon, current balance sum or latest ledger ID alone does not prove this day's coverage.

Monthly output uses the existing governed report/export artifact pipeline (domains/20 §5), with an embedded immutable constituent manifest, retained content digest, issued revision and replacement link in its reporting-owned export metadata. It does not insert a month into statement_day_windows or reuse the daily statement_publications/statement_artifacts schema with a fabricated day/capture. Access, retention and issued-revision preservation cover the monthly output and every referenced daily capture; an unretained constituent prevents issuance.

Monthly reports assemble outside the admission gate from complete retained daily captures/revisions with a pinned constituent list. Sum period movement columns; take opening liability from the first boundary and closing liability/stock memo lines from the final boundary rather than adding daily balances or outstanding-debt stocks. Verify historical day-window continuity and currency, preserve the constituent capture/revision IDs and content digests, and require every day (including proven zero days) before claiming the month complete. A changed constituent revision produces a traced new period artifact; existing issued contents remain fixed. Missing history or an unqualified day leaves the period incomplete. This does not authorize a whole-month or whole-history mutable source copy under one exclusive gate.
