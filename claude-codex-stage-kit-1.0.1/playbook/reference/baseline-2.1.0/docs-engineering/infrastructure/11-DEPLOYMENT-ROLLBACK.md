---
doc_id: infrastructure/11
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# INFRASTRUCTURE 11 — DEPLOYMENT & ROLLBACK
## The release pipeline, sequencing rules, and the rollback contract

**Classification:** NORMATIVE. Owns pipeline shape and rollback procedure; migration-phase rules owned by `database/11` (consumed here); gate contents by `security/12` and `implementation/06`.
**Source requirements:** Spec §37A.17 (pipeline), §29.15.10–11; `database/11 §3/§6`, `infrastructure/01 §3` (V3), `frontend/07 §8`.

---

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

## 2. Production sequencing (normative)

Rolling deploys; **release trains carry at most one migration phase per financial table set** (`database/11 §3` phases mapped to trains: EXPAND train → TOLERATE train → ENABLE train → CONTRACT train; non-financial changes may compress phases with review). Deploy-order (migrate-before-code vs after) fixed once V3 verifies platform behavior (`VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`); until then the rule is conservative: migrations are EXPAND-safe for the running version *and* the incoming version, so either order is safe (this is exactly what the phase discipline buys). Worker fleets fully roll before any ENABLE-phase activation (`infrastructure/06 §4`); frontend deploys honor the iframe asset-retention window (`frontend/01 §3`).

## 3. Post-deploy verification

Automated: smoke suite on golden journeys, error-rate/latency deltas vs baseline, outbox lag, financial-recovery age, reconciliation quick-suite trigger; time-boxed observation window before the train is marked green; regressions inside the window auto-recommend rollback.

## 4. Rollback contract (normative)

**Application rollback is the mechanism; schema rollback is not** (`database/11 §6`): redeploy release N−1 (always schema-compatible by CONTRACT lag); down-migrations do not exist for financial tables. Rollback steps: freeze further trains → redeploy N−1 (web+workers, full roll) → re-run post-deploy verification → incident record. Data written by N's ENABLE-phase features remains (TOLERATE guarantees N−1 reads it safely); genuinely bad data is corrected forward via typed compensating processes, never rollback-deletion. The frontend kill-switch (`frontend/07 §8`) covers the rare client-side force-off. Rollback drills: per release-train candidate in staging (`infrastructure/02 §3`), timed.

## 5. Emergency ("hotfix") path

Same pipeline, expedited review quorum; no stage skipping for financial code (the pipeline *is* the safety argument); config-tunable mitigations (throttles, emergency controls, feature flags) are the true fast path and are preferred over emergency code deploys.

## 6. Tests / acceptance criteria

Pipeline-stage presence enforced by branch protection; rolling-window bidirectional compatibility test (staging: N binaries vs N+1 schema and inverse, `database/11 §10`); rollback drill timing tracked; sequencing lint (one-phase-per-train rule machine-checked from migration metadata). Acceptance: V3 dispositioned and the deploy-order rule finalized in this document's next revision; zero financial hotfixes bypassing stages (audit).

## 7. Dependencies

`database/11`, `security/12`, `implementation/06`, `infrastructure/01/02/06`, `frontend/01/07`, `operations/04` (bad-deployment runbook).

## 8. Release 2.0 compatibility floor

The transfer entry types, obligation-resolution states and reconciliation v2 are one coordinated capability migration (`database/11`). Before enabling writers, every web/worker/import/recovery path must tolerate the new rows and enforce report admission. Record the oldest compatible rollback artifact in the release manifest; an older binary that lacks writer admission or paired-transfer semantics is not a valid N−1 target. Roll back to the recorded compatible build, keep new entry gated, and repair existing financial state only forward. Published revisions and notices survive rollback.

