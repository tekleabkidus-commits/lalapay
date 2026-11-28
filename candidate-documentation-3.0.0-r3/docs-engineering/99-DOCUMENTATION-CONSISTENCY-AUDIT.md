---
doc_id: 99
doc_version: 1.8.1
status: AUDIT
changed_on: 2026-09-09
change_ref: CHG-0009
supersedes: 1.8.0
---

# 99 — DOCUMENTATION CONSISTENCY AUDIT
## Final architecture consistency audit of the complete engineering documentation library

**Classification:** Audit record (master prompt §55 — mandatory final step).
**Current release:** 2.0.0 / CHG-0007; see §12 for the current review. Sections1–11 below are historical release records, including claims superseded by the corrections in §12. They are not current runtime certification.

**Original scope:** all 122 documents of the library at Batch-16 completion, checked against the Authoritative V4.4 Specification and the anti-duplication/normative-ownership rules (`00-README §3`).
**Method:** mechanical cross-checks (token-level greps for state names, ledger types, error codes, capability enums, ODR labels, lock-order restatement, forward references) + targeted reads of every owner document against its consumers. Evidence commands and outputs retained in the Batch-16 session record.

---

## VERDICT: **PASS** (with corrections applied during this audit — all findings below are CLOSED)

Zero unresolved critical or high inconsistencies. Two medium and three low findings were identified; every one was corrected inside Batch 15–16 rather than deferred. No business decision was made or altered by any correction.

---

## 1. Findings register

### Critical — none found

### High

**H-1 — `ROUTING_EXHAUSTED` used but absent from the normative error catalog. CLOSED (fixed).**
*Evidence:* the code appears in `backend/04`, `domains/10`, `domains/11`, `domains/12`, `qa/10` (and in the master prompt's own example catalog), but `api/09-ERROR-CATALOG.md` — the normative owner — did not define it.
*Impact if unfixed:* implementers would invent its status/retryability/UX per call site, exactly the drift the catalog exists to prevent.
*Correction:* added to `api/09 §3.5` (internal/state class, exhaustion-policy semantics per Spec §16.13, Health Center gauge). Matrix row M14 now cites it.

### Medium

**M-1 — Generation-tracker false completeness and unscheduled required documents. CLOSED (fixed at Batch 15, delivered by 15b/15c).**
*Evidence:* tracker row 12a claimed `/infrastructure 01–11` complete while five files were absent from the library; eleven further documents (`backend/06/09/10`, `database/01/04–10`) were required by the directory plan and cross-referenced by existing docs (`database/02` delegates explicitly to 04–09/10; `backend/04` references `backend/09`) yet appeared in no batch.
*Correction:* tracker corrected with explicit 15b/15c rows at discovery (no silent patching); all sixteen documents generated and verified present; tracker closed at Batch 16.

**M-2 — Open-decision ID convention drift. CLOSED (fixed).**
*Evidence:* `00-README §11` declared the label format `OPEN BUSINESS DECISION (ODR-nn)`, but zero documents use numeric `ODR-nn` IDs; the library consistently cites spec anchors (`ODR §50.8` — 15 references; `ODR §50.9` — 11; `ODR §50.1.x` — 8; etc.).
*Correction:* `98-OPEN-DECISION-REGISTER.md` adopts the spec-anchor convention (`D-50.n` / `D-50.1.n` / `D-L*`) as normative, matching actual usage; `00-README §11` convention line updated in the Batch-16 consolidation. No document required editing — usage was already uniform.

### Low

**L-1 — Two library-introduced open decisions lacked register rows until Batch 16. CLOSED.**
RPO/RTO commitments (`infrastructure/09 §3`) and hypercare parameters (`implementation/07 §10`) were flagged in-document as owner decisions but existed nowhere centrally. Filed as `D-L1`/`D-L2` in `98` with interim defaults; the §5 obligation in `98` now prevents recurrence.

**L-2 — Presence state naming carries a declared alias, not a contradiction. CLOSED (no change).**
`BLOCKED` as a presence state is annotated in both `00-README §7` and `domains/13` as lifecycle-derived and possibly rendered `LIFECYCLE_RESTRICTED` — consistent with Spec §11.2's naming note. Verified the alias is declared identically in both places; recorded here so future authors don't "fix" one side.

**L-3 — One withdrawal *event* name (`withdrawal.player_balance_held`) superficially resembles a state variant. CLOSED (no change).**
`domains/10 §events` uses lowercase dotted event names derived from states per the `domains/17` envelope convention; not a state-name variant. Recorded to pre-empt false positives in future mechanical checks (the check now whitelists the event-name pattern).

## 2. Mechanical check results (all PASS)

| Check | Result |
|---|---|
| Deposit/manual/withdrawal state strings: only canonical values, zero variants/misspellings across 122 files | PASS |
| Agent lifecycle: exactly `PENDING/ACTIVE/SUSPENDED/BLOCKED/RISK_FROZEN`; no fraud-surface path to SUSPENDED anywhere; all fraud-adjacent mentions phrased as the restriction | PASS |
| Ledger entry types: exactly the closed **ten** (WITHDRAWAL_EXCEPTION_CREDIT added by DEC-015); zero non-canonical `*_DEBIT/*_CREDIT` tokens | PASS (re-run post-corrections) |
| Canonical lock order: stated once (`backend/04 §5`); all other mentions are references; zero restatements | PASS |
| Capability enums (`withdrawal_mode`, `status_lookup_visibility`, `callback_ack_semantics`): only declared values, consistent spellings | PASS |
| FROZEN_FOR_REVIEW: every one of the 22 referencing documents consistent on entry condition + exactly three dual-controlled exits | PASS |
| Error codes used library-wide ⊆ `api/09` catalog (post H-1 fix) | PASS |
| ODR labels: every `OPEN BUSINESS DECISION`/`ODR` citation resolves to a `98` row | PASS |
| Forward references to `97`/`98`/`99` (14 documents): all now resolve | PASS |
| Matrix cell targets (`97`): every cited document exists; spot-checked section anchors resolve | PASS |
| Redis-as-money / realtime-authority / Telegram-authority violations: none — every mention of these channels carries the helper/notification-only framing | PASS |
| Tenant-context leaks: no document describes an unscoped tenant query path; workers/schedulers/exports all route through `backend/07` | PASS |
| Retry-semantics contradictions: boundary-only retry stated identically in `backend/04`, `backend/10`, `backend/05`, `database/01` | PASS |
| Provider-finality contradictions: AMBIGUOUS-never-FAILED consistent across journal, taxonomy, flows, runbooks | PASS |
| Stale-reason rules: version-handshake/409/snapshot-only-ranking consistent across `domains/10/11/14`, `database/05`, `frontend/02`, `api/09` | PASS |
| Deposit-reassignment absence: no affordance, endpoint, flow, or schema support anywhere (M6 structural proof holds) | PASS |

## 3. Library completeness

122 documents present: the full master-prompt §5 structure (95 pre-existing + 16 gap-closure from Batches 15b/15c + 8 Batch 15 + `97`/`98`/this audit), plus the three extra domain-split documents the original plan absorbed into siblings. Generation tracker in `00-README §9` closed with all rows ✅. Open business decisions: 19 items registered (`98`), all OPEN with interim defaults in force; none decided silently anywhere in the library (verified by the ODR citation sweep).

## 4. Standing guarantees for future maintenance

The audit's mechanical checks are reproducible; they should run as the docs-lint suite each release (the check specs are recorded with `implementation/03`'s CI section). The three recurrence-prevention rules now in force: no new open decision without a `98` row in the same PR (`98 §5`); no new error code outside `api/09` in the same PR (`implementation/04 §3`); matrix rows updated in the PR that moves any owner (`97 §6`).

