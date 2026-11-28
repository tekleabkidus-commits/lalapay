# Source guide — domains/14

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/14-RANKING.md](../baseline-2.1.0/docs-engineering/domains/14-RANKING.md). SHA-256: `d3b43581a999d92c7ffc4eef7d8763fbf35d59fe68c673d920ed46f697662ee6`.

Primary planning allocation: [E12](../../engineering/E12/README.md). Consuming work packages: [E10.04](../../engineering/E10/E10.04/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E12.02](../../engineering/E12/E12.02/README.md), [E12.03](../../engineering/E12/E12.03/README.md), [E12.04](../../engineering/E12/E12.04/README.md), [E12.05](../../engineering/E12/E12.05/README.md), [E12.06](../../engineering/E12/E12.06/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [U12.01](../../ui/U12/U12.01/README.md), [U12.02](../../ui/U12/U12.02/README.md), [U12.03](../../ui/U12/U12.03/README.md), [U12.04](../../ui/U12/U12.04/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U14.03](../../ui/U14/U14.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC052-S001: Document preamble and metadata](#src052-s001)
- [SRC052-S002: DOMAINS 14 — RANKING](#src052-s002)
- [SRC052-S003: Agent performance scoring: published ranks, live routing weight, confidence, overrides, and input integrity](#src052-s003)
- [SRC052-S004: 1. Purpose](#src052-s004)
- [SRC052-S005: 2. The two outputs (normative distinction)](#src052-s005)
- [SRC052-S006: 3. Input rules (normative — the integrity core)](#src052-s006)
- [SRC052-S007: 4. Score structure (configurable architecture)](#src052-s007)
- [SRC052-S008: 5. Confidence & probation](#src052-s008)
- [SRC052-S009: 6. Live weight composition](#src052-s009)
- [SRC052-S010: 7. Runs: schedule, timezone, run_now](#src052-s010)
- [SRC052-S011: 8. Overrides (governance)](#src052-s011)
- [SRC052-S012: 9. Authorization / Errors](#src052-s012)
- [SRC052-S013: 10. Observability](#src052-s013)
- [SRC052-S014: 11. Edge cases](#src052-s014)
- [SRC052-S015: 12. Tests / acceptance criteria](#src052-s015)
- [SRC052-S016: 13. Open decisions](#src052-s016)
- [SRC052-S017: 14. Dependencies / implementation notes](#src052-s017)

<a id="src052-s001"></a>

## SRC052-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/14
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src052-s002"></a>

## SRC052-S002 — DOMAINS 14 — RANKING

Original source lines 10–10. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 14 — RANKING

---

<a id="src052-s003"></a>

## SRC052-S003 — Agent performance scoring: published ranks, live routing weight, confidence, overrides, and input integrity

Original source lines 11–17. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Agent performance scoring: published ranks, live routing weight, confidence, overrides, and input integrity

**Classification:** NORMATIVE. Normative owner of: ranking input rules (what may and may not feed scores), the published-rank vs live-weight distinction, confidence/probation policy, run scheduling, and override governance. Formulas are **configurable architecture** — this document fixes structure and inputs, not magic constants (master prompt §28). Tables: `database/02 §6` (`agent_ranking_snapshots/overrides`). Reason snapshots: `domains/11 §8`.
**Source requirements:** Spec §18 (all), §16.12, §16.17.11, §16.21, §13.2, §15.5, §12.13; Spec §49.29.

---


---

<a id="src052-s004"></a>

## SRC052-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Rank agents on evidence that is immutable, attributable, and gaming-resistant — publishing periodic official ranks for humans while feeding routing a continuously adjusted live weight — without ever rewriting history to punish suspicion.


---

<a id="src052-s005"></a>

## SRC052-S005 — 2. The two outputs (normative distinction)

Original source lines 22–33. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. The two outputs (normative distinction)

```text
PUBLISHED RANK   periodic, official, human-visible (portal/backoffice); computed
                 by scheduled runs; immutable snapshots per period; override-able
                 with governance.
LIVE ROUTING WEIGHT  continuous operational input to selection (domains/12 §5):
                 published rank adjusted by confidence, probation, availability
                 factors, and reversible fraud-case damping. Never displayed as
                 an official rank; never persisted as history beyond telemetry.
```


---

<a id="src052-s006"></a>

## SRC052-S006 — 3. Input rules (normative — the integrity core)

Original source lines 34–44. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Input rules (normative — the integrity core)

1. **Withdrawal classification reads `withdrawal_reason_snapshots` only** (Spec §16.17.11); `performance_impact` at use-time governs; player/external categories never penalize (Spec §16.12).
2. **Deposit inputs enumerate routed sources only** — manual deposits structurally excluded (`domains/09 §8`). Parent transfers and corrections, debt write-offs and later external recoveries (`domains/30–31`) are also excluded from payment completion, player volume, speed and rank inputs. Moving 5,000 birr between two agents creates no player transaction or completed-work credit; S24/S25 signals require the same reviewed-case rules before any permitted risk consequence.
3. **Staff-resolved transactions** (`resolved_on_behalf`, `resolved_by_staff`) excluded from agent response-time metrics (`domains/07 §7`); completion still counts where the agent's work completed.
4. **Fraud exclusions:** transactions inside *confirmed* fraud cases are excluded prospectively from the next run's window; **no historical run is recomputed** (published snapshots immutable) — corrections surface as annotations, not rewrites.
5. **Cherry-picking input:** only *reviewed-and-confirmed* cases (`domains/11 §9.6`) may enter as an explicit separate score component; raw anomaly signals never auto-penalize.
6. **Unique-player weighting:** volume components weight distinct players over repeat pairs (farming resistance); repeated-pair concentration is simultaneously a fraud signal (`domains/15`).
7. **Sample-size floors:** components below minimum n contribute at reduced confidence (§5), never fabricate precision.
8. Freeze/redirect attribution anchors per `domains/10 §9.5`.


---

<a id="src052-s007"></a>

## SRC052-S007 — 4. Score structure (configurable architecture)

Original source lines 45–48. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Score structure (configurable architecture)

Per domain (DEPOSIT, WITHDRAWAL), per period: weighted components — completion rate, response/processing speed percentiles, volume (unique-player-weighted), negative events (AGENT_CAUSED snapshot impacts, SLA breaches), and the §3.5 reviewed-case component. Weights, windows, percentile definitions, and floors are tenant config (SaaS defaults) with `config_version` stamped on every snapshot row — a rank is always interpretable against the exact config that produced it. No constant appears in code; all in versioned config.


---

<a id="src052-s008"></a>

## SRC052-S008 — 5. Confidence & probation

Original source lines 49–52. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Confidence & probation

Confidence ∈ [0,1] from sample sizes + tenure; probation = new/returning agents below tenure/sample thresholds. Effects live only in the **live weight** (damping, optional high-amount withdrawal exclusion per `domains/12 §4.6`); published views display rank with confidence/probation badges rather than hiding agents. Thresholds: tenant config.


---

<a id="src052-s009"></a>

## SRC052-S009 — 6. Live weight composition

Original source lines 53–56. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Live weight composition

`weight = f(published_rank_score, confidence, probation_damping, availability_factor, active_fraud_damping)` — pure function over current inputs, recomputed on read (cached seconds-scale, never authoritative); every factor's presence is telemetried so routing decisions are explainable (`domains/12 §9` fairness metrics).


---

<a id="src052-s010"></a>

## SRC052-S010 — 7. Runs: schedule, timezone, run_now

Original source lines 57–60. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Runs: schedule, timezone, run_now

Scheduled per tenant (cron in tenant timezone; default daily); `ranking.run_now` triggers an off-cycle run (rate-limited; audited); runs are idempotent per (tenant, domain, period_key) — re-execution overwrites nothing (snapshot UNIQUE) and no-ops if present; partial-failure re-runs complete the period atomically per agent batch. Run metadata (duration, input counts, config_version) recorded per run.


---

<a id="src052-s011"></a>

## SRC052-S011 — 8. Overrides (governance)

Original source lines 61–64. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Overrides (governance)

`ranking.override_agent` / `ranking.remove_override` (dangerous): staff sets an override rank with reason; stored alongside automatic value (`agent_ranking_overrides`: automatic/override/effective + `version` optimistic guard, Spec §18.5); **expires at the next scheduled run** unless explicitly renewed (anti-fossilization); full history append-only; portal displays effective rank with an "adjusted" badge to staff (agent-facing display policy per tenant). Override racing a run: the run consumes the version guard — stale override edits 409.


---

<a id="src052-s012"></a>

## SRC052-S012 — 9. Authorization / Errors

Original source lines 65–68. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Authorization / Errors

`ranking.view/run_now/override` per `security/03`; errors: `STALE_RESOURCE_VERSION` (override races), run-rate limits, config validation.


---

<a id="src052-s013"></a>

## SRC052-S013 — 10. Observability

Original source lines 69–72. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Observability

Run health (duration, failures, input volumes), rank churn distribution (instability alarm), override usage per staff (risk signal), damping-factor activation rates, correlation telemetry between live weight and actual assignment share (`domains/12 §9`).


---

<a id="src052-s014"></a>

## SRC052-S014 — 11. Edge cases

Original source lines 73–76. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Edge cases

Zero-activity periods ⇒ carry-forward with decayed confidence (config); tenant config change mid-period ⇒ period completes under its opening config_version, next period adopts new; agent reactivated after long absence ⇒ probation re-entry per thresholds; deleted/never-active agents simply absent (no synthetic ranks).


---

<a id="src052-s015"></a>

## SRC052-S015 — 12. Tests / acceptance criteria

Original source lines 77–80. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Tests / acceptance criteria

Input-integrity suite: each §3 rule with violating fixtures (manual deposit leakage, current-config classification, historical recompute attempt — all must fail); snapshot immutability property; run idempotency; override expiry + version races; live-weight function unit matrix; probation/confidence effects bounded to weight (published untouched). Acceptance: §3 rules ↔ query implementations audited (static source review item in `implementation/04`); every snapshot row carries config_version.


---

<a id="src052-s016"></a>

## SRC052-S016 — 13. Open decisions

Original source lines 81–84. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Open decisions

Default component weights/windows (SaaS defaults are product-tunable config, not ODR); agent-facing override visibility (tenant policy; SaaS default open — minor ODR candidate if the owner wants a fixed stance).


---

<a id="src052-s017"></a>

## SRC052-S017 — 14. Dependencies / implementation notes

Original source lines 85–87. Mapping: document-level fallback. Review queue: E10.04, E12.01, E12.02, E12.03, E12.04, E12.05, E12.06, E13.01, U12.01, U12.02, U12.03, U12.04, U13.02, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Dependencies / implementation notes

`domains/11 §8–9`, `domains/12 §5`, `domains/07/09/10` attribution fields, `domains/15`, `database/02 §6`. Implementation: `RankingRun` engine consumes a declarative component registry (id, query source, weight ref, floor ref) so adding a component is config+registry, not engine surgery.
