# Source guide — infrastructure/11

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md](../baseline-2.1.0/docs-engineering/infrastructure/11-DEPLOYMENT-ROLLBACK.md). SHA-256: `395316145f466bbb4f0beaafab1aeed9926423f9bd3a5c04b8e2620a350bd604`.

Primary planning allocation: [E16](../../engineering/E16/README.md). Consuming work packages: [E0.04](../../engineering/E00/E0.04/README.md), [E0.06](../../engineering/E00/E0.06/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [E18.03](../../engineering/E18/E18.03/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U18.05](../../ui/U18/U18.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC098-S001: Document preamble and metadata](#src098-s001)
- [SRC098-S002: INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK](#src098-s002)
- [SRC098-S003: The release pipeline, sequencing rules, and the rollback contract](#src098-s003)
- [SRC098-S004: 1. Pipeline (normative stages)](#src098-s004)
- [SRC098-S005: 2. Production sequencing (normative)](#src098-s005)
- [SRC098-S006: 3. Post-deploy verification](#src098-s006)
- [SRC098-S007: 4. Rollback contract (normative)](#src098-s007)
- [SRC098-S008: 5. Emergency ("hotfix") path](#src098-s008)
- [SRC098-S009: 6. Tests / acceptance criteria](#src098-s009)
- [SRC098-S010: 7. Dependencies](#src098-s010)
- [SRC098-S011: 8. Release 2.0 compatibility floor](#src098-s011)

<a id="src098-s001"></a>

## SRC098-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: infrastructure/11
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src098-s002"></a>

## SRC098-S002 — INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK

---

<a id="src098-s003"></a>

## SRC098-S003 — The release pipeline, sequencing rules, and the rollback contract

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## The release pipeline, sequencing rules, and the rollback contract

**Classification:** NORMATIVE. Owns pipeline shape and rollback procedure; migration-phase rules owned by `database/11` (consumed here); gate contents by `security/12` and `implementation/06`.
**Source requirements:** Spec §37A.17 (pipeline), §29.15.10–11; `database/11 §3/§6`, `infrastructure/01 §3` (V3), `frontend/07 §8`.

---


---

<a id="src098-s004"></a>

## SRC098-S004 — 1. Pipeline (normative stages)

Original source lines 18–30. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Pipeline (normative stages)

```text
PR → CI: unit/feature + architecture tests + migration lint + SAST +
         dependency & secret scans + tenant-isolation suite + unknown-status suite
→ merge → staging deploy: integration/concurrency suites, provider contract
         (sandbox), DAST pass, migration rehearsal on production-shaped volumes,
         canary-tenant probes, chaos smoke subset
→ release gate: implementation/06 checklist (incl. VERIFY register state,
         drill currency) — high/critical security findings block (security/12)
→ production deploy (§2 sequencing) → post-deploy verification (§3)
```


---

<a id="src098-s005"></a>

## SRC098-S005 — 2. Production sequencing (normative)

Original source lines 31–34. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Production sequencing (normative)

Rolling deploys; **release trains carry at most one migration phase per financial table set** (`database/11 §3` phases mapped to trains: EXPAND train → TOLERATE train → ENABLE train → CONTRACT train; non-financial changes may compress phases with review). Deploy-order (migrate-before-code vs after) fixed once V3 verifies platform behavior (`VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`); until then the rule is conservative: migrations are EXPAND-safe for the running version *and* the incoming version, so either order is safe (this is exactly what the phase discipline buys). Worker fleets fully roll before any ENABLE-phase activation (`infrastructure/06 §4`); frontend deploys honor the iframe asset-retention window (`frontend/01 §3`).


---

<a id="src098-s006"></a>

## SRC098-S006 — 3. Post-deploy verification

Original source lines 35–38. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Post-deploy verification

Automated: smoke suite on golden journeys, error-rate/latency deltas vs baseline, outbox lag, financial-recovery age, reconciliation quick-suite trigger; time-boxed observation window before the train is marked green; regressions inside the window auto-recommend rollback.


---

<a id="src098-s007"></a>

## SRC098-S007 — 4. Rollback contract (normative)

Original source lines 39–42. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Rollback contract (normative)

**Application rollback is the mechanism; schema rollback is not** (`database/11 §6`): redeploy release N−1 (always schema-compatible by CONTRACT lag); down-migrations do not exist for financial tables. Rollback steps: freeze further trains → redeploy N−1 (web+workers, full roll) → re-run post-deploy verification → incident record. Data written by N's ENABLE-phase features remains (TOLERATE guarantees N−1 reads it safely); genuinely bad data is corrected forward via typed compensating processes, never rollback-deletion. The frontend kill-switch (`frontend/07 §8`) covers the rare client-side force-off. Rollback drills: per release-train candidate in staging (`infrastructure/02 §3`), timed.


---

<a id="src098-s008"></a>

## SRC098-S008 — 5. Emergency ("hotfix") path

Original source lines 43–46. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Emergency ("hotfix") path

Same pipeline, expedited review quorum; no stage skipping for financial code (the pipeline *is* the safety argument); config-tunable mitigations (throttles, emergency controls, feature flags) are the true fast path and are preferred over emergency code deploys.


---

<a id="src098-s009"></a>

## SRC098-S009 — 6. Tests / acceptance criteria

Original source lines 47–50. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Tests / acceptance criteria

Pipeline-stage presence enforced by branch protection; rolling-window bidirectional compatibility test (staging: N binaries vs N+1 schema and inverse, `database/11 §10`); rollback drill timing tracked; sequencing lint (one-phase-per-train rule machine-checked from migration metadata). Acceptance: V3 dispositioned and the deploy-order rule finalized in this document's next revision; zero financial hotfixes bypassing stages (audit).


---

<a id="src098-s010"></a>

## SRC098-S010 — 7. Dependencies

Original source lines 51–54. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`database/11`, `security/12`, `implementation/06`, `infrastructure/01/02/06`, `frontend/01/07`, `operations/04` (bad-deployment runbook).


---

<a id="src098-s011"></a>

## SRC098-S011 — 8. Release 2.0 compatibility floor

Original source lines 55–58. Mapping: document-level fallback. Review queue: E0.04, E0.06, E16.06, E18.03, U0.03, U18.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Release 2.0 compatibility floor

The transfer entry types, obligation-resolution states and reconciliation v2 are one coordinated capability migration (`database/11`). Before enabling writers, every web/worker/import/recovery path must tolerate the new rows and enforce report admission. Record the oldest compatible rollback artifact in the release manifest; an older binary that lacks writer admission or paired-transfer semantics is not a valid N−1 target. Roll back to the recorded compatible build, keep new entry gated, and repair existing financial state only forward. Published revisions and notices survive rollback.