## 5. Addendum — deferred obligation executed: Spec §5.4 permission tri-parity

`security/03 §Catalog-note/§Acceptance` assigned verbatim verification of permission strings against Spec §5.4 to this audit; the initial §2 run omitted it (surfaced by an independent parallel-session audit — credited). Executed post-release; results:

**M-3 — Prose shorthand diverges from canonical §5.4 strings in a handful of `security/03` group summaries. CLOSED (resolved by declaration, no string changes).**
*Evidence:* the library's prose occasionally uses collapsed forms (`fraud.configure_rules`, `fraud.manage_flags`, `ranking.override`, `routing.configure`, `telegram.configure`, `agents.hierarchy.manage`, `reports.view/export` as a pattern name) where Spec §5.4 defines granular strings (`fraud.rules.view/edit`, `fraud.thresholds.edit`, `fraud.flag_agent/…`, `ranking.override_agent`, six `routing.configure_*` strings, seven `telegram.*` strings, `agents.reparent`, per-report permissions).
*Resolution (normative, recorded here per the catalog note's own instruction):* **the Spec §5.4 strings are canonical for the catalog seed**; prose shorthand is group-level summary only and maps 1→n onto the canonical strings; the Kernel-constants seed implements §5.4 verbatim. No spec string is dropped or merged in the seed — the §50-lineage granularity decision stands.

**Declared catalog extensions (spec-sourced beyond the §5.4 list, now the normative extension register):**
`deposits.resolve_on_behalf_confirm` / `deposits.resolve_on_behalf_pnf` (split of §5.4's `deposits.resolve_on_behalf` because Spec §12.13 assigns them different control levels: dual vs single approver); `withdrawals.freeze`, `withdrawals.resolve_frozen_paid`, `withdrawals.resolve_frozen_unpaid_redirect`, `withdrawals.resolve_frozen_unpaid_cancel`, `withdrawals.resolve_post_payout_exception` (Spec §16.14–16.15 staff actions); the `withdrawal_reasons.*` set (Spec §47 backoffice requirement); `agents.limits.override` (Spec §20 agent-level overrides — no §5.4 string existed); `audit.view_*` per-category strings (Spec §5.4 names the categories, not strings); the `iframe.*` set (Spec §6.1 — SaaS realm); the `saas.*` / `cross_tenant.*` realm strings (`security/03 §3` SaaS-realm catalog). Additions beyond this register follow the existing rule: catalog + `security/03` + seed in one PR.

*Non-findings:* `iframe.php`/`saas.php` (route filenames), `agent_payment_accounts.current_version_id` (column), and prefix fragments matched by the scan are not permission strings.

**Verdict unchanged: PASS.** Tri-parity obligation now discharged at documentation level; the code-level parity test (catalog table ↔ Kernel constants ↔ this register + §5.4) remains the `qa/09` harness item `security/03` already specifies.

**Audit complete. Library released as consistent.**

## 6. Addendum — external adversarial audit accepted (2026-08-26)

An independent full-platform audit (`LALAPAY-DOCUMENTATION-AUDIT-REPORT.md`, vendored alongside the spec) attacked the *semantics* this audit's mechanical checks could not: guard bases, constraint scopes, state-machine completeness, and failure-path coverage. **Every P0 claim was re-verified against corpus text before acceptance; all five verified accurate.** Verdict amendment: this library's PASS stands for *consistency*; implementation readiness now follows the external audit's gate structure.

**Corrections applied in this addendum's batch (✎):** BLOCKER-001 (spec vendored at `spec/`, external set classified, count corrected to 140) · P0-001/CON-001 (Flows 21/23 + `domains/05/06` → AVAILABLE basis; the flows had contradicted their own §6 item 6) · P0-002/CON-005 (finality index tenant-scoped; global ULID reference rule in `database/02 §3.1`) · P0-003/CON-002/CON-003 (idempotency scope redesign `scope_realm/scope_id`; ledger `operation_reference` + `ux_ledger_operation_ref` permanent Kind-2) · P0-004 (hold-lifetime capability, `hold_expires_at`, EXCEPTION_REVIEW state family + Flow 24 in `domains/10 §12`) · P0-005/CON-004 (emergency: PROCESSING ⇒ freeze, never cancel) · P1-001 (recovery index includes IN_FLIGHT with stale-CAS rule) · P1-002 (false Redis-loss claim corrected; sweep fully specified in the recheck batch — `backend/05` addendum) · P1-006/CON-006 (capability columns aligned to `domains/19`).

**Accepted and scheduled (the P1/P2 batch, gated per the audit's pre-implementation checklist):** P1-002 sweep spec into `backend/05–06`+`operations/03` · P1-003/P1-007 SLA/retry-window settings (DEC-005) · P1-004 FAILED_PROVIDER reachability/disposition (DEC-006) · P1-005 callback content guard (INV-020) · P1-008/DEC-011 · P1-010 provider-side reconciliation mechanism · P2-001 external postMessage regeneration from `domains/18 §7` · P2-002 report time-basis labeling · MR-017 registry outcome table · remaining P2/P3 items. New invariants INV-013…INV-020 and races R25–R28 are adopted into the `qa/05–06` obligations.

**Disputed: none.** Two notes: CON-013 confirms this audit's ODR checks verified row *existence* not topic correctness — docs-lint scope extended accordingly; the audit's implementation-order overlay (E0/E1/E2/E5 may start; E3+ gated) supersedes the unqualified "begin E0" guidance in `implementation/01` until the P1 batch lands.


## 7. Addendum — recheck accepted and residuals closed (2026-08-26)

The recheck (`LALAPAY-AUDIT-RECHECK-P0-FIXED.md`, vendored) confirmed all five financial P0s resolved in substance and correctly identified propagation gaps plus one design gap in this library's own Flow-24 draft. All applied in this batch: **P1-011** hold-disposition branching (entry evidence `LAPSED_OR_NOT_FOUND|LIVE_CONFIRM_REJECTED`; live holds released-to-finality before UNPAID terminal, re-confirmed before CREDIT_AGENT) · **R-001** `spec/ERRATA-V4.4.md` created; DEC-002 wording corrected (this addendum also corrects §6's two overstatements — R-011) · **R-002** EXCEPTION family propagated (diagram note, payout-ref CHECK, `security/03` dual marking, test obligations recorded in `domains/10 §16` (the `qa/04` file itself consumes them at implementation), DEC-014 projection) · **R-003** operation_reference known to `backend/04` (Flows 17–21 note + §30.2 rows), `api/08`, `domains/05` · **R-004** Flow 24 relocated to `backend/04 §29A` (24 flows) with locks/CAS/backstop/crash points and DEC-015 entry type · **R-005** hold-horizon owners (routing gate, `HOLD_HORIZON_SYSTEM` protected reason, typed tenant settings, scheduler inventory rows, freeze-cause vocabulary) · **R-006–R-010** wording/DDL fixes incl. `ux_ledger_operation_ref` without entry_type · **P1-004/DEC-006** FAILED_PROVIDER reachability+disposition (`domains/07`) · **P1-005/DEC-012** callback content guard (`api/07`) · **P1-002** disposition sweep specified · **P1-003/P1-007** SLA/retry settings typed with defaults (DEC-005 interim) · **P2-002** time-basis labeling · **MR-017** registry outcome table · **P2-015** noted. Remaining scheduled: P2-001 (external postMessage regeneration — applied in this batch to `docs-external/13`), P1-008/DEC-011, CON-008…CON-011/013/014 leftovers, P2/P3 tail. Withdrawal-gating documentation items are now closed; deposit gates closed.


## 8. Addendum — recheck 2 closed (2026-08-26)

Recheck 2 (received in-session; recheck 3 is vendored at `spec/LALAPAY-AUDIT-RECHECK-3.md` as the lineage's converged record — R3-005 resolution) confirmed all first-recheck residuals closed and found one genuine P1 in this library's own correction work: **R2-001** — the tenth entry type was added without extending `ck_ledger_sign`, making the Flow 24 credit unrepresentable (every Exit A would abort at commit). Fixed, with the full R2 set: **R2-001** sign-CHECK credit branch · **R2-002** Exit B stays `EXCEPTION_REVIEW` during live-hold release (CANCEL_PENDING never reused; Phase C CAS to EXCEPTION_RESOLVED_UNPAID on proven finality) · **R2-003** `EXCEPTION_REVIEW → CONFIRMED` legal for successful re-confirm; credit-type exclusivity guard under the account lock; conservation suite counts both credit types · **R2-004** provider surfaces carry `provider_finality: NONE|FINALIZED` + `withdrawal.exception_resolved` (a CREDIT_AGENT on a lapsed hold never finalized the provider wallet — DEC-014 refined) · **R2-005** the three repairing rules are detection-only in `operations/03`; repair lives in the worker layer · **R2-006** glossary updated (exception branch; ten entry types) · **R2-007** stale ADJUSTMENT_CREDIT sentence removed from `domains/10 §12` · **R2-008** `ck_finality_refs` covers the exception credit (reference NOT NULL keeps it inside `ux_ledger_finality`; provider op nullable for LAPSED) · **R2-009** global `UNIQUE (reference)` on all three request tables · **R2-010** §30.1 Flow 24 row, `api/05 §7` emergency-fuzz line, `hold_disposition` comment splice, and this addendum's own prior `qa/04` overstatement corrected. Per the recheck's gate: **E3 and E6 documentation conditions are now fully satisfied; E7's five documentation gates (R2-002/003/004/005/007) are closed in this batch.** Remaining open: P1-008/DEC-011 (agent MFA floor — interim default in force) and the P2/P3 tail; production gates unchanged (Laravel Cloud VERIFY, B-1/B-2/B-4, DEC-003).


## 9. Convergence record (recheck 3, 2026-08-26)

Recheck 3 verified all ten R2 closures consistent and found **zero material contradictions** — only the R3 dangling-reference tail, closed in this batch (capability row `transaction_list`, event-registry additions, nine→ten wording, the live-hold runbook line, vendoring correction). Audit lineage: 6 P0-class → 1 P1 + ambiguities → 0 material. Final standing: **documentation is converged and safe to build from.** Open at convergence: P1-008/DEC-011 (decide before E4 grant seeding; interim default in force), the scheduled P2 tail (P2-003/005/007/011/013/014, CON-008/009/011/013 — land with their owning epics), 25 business decisions, and the production gates (Laravel Cloud VERIFY, B-1/B-2/B-4/B-14, `implementation/06`). Per the master prompt's first rule, no code exists; implementation starts only on explicit instruction.


## 10. Addendum — release 1.5.0 batch record (CHG-0005, 2026-08-26)

**Scope.** Twelve pre-authored documents integrated as accepted (`security/13`, `domains/24–28`, `backend/11`, `infrastructure/12`, `implementation/08`, `domains/23` 1.2.0, root `CHANGELOG.md`, `archive/LIBRARY-ADDENDA-1.5.0.md`); the addenda applied to their owners in §1–§9 order; items 10 (`domains/29`) and 11 (`api/02 §7–§12`) authored in the same release under the toggle framework; external projections regenerated; front-matter applied to every live file; `archive/docs-manifest.json` generated. The 1.1.0 `domains/23` is retained under `archive/` with a tombstone header (archive is excluded from docs-lint and the manifest — recorded here as the convention).

**Conflicts found while integrating (resolved in favor of the owner unless the package supersedes):** CONFLICT-001 — `domains/27 §6` cites limit key `player_withdrawal_cancels_per_day`, absent from the `domains/24 §3` catalog ⇒ key registered in the owner's player-side row (`domains/24` 1.1.0). GAP-001 — `domains/23` 1.2.0 and the addenda describe `emergency_controls` rows "gaining" scope columns, but no such table existed in `database/02` ⇒ table + history added to `database/02 §6` (owner was silent, not contradicting). CONFLICT-002 — `backend/05` restated the freeze-cause list while naming `domains/10` owner, and `domains/10 §8.1` had no registry ⇒ registry created in the owner; `backend/05` reduced to a citation. CONFLICT-003 — Flow 10's `§30.1` predicate covered `AGENT_ASSIGNED, PROCESSING` only while four consumers (`domains/27/25/23`, `domains/10 §12`) cancel from `PLAYER_BALANCE_HELD` ⇒ actor-path predicate row added to `backend/04` (latent since 1.2.0; addenda-directed). CONFLICT-004 — `domains/28 §3` pointer "to be authored" ⇒ PATCH (1.0.1) after `domains/29` landed. CONFLICT-005 — four permission sets said "register in `security/13 §7`" but were absent ⇒ `security/13` §4/§7 completed (1.1.0). Non-conflict notes: `api/09` `FEATURE_DISABLED` citation extended to `domains/28 §5`; `domains/26 §7` "until then the export is the artifact" left as-is (non-contradictory). Version scheme applied retroactively for front-matter: a document's `doc_version` equals the library release at which it last changed (reconstructed from the CHANGELOG lineage), then bumped per the class of this batch's edit; untouched documents carry `1.0.0` / `CHG-0000`.

**Mechanical checks (re-run on the 1.5.0 corpus; evidence commands in `/tools/checks.sh` of the batch session):**

| Check | Method (evidence) | Result |
|---|---|---|
| State strings | grep every `*_PENDING/HELD/CLAIMED/…` token library-wide vs `database/02` CHECK lists; residual non-state tokens (`PLAYER_CANCELLED` = revoke cause; audit-report quotes) whitelisted | PASS |
| Reasons / causes | `PLAYER_CANCELLED_SYSTEM`, `PROVIDER_HOLD_REVOKED_SYSTEM`, `HOLD_HORIZON_SYSTEM` present in `domains/11 §7` (+addenda); freeze-cause list stated in `domains/10 §8.1` and README §7 only (grep of the full list outside the owner: zero) | PASS |
| Ledger entry types | exactly ten, identical sets in `database/03`, `00-README §7`, `domains/26 §3`; zero non-canonical `*_DEBIT/*_CREDIT` tokens outside the vendored audit report | PASS |
| Error codes | every backticked code used ⊆ `api/09` catalog; `SOD_CONFLICT` registered (§3.3, informational) | PASS |
| Permission strings | every permission-like string ∈ Spec §5.4 ∪ `security/13 §7`; prose shorthand replaced by canonical strings in `security/03 §3`, `domains/03/04/12/14/15/16/20/21`, `frontend/03`, `api/03` (M-3 resolution completed at text level); shorthand now appears only in `security/13 §7`'s mapping table and §5 of this audit (record); residual: `domains/26 §7`'s generated-pattern placeholder `reports.<float_control>.export` (= registered `reports.float_control.export`) | PASS |
| Feature keys | every `toggle: … key <k>` pointer ∈ `domains/28 §3`; `feature_catalog` CHECK list (§7) identical to §3 (diff = ∅); every key has an owner document (`domains/29` now exists) | PASS |
| ODR labels | every `DEC-nnn` / `D-50.x` / `D-L*` citation resolves to a `98` row; topic check performed by reading each citing sentence against the row (DEC-016…023) | PASS |
| Errata | entries 6–13 present; the only MAJOR-class change in this batch is spec-additive (errata 12/13); no MAJOR bump on a spec-citing document without an entry | PASS |
| Anti-duplication | canonical lock-order phrase appears outside `backend/04` only in the vendored spec; no new document lists the withdrawal/deposit state sets, the permission catalog, or the capability set — each cites | PASS |
| Ownership | `00-README §3` carries one owner row for every new rule (12 rows: `security/13`, `domains/24–29`, `backend/11`, `infrastructure/12`, `implementation/08`, `api/02 §7–§8`, `domains/23` 1.2.0); `97` has rows M23–M32 (M31/M32 = items 10/11) | PASS |
| Front-matter / manifest | 155/155 live files carry schema-valid front-matter (OpenAPI as a `# ---` comment block); `doc_id` unique; `archive/docs-manifest.json` count = 155 = `00-README §9` count | PASS |
| External trace | every `docs-external` hunk maps to an owner change of this batch: OpenAPI ← `backend/11 §6`, `api/02 §7–§8`, `api/07 §7`, `domains/25 §3`, `domains/27 §7`; Integration Guide ← `api/02 §7.3`, `domains/27`, `domains/25`, `backend/11 §6`; Certification ← `api/02 §8.2`, `domains/25 §8`; Questionnaire ← `domains/19 §5` rows, `backend/11 §7`; Backoffice guide ← `domains/26/28/29/23/25`; Agent handbook ← `domains/29/27/23`, `domains/24 §9`; `docs-external/13` unchanged (per addenda) | PASS |

**Adversarial pass (items 10/11):** `domains/29 §11` (10 attacks) and `api/02 §10` (5 attacks) — every row lists ≥ 2 independent layers; catalog rows A22/A23 added to `security/05 §2` alongside A18–A21 from the package; races R35–R41 registered in `qa/06`. 0 open.

**Findings closed by this batch:** A5 (no document versioning — `implementation/08` + front-matter + manifest), "day boundary undefined" (`domains/24`), MR-018/CON-011/P2-006 (`backend/11`), P2-008/DEC-013 interim (`infrastructure/12`), the `implementation/06 §3` agent-scope test gap (`domains/23` 1.2.0), and the `domains/26`/`implementation/01 E14` closing-statement definition gap. Open after this release: DEC-016/017/019/020/021/022/023 (interim defaults in force), the earlier open items of §9, and the production gates. Verdict unchanged: **PASS (consistency)**.

**Post-verification corrections folded into 1.5.0 before publication** (independent verification of the integration, 2026-08-26): R4-001 — `currencies` and the five feature-toggle tables' DDL relocated from `backend/11 §3.1` / `domains/28 §7` into `database/02 §3.1/§5.15` (physical-schema ownership rule restored; semantics stay with their owners; `tenants.operating_currency` FK added); R4-002 — `ux_ffr_proof_digest` predicate narrowed to live/executed statuses so a REJECTED request no longer burns a legitimate proof forever; `rejection_resubmittable` added (`database/02 §5.16`, `domains/29 §4/§6`, `frontend/02 §6A`, `qa/05`); R4-003 — the readiness gate recorded here.

**Readiness gate (release 1.5.0):**

```text
RELEASE 1.5.0 INTEGRATION

Documents placed:        12 (9 byte-identical; 3 edited for cause: domains/24 1.1.0, security/13 1.1.0, domains/28 1.0.2)
Owners edited:           79 (+ R4 corrections: database/02, backend/11 1.0.1, domains/29, qa/05, frontend/02, 99)
Documents authored:      2 (domains/29; api/02 §7–§12) + 8 external regenerations
Conflicts found:         6 (CONFLICT-001…005, GAP-001 — all resolved in favor of owners unless package-superseded)
New decisions filed:     DEC-022, DEC-023 (interim defaults in force)
Errata entries:          8 (6–13)
Mechanical checks:       PASS (all rows of the table above)
Adversarial (items 10/11): 15 attacks, 15 with ≥2 layers, 0 open
Manifest:                archive/docs-manifest.json generated, count = 155

Safe to begin E2 template seeding:              YES
Safe to begin E3 with backend/11 + domains/26:  YES
Safe to begin E6/E7 with caps/toggles/cancel:   YES
Safe to begin E8 funding requests:              YES
Safe to begin E9/E14 feed + toggle UI:          YES
Safe to begin production deployment:            NO  (unchanged: B-1/B-2/B-4/B-14, Laravel Cloud VERIFY items, implementation/06)
```


## 11. Addendum — correction release 1.5.1 (CHG-0006, 2026-09-05)

An external contract review of the published 1.5.0 package (`lalapay-1.5.0-review.md`, vendored expectations treated as findings, independently verified against the corpus) surfaced four P1 and two P2 defects in the 1.5.0 additions. All six were confirmed real and are corrected in this release; each fix names its finding as `RV-00n`.

| RV | Sev | Defect (confirmed) | Correction |
|---|---|---|---|
| RV-001 | P1 | `finalized_at` is written from `now()` (transaction-**start** in PostgreSQL) and visible only at commit, so a statement marked closed at bare midnight could miss a row that commits seconds later with a pre-midnight timestamp — later regeneration would change the digest; open-window keyset readers could likewise skip late-committing rows | `domains/20 §2.9` rewritten: visibility horizon `G` (= enforced max financial-transaction age, DEC-024, interim 60 s) caps every feed/statement/projection read at `now()−G`; a day **closes at `local_midnight + G`**; the closed statement is generated **once** as a persisted artifact (header + ordered row ids + digest) and every read incl. every page serves the artifact; on-demand pre-closure fetches are `closed:false`. `api/02 §7–§8`, `database/01 §10`, `backend/05 §7`, `operations/03`, OpenAPI, Integration Guide; race R42; `qa/08` paused-commit fixture |
| RV-002 | P1 | the funding-request `payload_hash` binds `proof_digest` at submission, but 1.5.0 computed the digest during the (later) scan, over possibly re-encoded bytes — the hash could not bind what did not yet exist | `backend/09 §5` digest rule: digest computed **synchronously at upload-persist** over byte-stable bytes (transforms before persist; scan never rewrites; QUARANTINED instead), returned with the upload result; `domains/29 §3` seals the payload only with that digest; submit requires upload completion; scan gates review, not submission (`frontend/02 §6A`) |
| RV-003 | P1 | `APPROVED` (dual pending) had execution as its only exit — a blocked agent, an expired dual approval, or an unpayable amount left the request permanently stuck and `ux_ffr_one_open_per_agent_kind` blocked any replacement | `domains/29 §4`: `APPROVED → REJECTED \| WITHDRAWN \| UNDER_REVIEW` (dual-expiry return, scheduler) added; **every** exit CAS-settles the linked `dual_approval_requests` row in the same commit so a late second approval finds a non-PENDING row (`database/07 §5` note); races R43; `qa/04` pairs |
| RV-004 | P1 | `cap_day` sat immutably on the **request** row while consumption happens at assignment — a request created before midnight and assigned (or redirected) after it charged the wrong day, and one column could not hold two assignees' never-released counts on two days | `domains/24 §4.3/§5` (1.2.0): `cap_day` relocated to the **consumption rows** — `deposit_assignments`, each `withdrawal_assignments` row, `manual_deposits` — plus `delta_cap_day` on `deposit_customization_metadata` for the Flow-4 upward delta (checked against and attributed to the confirmation day); request-level columns removed; `database/02/04/05/10/11`, `backend/04`, `97` M23, README glossary, `operations/03`, `qa/05` |
| RV-005 | P2 | `rejection_resubmittable = false` was advisory — the uniqueness predicate excluded all REJECTED rows, so a "never again" proof was structurally reusable | enforceable blocklist: rejecting commit inserts `funding_proof_blocklist (tenant_id, proof_digest)`; submission and blocklisting rejection both take a per-`(tenant,digest)` advisory lock and the submission checks the blocklist in-transaction ⇒ `VALIDATION_FAILED` `fields.proof='PROOF_BLOCKED'`, tenant-wide; timing rejections stay reusable; race R44 (`domains/29 §6`, `database/02 §5.16`) |
| RV-006 | P2 | daily-statement `totals` differed between `api/02 §8` and the OpenAPI in names and meaning | one exact schema settled in the owner (`deposits: {count, confirmed_count, confirmed_amount, not_confirmed_count}`; `withdrawals: {count, confirmed_count, confirmed_amount, confirmed_provider_unfinalized_count, cancelled_count, failed_count}` with stated invariants and the exception-credit treatment); OpenAPI regenerated to it; shared fixture mandated in `qa/08` and embedded as the OpenAPI example |

Mechanical checks re-run on the corrected corpus: PASS (state strings, entry types 10/10/10, error codes, permission strings, feature-key parity, ODR labels — DEC-024 added as RESOLVED-technical, anti-duplication, ownership, front-matter/manifest at release 1.5.1, external trace). The 1.5.0 readiness gate stands with these corrections applied; findings 1–4 are the reason the gate is dated to this release for E6/E7 (caps), E8 (funding), and E9/E14 (feed) implementation acceptance.

## 12. Release 2.0.0 — integrated update and review (CHG-0007, 2026-09-06)

### 12.1 Scope and baseline

The user requested actual updates to the full documentation library for six selected topics, following review of the 1.5.1 package. The 155 baseline manifest entries were rehashed with zero mismatches. Existing engineering/external documents were reviewed across domain, financial, reporting, UI/operations and final independent review passes; current owners and affected consumers were updated together. The frozen specification, vendored historical audits and archive remain unchanged. Embedded historical editing prompts were treated as source material, not instructions to execute application changes.

The live release contains 160 files: 138 engineering documents, 18 external documents, 3 exact JSON contract fixtures and the root CHANGELOG. Root docs-manifest.json is authoritative. Archived manifest copies describe earlier releases only. Packaging companions are identified separately and included in the package-wide hash inventory.

### 12.2 Resolved findings and implemented document scope

| Finding | Resolution and principal owners |
|---|---|
| Elapsed G was asserted as a whole-transaction bound | Shared writer/exclusive closer admission, drain, fresh primary capture and durable safe_through; bootstrap/failover and bypass writers covered. G is only a liveness budget. domains20/database01/backend04 |
| Row-ID artifacts could change when projected values changed | Store full canonical header/rows/totals/bytes; no live re-serialization under old revision; provider_reversal_status explicitly excluded. api02/database02 |
| Boolean closed had no reliable lifecycle or correction | OPEN/CLOSING/FINAL, failure remains CLOSING, pinned revision pages, versioned replacement and commit-ordered durable notices; effective historical timezone. domains20/api02 |
| Daily caps conflated creation, assignment and execution | Per-limit event/basis table; immutable assignment/delta/manual/player/staff evidence; cross-midnight and refused-increase examples. DRAFT manual deposits reserve no cap or external reference; transfer cap records retain historical window. domains24/database02 |
| Totals names and amount bases diverged | One v2 schema and three shared exact fixtures, including five×2,000 and a proven zero day; finality-day versus creation-day stated. api02/OpenAPI/qa08 |
| Unrecoverable obligations lacked a controlled close | Full dual-approved write-off, explicit loss policy, immutable obligation history, no float posting and no auto-unblock; recovery/write-off races and full later evidence receipts. domains30/domains06 |
| Recoverable debt could wait indefinitely after commitments released | Explicit permissioned Flow23 evaluation, permanently deduplicated result receipt, no synthetic credit. backend04/api05/database02 |
| Direct parent-child transfer lacked one atomic contract | Optional Flow25, twelve-entry catalog, ascending account locks, equal paired entries, permanent FT references, recipient Flow23 evaluation, full linked correction and no generic leg reversal. domains31/backend04/database03 |
| New UI/actions lacked consistent access and failure rules | Permissions/templates, subject and approval state alignment, current-policy recheck, privacy-safe parent preview, receipt dispute annotations, error/empty/stale/permission-lost pages and runbooks. security03/13, api04/05, frontend02/03 |
| SaaS commercial dashboard mixed absent data with zero | Extend existing page; production-integration scope and missing-history availability; source-defined operational metrics; commercial values NOT_CONFIGURED until pricing/billing sources exist. domains20/api03/frontend04/business96 |
| Older consumer text contradicted corrected owners | Replace stale replica-only closing, current-timezone backfill, G-only proof, proof-rewrite/outage, approval-state and lifecycle sweep claims in place. Explicit errata retains the prior documented lifecycle interpretation rather than silently changing it. |

Changes are traced through matrix97 M33–M41, decisions DEC025–027, and errata14–21. The common report admission rule applies to every listed financial writer, including transfer, debt resolution, recovery, backfill and administrative paths. No new cash-out settlement-tracking feature was added.

### 12.3 Verification evidence and limits

Document checks performed in this editing session: baseline SHA256 verification; complete live-file inventory and changed-file comparison; owner/consumer cross-review; ledger catalog/feature-key consistency checks; section/cross-reference checks for the updated contracts; metadata/version/manifest verification; and final ZIP content/hash verification. The package's verification companion records the actual final results.

The reporting review on 2026-09-05 parsed the OpenAPI, resolved its internal references, validated all three fixture responses with JSON Schema, recomputed their totals with exact decimal arithmetic and their RFC8785 SHA256 digests, compared them with the embedded OpenAPI examples, and rejected a malformed FINAL response with null totals. Those wire examples and schema body remain unchanged by release metadata packaging. Final packaging independently rechecks fixture counts, amounts, digest bytes and archive copies using the final files. The earlier full-schema validation is recorded as earlier evidence, not described as a newly rerun application test.

No application source, database migration, PostgreSQL concurrency test, provider/bank integration test, browser E2E test, load test or production deployment was executed. SQL blocks are physical-design specifications, not certified runnable migrations. Scenario lists in qa/ are required implementation tests, not green test results. Independent agent review does not satisfy named human architecture/security/business sign-off by itself.

### 12.4 Readiness

Documentation authoring and packaging for the six requested topics are complete. Implementation can use these linked contracts with the library/version pins in the CHANGELOG. Production remains gated by implementation06–08, the platform verification register and actual provider certification. Before enablement: prove all-writer admission and restore/capture behavior; implement and run money/race/isolation tests; approve debt loss/recovery policy; configure explicit transfer limits, grants and any risk exception; and supply approved commercial sources before displaying commercial values. Partial debt collection and receipt-replacement resolution remain disabled pending explicit policy. No fee, loss bearer or unlimited transfer allowance was silently selected.

## 13. Release 2.1 independent-review follow-up (CHG-0008)

**Scope.** Review findings RW-001–RW-005 from the user-supplied independent review were checked against the supplied 2.0.0 package. RW-001 is resolved by complete bounded scopes and availability/size/cancellation qualification rather than timestamp-only deltas. RW-002 aligns the manifest owner with the root already identified by START-HERE and this audit. RW-003 preserves the four historical infrastructure versions with an explicit historical annotation; no original author rationale is invented. RW-004 adds a repeatable verifier and negative regression suite. RW-005 adds contextual vocabulary checks without renaming legitimate withdrawal or case states.

**Source evidence.** The current authoring run rehashed all 160 entries of the supplied 2.0.0 manifest and checked those same bytes against the supplied ZIP. The original 1.5.1 complete package was not supplied to this run; its prior full-tree comparison is not re-certified here. For RW-003 alone, reconstruction of each of the four prior headers with its unchanged current body matches the exact archived 1.5.1 full-file hash (4/4). This confirms metadata-only version/status/date/reference changes, while the original rationale remains unknown. The archived 1.5.1 manifest and frozen historical files are retained byte-for-byte.

**Verification record.** VERIFICATION-RESULTS.json names the actual focused checks, regression results, interpreter/dependencies and remaining limits. scripts/verify_documentation.py reads the canonical root manifest, validates fixture schemas, independently derives row totals and RFC8785 digests, and checks linked approval vocabulary. It does not implement every historical docs-lint obligation or prove executable migrations, gate cancellation, load capacity, financial concurrency, provider certification or browser/security behavior.

**Review and enablement.** Automated document review is recorded as such. Proposed infrastructure/12 §11 timing defaults and required per-tier sizing remain to be implemented, measured and signed off for a deployment. No human architecture/security/business approval, corrected application, enabled transfer/write-off policy or production release is asserted. Reconciliation keeps v2, checkout/callbacks keep v1, the 25 financial flows and 12 ledger types remain unchanged.

**Additional verifier finding.** Twenty-three pre-existing metadata/body classification mismatches were corrected to match the body authority already present. Twenty-one otherwise unchanged documents carry explained PATCH metadata updates; operations/03 and qa/11 include their corrections in this batch's substantive changes. The negative regression suite retains the unexplained-metadata-bump rejection.


## 14. Candidate3.0.0 audit boundary (CHG-0009)

NOT ADOPTED. This append retains all historical audit text and PASS entries without reusing them as current evidence. security/09 §§1–2/7–13 adds the exact DB-credential/TLS-key inventory and bounded custody contract; database/01 §12 consumes it; 97 §9 maps it. The root RELEASE-REVIEW.md, VERIFICATION-RESULTS.json and accompanying immutable verification report identify actual candidate checks against supplied2.1.0 bytes. Passing documentary checks is not qualified security approval or fixture execution. All FX01–12 runtime scenarios, qualified architecture/security/DB-owner decisions and SUP-G004-A/B/C are pending; no credentials/keys issued. No 2.0.0 or full historical1.5.1 comparison is claimed by this batch. This release's focused mechanical review checks the changed text and unchanged governing catalogs; it does not claim a new full natural-language audit of every old document.


### CHG-0009 candidate revision r2 — S1B-SRC-011-F01

The first immutable candidate remains retained as REQ-011 / ZIP d3d08de09f96996dbd72a709dff4afd078774e2e4dbb354b72e85d13b21f568d. Its connection-time SO_PEERCRED description could not satisfy its own transferred-descriptor denial requirement. security/09 §9 now specifies one bounded SOCK_SEQPACKET request, SO_PASSCRED/SCM_CREDENTIALS sender authentication on every recvmsg, ancillary/truncation rejection, launch-bound live identity/capability checks and separate FD-export/response-custody restrictions. FX02 and the contract/model faults match those obligations. This is an unadopted design repair, not an implemented bypass or a runtime PASS. S1B-SRC-011-F01 is FIXED_PENDING_AGENT_RETEST. Source/library candidate versions remain3.0.0/security2.0.0 within the same unreleased CHG-0009; comparison is still against actual2.1.0, with all six substantive changed bodies. No qualified approval, source adoption or material issuance follows.


### Candidate r2 encrypted-store correction — SUP-010 / S1B-SRC-011-Q01

No volatile-store exemption from Spec37.3 is inferred. security/09 now proposes authenticated encrypted child objects and a separately registered broker-only root encryption-key class, direct AES-256-GCM rather than an invented wrapping hierarchy. §§9.1–9.2 define bounded exact frame/AAD/reference/run/version/deadline binding, serialized non-reused nonce reservation, no-export root bootstrap/audit without recursion, limited plaintext use and verified object/root cleanup. FX13 and static metadata fault cases extend the pending qualification contract. This is additional proposed normative scope within the same unreleased MAJOR CHG-0009, not material issuance, KMS/host-compromise parity or qualified conformance. The first unencrypted candidate/REQ011 remains retained unchanged; its rationale is superseded for authoring. Current3.0.0 r2 and security09 2.0.0 remain NOT ADOPTED; all G004 phases and qualified decisions remain OPEN/PENDING.


Candidate r3 CHG-0009 clarification: security/09 §9.3 repairs S1B-SRC-014-F01 with repeat resolution on one persistent broker channel and disjoint native lease launch profiles. The earlier single-use socket design was incompatible with provisioning/reconnect and remains preserved in candidate r2. This is an unreleased candidate correction; actual qualification and source adoption remain pending.
