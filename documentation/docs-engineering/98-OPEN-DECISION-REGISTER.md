---
doc_id: 98
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---

# 98 — OPEN DECISION REGISTER
## Every intentionally undecided business item, its owner-facing framing, interim default, and blast radius

**Classification:** NORMATIVE for open decisions. This register is the single consolidation point required by master prompt §54: no document may decide these items silently, and every `OPEN BUSINESS DECISION` / `ODR` label in the library resolves here.
**ID convention:** decisions are indexed by their Authoritative V4.4 anchor — `D-50.n` for Spec §50 items, `D-50.1.n` for §50.1 items — because that is how the library actually cites them (`ODR §50.8` etc.). Two items introduced by the engineering library itself (not in Spec §50) carry `D-L*` IDs. The older `ODR-nn` phrasing in `00-README §11` is superseded by this convention (recorded as audit finding M-2 in `99-DOCUMENTATION-CONSISTENCY-AUDIT.md`).
**Status values:** `OPEN` (undecided; interim default in force) · `RESOLVED` (owner decided; date + decision recorded; affected docs updated).

---

## 1. How to use this register

For each decision: the question as the business owner should hear it, why it matters, affected modules/docs, options with technical consequences, the **interim default currently in force** (every OPEN item has one — the platform never runs on an undecided behavior), and a recommendation where the engineering position is clear. Resolving an item = owner signs the decision → this row flips to RESOLVED → the affected docs' `OPEN BUSINESS DECISION` labels are removed in one PR.

## 2. Spec §50 items

### D-50.1 — Maximum total active payment accounts default
**Question:** SaaS default for max *active* accounts per agent: 2 or 3? (Stored-per-method ≤6 and active-per-method =1 defaults are settled.)
**Why it matters:** operational flexibility vs pattern-hiding risk (rapid account rotation is a fraud signal, Spec §22.1).
**Affected:** `domains/04`, `database/06 §7`, tenant defaults seed.
**Options:** 3 (documented working default) · 2 (tighter). Schema/ceiling logic supports any value.
**Interim default:** **3** active total.
**Recommendation:** keep 3; tenants can tighten.

### D-50.2 — Parent → direct sub-agent float transfer
**Status:** RESOLVED (scope authorized for documentation by the owner, 2026-09-05; production activation conditional).
**Decision:** optional direct parent-to-child transfer is specified in `domains/31`, with Flow25 and paired ledger entries. Staff funding remains available; no implicit child permission or cross-tenant transfer is introduced. Source AVAILABLE, full correction and recipient recovery guards are mandatory. Feature defaults OFF; policy limits/exception posture are DEC-026. This replaces the earlier staff-only V1 exclusion via errata17.

