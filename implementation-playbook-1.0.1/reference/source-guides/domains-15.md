# Source guide — domains/15

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/15-FRAUD-RISK.md](../baseline-2.1.0/docs-engineering/domains/15-FRAUD-RISK.md). SHA-256: `8225893d531d229f20deee15c6f40c60499510b912b858c6f774875884dd7e2f`.

Primary planning allocation: [E13](../../engineering/E13/README.md). Consuming work packages: [E12.06](../../engineering/E12/E12.06/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [E13.02](../../engineering/E13/E13.02/README.md), [U6.05](../../ui/U06/U6.05/README.md), [U12.04](../../ui/U12/U12.04/README.md), [U13.01](../../ui/U13/U13.01/README.md), [U13.02](../../ui/U13/U13.02/README.md), [U13.03](../../ui/U13/U13.03/README.md), [U13.04](../../ui/U13/U13.04/README.md), [U13.05](../../ui/U13/U13.05/README.md), [U13.06](../../ui/U13/U13.06/README.md), [U14.03](../../ui/U14/U14.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC053-S001: Document preamble and metadata](#src053-s001)
- [SRC053-S002: DOMAINS 15 — FRAUD & RISK](#src053-s002)
- [SRC053-S003: Signal architecture, the signal catalog, case workflow, and the automatic-action boundary](#src053-s003)
- [SRC053-S004: 1. Purpose](#src053-s004)
- [SRC053-S005: 2. Pipeline architecture](#src053-s005)
- [SRC053-S006: 3. Signal catalog](#src053-s006)
- [SRC053-S007: 4. Automatic-action policy (normative)](#src053-s007)
- [SRC053-S008: 5. Case workflow](#src053-s008)
- [SRC053-S009: 6. Authorization / Observability / Tests](#src053-s009)
- [SRC053-S010: 7. Dependencies](#src053-s010)

<a id="src053-s001"></a>

## SRC053-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/15
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.1.0
---


---

<a id="src053-s002"></a>

## SRC053-S002 — DOMAINS 15 — FRAUD & RISK

Original source lines 10–10. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 15 — FRAUD & RISK

---

<a id="src053-s003"></a>

## SRC053-S003 — Signal architecture, the signal catalog, case workflow, and the automatic-action boundary

Original source lines 11–17. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Signal architecture, the signal catalog, case workflow, and the automatic-action boundary

**Classification:** NORMATIVE. Normative owner of: the fraud pipeline architecture, the signal catalog, and the automatic-action policy. Individual signal *definitions* referenced from their owning docs are bound here as the complete registry. Tables: `database/02 §4.10`. Staff UX: `frontend/03`.
**Source requirements:** Spec §22 (all), §12.8, §13.2, §15.6, §16.21, §3.5 (fraud-workflow restriction); `security/05 §4` (required-detection coupling); master prompt §29 format.

---


---

<a id="src053-s004"></a>

## SRC053-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Detect value-extraction and manipulation patterns across agents, players, and staff — with a pipeline that flags loudly, never punishes silently, and never touches history.


---

<a id="src053-s005"></a>

## SRC053-S005 — 2. Pipeline architecture

Original source lines 22–35. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Pipeline architecture

```text
Rules (config, versioned, tenant-scoped w/ SaaS templates)
→ Signal computation (scheduled jobs + event-triggered evaluators; append-only
  fraud_signals with evidence JSONB + window refs)
→ Flags/Cases (staff workflow: OPEN → REVIEWING → CONFIRMED | DISMISSED, notes,
  assignee, evidence attach)
→ Consequences (§4 policy)
Cross-tenant analytics: SaaSContext capability paths only, flag-only (Spec §22.4).
```

Signals are facts about patterns; cases are human judgments; consequences flow only from judgments or from the two sanctioned automatic actions (§4).


---

<a id="src053-s006"></a>

## SRC053-S006 — 3. Signal catalog

Original source lines 36–70. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Signal catalog

Format per master prompt §29: purpose · sources · calculation sketch · threshold model · severity · tenant-configurable · target · auto-action · FP considerations. Thresholds are config (defaults SaaS-templated); calculation details live in rule config, versioned.

| # | Signal | Target | Sources / calculation | Sev | Auto | FP notes |
|---|---|---|---|---|---|---|
| S1 | Duplicate external reference attempts | agent+player | registry rejections by usage_type; rate vs baseline | M–H | flag | legit re-submits after typo — rejection *rate*, not single events |
| S2 | Cross-tenant reference clusters | platform | SaaSContext registry analytics | H | flag-only (Spec §12.8) | shared PSP ref formats — normalize scope |
| S3 | Customization rate/skew anomaly | agent | metadata: rate, signed pct skew vs tenant baseline (`domains/08 §7`) | M | flag | cash markets legitimately customize — baseline-relative only |
| S4 | Repeated player↔agent customized/manual pairs | pair | pair-frequency over window | M–H | flag | family/regular customers — pair volume floor |
| S5 | Upward-customization adjacent to top-ups | agent | temporal join ledger/metadata | H | flag | coincidence at low n — require repetition |
| S6 | Manual-vs-routed volume ratio | agent | `domains/09 §9` | M | flag; caps bind hard separately | legit correction-heavy agents — ratio + linkage-absence combo |
| S7 | PNF rate anomaly | agent / player | PNF per submitted, both directions | M–H | flag | provider outages inflate — cross-check method health |
| S8 | Circular flow (deposit↔withdrawal same player/agent) | pair | sequence detection within window (Spec §22.2) | H | flag | genuine churn — amount-linkage weighting |
| S9 | Agent-player concentration | agent | distinct-player entropy / top-pair share | M | flag | small-town agents — tenant baseline |
| S10 | Suspicious redirect patterns / cherry-picking | agent | `domains/11 §9` decile + outage-mismatch battery | M–H | flag → case → optional weight damping (reviewed) | the §9 no-reclassification rule is absolute |
| S11 | Payout-reference anomalies | agent | registry collisions on claims, format outliers | H | flag; registry rejection binds hard | bank ref format drift — adapter normalization versioning |
| S12 | Account switching / shared identifiers | agent | vault token equality across agents (`domains/04 §5`); Telegram numeric-ID reuse (`domains/16 §7`) | H | flag | family devices — corroboration required |
| S13 | Synthetic presence | agent | `domains/13 §7` battery | M | flag + optional weight damping while flagged | poor connectivity patterns — entropy floors |
| S14 | Staff resolve-on-behalf abuse | staff | per-staff resolve rates, agent-pair concentration (Spec §22.3) | H | flag | small teams concentrate naturally — pair+outcome weighting |
| S15 | Balance-op abuse (topup/deduct/adjust/reversal patterns) | staff | per-staff op rates, off-hours, evidence-absence | H | flag | month-end spikes — calendar baselines |
| S16 | Dangerous-permission usage anomaly / escalation attempts | staff | `security/03 §10` events, self-escalation rejections | H | flag + S-event | — |
| S17 | Frozen-exit verdict anomaly | staff | verdict mix per approver-pair, later registry collisions (`domains/10 §8.7`) | H | flag | low volume — pair-level over time |
| S18 | Velocity/limit-probing | player/agent | cap-proximity patterns (`domains/09 §9`) | M | flag; caps bind hard | busy periods — proximity persistence |
| S19 | Player cancel velocity (CHG-0005) | player / player↔agent pair | cancel-after-assignment rate per player and per pair (`domains/27 §6`) | M | flag (cap binds hard, `domains/24 §7`) | genuine change-of-mind — pair repetition required; never an agent-performance input |
| S20 | Provider reversal rate / concentration (CHG-0005) | player / agent | `player_credit.reversed` events per confirmed deposit vs tenant baseline; reversal-adjacent manual deposits (`domains/25 §4.5`) | H | flag → case (lifecycle only via case) | provider-side fraud rules vary — baseline-relative |
| S21 | Boundary-adjacent cap activity (CHG-0005) | agent | assignments in the last 10 min of the tenant-local day; repeated same-instant pairs across midnight (`domains/24 §10`) | M | flag | end-of-day rushes — persistence over days |
| S22 | Funding-request patterns (CHG-0005) | agent / staff | proof-reuse rejections (`ux_ffr_proof_digest`), request cadence/amount patterns, top-up↔upward-customization adjacency (S5 join), per-staff approval concentration on one agent (`domains/29 §6`) | H | flag; rejection binds hard | seasonal float cycles — baseline-relative; small finance teams concentrate naturally |
| S23 | Proof reuse across surfaces (reserved for `domains/29` proof digests × deposit proofs) | agent | digest equality across `deposit_payment_submissions.proof_object_key` objects and funding proofs | H | flag | identical bank-app screenshots of distinct transfers are rare — corroborate with reference |

| S24 | Parent transfer/correction cycling | parent/child pair + staff approver pair | POSTED normal/correction links, amounts, failed cap/AVAILABLE attempts, repeated full countertransfers and adjacency to other credits (`domains/31`) | H | flag only; caps and paired posting bind separately | legitimate float redistribution/corrections: require repetition, compare tenant baseline and review evidence |
| S25 | Debt write-off/recovery abuse | agent + proposing/approving staff pair | approved policy and loss-bearer evidence, executed case amount/frequency, pair concentration, debt recovery races, repeated receipt references, disputed/superseding recovery evidence (`domains/30`) | H | flag only; distinct approval and uniqueness bind separately | small teams naturally share approvers; externally recovered debts need source evidence, not an automatic misconduct verdict |

Registry rule: every signal referenced anywhere in this library (`domains/08 §7`, `09 §9`, `10 §8.7`, `11 §9`, `13 §7`, `30–31`, `security/05 §4`) exists in this table — adding one elsewhere without a row here fails the consistency matrix.


---

<a id="src053-s007"></a>

## SRC053-S007 — 4. Automatic-action policy (normative)

Original source lines 71–74. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Automatic-action policy (normative)

Automatic consequences are exactly two, both reversible-or-governed: (1) **hard operational binds** that are guards, not fraud actions (registry rejections, caps) — they fire regardless of any rule config; (2) **routing-weight damping** while specific flag classes are open (S10, S13) — operational, reversible, never touches history or lifecycle. Lifecycle changes from fraud contexts are **never automatic** except the sanctioned workflow direction: an *approved automated fraud workflow* may set BLOCKED/RISK_FROZEN only (Spec §3.5 restriction; `domains/02 §2`), and such workflows are individually reviewed, versioned config with P1 alerts on every firing. Nothing ever auto-reverses money (reversals are human, `domains/05 §6.8`).


---

<a id="src053-s008"></a>

## SRC053-S008 — 5. Case workflow

Original source lines 75–78. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Case workflow

OPEN (from signal threshold or manual) → assign → REVIEWING (evidence workspace: signals, timelines, attachments) → CONFIRMED (feeds: ranking's reviewed-case input `domains/14 §3.5`, lifecycle recommendations, obligation creation grounds) or DISMISSED (with reason — dismissals tune FP telemetry). All transitions audited; SLA on open-case age.


---

<a id="src053-s009"></a>

## SRC053-S009 — 6. Authorization / Observability / Tests

Original source lines 79–82. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Authorization / Observability / Tests

`fraud.rules.view` (+ per-page `fraud.<page>.view`), `fraud.rules.edit`/`fraud.thresholds.edit`, `fraud.flag_agent`/`fraud.flag_transaction`; rule edits versioned+audited. Metrics: signal volumes by type, case funnel, confirm/dismiss ratios (FP health), damping activations, auto-workflow firings (P1). Tests: per-signal fixture batteries (positive + FP-negative per the FP-notes column), §4 policy tests (no unauthorized automatic path — fuzz the consequence layer), case-workflow matrix, registry-completeness check (generated). Acceptance: `security/05 §4`'s required-detection attacks (A3–A5, A10–A11, A24–A25) each map to firing signals in staging fixtures.


---

<a id="src053-s010"></a>

## SRC053-S010 — 7. Dependencies

Original source lines 83–85. Mapping: document-level fallback. Review queue: E12.06, E13.01, E13.02, U6.05, U12.04, U13.01, U13.02, U13.03, U13.04, U13.05, U13.06, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`database/02 §4.10`, `domains/04/08–11/13/16`, `security/03/05`, `backend/07 §8`, `frontend/03`.
