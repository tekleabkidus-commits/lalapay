# Source guide — domains/09

Baseline version: **1.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/09-MANUAL-DEPOSITS.md](../baseline-2.1.0/docs-engineering/domains/09-MANUAL-DEPOSITS.md). SHA-256: `ed2e424be39d886ce455f311e0e6b597fad38af9fd84ccf5d1551bd15e255c19`.

Primary planning allocation: [E8](../../engineering/E08/README.md). Consuming work packages: [E8.01](../../engineering/E08/E8.01/README.md), [E8.02](../../engineering/E08/E8.02/README.md), [E12.01](../../engineering/E12/E12.01/README.md), [E13.01](../../engineering/E13/E13.01/README.md), [U8.01](../../ui/U08/U8.01/README.md), [U8.02](../../ui/U08/U8.02/README.md), [U8.03](../../ui/U08/U8.03/README.md), [U8.04](../../ui/U08/U8.04/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U8.06](../../ui/U08/U8.06/README.md), [U8.07](../../ui/U08/U8.07/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U14.03](../../ui/U14/U14.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC047-S001: Document preamble and metadata](#src047-s001)
- [SRC047-S002: DOMAINS 09 — MANUAL DEPOSITS](#src047-s002)
- [SRC047-S003: Agent-initiated player credits for verified corrections, outside the routed flow](#src047-s003)
- [SRC047-S004: 1. Purpose](#src047-s004)
- [SRC047-S005: 2. Scope / Non-goals](#src047-s005)
- [SRC047-S006: 3. Definitions](#src047-s006)
- [SRC047-S007: 4. Lifecycle (normative)](#src047-s007)
- [SRC047-S008: 5. Creation inputs & validation](#src047-s008)
- [SRC047-S009: 6. Financial semantics](#src047-s009)
- [SRC047-S010: 7. Late-payment recovery pattern (primary use case)](#src047-s010)
- [SRC047-S011: 8. Structural performance exclusion (normative)](#src047-s011)
- [SRC047-S012: 9. Fraud posture (signal set)](#src047-s012)
- [SRC047-S013: 10. Authorization](#src047-s013)
- [SRC047-S014: 11. Errors](#src047-s014)
- [SRC047-S015: 12. Concurrency & idempotency](#src047-s015)
- [SRC047-S016: 13. Audit & observability](#src047-s016)
- [SRC047-S017: 14. Edge cases](#src047-s017)
- [SRC047-S018: 15. Failure modes](#src047-s018)
- [SRC047-S019: 16. Tests](#src047-s019)
- [SRC047-S020: 17. Acceptance criteria](#src047-s020)
- [SRC047-S021: 18. Open decisions](#src047-s021)
- [SRC047-S022: 19. Dependencies / implementation notes](#src047-s022)

<a id="src047-s001"></a>

## SRC047-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/09
doc_version: 1.1.0
status: NORMATIVE
changed_on: 2026-08-26
change_ref: CHG-0005
supersedes: 1.0.0
---


---

<a id="src047-s002"></a>

## SRC047-S002 — DOMAINS 09 — MANUAL DEPOSITS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 09 — MANUAL DEPOSITS

---

<a id="src047-s003"></a>

## SRC047-S003 — Agent-initiated player credits for verified corrections, outside the routed flow

Original source lines 11–17. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Agent-initiated player credits for verified corrections, outside the routed flow

**Classification:** NORMATIVE. Normative owner of manual-deposit business rules: eligibility, allowance model, verification inputs, related-deposit linkage, late-payment recovery, and the structural performance exclusion. Mechanics: `backend/04` Flow 5. Table: `database/02 §5.6`. Parent concepts: `domains/07` (expired/PNF deposits it recovers).
**Source requirements:** Spec §15 (all), §33.2, §39.6, §39.10, §46.4, §22.2 (manual-deposit signals), §49.14–49.15.

---


---

<a id="src047-s004"></a>

## SRC047-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Give agents a controlled way to credit a player they can verify paid them — late payment after expiry, off-flow cash receipt, correction scenarios — with full financial rigor (float-backed, provider-final, registry-deduped) while keeping these credits **structurally invisible to routed-deposit KPIs and ranking** (Spec §15.5: separate entity, separate reports; exclusion is architectural, not a filter).


---

<a id="src047-s005"></a>

## SRC047-S005 — 2. Scope / Non-goals

Original source lines 22–25. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Scope / Non-goals

In scope: enablement, allowance, creation inputs, lifecycle, linkage, limits, fraud posture, reporting. Not in scope: transaction phases (Flow 5), hold/ledger physics (`database/03`), player lookup adapter details (`domains/19`).


---

<a id="src047-s006"></a>

## SRC047-S006 — 3. Definitions

Original source lines 26–31. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Definitions

- **Allowance**: the layered permission to use manual deposits: tenant feature toggle → agent permission grant → per-agent limits. All three required (Spec §15.1). Since release 1.5.0 this chain is Layer 3 of `domains/28 §4` (toggle: `domains/28 §3` key `manual_deposits`, agent allowance `manual_deposits.create`); behavior unchanged — the retrofit is parity-tested (`domains/28 §7`). Daily caps resolve and consume per `domains/24 §5`.
- **Related deposit**: optional (tenant-configurably mandatory) link to the expired/PNF routed deposit being recovered.
- **Reason code**: mandatory classification (tenant-configurable list, e.g. LATE_PAYMENT, CORRECTION, OFF_FLOW_CASH) — a config list distinct from withdrawal reasons; no action semantics, reporting-only.


---

<a id="src047-s007"></a>

## SRC047-S007 — 4. Lifecycle (normative)

Original source lines 32–40. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Lifecycle (normative)

```text
DRAFT → HARD_HOLD_CREATED → PROVIDER_CREDIT_PENDING
      → (RECOVERY_PENDING | FAILED_PROVIDER) → CONFIRMED
```

DRAFT holds the validated inputs before financial commitment (agent review screen); Flow 5's Phase A executes DRAFT→HARD_HOLD_CREATED→PROVIDER_CREDIT_PENDING as one commit (two names, one transition, event granularity). Terminal rules mirror routed deposits: exactly one `MANUAL_DEPOSIT_DEBIT` on CONFIRMED; hold released on FAILED_PROVIDER; RECOVERY_PENDING under §4.1 machinery. No expiry (agent-initiated; abandoned DRAFTs are purged by hygiene job, no financial effect). No PNF (the agent is the payment verifier). No customization (the amount *is* the verified amount).


---

<a id="src047-s008"></a>

## SRC047-S008 — 5. Creation inputs & validation

Original source lines 41–49. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Creation inputs & validation

1. **Enablement chain** (§3 allowance) verified at endpoint + re-verified inside Phase A under lock (lifecycle matrix: **ACTIVE agents only** — SUSPENDED/BLOCKED/RISK_FROZEN/PENDING cannot create; Spec §3.6).
2. **Player lookup**: provider `lookupPlayer` by Player ID — mandatory, displayed identity confirmed by the agent (masked per PII rules). No lookup capability ⇒ manual deposits unavailable for that integration (capability gate, `domains/19`).
3. **Amount**: within per-agent manual limits (per-transaction max, daily count/amount caps — tenant-configured, agent-overridable per Spec §20) and method rules.
4. **External transaction reference**: mandatory; unified registry insert `usage_type=MANUAL_DEPOSIT` — the primary duplicate-crediting shield (double-entry of the same bank ref by any path: routed submission, another manual deposit ⇒ `EXTERNAL_REFERENCE_ALREADY_USED`; Spec §12.8, §15.4).
5. **Reason code** (mandatory) + free-text note; **related deposit** optional-or-mandatory per tenant config; when linked, the related deposit must belong to the same tenant+player and be in EXPIRED or PAYMENT_NOT_FOUND (linkage to live/confirmed deposits rejected — prevents double-crediting a deposit that can still confirm normally). *This eligibility list is this document's fixed interpretation; widen only via ODR.*
6. **Evidence**: optional proof upload per tenant policy.


---

<a id="src047-s009"></a>

## SRC047-S009 — 6. Financial semantics

Original source lines 50–53. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Financial semantics

Flow 5: AVAILABLE check under the account lock (§6 item 3 — competes fairly with concurrent routing exposures, Spec §39.10), hard hold for the full amount, provider credit with persisted idempotency key, exactly-one ledger debit at finality. Identical crash/recovery envelope to routed confirmation (`backend/04 §30.3`). The player is never credited without the committed hold (Spec §46.4).


---

<a id="src047-s010"></a>

## SRC047-S010 — 7. Late-payment recovery pattern (primary use case)

Original source lines 54–57. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Late-payment recovery pattern (primary use case)

*Spec §14.3, §39.6:* routed deposit EXPIRED/PNF → player actually paid → agent verifies receipt on their real account → creates manual deposit linked to the dead deposit with reason LATE_PAYMENT → player credited. The dead deposit's terminal state never changes (append-only history); support lookup shows both records linked. The routed deposit's submitted reference (if any) and the manual deposit's reference are distinct registry entries unless policy-mediated reuse applies (`database/03 §7.2` supersede path — the common case: the player's real bank ref was already submitted on the expired deposit; tenant policy decides whether the same ref may back the manual deposit; default **allow via supersede with fraud signal**, since it is the genuinely same payment. Flagged as the default this document fixes; ODR if the owner disagrees).


---

<a id="src047-s011"></a>

## SRC047-S011 — 8. Structural performance exclusion (normative)

Original source lines 58–63. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Structural performance exclusion (normative)

- Separate table (`manual_deposits`), separate services, separate report sources. Routed-deposit KPI queries physically cannot include manual rows; "all player credits" views UNION explicitly and label sources (Spec §15.5, `database/02 §5.6` note).
- Ranking never reads manual deposits (deposit score inputs enumerate routed sources only — `domains/14`).
- Manual-deposit volume/count per agent is itself a fraud/ops metric (below), not a performance credit.


---

<a id="src047-s012"></a>

## SRC047-S012 — 9. Fraud posture (signal set)

Original source lines 64–67. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Fraud posture (signal set)

Per Spec §15.6/§22.2: manual-vs-routed volume ratio per agent; daily-cap proximity patterns; repeated player↔agent manual pairs; manual deposits without related-deposit linkage where tenant expects linkage; reference-supersede frequency; manual credits adjacent to same-player withdrawals (circular flow). Signals flag; limits bind hard (cap breach ⇒ rejection, not flag).


---

<a id="src047-s013"></a>

## SRC047-S013 — 10. Authorization

Original source lines 68–71. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Authorization

`manual_deposits.create` (dangerous permission ⇒ MFA re-auth per session policy), granted per-agent within tenant toggle; staff view/report permissions; staff cannot create manual deposits on behalf of agents in V1 (no such path exists; support recourse is tenant procedure — keeps the "agent verifies receipt" semantic honest).


---

<a id="src047-s014"></a>

## SRC047-S014 — 11. Errors

Original source lines 72–75. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Errors

`FEATURE_DISABLED`/permission errors, `EXTERNAL_REFERENCE_ALREADY_USED`, `INSUFFICIENT_AVAILABLE_FLOAT`, limit-cap validation errors, `PLAYER_NOT_FOUND` (lookup), `RELATED_DEPOSIT_INELIGIBLE`, `INVALID_STATE_TRANSITION` (stale DRAFT), provider ambiguity internals. Catalog: `api/09`.


---

<a id="src047-s015"></a>

## SRC047-S015 — 12. Concurrency & idempotency

Original source lines 76–79. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Concurrency & idempotency

API idempotency key mandatory on submission; DRAFT CAS; registry uniqueness; ledger finality uniqueness — four layers, one financial effect (`backend/04` Flow 5 notes). Named races: manual deposit vs routing exposure on the same float (account lock); duplicate submission (key + CAS); same-reference race between routed submission and manual creation (registry arbitration).


---

<a id="src047-s016"></a>

## SRC047-S016 — 13. Audit & observability

Original source lines 80–83. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Audit & observability

Full audit at creation/finality with evidence refs; metrics: creation rate, cap-rejection rate, registry-rejection rate, supersede count, recovery-pending age, ratio-to-routed per agent; alerts on tenant-configured anomaly thresholds and on RECOVERY_PENDING age.


---

<a id="src047-s017"></a>

## SRC047-S017 — 14. Edge cases

Original source lines 84–87. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 14. Edge cases

Agent suspended between DRAFT and submit ⇒ Phase-A lifecycle re-check rejects. Player ID valid but wrong player (agent misread) ⇒ provider-final credit stands; correction is a staff/risk process (reversal obligation path if warranted, `domains/06`) — the confirm screen therefore requires explicit identity confirmation. Cap boundary race (two submissions near daily cap) ⇒ cap evaluated under per-agent serialized check inside Phase A (advisory lock or counter row) — exactly one exceeds. Lookup-capability integration outage ⇒ creation blocked with provider-health messaging (fail closed).


---

<a id="src047-s018"></a>

## SRC047-S018 — 15. Failure modes

Original source lines 88–91. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 15. Failure modes

Identical provider/queue/DB failure envelope as routed confirmation; no expiry means abandoned intents are impossible post-Phase-A (ProviderOperation recovery owns them) and harmless pre-Phase-A (DRAFT purge).


---

<a id="src047-s019"></a>

## SRC047-S019 — 16. Tests

Original source lines 92–95. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 16. Tests

`qa/04`: lifecycle + every §5 validation rejection. `qa/05`: exactly-one-debit, hold=credit=debit equality, registry-shield property (same ref via routed+manual ⇒ one credit ever). `qa/06`: manual-vs-exposure float race; duplicate submission; cap-boundary race. Scenario: §7 recovery pattern end-to-end incl. supersede policy on/off. Structural-exclusion test: routed KPI queries return identical results with/without manual rows present (fixture proof).


---

<a id="src047-s020"></a>

## SRC047-S020 — 17. Acceptance criteria

Original source lines 96–99. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 17. Acceptance criteria

Allowance chain enforced at both layers; §8 exclusion structurally demonstrated; §7 pattern shippable with policy toggle; Spec §46.4 invariants trace to tests; caps bind hard under concurrency.


---

<a id="src047-s021"></a>

## SRC047-S021 — 18. Open decisions

Original source lines 100–103. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 18. Open decisions

Same-reference supersede default for late-payment recovery (§7 — default fixed here as allow-with-signal; ODR if contested); mandatory related-deposit linkage default (tenant config; SaaS default open).


---

<a id="src047-s022"></a>

## SRC047-S022 — 19. Dependencies / implementation notes

Original source lines 104–106. Mapping: document-level fallback. Review queue: E8.01, E8.02, E12.01, E13.01, U8.01, U8.02, U8.03, U8.04, U8.05, U8.06, U8.07, U9.04, U14.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 19. Dependencies / implementation notes

Flow 5; `database/02 §5.6`; `database/03 §7`; `domains/07` (recovered deposits); `domains/19` (lookup gate); `domains/15`; `domains/20` (separate report sources). Implementation: creation wizard = lookup → verify identity → inputs → review (DRAFT) → MFA/submit; the review screen shows the AVAILABLE impact before submission (advisory display; the binding check remains in-transaction).
