# Source guide — domains/08

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md](../baseline-2.1.0/docs-engineering/domains/08-CUSTOMIZED-DEPOSITS.md). SHA-256: `807bc566b18632d52bef9eb1b38c0376ad61f58d54f6667124e1caf51dc3dffe`.

Primary planning allocation: [E6](../../engineering/E06/README.md). Consuming work packages: [E6.05](../../engineering/E06/E6.05/README.md), [E9.03](../../engineering/E09/E9.03/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [U6.01](../../ui/U06/U6.01/README.md), [U6.02](../../ui/U06/U6.02/README.md), [U6.03](../../ui/U06/U6.03/README.md), [U6.04](../../ui/U06/U6.04/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U14.02](../../ui/U14/U14.02/README.md), [U18.03](../../ui/U18/U18.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC046-S001: Document preamble and metadata](#src046-s001)
- [SRC046-S002: DOMAINS 08 — CUSTOMIZED DEPOSITS](#src046-s002)
- [SRC046-S003: Confirming a different amount than requested: downward and upward semantics](#src046-s003)
- [SRC046-S004: 1. Purpose](#src046-s004)
- [SRC046-S005: 2. Scope / Non-goals](#src046-s005)
- [SRC046-S006: 3. Definitions](#src046-s006)
- [SRC046-S007: 4. Rules (normative)](#src046-s007)
- [SRC046-S008: 5. Player experience](#src046-s008)
- [SRC046-S009: 6. Limits & eligibility interactions](#src046-s009)
- [SRC046-S010: 7. Fraud surface (signal set owned here; computation in `domains/15`)](#src046-s010)
- [SRC046-S011: 8. Reporting & KPI treatment (normative)](#src046-s011)
- [SRC046-S012: 9. Authorization / Errors / Concurrency](#src046-s012)
- [SRC046-S013: 10. Audit & observability](#src046-s013)
- [SRC046-S014: 11. Edge cases](#src046-s014)
- [SRC046-S015: 12. Tests](#src046-s015)
- [SRC046-S016: 13. Acceptance criteria](#src046-s016)
- [SRC046-S017: 14. Open decisions](#src046-s017)
- [SRC046-S018: 15. Dependencies / implementation notes](#src046-s018)

<a id="src046-s001"></a>

## SRC046-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/08
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src046-s002"></a>

## SRC046-S002 — DOMAINS 08 — CUSTOMIZED DEPOSITS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 08 — CUSTOMIZED DEPOSITS

---

<a id="src046-s003"></a>

## SRC046-S003 — Confirming a different amount than requested: downward and upward semantics

Original source lines 11–17. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Confirming a different amount than requested: downward and upward semantics

**Classification:** NORMATIVE. Normative owner of customization business rules, metadata semantics, KPI/reporting treatment, and the customization fraud-signal set. Mechanics: `backend/04` Flows 3–4. Parent lifecycle: `domains/07`. Metadata table: `database/02 §6` (`deposit_customization_metadata`).
**Source requirements:** Spec §13 (all), §33.1, §39.9, §46.4 (hold/debit equality), §49.10, §22.2 (customization signals).

---


---

<a id="src046-s004"></a>

## SRC046-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Handle the cash reality that players hand agents amounts different from what they requested — without amount edits, without redirects, without a second request, and without ever crediting more than committed float covers.


---

<a id="src046-s005"></a>

## SRC046-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: eligibility, the three confirmation outcomes, metadata, float deltas, limits interaction, KPI/report treatment, abuse detection. Not in scope: the confirmation transaction phases (Flows 2–4), agent UI layout (`frontend/02`), signal computation internals (`domains/15`).


---

<a id="src046-s006"></a>

## SRC046-S006 — 3. Definitions

Original source lines 26–31. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions

- **R**: requested amount (immutable). **C**: confirmed amount (agent-entered).
- **Customization type**: `NONE (C=R) | DOWNWARD (0<C<R) | UPWARD (C>R)` — an attribute of CONFIRMED, never a distinct state (Spec §33.1).
- **Metadata**: immutable record `{type, requested, confirmed, difference, pct}` written at confirmation commit.


---

<a id="src046-s007"></a>

## SRC046-S007 — 4. Rules (normative)

Original source lines 32–40. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Rules (normative)

1. Only the assigned agent (or dual-controlled staff on-behalf, `domains/07 §7`) may confirm a different amount; the same CAS/actor guards as exact confirmation apply.
2. **The provider is credited C** — exactly what the agent verified received. Never R when C≠R.
3. **Hold equals C** (invariant: player credit amount = converted hold amount = ledger debit amount; Spec §46.4 family). Downward: exposure R splits into hold C + released delta (R−C), one commit (Flow 3). Upward: additional delta (C−R) passes an **atomic AVAILABLE re-check under the account lock**; on failure the confirmation is blocked **before any provider call** and the deposit remains PAYMENT_SUBMITTED and fully actionable — retry after float or authorized policy changes; exact, downward, or PNF actions remain available only when their description matches the verified cash facts (Flow 4; Spec §13.1, §39.9).
4. `C > 0`. `C = 0` is not a customization — that is PNF (no money) or a rejected input. Upper bound: C must respect method/tenant max-amount limits and per-agent transaction limits evaluated at confirmation time; tenant policy may additionally cap upward deviation percentage (config hook; default unlimited within limits).
5. Metadata is written in the same commit as the hold swap and is append-only; reports and fraud read metadata, never recompute from R/C columns alone (single source for `pct`).
6. Customization never alters the external-reference registry entry (the submission reference already recorded), the snapshot, or the assignment.


---

<a id="src046-s008"></a>

## SRC046-S008 — 5. Player experience

Original source lines 41–44. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Player experience

The player sees the confirmed credited amount and, where C≠R, a clear "requested R / credited C" presentation in the iframe terminal screen (copy in `frontend/05`). No approval step exists — the agent's cash observation is authoritative for what was received; disputes are staff-mediated support flows (V1 locked posture, Spec §41).


---

<a id="src046-s009"></a>

## SRC046-S009 — 6. Limits & eligibility interactions

Original source lines 45–50. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Limits & eligibility interactions

- Downward C below method minimum: **permitted** — the money already arrived; minimums gate *request creation*, not confirmation of received cash. Flagged in metadata for reporting (below-minimum count is a tenant hygiene metric). This is this document's fixed interpretation of an unstated case, chosen so real money is never unconfirmable; if the owner prefers rejection-to-PNF, it is a one-line policy switch.
- Upward C above method/tenant/agent maximums: **rejected** at validation (before float check) — maxima exist for risk and must bind confirmations; the request remains PAYMENT_SUBMITTED with its existing exposure and no new hold, delta consumption or provider intent. Staff must resolve the verified received amount under authorized policy and evidence. Never enter a false exact/downward amount, claim PNF despite received cash, or split the same payment into a manual deposit merely to evade a cap. Any independently justified manual recovery still obeys its reference-dedup and policy rules.
- Counter bases come from `domains/24 §5–§5.2`: player request caps use creation; agent daily assignment caps initially consume R on assignment day; upward C−R consumes on confirmation day; downward R−C releases on the original assignment day; daily assignment counts stay consumed. On-behalf caps use full C on execution day. A refused upward change consumes no extra delta. Example: 2,000 Monday → 2,500 Tuesday keeps 2,000 Monday and adds only 500 Tuesday; 400 Tuesday headroom refuses the change without moving money.


---

<a id="src046-s010"></a>

## SRC046-S010 — 7. Fraud surface (signal set owned here; computation in `domains/15`)

Original source lines 51–54. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Fraud surface (signal set owned here; computation in `domains/15`)

Per Spec §13.2/§22.2: customization rate per agent vs tenant baseline; average |pct| and signed skew (systematic upward vs downward); repeated player↔agent customization pairs; upward customizations adjacent to float top-ups (possible balance-parking); downward clusters on specific methods (possible skimming narrative); customization immediately preceding withdrawal activity of the same player (circular-flow input, Spec §22.2). Signals flag for review; they never auto-reverse a confirmation.


---

<a id="src046-s011"></a>

## SRC046-S011 — 8. Reporting & KPI treatment (normative)

Original source lines 55–60. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Reporting & KPI treatment (normative)

- Deposit KPIs count customized deposits as CONFIRMED with amount **C**; conversion funnels use request counts with R for demand analytics — reports must label which amount basis they use (report catalog, `domains/20`).
- Customization rate/type/pct distributions are first-class report dimensions (metadata-driven).
- Ranking: customized confirmations count as completions; abnormal customization *patterns* enter ranking only via reviewed fraud cases (`domains/14`), never as automatic penalties (Spec §13.2 — customization is legitimate cash behavior).


---

<a id="src046-s012"></a>

## SRC046-S012 — 9. Authorization / Errors / Concurrency

Original source lines 61–64. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Authorization / Errors / Concurrency

Identical envelope to exact confirmation (`domains/07 §9–11`): assignee binding, CAS `PAYMENT_SUBMITTED`, `INSUFFICIENT_AVAILABLE_FLOAT` (upward), `INVALID_STATE_TRANSITION`, limit-validation errors; races arbitrated by the same CAS + account lock (exact-vs-upward double confirm is a named `qa/06` race — exactly one financial effect).


---

<a id="src046-s013"></a>

## SRC046-S013 — 10. Audit & observability

Original source lines 65–68. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Audit & observability

Metadata + audit in-commit; metrics: customization counts by type, pct histograms, upward-block rate (`INSUFFICIENT_AVAILABLE_FLOAT` on confirm), below-minimum downward count; alert hooks on tenant-configured anomaly thresholds (fraud pipeline).


---

<a id="src046-s014"></a>

## SRC046-S014 — 11. Edge cases

Original source lines 69–72. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Edge cases

Agent enters C=R via the customized path ⇒ recorded as NONE (normalize at validation; type derives from comparison, not button). Two-step cash (player tops up mid-window) ⇒ single confirmation of the total observed; references already bound. Upward block followed by float top-up ⇒ retry succeeds; ProviderOperation intent is created only on the successful attempt (no orphan intents from blocked validations — Flow 4 ordering). Staff on-behalf customized ⇒ dual control + evidence per `domains/07 §7`.


---

<a id="src046-s015"></a>

## SRC046-S015 — 12. Tests

Original source lines 73–76. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests

`qa/04`: outcome matrix {exact, down, up} × {float sufficient, insufficient} × {actor: agent, staff-on-behalf}. `qa/05`: hold=C=credit=debit equality property; metadata-immutability; released-delta accounting (`exposure.amount = hold.amount + released_amount`, `database/03 §5.5`). `qa/06`: exact-vs-upward race; upward vs admin-deduction race. Report basis labeling checks (`domains/20` acceptance).


---

<a id="src046-s016"></a>

## SRC046-S016 — 13. Acceptance criteria

Original source lines 77–80. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Acceptance criteria

Flows 3–4 bound; §4 rules each tested; upward failure provably provider-call-free (assert no ProviderOperation row on block); §8 report treatments implemented and labeled; §7 signals emitting in staging fixtures.


---

<a id="src046-s017"></a>

## SRC046-S017 — 14. Open decisions

Original source lines 81–84. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Open decisions

Below-minimum downward posture (§6 — interpretation flagged); upward deviation-percentage cap default (config hook, tenant-decidable, no ODR needed unless the owner wants a SaaS default).


---

<a id="src046-s018"></a>

## SRC046-S018 — 15. Dependencies / implementation notes

Original source lines 85–87. Mapping: document-level fallback. Review queue: E6.05, E9.03, E13.01, U6.01, U6.02, U6.03, U6.04, U6.05, U9.04, U14.02, U18.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Dependencies / implementation notes

Flows 3–4; `domains/07`; `database/02–03`; `domains/15`; `domains/20`. Implementation: one confirmation endpoint with `confirmed_amount` optional (absent ⇒ exact); type derivation server-side; UI must display the derived consequence ("credits C, releases/holds delta") before submission (`frontend/02`).
