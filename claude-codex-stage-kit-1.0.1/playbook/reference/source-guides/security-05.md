# Source guide — security/05

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/05-FINANCIAL-SECURITY.md](../baseline-2.1.0/docs-engineering/security/05-FINANCIAL-SECURITY.md). SHA-256: `e32a17105ebfca248a8ccec80e40111126e7a4dcffdb1332900dbf9672e6d9e9`.

Primary planning allocation: [E3](../../engineering/E03/README.md). Consuming work packages: [E3.06](../../engineering/E03/E3.06/README.md), [E13.02](../../engineering/E13/E13.02/README.md), [E15.03](../../engineering/E15/E15.03/README.md), [E16.02](../../engineering/E16/E16.02/README.md), [U3.03](../../ui/U03/U3.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC127-S001: Document preamble and metadata](#src127-s001)
- [SRC127-S002: SECURITY 05 — FINANCIAL SECURITY](#src127-s002)
- [SRC127-S003: Attack catalog → controls → required tests for every money-threatening scenario](#src127-s003)
- [SRC127-S004: 1. Purpose](#src127-s004)
- [SRC127-S005: 2. Attack catalog](#src127-s005)
- [SRC127-S006: A1 — Double deposit credit](#src127-s006)
- [SRC127-S007: A2 — Over-reserved / phantom float](#src127-s007)
- [SRC127-S008: A3 — Duplicate manual deposit / same-money-twice](#src127-s008)
- [SRC127-S009: A4 — Fake withdrawal payout claim](#src127-s009)
- [SRC127-S010: A5 — Duplicate withdrawal payout (two agents pay one player)](#src127-s010)
- [SRC127-S011: A6 — Release-after-payout (player refunded though paid)](#src127-s011)
- [SRC127-S012: A7 — Callback forgery / replay](#src127-s012)
- [SRC127-S013: A8 — Provider timeout exploitation](#src127-s013)
- [SRC127-S014: A9 — Queue/duplication artifacts](#src127-s014)
- [SRC127-S015: A10 — Staff abuse: balance manipulation](#src127-s015)
- [SRC127-S016: A11 — Staff abuse: resolve-on-behalf & frozen exits](#src127-s016)
- [SRC127-S017: A12 — Permission escalation to financial capability](#src127-s017)
- [SRC127-S018: A13 — Ledger tampering / history rewrite](#src127-s018)
- [SRC127-S019: A14 — PendingReversal gaming](#src127-s019)
- [SRC127-S020: A15 — Iframe/client-side money manipulation](#src127-s020)
- [SRC127-S021: A16 — Cross-tenant financial access](#src127-s021)
- [SRC127-S022: A17 — Reconciliation blind spots](#src127-s022)
- [SRC127-S023: A18 — Player cancel storms / cancel-vs-payout races (CHG-0005)](#src127-s023)
- [SRC127-S024: A19 — Forged / replayed provider reversal or hold revocation (CHG-0005)](#src127-s024)
- [SRC127-S025: A20 — Emergency agent-stop bypass (CHG-0005)](#src127-s025)
- [SRC127-S026: A21 — Cap boundary gaming (CHG-0005)](#src127-s026)
- [SRC127-S027: A22 — Funding-request abuse (CHG-0005, `domains/29`)](#src127-s027)
- [SRC127-S028: A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`)](#src127-s028)
- [SRC127-S029: 3. Control-depth principle (normative)](#src127-s029)
- [SRC127-S030: 4. Fraud-analytics coupling](#src127-s030)
- [SRC127-S031: 5. Tests / acceptance criteria](#src127-s031)
- [SRC127-S032: 6. Dependencies](#src127-s032)
- [SRC127-S033: Release 2.0 adversarial extensions](#src127-s033)

<a id="src127-s001"></a>

## SRC127-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/05
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.3.0
---


---

<a id="src127-s002"></a>

## SRC127-S002 — SECURITY 05 — FINANCIAL SECURITY

Original source lines 10–10. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 05 — FINANCIAL SECURITY

---

<a id="src127-s003"></a>

## SRC127-S003 — Attack catalog → controls → required tests for every money-threatening scenario

Original source lines 11–17. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Attack catalog → controls → required tests for every money-threatening scenario

**Classification:** NORMATIVE for the attack↔control↔test mapping. Controls are owned where cited; this document owns the adversarial completeness argument: every known way to create, duplicate, free, or steal value, and the proof obligations against each.
**Source requirements:** Spec §37A (adversarial review), §40 (financial risk register), §46 (invariants), §12.8, §16.5–16.6, §22, §30.2–30.4, §34; master prompt §34 list.

---


---

<a id="src127-s004"></a>

## SRC127-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Treat the platform as an adversary would: enumerate value-extraction attacks (external, player, agent, staff, provider-side, and bug-shaped "attacks by accident"), bind each to its control stack and its binding test, and keep this mapping the review gate for any financial change.


---

<a id="src127-s005"></a>

## SRC127-S005 — 2. Attack catalog

Original source lines 22–25. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Attack catalog

Format: attack · vector · control stack · binding tests.


---

<a id="src127-s006"></a>

## SRC127-S006 — A1 — Double deposit credit

Original source lines 26–28. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A1 — Double deposit credit
Duplicate confirm clicks / duplicate queue jobs / replayed callbacks / recovery-vs-callback race. **Controls:** CAS `PAYMENT_SUBMITTED`; single-writer Phase C; inbox dedup; `ux_ledger_finality` (last line). **Tests:** `qa/06` duplicate-confirm, duplicate-callback, worker-vs-callback race ⇒ exactly one `DEPOSIT_DEBIT`.


---

<a id="src127-s007"></a>

## SRC127-S007 — A2 — Over-reserved / phantom float

Original source lines 29–31. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A2 — Over-reserved / phantom float
Routing more exposure than AVAILABLE via concurrency; upward customization sneaking past. **Controls:** AVAILABLE check under account lock, closed list (`backend/04 §6`); Flow-4 atomic delta check with no-provider-call-on-fail; `ledger_balance >= 0` + `balance_after >= 0` CHECKs. **Tests:** 100-routings-vs-one-pool; exact-vs-upward race; property AVAILABLE ≥ 0 under fuzz.


---

<a id="src127-s008"></a>

## SRC127-S008 — A3 — Duplicate manual deposit / same-money-twice

Original source lines 32–34. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A3 — Duplicate manual deposit / same-money-twice
Same bank ref via routed submission + manual, or two manual entries; two agents claiming one payment. **Controls:** unified external-ref registry (tenant+scope unique) across all four usages; supersede-only policy path; fraud signal on every rejection. **Tests:** same-ref matrix across usage types ⇒ one credit ever; supersede policy on/off scenarios.


---

<a id="src127-s009"></a>

## SRC127-S009 — A4 — Fake withdrawal payout claim

Original source lines 35–37. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A4 — Fake withdrawal payout claim
Agent claims paid without paying; invents or reuses a reference. **Controls:** mandatory payout ref through registry (reuse ⇒ rejection+signal); normal float credited only at provider finality (nothing at claim), with only the separately evidenced dual-approved Flow 24 exception permitted; reconciliation exactly-one-credit-per-CONFIRMED; false-claim analytics (`domains/15`); post-hoc reversal/PendingReversal path. **Tests:** duplicate-ref claim; claim-then-dispute scenario incl. obligation creation.


---

<a id="src127-s010"></a>

## SRC127-S010 — A5 — Duplicate withdrawal payout (two agents pay one player)

Original source lines 38–40. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A5 — Duplicate withdrawal payout (two agents pay one player)
Redirect racing a real payout; stale assignee acting; freeze mishandling. **Controls:** one-unrevoked-assignment + assignee-once uniques; assignment_version guard; PAYOUT_CLAIMED structural CAS exclusion; §16.16 unpaid confirmation; FROZEN_FOR_REVIEW for unprovable cases; dual-controlled exits. **Tests:** redirect-vs-claim race; stale-version action storm; freeze-vs-claim race; wrong-verdict registry-collision scenario (`domains/10 §8.7`).


---

<a id="src127-s011"></a>

## SRC127-S011 — A6 — Release-after-payout (player refunded though paid)

Original source lines 41–45. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A6 — Release-after-payout (player refunded though paid)

*Emergency-path note (P0-005): system mass-cancellation can never touch PROCESSING — those freeze (Flow 13, cause EMERGENCY); `domains/23 §3`.*
Cancel/release fired after money left agent. **Controls:** PAYOUT_CLAIMED exclusion in every cancel path; RECOVERY_PENDING never auto-releases (Spec §16.14); emergency-cancel frozen/claimed allowlist exclusion (Spec §21); release finality proof before CANCELLED. **Tests:** cancel-after-claim fuzz across all surfaces incl. emergency tooling; ambiguity-path assertions (hold intact).


---

<a id="src127-s012"></a>

## SRC127-S012 — A7 — Callback forgery / replay

Original source lines 46–48. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A7 — Callback forgery / replay
Forged finality, replayed success, out-of-window replay, cross-integration confusion. **Controls:** signature over raw body; timestamp window; inbox uniqueness; tenant-from-credential with claim cross-check; capability-declared ack semantics. **Tests:** `qa/08` tamper/replay matrix; forged cross-tenant callback.


---

<a id="src127-s013"></a>

## SRC127-S013 — A8 — Provider timeout exploitation

Original source lines 49–51. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A8 — Provider timeout exploitation
Inducing ambiguity to trigger blind resends or false failure handling. **Controls:** AMBIGUOUS-never-FAILED normalization; same-key-only retries gated by certified idempotency; visibility-gated NOT_FOUND semantics; contradiction freeze + P1. **Tests:** response-loss injection per operation class; COMPLETED_ONLY NOT_FOUND non-conversion.


---

<a id="src127-s014"></a>

## SRC127-S014 — A9 — Queue/duplication artifacts

Original source lines 52–54. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A9 — Queue/duplication artifacts
Duplicate jobs, retry_after under-runs, dispatch-before-commit ghosts. **Controls:** hazard register H1–H9 mitigations (`backend/05 §8`); idempotent handlers; Kind-2 backstops. **Tests:** duplicate-delivery per consumer; H-register regression suite; chaos worker-restart.


---

<a id="src127-s015"></a>

## SRC127-S015 — A10 — Staff abuse: balance manipulation

Original source lines 55–57. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A10 — Staff abuse: balance manipulation
Fraudulent top-ups/deductions/adjustments/reversals; approval replay. **Controls:** dangerous permissions + MFA step-up; optional dual control (ODR §50.9 hook); mandatory reason/evidence; payload-hash-bound single-execution approvals; per-staff operation analytics (Spec §22.3); append-only ledger with actor identity. **Tests:** authz matrix (`security/03 §9`); approval-replay attempt; analytics fixtures.


---

<a id="src127-s016"></a>

## SRC127-S016 — A11 — Staff abuse: resolve-on-behalf & frozen exits

Original source lines 58–60. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A11 — Staff abuse: resolve-on-behalf & frozen exits
Confirming unpaid deposits on behalf; wrong VERIFIED verdicts colluding with agents. **Controls:** dual control on confirm-type on-behalf and all frozen exits; evidence requirements; per-staff resolve-rate signals; registry collision as retroactive detector; `resolved_by_staff` flags in reporting. **Tests:** dual-workflow rejection matrix; collusion-pattern analytics fixtures.


---

<a id="src127-s017"></a>

## SRC127-S017 — A12 — Permission escalation to financial capability

Original source lines 61–63. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A12 — Permission escalation to financial capability
Self-grant, boundary bypass, dual self-approval. **Controls:** boundary intersection; no-self-edit rules; approver≠initiator CHECK; escalation attempts as S-events. **Tests:** §4 self-escalation suite (`security/03`).


---

<a id="src127-s018"></a>

## SRC127-S018 — A13 — Ledger tampering / history rewrite

Original source lines 64–66. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A13 — Ledger tampering / history rewrite
Direct UPDATE/DELETE, migration "fixes", partial reversals. **Controls:** grant revocation + triggers; additive-only migration lint (`database/11 §4.3`); reversal exclusivity uniques; no-partial-representation schema. **Tests:** grant tests; lint fixtures; reversal-path exclusivity.


---

<a id="src127-s019"></a>

## SRC127-S019 — A14 — PendingReversal gaming

Original source lines 67–69. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A14 — PendingReversal gaming
Ordering manipulation to starve large obligations; posting races; premature release. **Controls:** oldest-first stop-at-first-unfit serialization inside credit lock; no background poster; release gated on zero outstanding + explicit permissioned action. **Tests:** ordering property (prefix rule); release gating; credit-race suite (`domains/06 §15`).


---

<a id="src127-s020"></a>

## SRC127-S020 — A15 — Iframe/client-side money manipulation

Original source lines 70–72. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A15 — Iframe/client-side money manipulation
Amount tampering, hidden-field games, session forging, disabled-button bypass. **Controls:** session row as sole authority; server-recomputed everything; no client-supplied financial truth (Spec §29.4 list); signed session tokens hashed at rest. **Tests:** tampered-payload matrix (`qa/09`); session forge attempts.


---

<a id="src127-s021"></a>

## SRC127-S021 — A16 — Cross-tenant financial access

Original source lines 73–75. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A16 — Cross-tenant financial access
Foreign refs, foreign credentials, registry oracles. **Controls:** `security/04 §3` rows 2, 10, 12, 17. **Tests:** as bound there.


---

<a id="src127-s022"></a>

## SRC127-S022 — A17 — Reconciliation blind spots

Original source lines 76–78. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A17 — Reconciliation blind spots
Value drift that no constraint catches (projection drift, orphan holds, SUCCESS-op-without-ledger). **Controls:** reconciliation suites with mismatch classes + never-silent-repair (Spec §34.4); zero-tolerance P1 on drift. **Tests:** seeded-mismatch detection drills (`qa/12` + `operations/03` acceptance).


---

<a id="src127-s023"></a>

## SRC127-S023 — A18 — Player cancel storms / cancel-vs-payout races (CHG-0005)

Original source lines 79–81. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A18 — Player cancel storms / cancel-vs-payout races (CHG-0005)
Player cancels racing an agent's start-processing/claim; replayed cancel taps; cancel at the hold horizon; griefing agents with cancel storms. **Controls:** legality window excludes PROCESSING+ structurally (`domains/27 §3`); Flow 10 CAS; idempotency claim-first + session lineage; daily cap (`domains/24 §7`) + S19 signal; never a performance input. **Tests:** `qa/06` R30–R34; `qa/04` window matrix; `qa/10` loser-of-race copy.


---

<a id="src127-s024"></a>

## SRC127-S024 — A19 — Forged / replayed provider reversal or hold revocation (CHG-0005)

Original source lines 82–84. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A19 — Forged / replayed provider reversal or hold revocation (CHG-0005)
Attacker or misbehaving provider pushes `player_credit.reversed`/`withdrawal_hold.revoked` to trigger an agent re-credit or a hold release after payout. **Controls:** signature + replay window + inbox uniqueness (`api/07 §2`); INV-020 content check; **no automatic ledger effect** — dual human verdict (`domains/25 §4.3`); state table never releases at PAYOUT_CLAIMED+ (Flow 24 path). **Tests:** `qa/08` event content matrix; `qa/05` zero-auto-write assertion; `qa/04` §5 state table.


---

<a id="src127-s025"></a>

## SRC127-S025 — A20 — Emergency agent-stop bypass (CHG-0005)

Original source lines 85–87. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A20 — Emergency agent-stop bypass (CHG-0005)
Stopped agent keeps receiving work via redirect, or the stop is used to strand in-flight money. **Controls:** `emergency_stopped` hard gate in both routing stages incl. redirect selection (`domains/12 §3/§4`); in-flight actions deliberately permitted (`domains/23 §3.1`); lifecycle is the separate tool. **Tests:** `qa/04 §3` agent-scope fixture; `domains/23 §5` scope-composition matrix.


---

<a id="src127-s026"></a>

## SRC127-S026 — A21 — Cap boundary gaming (CHG-0005)

Original source lines 88–90. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A21 — Cap boundary gaming (CHG-0005)
Splitting requests across a day boundary, timezone edits to reset windows, racing the last unit of headroom. **Controls:** `cap_day` snapshotted at the consumption statement from DB time (`domains/24 §4.3`); timezone changes take effect at the next old-local midnight and never re-label rows (`§4.2`); account-lock serialization (`§6`); `daily_transaction_count` never released; S21 signal. **Tests:** `domains/24 §12` boundary matrix + races (R18 generalized, R29).


---

<a id="src127-s027"></a>

## SRC127-S027 — A22 — Funding-request abuse (CHG-0005, `domains/29`)

Original source lines 91–93. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A22 — Funding-request abuse (CHG-0005, `domains/29`)
Double approval (concurrent approvers / replay after idempotency-cache expiry); proof reused across requests or agents; amount edited after proof upload; cash-out racing a deposit confirm on the same float; cash-out by a RISK_FROZEN/BLOCKED agent; finance user approving their own agent's request; forged proof. **Controls:** request row CAS + `executed_ledger_entry_id UNIQUE` + `ux_ledger_operation_ref` ('FFR-') — three independent exactly-once layers; `ux_ffr_proof_digest` + S22/S23; immutable `payload_hash` bound at submission (edit = new request); Flow 18 guards under the account lock (lifecycle, obligations, AVAILABLE); requester has no staff identity + reviewer≠approver + distinct-approver CHECK + SoD rule 7 (`security/13 §5`); proof scanned before review and amount never OCR-parsed. **Tests:** `qa/06` R35–R39; `qa/05` exactly-one-entry-per-executed-request; `qa/09` SoD/authz; `qa/08` n/a.


---

<a id="src127-s028"></a>

## SRC127-S028 — A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`)

Original source lines 94–96. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

### A23 — Reconciliation feed as an oracle (CHG-0007, `api/02 §7–§8`)
Probing foreign refs/cursors, other tenants' or credentials' rows, unfinalized rows leaking, premature closure and mutable projected statement content. **Controls:** credential-lineage entitlement and uniform scope failures; `finalized_at IS NOT NULL`; immutable feed snapshots and revision-bound cursors; tenant report-admission drain and primary capture prove completeness before FINAL; retained canonical row/header/totals bytes preserve each revision (`domains/20`). A new finality event belongs to its admitted finality day; a later authoritative change to a row already published requires a new superseding revision and durable notice, never an in-place rewrite. G and statement/idle timeouts are operational targets, not proof that old transactions cannot commit. Provider throttles apply to v2 feeds/statements/notices. **Tests:** `qa/07` lineage/cursor isolation; `qa/08` retained bytes, finality-day and changed-projection fixtures; `qa/06` writer/closer races; `qa/09` entitlement fuzz.


---

<a id="src127-s029"></a>

## SRC127-S029 — 3. Control-depth principle (normative)

Original source lines 97–100. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Control-depth principle (normative)

Every attack above must be stopped by **at least two independent layers** (guard + constraint, or guard + detection). Single-layer defenses are review-blocking for financial code (`implementation/04`). The layer inventory per attack is the table above; removing a layer requires amending this document.


---

<a id="src127-s030"></a>

## SRC127-S030 — 4. Fraud-analytics coupling

Original source lines 101–104. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Fraud-analytics coupling

Attacks A3–A5, A10–A11, A24–A25 have post-hoc detection requirements in `domains/15` (signals named in `domains/08 §7`, `domains/09 §9`, Spec §22.2–22.3); this document binds them as *required compensating detection*, not optional analytics. Transfer/correction cycling maps to S24 and debt approver-pair/receipt abuse maps to S25 (`domains/15 §3`); neither signal automatically reverses money or writes off debt.


---

<a id="src127-s031"></a>

## SRC127-S031 — 5. Tests / acceptance criteria

Original source lines 105–108. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Tests / acceptance criteria

Every attack row's binding tests exist and are release-gating (`qa/05/06/08/09` + chaos); the attack↔control↔test rows are consistency-matrix entries; pen-test scope (`security/10`) includes manual exploitation attempts of A1, A4–A7, A11, A15 with custom race harnesses (automated scanners cannot find business-logic races — master prompt §37 emphasis).


---

<a id="src127-s032"></a>

## SRC127-S032 — 6. Dependencies

Original source lines 109–112. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Dependencies

`backend/04–05`, `database/03`, `database/11`, `domains/05–11, 15, 19`, `api/07–08`, `security/03–04`, `operations/03`, `qa` suites.


---

<a id="src127-s033"></a>

## SRC127-S033 — Release 2.0 adversarial extensions

Original source lines 113–117. Mapping: document-level fallback. Review queue: E3.06, E13.02, E15.03, E16.02, U3.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Release 2.0 adversarial extensions

Add A24: two competing parent transfers / parent reparent / recipient obligation change / correction after spending — account+hierarchy admission serialization, exact intent/preview versions, paired-entry constraints and independent conservation checks (`domains/31`). Add A25: collusive or repeated write-off / recovery race / fabricated later receipt — distinct dual approval, immutable loss policy/evidence, account/obligation CAS, one-writeoff/one-receipt uniqueness and external evidence review (`domains/30`). Add A26: premature or mutable final statement / stale replica / reordered notice — admission drain, primary snapshot, retained canonical artifact and independent source-completeness/notice-chain checks (`domains/20`).

Record prevention versus detection honestly. Human evidence review and business loss decisions are residual controls, not cryptographic proof of external payment. Duplicate constraints do not prevent an authorized dishonest pair from colluding; immutable audit, separation and investigation remain necessary. No runtime attack tests are claimed by this documentation release.
