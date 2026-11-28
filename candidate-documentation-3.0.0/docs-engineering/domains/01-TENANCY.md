---
doc_id: domains/01
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# DOMAINS 01 — TENANCY
## Tenant lifecycle, onboarding, settings/branding governance, suspension semantics, offboarding

**Classification:** NORMATIVE. Normative owner of tenant lifecycle and onboarding/offboarding pipelines. Context mechanics: `backend/07` (owned there). Tables: `database/02 §4.1/§5.1`. SaaS UI: `frontend/04 §2`.
**Source requirements:** Spec §2, §4 (all), §6–§7, §48.3; `domains/06 §13`, `domains/11 §5`.

---

## 1. Purpose

Define what a tenant *is* operationally: how one comes to exist correctly configured, what its settings/branding may change and with what fidelity, what suspension actually stops, and how one leaves without stranding money or history.

## 2. Lifecycle

```text
ACTIVE → SUSPENDED → ACTIVE          (reversible; SaaS action)
ACTIVE|SUSPENDED → OFFBOARDING → TERMINATED   (checklist-gated; one-way)
```

**Suspension semantics (normative):** new checkout sessions refused; new deposits/withdrawals uncreatable; **in-flight transactions continue their state machines to terminal** (the Spec §21 boundary generalized — suspension gates entry, never mutates flight); agent portal read-only banner mode (completions of already-submitted work permitted — mirrors `domains/02 §3` SUSPENDED philosophy at tenant scale); staff backoffice remains available (they must manage the wind-down); scheduled jobs continue (expiries, recovery, reconciliation — correctness doesn't pause). Interpretation fixed here and flagged: tenant suspension ≠ freeze-everything; it is entry-gating plus operational continuity.

## 3. Onboarding pipeline (normative sequence)

`saas.tenants.*` create → identity/currency/timezone (currency immutable post-creation in V1 — one operating currency, Spec §4.2) → **seeding transaction**: protected withdrawal reasons (5, `domains/11 §7`), default reason templates, settings defaults, method catalog adoption skeleton, grant boundary baseline, branding defaults plus report-checkpoint bootstrap (`domains/20 §2.9`, `database/02 §5.19`) → **verification response** enumerates seeded artifacts (`api/03 §2`) → iframe config (origins) → provider integration setup + certification gate → staff users/roles → first agents → activation checklist (Health Center green on: seeds verified, ≥1 certified integration, ≥1 boundary-granted admin) → ACTIVE. Partial onboarding is resumable; nothing player-facing works pre-ACTIVE.

## 4. Settings model

Typed financially-relevant settings (`database/02 §6`: expiry seconds, SLA seconds, max_reassignments, presence thresholds, player caps, limits defaults) with **history table + snapshot consumption**: live transactions use values snapshotted at their binding moments (expiry duration at assignment — Spec §12.6 — max_reassignments at creation), so settings edits never retro-affect flight. Every edit audited with before/after; financially-relevant edits are dangerous-classed.

## 5. Branding

Structured fields + asset refs only (never raw HTML — Spec §37A.6 / `frontend/09 §2`); scoped to player iframe + agent portal theming; edits audited; asset uploads through Files pipeline with type/size constraints.

## 6. Offboarding (checklist-gated, normative)

OFFBOARDING entered only with: zero non-terminal transactions (or explicit dispositions executed per family — frozen cases resolved, recovery cases closed via runbooks), **PendingReversal obligations dispositioned through `domains/06` and `domains/30`**: collect through Flow 23, or execute an approved full write-off only under a loss-allocation policy; where no policy exists, obligations remain recorded and the offboarding gate cannot silently mark them resolved, float accounts zeroed or residuals documented, exports delivered, retention plan confirmed (Spec §48.3: financial/audit history preserved per legal class — TERMINATED tenants' data is retained, access-restricted, never purged ahead of retention). TERMINATED: all surfaces off, data frozen read-only under SaaS legal-access controls.

## 7. Authorization / Errors / Concurrency

All lifecycle ops SaaS realm (`security/03 §3`); checklist violations return itemized `VALIDATION_FAILED`; lifecycle CAS-guarded; seeding transaction idempotent (re-run completes missing artifacts only).

## 8. Observability / Tests

Onboarding funnel metrics; suspension entry-gating verification (session-refusal + flight-continuity scenario test); seeding idempotency + verification contract; settings snapshot-consumption tests (edit mid-flight fixtures per family); offboarding checklist matrix incl. obligation-block; retention-freeze access tests. Acceptance: no tenant reaches ACTIVE without the checklist (gate test); no setting edit affects any bound in-flight value (generated per snapshot-consuming field).

## 9. Dependencies

`backend/07`, `database/02`, `domains/06/11`, `api/03`, `frontend/04`, `operations/01`.

## 10. New feature lifecycle and retention

Tenant suspension/offboarding refuses new parent/sub-agent transfer drafts and confirmations. Recovery, statement publication/correction, debt review and guarded correction cases remain available to authorized staff under their own emergency and policy rules. Termination does not erase posted pairs, write-off evidence, external-recovery receipts or published statement revisions. Effective day windows and settings history remain available for reporting; no historical timezone is replaced by the tenant's latest value.

