# Source guide — implementation/06

Baseline version: **2.1.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md](../baseline-2.1.0/docs-engineering/implementation/06-PRE-PRODUCTION-CHECKLIST.md). SHA-256: `9f547489789ee1e41b3340ad14f26875c29ec1ef4059de256bc5284495b6dd7d`.

Primary planning allocation: [E18](../../engineering/E18/README.md). Consuming work packages: [E15.05](../../engineering/E15/E15.05/README.md), [E17.04](../../engineering/E17/E17.04/README.md), [E18.01](../../engineering/E18/E18.01/README.md), [E18.02](../../engineering/E18/E18.02/README.md), [U16.05](../../ui/U16/U16.05/README.md), [U18.01](../../ui/U18/U18.01/README.md), [U18.02](../../ui/U18/U18.02/README.md), [U18.03](../../ui/U18/U18.03/README.md), [U18.04](../../ui/U18/U18.04/README.md), [U18.05](../../ui/U18/U18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC085-S001: Document preamble and metadata](#src085-s001)
- [SRC085-S002: IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST](#src085-s002)
- [SRC085-S003: The gate between feature-complete and go-live preparation](#src085-s003)
- [SRC085-S004: 1. Purpose](#src085-s004)
- [SRC085-S005: 2. Financial integrity **[all BLOCKER]**](#src085-s005)
- [SRC085-S006: 3. State machines & business rules](#src085-s006)
- [SRC085-S007: 4. Security **[items 1–5 BLOCKER]**](#src085-s007)
- [SRC085-S008: 5. Infrastructure & operations](#src085-s008)
- [SRC085-S009: 6. Performance & capacity](#src085-s009)
- [SRC085-S010: 7. Data & configuration readiness](#src085-s010)
- [SRC085-S011: 8. Provider & integration readiness](#src085-s011)
- [SRC085-S012: 9. Documentation & decision hygiene](#src085-s012)
- [SRC085-S013: 10. Exit](#src085-s013)
- [SRC085-S014: 11. Open decisions](#src085-s014)
- [SRC085-S015: 12. Dependencies / implementation notes](#src085-s015)
- [SRC085-S016: 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]**](#src085-s016)
- [SRC085-S017: Capture and documentation follow-up gates (CHG-0008)](#src085-s017)

<a id="src085-s001"></a>

## SRC085-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: implementation/06
doc_version: 2.1.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 2.0.0
---


---

<a id="src085-s002"></a>

## SRC085-S002 — IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST

Original source lines 10–10. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# IMPLEMENTATION 06 — PRE-PRODUCTION CHECKLIST

---

<a id="src085-s003"></a>

## SRC085-S003 — The gate between feature-complete and go-live preparation

Original source lines 11–18. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The gate between feature-complete and go-live preparation

**Classification:** NORMATIVE (gate). Every item is answered with evidence links; unresolved items are either fixed or explicitly risk-accepted in writing by the accountable owner named per section. Blocking items are marked **[BLOCKER]** — they cannot be risk-accepted.
**Source requirements:** Spec §29.15, §37A.17–37A.18, §44, §46, §48; master prompt §5 `/implementation/06`.
**Depends on:** all `/qa`, `/security`, `/infrastructure`, `/operations` documents; `implementation/05`.

---


---

<a id="src085-s004"></a>

## SRC085-S004 — 1. Purpose

Original source lines 19–22. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Verify — once, systematically, with evidence — that the platform as built satisfies the invariants, security posture, operational readiness, and data-safety requirements before any go-live activity begins. `implementation/07` then covers the cutover itself.


---

<a id="src085-s005"></a>

## SRC085-S005 — 2. Financial integrity **[all BLOCKER]**

Original source lines 23–31. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Financial integrity **[all BLOCKER]**

- [ ] Every Spec §46 invariant (46.1–46.5) maps to a DB constraint or detection sweep, with the mapping complete in `97-CONSISTENCY-MATRIX.md`, and all `qa/05` property tests green on the release candidate.
- [ ] Full `qa/06` concurrency suite green, including: 100-routes-vs-float, expiry-vs-submit, redirect-vs-claim, duplicate callback, duplicate queue job, admin-deduction-vs-confirm, PendingReversal-vs-credit.
- [ ] Ledger replay equality: reconciliation full-replay reproduces every seeded staging account balance exactly (`operations/03`); zero unexplained mismatches open.
- [ ] All 25 flows exercised end-to-end in staging against FakeProvider (and real sandbox where E17 applies) with crash-point chaos cases from `qa/12` (crash after provider success/before commit; before provider call; worker restart) producing the documented safe outcomes.
- [ ] RECOVERY_PENDING, AMBIGUOUS, and FROZEN_FOR_REVIEW queues dispositioned after the staging campaign: verified outcomes resolve through documented paths and deliberate inconclusive fixtures remain honestly pending/frozen with evidence, alerts and assigned ownership (no manual DB edits — verified via audit log).
- [ ] External-reference registry, provider intents, and inbox uniqueness verified under replay storms (no duplicate finality anywhere).


---

<a id="src085-s006"></a>

## SRC085-S006 — 3. State machines & business rules

Original source lines 32–37. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. State machines & business rules

- [ ] `qa/04` matrix green: every valid transition succeeds, every invalid transition rejected, for deposit, manual deposit, withdrawal (incl. all FROZEN entries/exits with dual control).
- [ ] Locked-decision spot-audit passes: no deposit reassignment path; no cancel/redirect after PAYOUT_CLAIMED; manual deposits absent from all main KPIs (report-layer test); fraud surfaces cannot emit SUSPENDED; reason codes permanently unique with reactivation semantics; overrides expire at scheduled ranking runs.
- [ ] Emergency controls verified per scope (tenant, method, direction, agent, platform): entry blocked, in-flight per policy, frozen-exemption allowlist honored.


---

<a id="src085-s007"></a>

## SRC085-S007 — 4. Security **[items 1–5 BLOCKER]**

Original source lines 38–47. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Security **[items 1–5 BLOCKER]**

- [ ] `security/12` pipeline evidence: SAST, dependency, secret scans clean; zero open critical/high findings anywhere.
- [ ] `security/10` penetration test executed on the release candidate: business-logic cases (financial races, BOLA/tenant isolation, permission escalation, callback forgery/replay, iframe parent attacks) with all critical/high findings remediated and re-tested.
- [ ] `qa/07` tenant-isolation suite green on every API/resource, including uniform-404 (Spec §37A.21) and composite-FK rejection.
- [ ] IAM verification: resolver precedence, deny-wins, platform boundaries, anti-self-escalation tests green; dangerous-permission list wired to MFA re-auth/dual control and exercised; permission cache invalidation verified.
- [ ] Secrets: production secrets exist only in the platform secret store; rotation rehearsed for one credential of each class (API credential, webhook secret, encryption key ref) without downtime; no secrets in logs verified by scan.
- [ ] PII: vault/masking verified surface-by-surface; crypto-erasure rehearsed on a synthetic subject; retention jobs configured per the decided (or interim-default, ODR-flagged) retention classes.
- [ ] Session/MFA posture: step-up re-auth on dangerous actions verified; device/session revocation works; iframe security suite (`qa/10` browser matrix incl. Safari/iOS cookie restrictions, forged postMessage, replayed session tokens) green.


---

<a id="src085-s008"></a>

## SRC085-S008 — 5. Infrastructure & operations

Original source lines 48–58. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Infrastructure & operations

- [ ] Environments per `infrastructure/02`: production fully separated from sandbox/staging (data, secrets, provider endpoints, Telegram bots); config drift check clean. `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION` items in `/infrastructure` re-verified against current docs and closed.
- [ ] Backup/DR: automated PostgreSQL backups enabled; restore rehearsed into a clean environment with integrity verification (ledger replay on restored data); RPO/RTO measured against Spec §48.1 targets and recorded.
- [ ] Deployment/rollback: `infrastructure/11` procedure rehearsed including a rollback during the TOLERATE window on a schema-changing release; zero-downtime migration behavior confirmed.
- [ ] Queue/worker topology per `backend/05` live: financial queues isolated, outbox publishers scaled, dead-letter alerting tested by injecting a poison message.
- [ ] Redis failure posture verified in staging: presence/routing fail closed, financial paths unaffected, recovery clean (Spec §39.20; `operations/07`).
- [ ] Observability: `infrastructure/08` metric catalog live; dashboards for financial/routing/provider/queue/realtime health exist; every alert has a runbook link; alert routing (on-call) tested end-to-end with a synthetic page.
- [ ] All `/operations` runbooks (04–11) walked through in staging game-days; gaps found were fixed in the runbooks.
- [ ] Reconciliation sweeps scheduled in production configuration with alert severities per `operations/03`; Health Center thresholds set.


---

<a id="src085-s009"></a>

## SRC085-S009 — 6. Performance & capacity

Original source lines 59–64. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Performance & capacity

- [ ] `qa/11` load targets met at the agreed launch scale point (Spec §48.5), with invariant assertions running *during* load; no financial lock weakened to pass (change log audited).
- [ ] Hot-row behavior measured: float-account lock contention, outbox throughput, presence write volume within budgets from `infrastructure/10`; headroom documented.
- [ ] Rate limits configured per class (Spec §37.6) and verified to trip correctly without harming legitimate flows.


---

<a id="src085-s010"></a>

## SRC085-S010 — 7. Data & configuration readiness

Original source lines 65–70. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Data & configuration readiness

- [ ] SaaS catalogs seeded: payment-method catalog, protected withdrawal reasons (Spec §16.18), default role templates, default ranking/presence/routing policies, SaaS default limits.
- [ ] Migration lint + schema drift check clean on the production database; `schema.sql` snapshot committed for the release.
- [ ] Timezone/clock: DB/server time authority verified (Spec §37.10); a tenant-timezone change in staging provably does not rewrite historical timestamps.


---

<a id="src085-s011"></a>

## SRC085-S011 — 8. Provider & integration readiness

Original source lines 71–77. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Provider & integration readiness

- [ ] For each launch integration: Spec §44 certification evidence archived; capability declarations sourced from documentation; sandbox scenario suite (Spec §31.2) green including duplicate webhook, signature failure, timeout recovery, status-lookup recovery.
- [ ] Paydrom-dependent functionality: every Spec §27.2 question answered in writing by the partner, or the dependent functionality is fenced off (disabled flags verified) — assumptions in production are **[BLOCKER]**.
- [ ] Circuit-breaker thresholds configured; provider degradation drill run (`operations/05`).
- [ ] Webhook endpoints registered with correct secrets; replay shield verified against a captured-and-replayed production-format callback in staging.


---

<a id="src085-s012"></a>

## SRC085-S012 — 9. Documentation & decision hygiene

Original source lines 78–83. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Documentation & decision hygiene

- [ ] `99-DOCUMENTATION-CONSISTENCY-AUDIT.md` produced with zero unresolved critical/high inconsistencies.
- [ ] `98-OPEN-DECISION-REGISTER.md` current: every open item has an owner and an interim default in force; no undecided item silently governs production behavior.
- [ ] Support/operations staff trained on Support Lookup, frozen-review workbench, PendingReversal handling, and the runbooks; training evidenced.


---

<a id="src085-s013"></a>

## SRC085-S013 — 10. Exit

Original source lines 84–87. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Exit

This checklist is complete when every item is checked with evidence or risk-accepted (non-BLOCKER only) by the named owner, and the release candidate is frozen. Proceed to `implementation/07-GO-LIVE-CHECKLIST.md`.


---

<a id="src085-s014"></a>

## SRC085-S014 — 11. Open decisions

Original source lines 88–91. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. Open decisions

Retention classes and dual-control thresholds may still be interim defaults at this gate (ODR); their *presence as configured defaults* is required even if the business value is provisional.


---

<a id="src085-s015"></a>

## SRC085-S015 — 12. Dependencies / implementation notes

Original source lines 92–95. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 12. Dependencies / implementation notes

Run the checklist as a tracked document per release candidate; re-run affected sections after any fix that changes code or configuration. Partial re-runs must include §2 whenever any financial module changed.


---

<a id="src085-s016"></a>

## SRC085-S016 — 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]**

Original source lines 96–109. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 13. Release-2.0 conformance **[BLOCKER for affected feature enablement]**

- [ ] Writer admission/drain/checkpoint config and timeout behavior verified for each writer pool, including recovery/CLI/admin; short-statements-over-G, restart/failover and prepared-transaction protections evidenced. No implicit midnight+G closure claim.
- [ ] Per-limit basis table and historical timezone windows demonstrated with midnight assignment/reassignment and 2,000→2,500 refusal; unchanged original exposure/hold/cap on refusal.
- [ ] Statement capture completeness, OPEN/CLOSING/FINAL, stalled-close alert, canonical content/digest, revision replacement/notices and same-revision pagination demonstrated; mutable provider finality and zero-activity fixtures pass.
- [ ] Shared requested/finality totals fixture matches API, OpenAPI, reports and exports; manual deposits and provider-unfinalized exceptions separated.
- [ ] Write-off/later-recovery dual permission coverage, explicit approved policies or disabled controls, race/retry evidence and no float/auto-unblock proof. Partial collection disabled.
- [ ] Transfer pair invariants, all-flow lock-order review, child recovery, hierarchy/currency/tenant checks, same-key retry and full correction tests pass; both entry types supported by every consumer before feature ON. Unconfigured limits block entry.
- [ ] Operational business metrics reconcile to sources; commercial NOT_CONFIGURED/null with no approved billing source; true-zero/stale/failed data fixtures and audited cross-tenant access pass.
- [ ] RB-N/RB-O/RB-P and expanded `operations/10` drilled; training and feature rollout/rollback evidence linked.
- [ ] Release audit lists documentation checks separately from actual runtime results and outstanding business decisions. Prior release PASS is not copied as new assurance.

Non-enabled new features can remain disabled with a documented scope exclusion, but shared financial enum/lock/writer changes still require regression evidence if deployed. A runtime invariant failure cannot be risk-accepted by simply switching its UI off.


---

<a id="src085-s017"></a>

## SRC085-S017 — Capture and documentation follow-up gates (CHG-0008)

Original source lines 110–119. Mapping: document-level fallback. Review queue: E15.05, E17.04, E18.01, E18.02, U16.05, U18.01, U18.02, U18.03, U18.04, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Capture and documentation follow-up gates (CHG-0008)

- [ ] Pin the canonical root `docs-manifest.json`, library release, implemented owner versions and operational capture policy in the release evidence; archived snapshots never define current inventory.
- [ ] Run `scripts/verify_documentation.py` and its negative regression suite against the delivered package. Record actual results, baseline used, and skipped checks separately.
- [ ] For RW-001, demonstrate R54–R58 plus the existing closing/correction cases on real PostgreSQL; qualify the largest indivisible day and supported feed query at the prescribed load.
- [ ] Required per-tier row/byte ceilings and watchdog/cancellation-release behavior are configured and tested. Gate-wait/hold alerts consume `infrastructure/12 §11`; absent measurements/configuration prevent capture enablement.
- [ ] Forced oversize, deadline, stalled-client and uncertain-commit cases leave no partial FINAL, retain prior evidence and follow `operations/03 §8`.
- [ ] Two-approver transitions use the canonical approval vocabulary; legitimate withdrawal CANCELLED and independent case states remain distinct. Naming lint is supplemented by actual authorization/settlement tests.

This library update does not tick any application, provider, security, owner-sign-off or production box.