### D-50.3 — Commission destination
**Question:** confirm commission is a manual `COMMISSION_CREDIT` to *agent float* (working interpretation), not a player-wallet credit.
**Affected:** `domains/05`, ledger type catalog (a player-destination variant would be a new typed operation per the decision record's own note).
**Interim default:** **agent float**, as built.
**Recommendation:** confirm as-is.

### D-50.4 — Withdrawal payout destination default source
**Question:** default source of the player payout destination: provider-supplied or player-entered in the iframe? (Adapters may support both; capability-gated.)
**Why it matters:** provider-supplied reduces player error/fraud but requires the capability; player-entered needs the name-matching regime (Spec §16.3) leaned on harder.
**Affected:** `domains/10 §destination`, `domains/18–19`, `frontend/05`, `database/05 §5`.
**Interim default:** **player-entered with confirm-destination step** (works for every provider); provider-supplied used automatically where the capability row declares it.
**Recommendation:** keep capability-driven auto-selection; the "default" only governs capability-absent providers.

### D-50.5 — Payment-account approval SaaS default
**Question:** SaaS default approval mode: AUTO_APPROVE or ADMIN_APPROVAL_REQUIRED? (Tenant + per-agent override exist regardless, Spec §9.3.)
**Affected:** `domains/04`, tenant defaults seed, onboarding friction.
**Interim default:** **ADMIN_APPROVAL_REQUIRED** (conservative for a payments platform; tenants relax knowingly).
**Recommendation:** keep conservative default.

### D-50.6 — Deposit proof upload default
**Question:** transaction-ID-only by default, or optional proof upload enabled by default?
**Why it matters:** proof adds evidence for support/fraud but adds player friction + the scanning pipeline dependency (`backend/09`).
**Affected:** `frontend/05`, `domains/07`, `backend/09` load profile.
**Interim default:** **proof optional-enabled** (field shown, never required — matches Spec §12.9 "proof if used").
**Recommendation:** keep optional-enabled.

### D-50.7 — Agent MFA
**Question:** MFA for agents: platform-required or tenant-optional?
**Why it matters:** agents move real money externally; account takeover = payout fraud. But field agents on basic devices may churn on friction.
**Affected:** `backend/08`, `frontend/02`, `security/03`.
**Interim default:** **tenant-optional, default ON** for new tenants.
**Recommendation:** tenant-optional with strong default; revisit after field feedback.

### D-50.8 — Retention durations per legal/data class
**Question:** concrete retention values per class (financial evidence, audit, api_logs, proofs, presence aggregates, exports, PII vault classes).
**Why it matters:** drives partition-drop schedules (`database/10 §6`), lifecycle rules (`infrastructure/07 §3`), crypto-erasure policy (`database/09 §7`), and legal exposure. The most-cited ODR in the library (15+ references).
**Affected:** `database/02 §8`, `database/09–10`, `backend/09`, `infrastructure/07`, `security/08`.
**Interim default:** **nothing is purged** except self-purging operational tables (outbox PUBLISHED, expired idempotency/sessions) and api_logs at a conservative 90 days; all evidence/financial/audit classes retained indefinitely until values are set.
**Recommendation:** resolve with counsel before data volumes make backfitting expensive; the schema supports any choice.

### D-50.9 — Dual-control threshold for large top-up/deduction
**Question:** the amount above which admin top-ups/deductions require maker-checker.
**Affected:** `domains/05` Flows 17–18 gating, `database/02 §5.13` (mechanism live), `security/03`.
**Interim default:** **threshold = 0 for deductions** (all deductions dual-controlled), **top-ups single-approver** with full audit.
**Recommendation:** owner sets a monetary threshold per tenant currency; the asymmetric interim default protects the dangerous direction.

### D-50.10 — Paydrom generic PSP connector behavior
**Question:** everything in Spec §27.2 — generic PSP onboarding, multi-submethod under one PSP, iframe-in-cashier embedding, callbacks/auth/sandbox/certification.
**Status note:** this is a *validation* item, not a choice: nothing Paydrom-specific is built until written documentation answers §27.2 (Spec §27.3; roadmap E17 fence; `implementation/06 §8` BLOCKER).
**Interim default:** all Paydrom-dependent behavior **fenced off/disabled**.

### D-50.11 — Account-name matching evidence source
**Question:** where a payment rail exposes no payer/account-holder name, what evidence classifies `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT`?
**Why it matters:** this protected CANCEL reason (Spec §16.18) has performance and fraud consequences; an evidence-free classification invites abuse in both directions.
**Affected:** `domains/10–11`, `domains/15`, agent UX copy (`frontend/02`).
**Options:** rail-provided name where available · proof screenshot review · disallow the reason on nameless rails (agent must use a different reason).
**Interim default:** **reason selectable only where the method's config declares a name source**; nameless rails hide it.
**Recommendation:** confirm the interim rule as policy.

## 3. Spec §50.1 items (V4 remaining)

### D-50.1.1 — PendingReversal recourse and loss ownership
**Question:** if a RISK_FROZEN agent never restores balance sufficient for the obligation: what contractual collection/write-off applies, and **who bears the loss** (tenant or SaaS)?
**Why it matters:** the sharpest open item — it is the only place platform mechanics end and money is simply *gone* pending a commercial answer. Aging OUTSTANDING obligations are alerted (`database/03 §6.4`) but have no terminal path.
**Affected:** `domains/06`, `operations/10`, tenant contracts (outside the library).
**Interim default:** obligations remain OUTSTANDING with alerts until recovered or an explicitly approved loss policy enables the full write-off mechanism in `domains/30` (DEC-025). Mechanism is documented; commercial loss ownership is not assumed.
**Decision boundary:** authorized write-off resolves the obligation record without a ledger entry, cash recovery claim or automatic lifecycle release. Policy approval must establish loss bearer/evidence; partial collection remains disabled. Subsequent external full receipt requires separately approved recovery policy.

### D-50.1.2 — Blocked-agent PAYOUT_CLAIMED commercial default
**Question:** evidence-first staff resolution exists technically (FROZEN exits); define the commercial default posture for *disputed* claims.
**Affected:** `domains/10`, `operations/09`, tenant support policy.
**Interim default:** every disputed claim resolves through the evidence workflow case-by-case; no default presumption either way.

### D-50.1.3 — Resolve-on-behalf caps
**Question:** maximum single amount and daily aggregate for staff-confirmed deposits.
**Affected:** `domains/07 §resolve-on-behalf`, `database/04 §13`.
**Interim default:** **no cap, but dual control + MFA on every instance** (per Spec §12.13) with a fraud signal on volume.
**Recommendation:** set caps; the config points exist.

### D-50.1.4 — `ranking.run_now` vs overrides
**Question:** does run-now always clear manual overrides (current default) or may overrides survive until their original expiry?
**Affected:** `domains/14 §run_now`, `database/06 §9`.
**Interim default:** **overrides clear on run_now** (documented current default).

### D-50.1.5 — Redirect handover visibility
**Question:** may receiving agents see prior high-level reason categories on a redirected withdrawal?
**Why it matters:** context helps completion; visibility may bias or leak prior-agent information.
**Affected:** `domains/10 §handover`, `database/05 §4` (full history stored regardless; this gates the *projection*), `frontend/02`.
**Interim default:** **no prior-reason visibility**; receiving agent sees the request fresh + system handover context only.

### D-50.1.6 — DEBIT_AND_REFUND without cancellation: exception governance
**Question:** platform default disables withdrawals on providers that cannot safely refund; may SaaS ever approve an exception, under what governance?
**Affected:** `domains/19`, `database/08 §3` gating.
**Interim default:** **no exceptions possible**; the gate is unconditional.
**Recommendation:** if an exception path is ever wanted, it must be SaaS-owner-only + per-integration + risk-signed; until decided, none exists.

## 4. Library-introduced items (not in Spec §50)

### D-L1 — RPO/RTO commitments
**Source:** `infrastructure/09 §3`. **Question:** confirm the business RPO/RTO targets. **Interim default:** RPO ≤ 5 min (PITR-bound, improved by forward provider-evidence recovery), RTO ≤ 4 h full restore. **Owner:** business + SRE.

### D-L2 — Hypercare parameters
**Source:** `implementation/07 §10`. **Question:** hypercare length and clean-day threshold before standard operations. **Interim default:** 14 days / N=5. **Owner:** business owner + cutover lead.

## 5. Cross-reference obligations

Every `OPEN BUSINESS DECISION` label in the library cites one ID above (verified in `99-DOCUMENTATION-CONSISTENCY-AUDIT.md §4`); resolving any item updates: this register (status), the citing documents (label removal), tenant-default seeds where applicable, and — for D-50.8/D-50.9 — the pre-production checklist evidence (`implementation/06 §9`). No new open decision may be introduced anywhere without a row here in the same PR.

## 6. Status summary

This section records the original register status. Current status is the individual row, including resolved technical decisions and release2.0 policy/activation gates. Unresolved business inputs use the row's explicit default, which may disable a feature; they are not silently treated as approved.

## 7. Audit-added decisions (external adversarial audit, 2026-08-26 — DEC-001…DEC-013)

Filed from the accepted external audit; interim defaults are the audit's recommendations, several already applied as documentation corrections (marked ✎).

| ID | Question | Interim default in force | Status |
|---|---|---|---|
| DEC-001 ✎ | Reference generation/scope | prefix + 26-char ULID, globally unique **and** tenant-scoped finality index (option c) — applied in `database/02 §3.1`/`database/03 §4` | RESOLVED (technical) |
| DEC-002 ✎ | Reversal guard basis | AVAILABLE (Flows 21/23 corrected); spec deviation recorded in `spec/ERRATA-V4.4.md` (the vendored spec is internally contradictory: §38.4 says ledger balance, §38.5 item 6 says AVAILABLE — the fix follows §38.5/§46.2) | RESOLVED (technical) |
| DEC-003 | Post-payout definitive failure: who bears the loss | typed EXCEPTION state exists (✎ `domains/10 §12A`); loss ownership commercial — ties to D-50.1.1 | OPEN |
| DEC-004 ✎ | Hold-horizon policy | freeze PROCESSING / cancel-with-release earlier states; headroom ≥ agent-processing SLA | RESOLVED (technical) |
| DEC-005 | Withdrawal accept/processing SLAs + staff reassign semantics | interim: reassign = AGENT_ASSIGNED-only redirect; SLA values pending | OPEN |
| DEC-006 | FAILED_PROVIDER deposit disposition | manual deposit w/ supersede + case; FAILED_PROVIDER reachable only on definitive evidence | OPEN (rule drafted, P1 batch) |
| DEC-007 ✎ | Emergency scope for PROCESSING | freeze, never cancel — applied `domains/23 §3` | RESOLVED (technical) |
| DEC-008 ✎ | Staff-op Kind-2 mechanism | ledger `operation_reference` + permanent unique — applied `database/03` | RESOLVED (technical) |
| DEC-009 | Top-up dual-control threshold | recommend dual above per-tenant threshold (refines D-50.9; top-ups create spendable float) | OPEN |
| DEC-010 | Tenant liability control totals | per-tenant Σ-balance projection in closing report; no double-entry in V1 — **applied technically in `domains/26`** (CHG-0005) | RESOLVED (technical; commercial residue = D-50.1.1) |
| DEC-011 | Agent MFA floor | `manual_deposits.create` grant requires MFA enrolled regardless of tenant default (refines D-50.7) | OPEN (recommended) |
| DEC-012 | Callback amount/currency mismatch | contradiction-freeze + P1, never applied (INV-020) | OPEN (rule drafted, P1 batch) |
| DEC-013 | Launch + 12-month scale targets | interim proposed envelopes in `infrastructure/12 §3–§4` (feeds `qa/11`); owner replaces inputs | OPEN (interim applied) |

## 8. Library-introduced interpretations promoted to register rows (audit P1-009 — D-L3…D-L12)

Per `§5`'s own rule, these previously in-document interpretations are now registered; each stands as the interim default unless the owner objects: **D-L3** SUSPENDED agents retain completion rights on in-flight work (`domains/02 §3`) · **D-L4** same-reference supersede default = allow-with-signal (`domains/09 §7`) · **D-L5** below-minimum downward confirmation permitted (`domains/08 §6`) · **D-L6** typo-vs-integrity correction routing (`domains/05 §6.4/§16`) · **D-L7** related-deposit linkage mandatory by default (`domains/09 §18`) · **D-L8** iframe status-view lifetime decoupling (`domains/18 §2`; interacts with P2-003) · **D-L9** no iframe broadcast channel (`domains/17 §4`) · **D-L10** extended grace never grants new routing (`domains/13 §5`) · **D-L11** label edits bump reason version (`domains/11 §4.4`) · **D-L12** security events live in audit_events, not a separate table (`domains/21 §2`).

**Recheck additions:** **DEC-014 ✎** projection of EXCEPTION states: player-facing REVIEW→PROCESSING, CREDIT_AGENT→CONFIRMED, UNPAID→FAILED; provider-facing additionally `provider_finality: NONE|FINALIZED` + `withdrawal.exception_resolved` event (R2-004 refinement — applied `api/09` addendum + OpenAPI) · **DEC-015 ✎** dedicated `WITHDRAWAL_EXCEPTION_CREDIT` finality entry type (applied `database/03`; never ADJUSTMENT_CREDIT, which is analytics-excluded) · **P2-015** (downgraded from P1-010): `operations/03` to state its provider reconciliation is the spec §34.3 journal-based mechanism, statement ingestion capability-gated optional.

## 9. Release 1.5.0 additions (CHG-0005 — gap batch A/B, feature toggles, items 10/11)

Every row has an interim default in force; each is labelled `OPEN BUSINESS DECISION (DEC-nnn)` in exactly the owner document named here.

| ID | Question | Interim default in force | Status |
|---|---|---|---|
| DEC-016 | Role-template matrix sign-off | `security/13 §4` matrix; SUP holds `withdrawals.cancel`; FIN+RSK share dual permissions | OPEN (interim applied) |
| DEC-017 | "Daily" window rule | tenant-local calendar day; hourly/velocity rolling (`domains/24 §4`) | OPEN (interim applied) |
| DEC-018 | Money rounding/wire policy | HALF_UP once; exact-scale wire (`backend/11`) | RESOLVED (technical) |
| DEC-019 | Player cancel: SaaS default + daily cap | ON; 3/day (`domains/27`) | OPEN (interim applied) |
| DEC-020 | Loss ownership for provider-initiated deposit reversals | tenant bears unless agent complicit (`domains/25 §4.4`); re-credit always dual | OPEN |
| DEC-021 | Feature-key SaaS defaults and boundary policy | `domains/28 §3` defaults; all keys enableable for pilot tenants | OPEN (interim applied) |
| DEC-022 | Funding requests: review SLA, dual thresholds, cash-out eligibility posture | review SLA 4 h from SUBMITTED (queue alert, `backend/05 §7`); approval thresholds reuse D-50.9 unchanged (top-up single-approver above no threshold, cash-out = deduction ⇒ dual at threshold 0); requesting agent never an approver; SUSPENDED agents may submit **cash-out only** (offboarding); "full cash-out only" tenant option default OFF (`domains/29 §5/§11`) | OPEN (interim applied) |
| DEC-023 | Reconciliation window/page/retention policy |31-day query max;200 max page (default100); historical400-day availability; immutable v2 snapshot/revision; feed-only snapshot TTL24h; source-evidence retention D-50.8, no purge of referenced artifact | OPEN (limits interim; closure mechanics DEC-024) |
| DEC-024 | Statement completeness and admission | shared writer/exclusive closer transaction gate, drain, fresh primary capture, durable watermark and immutable revisions per domains/20/database/01; G=60s is a monitoring budget only, not a correctness bound | RESOLVED technical design; deployment conformance unverified |

Status updates carried by this release: **DEC-010** → RESOLVED (technical) via `domains/26` (row in §7 updated); **DEC-013** → OPEN with interim envelopes applied in `infrastructure/12` (row in §7 updated). Highest id in use after release 1.5.1: **DEC-024**.

## 10. Release 2.0 decisions (CHG-0007)

| ID | Decision / owner input | Interim default and activation consequence | Status |
|---|---|---|---|
| DEC-025 | Debt loss bearer, policy authority, collection rights and lifecycle disposition | writeoff_enabled=false until two-person-approved evidence identifies responsible party; later full external recovery disabled until recovery policy approved; partial collections disabled; no automatic unblock | OPEN business policy; mechanism domains/30 complete |
| DEC-026 | Transfer min/max/daily amount/count bounds and risk-frozen recipient exception | parent_subagent_transfers OFF, allowance absent, no unlimited default; all positive policy bounds explicitly supplied; risk-frozen recipient false unless conditional dual risk approval; direct parent only, no cross-tenant | OPEN activation values; scope authorized by user |
| DEC-027 | Commercial dashboard source, pricing and recurring-revenue classification | operational measures use existing data; commercial values NOT_CONFIGURED until approved source/pricing coverage, never zero; no billing implementation inferred | OPEN dependent on B-5/B-8; B-17 operational scope specified |

The user's requested scope authorizes drafting these mechanisms and their safe gates; it is not approval of particular contractual loss allocations, monetary thresholds or fees. Decisions may be resolved through the documented tenant-policy controls without asking the documentation editor to invent values. Highest DEC ID after this release: DEC-027.

## 11. DEC-024 implementation clarification (CHG-0008; RW-001)

DEC-024 keeps admitted writer/exclusive-drain correctness and immutable scoped contents. `domains/20 §2.9.4` now explicitly bounds complete lineage/day, control/day and normalized feed captures; tenant H does not attest every scope. Historical source-version corrections remain eligible regardless of original finalized_at. A timestamp-only delta is not the selected implementation.

Proposed operational latency/attempt defaults are centralized in `infrastructure/12 §11`. Per-tier whole-capture row/byte ceilings and measured largest-scope qualification are required engineering inputs before enablement; this package does not invent capacity evidence or record an owner sign-off. Existing DEC-013 business volume inputs and DEC-025–027 policy/pricing gates are unchanged. Outside-gate live batching or a base/delta optimization remains a separate reviewed design with coverage/retention/catch-up proof.
