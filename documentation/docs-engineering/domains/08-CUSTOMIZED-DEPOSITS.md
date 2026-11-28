---
doc_id: domains/08
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# DOMAINS 08 — CUSTOMIZED DEPOSITS
## Confirming a different amount than requested: downward and upward semantics

**Classification:** NORMATIVE. Normative owner of customization business rules, metadata semantics, KPI/reporting treatment, and the customization fraud-signal set. Mechanics: `backend/04` Flows 3–4. Parent lifecycle: `domains/07`. Metadata table: `database/02 §6` (`deposit_customization_metadata`).
**Source requirements:** Spec §13 (all), §33.1, §39.9, §46.4 (hold/debit equality), §49.10, §22.2 (customization signals).

---

## 1. Purpose

Handle the cash reality that players hand agents amounts different from what they requested — without amount edits, without redirects, without a second request, and without ever crediting more than committed float covers.

## 2. Scope / Non-goals

In scope: eligibility, the three confirmation outcomes, metadata, float deltas, limits interaction, KPI/report treatment, abuse detection. Not in scope: the confirmation transaction phases (Flows 2–4), agent UI layout (`frontend/02`), signal computation internals (`domains/15`).

## 3. Definitions

- **R**: requested amount (immutable). **C**: confirmed amount (agent-entered).
- **Customization type**: `NONE (C=R) | DOWNWARD (0<C<R) | UPWARD (C>R)` — an attribute of CONFIRMED, never a distinct state (Spec §33.1).
- **Metadata**: immutable record `{type, requested, confirmed, difference, pct}` written at confirmation commit.

## 4. Rules (normative)

1. Only the assigned agent (or dual-controlled staff on-behalf, `domains/07 §7`) may confirm a different amount; the same CAS/actor guards as exact confirmation apply.
2. **The provider is credited C** — exactly what the agent verified received. Never R when C≠R.
3. **Hold equals C** (invariant: player credit amount = converted hold amount = ledger debit amount; Spec §46.4 family). Downward: exposure R splits into hold C + released delta (R−C), one commit (Flow 3). Upward: additional delta (C−R) passes an **atomic AVAILABLE re-check under the account lock**; on failure the confirmation is blocked **before any provider call** and the deposit remains PAYMENT_SUBMITTED and fully actionable — retry after float or authorized policy changes; exact, downward, or PNF actions remain available only when their description matches the verified cash facts (Flow 4; Spec §13.1, §39.9).
4. `C > 0`. `C = 0` is not a customization — that is PNF (no money) or a rejected input. Upper bound: C must respect method/tenant max-amount limits and per-agent transaction limits evaluated at confirmation time; tenant policy may additionally cap upward deviation percentage (config hook; default unlimited within limits).
5. Metadata is written in the same commit as the hold swap and is append-only; reports and fraud read metadata, never recompute from R/C columns alone (single source for `pct`).
6. Customization never alters the external-reference registry entry (the submission reference already recorded), the snapshot, or the assignment.

## 5. Player experience

The player sees the confirmed credited amount and, where C≠R, a clear "requested R / credited C" presentation in the iframe terminal screen (copy in `frontend/05`). No approval step exists — the agent's cash observation is authoritative for what was received; disputes are staff-mediated support flows (V1 locked posture, Spec §41).

## 6. Limits & eligibility interactions

- Downward C below method minimum: **permitted** — the money already arrived; minimums gate *request creation*, not confirmation of received cash. Flagged in metadata for reporting (below-minimum count is a tenant hygiene metric). This is this document's fixed interpretation of an unstated case, chosen so real money is never unconfirmable; if the owner prefers rejection-to-PNF, it is a one-line policy switch.
- Upward C above method/tenant/agent maximums: **rejected** at validation (before float check) — maxima exist for risk and must bind confirmations; the request remains PAYMENT_SUBMITTED with its existing exposure and no new hold, delta consumption or provider intent. Staff must resolve the verified received amount under authorized policy and evidence. Never enter a false exact/downward amount, claim PNF despite received cash, or split the same payment into a manual deposit merely to evade a cap. Any independently justified manual recovery still obeys its reference-dedup and policy rules.
- Counter bases come from `domains/24 §5–§5.2`: player request caps use creation; agent daily assignment caps initially consume R on assignment day; upward C−R consumes on confirmation day; downward R−C releases on the original assignment day; daily assignment counts stay consumed. On-behalf caps use full C on execution day. A refused upward change consumes no extra delta. Example: 2,000 Monday → 2,500 Tuesday keeps 2,000 Monday and adds only 500 Tuesday; 400 Tuesday headroom refuses the change without moving money.

