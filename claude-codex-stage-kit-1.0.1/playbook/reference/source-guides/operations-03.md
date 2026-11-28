# Source guide — operations/03

Baseline version: **1.6.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/operations/03-RECONCILIATION.md](../baseline-2.1.0/docs-engineering/operations/03-RECONCILIATION.md). SHA-256: `00d4327933167bb61161b663c90e07d3f52d83e156bdeeeb0f98a4f0eba94ed6`.

Primary planning allocation: [E15](../../engineering/E15/README.md). Consuming work packages: [E15.01](../../engineering/E15/E15.01/README.md), [E15.05](../../engineering/E15/E15.05/README.md), [E18.04](../../engineering/E18/E18.04/README.md), [U15.01](../../ui/U15/U15.01/README.md), [U15.02](../../ui/U15/U15.02/README.md), [U15.03](../../ui/U15/U15.03/README.md), [U15.04](../../ui/U15/U15.04/README.md), [U15.05](../../ui/U15/U15.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC102-S001: Document preamble and metadata](#src102-s001)
- [SRC102-S002: OPERATIONS 03 — RECONCILIATION](#src102-s002)
- [SRC102-S003: The verification suites: mismatch classes, severity, repair policy](#src102-s003)
- [SRC102-S004: 1. Principles (normative)](#src102-s004)
- [SRC102-S005: 2. Suite inventory (cadence · checks · mismatch classes)](#src102-s005)
- [SRC102-S006: 3. Mismatch taxonomy & severity](#src102-s006)
- [SRC102-S007: 4. Repair policy (normative)](#src102-s007)
- [SRC102-S008: 5. Acceptance criteria](#src102-s008)
- [SRC102-S009: 6. Dependencies](#src102-s009)
- [SRC102-S010: Addendum (P2-015) — provider-side reconciliation, stated explicitly](#src102-s010)
- [SRC102-S011: Release-2.0 detector extensions (CHG-0007)](#src102-s011)
- [SRC102-S012: 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001)](#src102-s012)

<a id="src102-s001"></a>

## SRC102-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: operations/03
doc_version: 1.6.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.5.0
---


---

<a id="src102-s002"></a>

## SRC102-S002 — OPERATIONS 03 — RECONCILIATION

Original source lines 10–10. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# OPERATIONS 03 — RECONCILIATION

---

<a id="src102-s003"></a>

## SRC102-S003 — The verification suites: mismatch classes, severity, repair policy

Original source lines 11–17. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The verification suites: mismatch classes, severity, repair policy

**Classification:** NORMATIVE. Owns the reconciliation architecture, mismatch taxonomy, and repair policy. The independent-recomputation twin of `qa/05` running continuously in production.
**Source requirements:** Spec §34 (all), §46; `database/03 §9`, `domains/06 §7/§12`, `backend/04 §4.1`, master prompt §40.

---


---

<a id="src102-s004"></a>

## SRC102-S004 — 1. Principles (normative)

Original source lines 18–24. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Principles (normative)

1. **Independent recomputation:** suites recompute from raw rows via their own queries — never through production helpers (the `qa/05 §3` independence rule in production).
2. **Never silently repair money** (Spec §34.4): suites *detect and classify*; every repair is a human-authorized, typed, audited action through existing governed mechanisms (compensating entries, recovery flows, runbook actions) — the suite itself writes nothing financial.
3. **Detection completeness:** every application-enforced rule in `database/02 §10.2` has its compensating detector here; every invariant not constraint-guaranteed is suite-verified.
4. **Alert-on-absence:** a suite that didn't run is a failure (`infrastructure/08 §4`).


---

<a id="src102-s005"></a>

## SRC102-S005 — 2. Suite inventory (cadence · checks · mismatch classes)

Original source lines 25–49. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Suite inventory (cadence · checks · mismatch classes)

| Suite | Cadence | Verifies |
|---|---|---|
| **Ledger integrity** | 15m incremental / nightly full | replay equality (projection drift **= zero**, P1 on any delta); balance_after chain; sequence gaplessness; sign discipline; finality exactly-once counts; withdrawal-conservation accepts a `withdrawal_hold.revoked` event ref as the one release finality for CANCELLED rows created by `domains/25 §5` (CHG-0005) |
| **Hold/exposure hygiene** | 5m | terminal-parent with ACTIVE exposure/hold (P1); aged-ACTIVE beyond thresholds (P1, Spec §46.3); downward-split accounting (`exposure = hold + released`) |
| **State-transition legality** | 15m | event-stream from→to pairs vs the machine diagrams (`database/02 §10.2`); system-authored causes where required |
| **Provider coupling** | 15m | SUCCESS financial op ⇔ ledger/state effect (both directions, Spec §46.5.8); orphan inbox events (received, unmatched — `api/07 §2`); AMBIGUOUS dwell vs ladder progress |
| **Withdrawal conservation** | 15m | exactly one WITHDRAWAL_CREDIT per CONFIRMED; exactly one release/refund finality per CANCELLED (Spec §34.3); hold accounted for every non-terminal |
| **Deposit conservation** | 15m | exactly one debit per CONFIRMED; zero ledger delta for PNF/EXPIRED; credited=hold=debit incl. customizations |
| **Obligations** | 15m | one-per-original across OUTSTANDING/POSTED/WRITTEN_OFF; full-amount POSTED recovery ordering skips WRITTEN_OFF; POSTED amount matches reversal; WRITTEN_OFF has exactly one executed case and no reversal/float effect; RISK_FROZEN coupling (outstanding ⇒ frozen; released ⇒ zero outstanding, no write-off auto-release); later recovery policy/evidence/dedup per `domains/30` |
| **Registry/idempotency** | hourly | registry usage-outcome coherence; in-flight idempotency claims aged (`api/08 §5`) |
| **Currency coherence** | nightly | tenant↔account↔ledger↔transaction↔operation (Spec §46.5.10) |
| **Config/coverage** | nightly | protected-reason set present per tenant; ceiling drift (`database/02 §10.2`); scoped-model parity |
| **Read-model drift** | nightly | financial-family projections vs source (`domains/20 §4`) |
| **Cross-tenant risk sweep** | nightly | SaaSContext duplicate-ref/token analytics (flag-only, `domains/15 §2`) |
| **Tenant control totals** (CHG-0005) | nightly + on demand | `domains/26 §6`: Σ balances = Σ entries (M1); projection `closing_liability(day)` = independent recomputation through `source_max_ledger_id` — drift = M1 P1; memo lines = hygiene totals; evidence coverage below threshold = M5 |
| **Feature coverage** (CHG-0005) | nightly (config suite) | boundary ⊇ enabled set per tenant; effective-vs-enabled divergence (dependency lost) listed with the dependency; catalog CHECK list ↔ `domains/28 §3` parity |
| **Dual-holder coverage** (CHG-0005) | nightly (config suite) | `security/13 §6`: ≥2 ACTIVE MFA-enrolled holders per mandatory-dual permission, ≥1 `emergency.activate` holder — below ⇒ P2 alert |
| **Cap-window anomalies** (CHG-0005) | nightly | `domains/24 §10`: over-cap-after-lowering counts, `cap_day` present on every consumption row — every assignment row, every manual deposit, `delta_cap_day` on every upward-customized confirmation (M5 hygiene, RV-004), boundary-adjacent activity (signal input S21), timezone-change events vs open windows |
| **Funding-request SLA / linkage** (CHG-0005) | 15m | `domains/29 §8`: `review_sla_at` breaches beyond the scan SLO (scan is behind); every `EXECUTED` row has exactly one linked entry whose `operation_reference = 'FFR-'‖reference` and amount matches (M1 on mismatch); no ledger entry with an `FFR-` reference lacking an EXECUTED row |
| **Reconciliation feed / statement stability** (CHG-0007) | nightly + each publication | `api/02 §8`: digest rederived from the stored canonical bytes/header/totals, not live mutable projections; source completeness validated against captured checkpoint/window at publication; FINAL requires closure proof, never merely midnight+G; no mixed-revision page or silent rewrite; durable correction notices and supersedes chain coherent; provider-reversal status excluded from rows and later finality changes only via explicit replacement revision |

On-demand: any suite via `api/03 §3`; post-restore full battery (`infrastructure/09 §3`); post-incident targeted runs.


---

<a id="src102-s006"></a>

## SRC102-S006 — 3. Mismatch taxonomy & severity

Original source lines 50–63. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Mismatch taxonomy & severity

```text
M1 VALUE-INTEGRITY   drift, missing/double finality, negative anything  → P1 +
                     freeze-writes-to-affected-accounts runbook (04) — contain first
M2 STATE-INTEGRITY   illegal transition observed, orphan hold on terminal → P1
M3 COUPLING          op-without-effect / effect-without-op, orphan events → P2
                     (each is a parked recovery case, not corruption)
M4 AGING             thresholds breached (recovery, frozen, obligations, claims) → P2/P3 tiered
M5 CONFIG/HYGIENE    seeds, ceilings, parity → P3 ticket
```

Every mismatch record: class, evidence query + rows, correlation pulls, suggested runbook — persisted (mismatch history is itself audit-grade).


---

<a id="src102-s007"></a>

## SRC102-S007 — 4. Repair policy (normative)

Original source lines 64–67. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Repair policy (normative)

M1/M2: incident path (`security/11 §3` — facts first, typed compensating entries after, never edits); M3: drive the existing recovery machinery (status lookup, Phase-C completion, orphan-event matching via support investigation); M4: the aging runbooks; M5: config correction via normal governed edits. **The reconciliation system has no write path to financial tables** (structurally: its DB role is read-only on them) — the strongest form of never-silent-repair.


---

<a id="src102-s008"></a>

## SRC102-S008 — 5. Acceptance criteria

Original source lines 68–71. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Acceptance criteria

`database/02 §10.2` detector-completeness mapping (matrix rows); drift-zero continuously demonstrated in staging soak; seeded-mismatch drills per class (inject each M-class in staging ⇒ detection + correct severity + runbook link — `security/05 §A17`'s test); read-only role verified; suite-absence alarms fire in drill.


---

<a id="src102-s009"></a>

## SRC102-S009 — 6. Dependencies

Original source lines 72–76. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`database/02/03`, `backend/04`, `domains/05–11/15/20`, `api/03/07/08`, `infrastructure/08/09`, `qa/05/12`, `operations/04`.



---

<a id="src102-s010"></a>

## SRC102-S010 — Addendum (P2-015) — provider-side reconciliation, stated explicitly

Original source lines 77–80. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Addendum (P2-015) — provider-side reconciliation, stated explicitly

The provider-coupling suites implement Spec §34.3's journal-based mechanism (SUCCESS operation ⇔ ledger/state effect, both directions; aged AMBIGUOUS escalation). Statement/file ingestion is an **optional, capability-gated** additional suite (`transaction_list`/statement capability in `domains/19 §5`) — enabled per integration where the provider exposes it, never assumed. New suites from the audit corrections — **detection only, consistent with this system's read-only role (R2-005)**: stale-IN_FLIGHT rows the recovery scan has not yet claimed (INV-018); BLOCKED/RISK_FROZEN × PROCESSING (or BLOCKED/RISK_FROZEN × AGENT_ASSIGNED) older than the sweep SLO — i.e., *the repairing sweep in `backend/05`/`backend/06` is behind* (INV-019); hold-horizon breaches the horizon scheduler missed (INV-016); EXCEPTION_REVIEW age (P1 gauge). Repairs execute exclusively in the worker layer through Flow 13 / Flow 9 / the recovery ladder — never under the reconciliation role.


---

<a id="src102-s011"></a>

## SRC102-S011 — Release-2.0 detector extensions (CHG-0007)

Original source lines 81–91. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release-2.0 detector extensions (CHG-0007)

| Suite | Cadence | Checks and classification |
|---|---|---|
| Transfer conservation | 15m incremental / nightly full | Each POSTED transfer has exactly one equal opposite TRANSFER_OUT/TRANSFER_IN on its recorded two accounts with same tenant/currency and shared FT reference; no orphan/duplicate/partial legs; corrections reverse full original between the same accounts exactly once; original remains unchanged. Pair net is zero; recipient Flow-23 recovery is verified separately. Any value mismatch M1/P1, correction workflow linkage M2/M3 as appropriate. |
| Write-off integrity | 15m | Executed case resolves exactly its eligible obligation WRITTEN_OFF for the full remaining amount; dual holders distinct and authorized, policy/evidence versions match; no ledger entry, float increase or auto-unblock; no simultaneous POSTED reversal; later full recovery record separate, policy-gated and unique. Integrity delta M1/M2; unauthorized action security escalation; case age M4. |
| Cap basis completeness | nightly | Each key matches `domains/24` basis table: player creation, assignment daily consumption, confirmation delta, on-behalf execution; historical settings effective for its window; rejected 2,000→2,500 increase has no partial cap/hold/state effect; reassignment release affects the stored prior bucket only. Missing basis/config M5; real overspend/value damage M1. |
| Business metric source health | configured feeder cadence | Canonical `domains/20 §8` filters/bases used; no volume/float counted as revenue, no cross-currency sum, recurring vs one-time separated. NOT_CONFIGURED/null is honest disabled state; zero only from complete source; stale feeder M4/M5 with runbook RB-P. |

Publication compares live source projection to captured content once under its verified snapshot. Subsequent live changes (for example provider finality NONE→FINALIZED) are correction candidates, not proof that the stored old artifact mutated. A genuine stored-artifact digest failure is M1. Revisions are complete replacements: recompute report contribution by replacing the old revision, never add both to totals or trigger provider money operations. Zero-day artifact validity includes rows=[], zero counts/exact-scale amounts and a genuine digest. Reconciliation remains read-only on money/obligation tables; repairs and case decisions use the owning application workflows.


---

<a id="src102-s012"></a>

## SRC102-S012 — 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001)

Original source lines 92–100. Mapping: document-level fallback. Review queue: E15.01, E15.05, E18.04, U15.01, U15.02, U15.03, U15.04, U15.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Capture contention, oversize and uncertain cancellation (CHG-0008; RW-001)

Use `domains/20 §2.9.4` and the deployed `infrastructure/12 §11` policy. A scope-limit refusal leaves an unpublished day CLOSING; an already published revision remains available while its replacement is pending. For investigative feeds, return safe range-narrowing guidance for a known oversized query or retry guidance for transient contention.

On budget alerts, coalesce/throttle new report attempts and inspect scope size, query plan, primary load and correction/backfill queue fairness. Financial writers and recovery retain admission priority. Do not repeatedly retry the same unqualified whole day, enlarge limits without measurements, kill arbitrary database sessions, or bypass the gate.

On cancellation or commit uncertainty, identify the exact attempt/capture ID and backend/transaction. An authorized recovery action verifies whether the atomic checkpoint/capture committed and confirms lock release; if neither can be established, stop new captures for that tenant and escalate. Preserve any committed capture for idempotent publication and reconcile source versions. A timeout alone is not proof of rollback or release.

Historical work runs bounded complete scopes with the same admission policy. Outside-gate batch materialization remains disabled without an explicitly proven immutable baseline/change-capture handoff. Restore service only after capture/checkpoint/source reconciliation and a measured plan meet the pinned policy. Record incident decisions; this runbook never repairs financial source rows.
