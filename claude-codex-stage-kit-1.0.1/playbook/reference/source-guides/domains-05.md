# Source guide — domains/05

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md](../baseline-2.1.0/docs-engineering/domains/05-DIGITAL-FLOAT-LEDGER.md). SHA-256: `cfe425ee8491876975f4cc71b02f7e679197d74ec2b2930fd9a7891ff90019da`.

Primary planning allocation: [E3](../../engineering/E03/README.md). Consuming work packages: [E3.02](../../engineering/E03/E3.02/README.md), [E3.04](../../engineering/E03/E3.04/README.md), [E3.05](../../engineering/E03/E3.05/README.md), [E4.01](../../engineering/E04/E4.01/README.md), [E8.06](../../engineering/E08/E8.06/README.md), [E14.05](../../engineering/E14/E14.05/README.md), [U3.01](../../ui/U03/U3.01/README.md), [U3.02](../../ui/U03/U3.02/README.md), [U3.03](../../ui/U03/U3.03/README.md), [U3.04](../../ui/U03/U3.04/README.md), [U3.05](../../ui/U03/U3.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U14.07](../../ui/U14/U14.07/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC043-S001: Document preamble and metadata](#src043-s001)
- [SRC043-S002: DOMAINS 05 — DIGITAL FLOAT / LEDGER](#src043-s002)
- [SRC043-S003: Business semantics of the agent float ledger and the four balance concepts](#src043-s003)
- [SRC043-S004: 1. Purpose](#src043-s004)
- [SRC043-S005: 2. Scope / Non-goals](#src043-s005)
- [SRC043-S006: 3. Definitions — the four numbers (normative)](#src043-s006)
- [SRC043-S007: 4. Prepaid model boundaries (locked decisions, restated for implementers)](#src043-s007)
- [SRC043-S008: 5. Top-up operational flow (business wrapper around Flow 17)](#src043-s008)
- [SRC043-S009: 6. Entry-type catalog (normative)](#src043-s009)
- [SRC043-S010: 6.1 `DEPOSIT_DEBIT`](#src043-s010)
- [SRC043-S011: 6.2 `WITHDRAWAL_CREDIT`](#src043-s011)
- [SRC043-S012: 6.3 `MANUAL_DEPOSIT_DEBIT`](#src043-s012)
- [SRC043-S013: 6.4 `ADMIN_TOPUP`](#src043-s013)
- [SRC043-S014: 6.5 `ADMIN_DEDUCTION`](#src043-s014)
- [SRC043-S015: 6.6 `COMMISSION_CREDIT`](#src043-s015)
- [SRC043-S016: 6.7 `ADJUSTMENT_CREDIT` / `ADJUSTMENT_DEBIT`](#src043-s016)
- [SRC043-S017: 6.8 `REVERSAL`](#src043-s017)
- [SRC043-S018: 6.9 `WITHDRAWAL_EXCEPTION_CREDIT`](#src043-s018)
- [SRC043-S019: 6.10 `TRANSFER_OUT` / `TRANSFER_IN` (CHG-0007)](#src043-s019)
- [SRC043-S020: 7. Ledger reading rules (normative for all consumers)](#src043-s020)
- [SRC043-S021: 8. Authorization summary](#src043-s021)
- [SRC043-S022: 9. Errors](#src043-s022)
- [SRC043-S023: 10. Concurrency & idempotency](#src043-s023)
- [SRC043-S024: 11. Audit & observability](#src043-s024)
- [SRC043-S025: 12. Edge cases](#src043-s025)
- [SRC043-S026: 13. Failure modes](#src043-s026)
- [SRC043-S027: 14. Tests](#src043-s027)
- [SRC043-S028: 15. Acceptance criteria](#src043-s028)
- [SRC043-S029: 16. Open decisions](#src043-s029)
- [SRC043-S030: 17. Dependencies / implementation notes](#src043-s030)

<a id="src043-s001"></a>

## SRC043-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.2.1
---


---

<a id="src043-s002"></a>

## SRC043-S002 — DOMAINS 05 — DIGITAL FLOAT / LEDGER

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 05 — DIGITAL FLOAT / LEDGER

---

<a id="src043-s003"></a>

## SRC043-S003 — Business semantics of the agent float ledger and the four balance concepts

Original source lines 11–17. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Business semantics of the agent float ledger and the four balance concepts

**Classification:** NORMATIVE. Normative owner of: ledger entry-type business semantics (the per-type catalog in §6), the four balance concepts and their display rules, and float-report semantics. Physical schema: `database/03`. Posting mechanics: `backend/04` (flows referenced per type). AVAILABLE check-list ownership: `backend/04 §6`. PendingReversal lifecycle: `domains/06`.
**Source requirements:** Spec §8 (all), §12.3, §38.2–38.3, §46.1–46.3, §49.1–49.2.

---


---

<a id="src043-s004"></a>

## SRC043-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define what each ledger entry *means* — who may create it, what it requires, what it affects — and what the four float numbers (`ledger_balance`, `routing_exposure`, `hard_hold`, `available_float`) mean to every consumer: agents, staff, routing, reports, reconciliation.


---

<a id="src043-s005"></a>

## SRC043-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: entry-type semantics, balance concepts, display/report rules, top-up operational flow. Not in scope: physical constraints (`database/03`), transaction phases (`backend/04`), commission calculation rules (`domains/14`/tenant policy), PendingReversal policy (`domains/06`).


---

<a id="src043-s006"></a>

## SRC043-S006 — 3. Definitions — the four numbers (normative)

Original source lines 26–40. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions — the four numbers (normative)

```text
ledger_balance   Σ(all ledger entries) for the account. The book truth projection.
routing_exposure Σ(ACTIVE routing exposures): float promised to assigned-but-
                 unconfirmed deposits. NOT ledger entries.
hard_hold        Σ(ACTIVE float holds): float locked behind in-flight provider
                 credits (agent already confirmed receipt). NOT ledger entries.
available_float  ledger_balance − routing_exposure − hard_hold. The ONLY number
                 any float-consuming operation may validate against, inside the
                 account-locked transaction (backend/04 §6).
```

Display rules (normative for `frontend/02–03`): the agent portal shows all four numbers with plain-language labels ("Balance / Reserved for assigned deposits / Locked pending confirmation / Available now"); staff float screens show the same plus per-component drill-down (which deposits hold which exposure). Any UI showing only one number must show **available_float**, never ledger_balance — showing book balance as spendable is the classic over-promise bug (Spec §12.3 rationale). Realtime float events carry versions and trigger re-fetch; displayed values are never client-computed (Spec §11A.3).


---

<a id="src043-s007"></a>

## SRC043-S007 — 4. Prepaid model boundaries (locked decisions, restated for implementers)

Original source lines 41–44. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Prepaid model boundaries (locked decisions, restated for implementers)

Digital float is the only balance; it is prepaid (real money collected tenant↔agent outside the platform); there is **no** physical-cash/liquidity tracking, **no** settlement engine, **no** platform money custody (Spec §8.1–8.2, §49.1–49.2). Engineering consequences: no code path may infer "agent has cash"; withdrawal capability is governed operationally (`domains/10 §9.4`); "settlement" appears nowhere in schema, API, or UI vocabulary.


---

<a id="src043-s008"></a>

## SRC043-S008 — 5. Top-up operational flow (business wrapper around Flow 17)

Original source lines 45–48. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Top-up operational flow (business wrapper around Flow 17)

Tenant finance verifies off-platform payment (bank deposit, cash office) → staff with `agents.topup_balance` enters amount + reason + optional bank reference → MFA → (optional dual approval if the ODR §50.9 threshold is configured) → Flow 17 posts `ADMIN_TOPUP` → agent notified (realtime + Telegram) with updated numbers. The off-platform evidence reference is strongly recommended tenant policy; the field exists and reports expose top-ups-without-reference as a hygiene metric.


---

<a id="src043-s009"></a>

## SRC043-S009 — 6. Entry-type catalog (normative)

Original source lines 49–52. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Entry-type catalog (normative)

Format per type: meaning · actor/permission · direction/AVAILABLE · required evidence/references · idempotency · reversal eligibility · report treatment.


---

<a id="src043-s010"></a>

## SRC043-S010 — 6.1 `DEPOSIT_DEBIT`

Original source lines 53–61. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.1 `DEPOSIT_DEBIT`
- **Meaning:** float consumed by a confirmed routed deposit (player credited C).
- **Actor:** system only, at Flow 2–4 finality. No human posts this directly.
- **Direction:** debit. AVAILABLE was consumed at exposure/hold stages; the entry converts the hold (net-zero at posting).
- **References:** mandatory `transaction_reference` (DP-…) + `provider_operation_id` (finality coupling, `database/03 §4.4`).
- **Idempotency:** `ux_ledger_finality` — exactly one per deposit.
- **Reversal eligibility:** yes, via Flow 21/22 with risk evidence (e.g., proven fraudulent confirmation). Reversing it does *not* un-credit the player (provider-final); it is an agent-book correction — the risk process owns player-side recourse.
- **Reports:** deposit volume, agent throughput, float-consumption analytics.


---

<a id="src043-s011"></a>

## SRC043-S011 — 6.2 `WITHDRAWAL_CREDIT`

Original source lines 62–69. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.2 `WITHDRAWAL_CREDIT`
- **Meaning:** float earned by a confirmed withdrawal (agent paid the player externally; provider finalized).
- **Actor:** system only, Flow 12 finality (incl. staff VERIFIED-PAID path, Flow 14).
- **Direction:** credit. Triggers PendingReversal evaluation for RISK_FROZEN accounts (Flow 23) after posting.
- **References:** WD-… + provider_operation_id. **Idempotency:** finality unique.
- **Reversal eligibility:** yes (e.g., proven false payout claim post-hoc) — the primary PendingReversal source in practice.
- **Reports:** withdrawal volume, float-replenishment analytics.


---

<a id="src043-s012"></a>

## SRC043-S012 — 6.3 `MANUAL_DEPOSIT_DEBIT`

Original source lines 70–72. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.3 `MANUAL_DEPOSIT_DEBIT`
- As 6.1 with MD-… reference; Flow 5 finality; reports **only** in manual-deposit sources (`domains/09 §8`).


---

<a id="src043-s013"></a>

## SRC043-S013 — 6.4 `ADMIN_TOPUP`

Original source lines 73–80. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.4 `ADMIN_TOPUP`
- **Meaning:** verified off-platform funding credited to float.
- **Actor:** staff `agents.topup_balance` (dangerous, MFA; optional dual control per ODR §50.9).
- **Direction:** credit (no AVAILABLE check). **Evidence:** reason mandatory; bank reference recommended.
- **Idempotency:** Kind-1 key + permanent Kind-2 `operation_reference` (`ux_ledger_operation_ref` — Flow 17 note; audit P0-003/INV-014). Applies to §6.4–6.7 operations identically.
- **Reversal eligibility:** yes (mis-entry correction path prefers a documented `ADJUSTMENT_DEBIT` for simple typos; formal REVERSAL for disputed/fraud cases — policy line fixed here: typo-class ⇒ adjustment with linkage note; integrity-class ⇒ reversal).
- **Reports:** funding reports, per-staff top-up analytics (staff-risk signal input, Spec §22.3). **Agent-requested funding (CHG-0005):** an agent may *request* a top-up or cash-out through `domains/29` (features `agent_topup_requests`/`agent_cashout_requests`); the request row is not a ledger operation — finance approval executes this flow (or §6.5 for cash-outs) verbatim with `operation_reference = 'FFR-' + request reference`, and the funding report gains request-level dimensions (`domains/20 §3`). The tenant-level control identity over all twelve types is `domains/26`.


---

<a id="src043-s014"></a>

## SRC043-S014 — 6.5 `ADMIN_DEDUCTION`

Original source lines 81–87. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.5 `ADMIN_DEDUCTION`
- **Meaning:** verified off-platform de-funding / collection debit.
- **Actor:** staff `agents.deduct_balance` (dangerous, MFA, optional dual control).
- **Direction:** debit — **AVAILABLE check mandatory** (§6 item 4); insufficient ⇒ rejected, never queued; forced recovery beyond AVAILABLE is a reversal-obligation matter (`domains/06`), not a deduction (Flow 18 note).
- **Evidence:** reason mandatory. **Idempotency:** API key mandatory.
- **Reversal eligibility:** yes. **Reports:** funding reports; deduction-frequency staff-risk signal.


---

<a id="src043-s015"></a>

## SRC043-S015 — 6.6 `COMMISSION_CREDIT`

Original source lines 88–95. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.6 `COMMISSION_CREDIT`
- **Meaning:** tenant-computed agent compensation credited to float (destination per current locked interpretation; Spec §24, ODR §50.3 notes the historical question — do not re-open in code).
- **Actor:** staff with commission permission or approved scheduled batch (batch runs under a system actor with per-run audit + per-entry references to the commission calculation record).
- **Direction:** credit. **Evidence:** calculation-period reference mandatory.
- **Idempotency:** batch idempotency — `(agent, commission_period)` uniqueness at the application layer + API key; duplicate batch execution posts nothing.
- **Reversal eligibility:** yes (mis-computed run) — full-entry reversal per entry, never netting.
- **Reports:** commission reports (separate from funding); never in performance metrics.


---

<a id="src043-s016"></a>

## SRC043-S016 — 6.7 `ADJUSTMENT_CREDIT` / `ADJUSTMENT_DEBIT`

Original source lines 96–103. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.7 `ADJUSTMENT_CREDIT` / `ADJUSTMENT_DEBIT`
- **Meaning:** typed corrective entries for authorized non-reversal corrections (typo-class fixes, agreed operational corrections).
- **Actor:** staff with adjustment permission (dangerous, MFA; dual-control eligible).
- **Direction:** as named; debit runs AVAILABLE check (§6 item 5).
- **Evidence:** reason + evidence reference mandatory; always fraud-visible (adjustment-frequency is a staff-risk signal).
- **Idempotency:** API key mandatory. **Reversal eligibility:** yes.
- **Reports:** corrections report; excluded from funding and performance analytics.


---

<a id="src043-s017"></a>

## SRC043-S017 — 6.8 `REVERSAL`

Original source lines 104–111. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.8 `REVERSAL`
- **Meaning:** full compensating entry against exactly one original (`reversal_of`), created under risk/correction authority.
- **Actor:** staff risk permissions (dangerous, MFA) or system via PendingReversal posting (Flow 23).
- **Direction:** opposite of original; debit-direction requires **full-amount AVAILABLE** (`backend/04 §6` item 6 — never `ledger_balance` alone; with RISK_FROZEN blocking new exposures/holds, AVAILABLE converges to ledger balance as in-flight holds convert) or becomes a PendingReversal (Flows 21–22). *(Basis corrected per external audit P0-001/INV-013.)*
- **Evidence:** reason + evidence mandatory. **Idempotency:** `ux_one_reversal_per_original` + obligation uniqueness.
- **Reversal eligibility:** **no** — reversals are not reversible; a wrong reversal is corrected by a new documented ADJUSTMENT pair with case linkage (fixed policy line; prevents reversal chains).
- **Reports:** risk/corrections reports; reversal count per staff is a risk signal.


---

<a id="src043-s018"></a>

## SRC043-S018 — 6.9 `WITHDRAWAL_EXCEPTION_CREDIT`

Original source lines 112–119. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.9 `WITHDRAWAL_EXCEPTION_CREDIT`
- **Meaning:** agent compensation for an evidenced payout whose provider finalization failed, through Flow 24 Exit A (`backend/04 §29A`, DEC-015). This existing tenth entry type is explicitly included in this business catalog.
- **Actor:** system execution of the mandatory dual-controlled, MFA-protected staff decision; never an ordinary agent credit button.
- **Direction:** credit; shared Flow 23 evaluation for a RISK_FROZEN account after posting.
- **References:** WD transaction reference; failed provider operation where one exists; finality uniqueness and exclusivity with WITHDRAWAL_CREDIT for the same withdrawal.
- **Reversal eligibility:** full formal correction via Flow 21/22 subject to ordinary evidence and AVAILABLE rules.
- **Reports:** withdrawal float credit shown separately from provider-finalized amount. Later provider finality cannot create a second withdrawal credit or rewrite an issued statement (`domains/20`).


---

<a id="src043-s019"></a>

## SRC043-S019 — 6.10 `TRANSFER_OUT` / `TRANSFER_IN` (CHG-0007)

Original source lines 120–127. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### 6.10 `TRANSFER_OUT` / `TRANSFER_IN` (CHG-0007)
- **Meaning:** two equal/opposite legs of one internal float transfer. Normal parent-to-direct-child funding or a full, dual-approved staff correction (`domains/31`). These are types eleven and twelve; the closed catalog now contains twelve types.
- **Actor:** parent with explicit `agent_float.transfer_to_child` allowance/permission and feature/policy gates; correction actor is staff `float_transfers.correct` with MFA and two distinct approvers.
- **Direction:** OUT is negative and checks source AVAILABLE under both account locks; IN is positive and invokes Flow 23 on a risk-frozen recipient. Both legs and any resulting recovery entries commit together. There is no exposure/hold or provider operation.
- **References:** transfer_id links to the shared FT reference; transaction_reference/provider_operation_id/reversal_of stay null; permanent `operation_reference` `<FT-reference>-OUT` / `-IN`, each unique forever. One POSTED transfer has exactly one matching pair.
- **Reversal eligibility:** neither leg permits a generic REVERSAL, PendingReversal or independent adjustment as transfer repair. Only a full linked Flow 25 countertransfer may correct it; no partial or correction-of-correction in this release.
- **Reports:** agent statements show their own signed leg and allowed counterparty label; tenant transfer report shows both. Gross IN and OUT appear separately in tenant control totals and net to zero per pair. Excluded from external funding, revenue, deposit/withdrawal performance and commission. Any recipient debt recovery is a separate REVERSAL, clearly disclosed.


---

<a id="src043-s020"></a>

## SRC043-S020 — 7. Ledger reading rules (normative for all consumers)

Original source lines 128–135. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Ledger reading rules (normative for all consumers)

1. History is append-only and complete: every balance question is answerable by replay; `balance_after` renders running history without recomputation (statements, exports).
2. Consumers never derive AVAILABLE from ledger alone — exposures/holds live outside the ledger by design (Spec §38.2 note); AVAILABLE surfaces come from the authoritative computation only.
3. Statements (agent-facing) show: entry time, type (plain-language label), amount signed, balance_after, counterpart reference (DP/WD/MD/FT where applicable), and never internal staff actor identities beyond "System/Staff". Transfer counterparty labels follow `domains/31` scope; no access to the counterparty's other history or fraud evidence is implied.
4. Staff ledger views add actor, reason, evidence links, correlation ID, reversal linkage both directions and transfer/correction linkage. Write-off and external-recovery evidence are obligation records (`domains/30`), not invented zero-amount ledger entries.
5. Exports are tenant-scoped, permission-gated, audited (Spec §35, §23 report permissions).


---

<a id="src043-s021"></a>

## SRC043-S021 — 8. Authorization summary

Original source lines 136–139. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Authorization summary

System-only types (6.1–6.3) have no direct API. Staff types map to dangerous permissions with MFA; dual-control threshold is the standing ODR §50.9 hook. All staff-posted entries require reason; adjustment/reversal additionally require evidence refs (enforced at validation, not just convention).


---

<a id="src043-s022"></a>

## SRC043-S022 — 9. Errors

Original source lines 140–143. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Errors

`INSUFFICIENT_AVAILABLE_FLOAT` (debit-direction staff ops), `IDEMPOTENCY_PAYLOAD_MISMATCH` (key reuse with different payload), conflict on duplicate reversal/obligation, validation errors for missing reason/evidence. Catalog: `api/09`.


---

<a id="src043-s023"></a>

## SRC043-S023 — 10. Concurrency & idempotency

Original source lines 144–147. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Concurrency & idempotency

All posting serializes on the account lock (`database/03 §3.1`); staff-op idempotency via API keys; system-op idempotency via finality uniqueness; commission batches via period uniqueness. Property (tested): for any interleaving, replay equality and non-negative balance hold (Spec §34.1, §46.2).


---

<a id="src043-s024"></a>

## SRC043-S024 — 11. Audit & observability

Original source lines 148–151. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Audit & observability

Write-off is obligation-only and has no ledger entry, balance or funding impact (`domains/30`). Every entry is itself audit-grade (actor, reason, correlation) plus a paired `audit_events` row for staff ops with before/after balances. Metrics: entries/day by type, staff-op counts per actor, funding net flow per tenant, reversal/adjustment rates, projection-drift (zero-tolerance P1), AVAILABLE-rejection counts by operation.


---

<a id="src043-s025"></a>

## SRC043-S025 — 12. Edge cases

Original source lines 152–155. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Edge cases

Zero-amount entries: unrepresentable (`amount <> 0` CHECK). Cross-currency: unrepresentable in V1 (account currency = tenant currency; coherence sweep per `database/02 §10.2`). Top-up to PENDING (not yet active) agents: permitted — funding may precede activation (onboarding sequence, Spec §3.5 PENDING semantics); routing eligibility still requires ACTIVE. Entry against a BLOCKED agent's account: staff funding ops remain possible (collection/correction needs); routed-system types cannot occur (no new work reaches BLOCKED agents; in-flight completions per disposition matrix).


---

<a id="src043-s026"></a>

## SRC043-S026 — 13. Failure modes

Original source lines 156–159. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Failure modes

Projection drift (bug class) ⇒ reconciliation P1 + freeze-writes runbook (`operations/04`); the ledger remains authoritative and replay rebuilds the projection. Partial batch (commission) crash ⇒ idempotent re-run completes the remainder exactly once.


---

<a id="src043-s027"></a>

## SRC043-S027 — 14. Tests

Original source lines 160–163. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Tests

`qa/05`: per-type property set (sign, references, finality uniqueness, reversal linkage); replay equality under concurrency; statement rendering equality with replay. `qa/03`: staff-op validation matrices (reason/evidence/MFA/permission). `qa/06`: top-up racing deduction; commission batch duplicate run; staff op racing system finality on one account (lock serialization). Report-source tests: funding vs corrections vs performance separation.


---

<a id="src043-s028"></a>

## SRC043-S028 — 15. Acceptance criteria

Original source lines 164–167. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Acceptance criteria

§6 catalog fully implemented with per-type validations; §3 display rules verified in both portals; §7 reading rules enforced in statement/export code paths; ODR §50.9 hook wired but undecided; no settlement/liquidity vocabulary anywhere (lint-level term check per Spec §49.1–49.2).


---

<a id="src043-s029"></a>

## SRC043-S029 — 16. Open decisions

Original source lines 168–171. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Open decisions

Dual-control threshold (ODR §50.9); commission destination historical note (ODR §50.3 — treated as closed to float in implementation). Typo-vs-integrity correction routing (§6.4/§6.8 policy lines) fixed here — flagged for owner review since the spec names both mechanisms without the routing rule.


---

<a id="src043-s030"></a>

## SRC043-S030 — 17. Dependencies / implementation notes

Original source lines 172–174. Mapping: document-level fallback. Review queue: E3.02, E3.04, E3.05, E4.01, E8.06, E14.05, U3.01, U3.02, U3.03, U3.04, U3.05, U8.06, U14.07. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Dependencies / implementation notes

`backend/04` Flows 2–5, 12, 14, 17–25; `database/03`; `domains/06`, `09`, `14`, `15`, `20`, `30`, `31`. Implementation: entry-type plain-language label map is a single shared constant (frontend + statements + Telegram templates); adding an entry type is a spec-level change requiring amendment of `backend/04 §6`'s closed list first — the catalog here is closed by the same rule.