## 7. Fraud surface (signal set owned here; computation in `domains/15`)

Per Spec §13.2/§22.2: customization rate per agent vs tenant baseline; average |pct| and signed skew (systematic upward vs downward); repeated player↔agent customization pairs; upward customizations adjacent to float top-ups (possible balance-parking); downward clusters on specific methods (possible skimming narrative); customization immediately preceding withdrawal activity of the same player (circular-flow input, Spec §22.2). Signals flag for review; they never auto-reverse a confirmation.

## 8. Reporting & KPI treatment (normative)

- Deposit KPIs count customized deposits as CONFIRMED with amount **C**; conversion funnels use request counts with R for demand analytics — reports must label which amount basis they use (report catalog, `domains/20`).
- Customization rate/type/pct distributions are first-class report dimensions (metadata-driven).
- Ranking: customized confirmations count as completions; abnormal customization *patterns* enter ranking only via reviewed fraud cases (`domains/14`), never as automatic penalties (Spec §13.2 — customization is legitimate cash behavior).

## 9. Authorization / Errors / Concurrency

Identical envelope to exact confirmation (`domains/07 §9–11`): assignee binding, CAS `PAYMENT_SUBMITTED`, `INSUFFICIENT_AVAILABLE_FLOAT` (upward), `INVALID_STATE_TRANSITION`, limit-validation errors; races arbitrated by the same CAS + account lock (exact-vs-upward double confirm is a named `qa/06` race — exactly one financial effect).

## 10. Audit & observability

Metadata + audit in-commit; metrics: customization counts by type, pct histograms, upward-block rate (`INSUFFICIENT_AVAILABLE_FLOAT` on confirm), below-minimum downward count; alert hooks on tenant-configured anomaly thresholds (fraud pipeline).

## 11. Edge cases

Agent enters C=R via the customized path ⇒ recorded as NONE (normalize at validation; type derives from comparison, not button). Two-step cash (player tops up mid-window) ⇒ single confirmation of the total observed; references already bound. Upward block followed by float top-up ⇒ retry succeeds; ProviderOperation intent is created only on the successful attempt (no orphan intents from blocked validations — Flow 4 ordering). Staff on-behalf customized ⇒ dual control + evidence per `domains/07 §7`.

## 12. Tests

`qa/04`: outcome matrix {exact, down, up} × {float sufficient, insufficient} × {actor: agent, staff-on-behalf}. `qa/05`: hold=C=credit=debit equality property; metadata-immutability; released-delta accounting (`exposure.amount = hold.amount + released_amount`, `database/03 §5.5`). `qa/06`: exact-vs-upward race; upward vs admin-deduction race. Report basis labeling checks (`domains/20` acceptance).

## 13. Acceptance criteria

Flows 3–4 bound; §4 rules each tested; upward failure provably provider-call-free (assert no ProviderOperation row on block); §8 report treatments implemented and labeled; §7 signals emitting in staging fixtures.

## 14. Open decisions

Below-minimum downward posture (§6 — interpretation flagged); upward deviation-percentage cap default (config hook, tenant-decidable, no ODR needed unless the owner wants a SaaS default).

## 15. Dependencies / implementation notes

Flows 3–4; `domains/07`; `database/02–03`; `domains/15`; `domains/20`. Implementation: one confirmation endpoint with `confirmed_amount` optional (absent ⇒ exact); type derivation server-side; UI must display the derived consequence ("credits C, releases/holds delta") before submission (`frontend/02`).
