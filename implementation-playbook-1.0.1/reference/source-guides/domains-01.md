# Source guide — domains/01

Baseline version: **2.0.0**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/domains/01-TENANCY.md](../baseline-2.1.0/docs-engineering/domains/01-TENANCY.md). SHA-256: `4b71e3ae736f1e4bb3d811928182fc3f334be49bccd6f17267bc9697a8500a22`.

Primary planning allocation: [E1](../../engineering/E01/README.md). Consuming work packages: [E1.02](../../engineering/E01/E1.02/README.md), [E1.03](../../engineering/E01/E1.03/README.md), [E1.04](../../engineering/E01/E1.04/README.md), [E1.06](../../engineering/E01/E1.06/README.md), [E2.03](../../engineering/E02/E2.03/README.md), [U1.01](../../ui/U01/U1.01/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U1.03](../../ui/U01/U1.03/README.md), [U1.04](../../ui/U01/U1.04/README.md), [U1.05](../../ui/U01/U1.05/README.md), [U2.03](../../ui/U02/U2.03/README.md), [U14.12](../../ui/U14/U14.12/README.md), [U18.01](../../ui/U18/U18.01/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC039-S001: Document preamble and metadata](#src039-s001)
- [SRC039-S002: DOMAINS 01 — TENANCY](#src039-s002)
- [SRC039-S003: Tenant lifecycle, onboarding, settings/branding governance, suspension semantics, offboarding](#src039-s003)
- [SRC039-S004: 1. Purpose](#src039-s004)
- [SRC039-S005: 2. Lifecycle](#src039-s005)
- [SRC039-S006: 3. Onboarding pipeline (normative sequence)](#src039-s006)
- [SRC039-S007: 4. Settings model](#src039-s007)
- [SRC039-S008: 5. Branding](#src039-s008)
- [SRC039-S009: 6. Offboarding (checklist-gated, normative)](#src039-s009)
- [SRC039-S010: 7. Authorization / Errors / Concurrency](#src039-s010)
- [SRC039-S011: 8. Observability / Tests](#src039-s011)
- [SRC039-S012: 9. Dependencies](#src039-s012)
- [SRC039-S013: 10. New feature lifecycle and retention](#src039-s013)

<a id="src039-s001"></a>

## SRC039-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: domains/01
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---


---

<a id="src039-s002"></a>

## SRC039-S002 — DOMAINS 01 — TENANCY

Original source lines 10–10. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# DOMAINS 01 — TENANCY

---

<a id="src039-s003"></a>

## SRC039-S003 — Tenant lifecycle, onboarding, settings/branding governance, suspension semantics, offboarding

Original source lines 11–17. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Tenant lifecycle, onboarding, settings/branding governance, suspension semantics, offboarding

**Classification:** NORMATIVE. Normative owner of tenant lifecycle and onboarding/offboarding pipelines. Context mechanics: `backend/07` (owned there). Tables: `database/02 §4.1/§5.1`. SaaS UI: `frontend/04 §2`.
**Source requirements:** Spec §2, §4 (all), §6–§7, §48.3; `domains/06 §13`, `domains/11 §5`.

---


---

<a id="src039-s004"></a>

## SRC039-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Define what a tenant *is* operationally: how one comes to exist correctly configured, what its settings/branding may change and with what fidelity, what suspension actually stops, and how one leaves without stranding money or history.


---

<a id="src039-s005"></a>

## SRC039-S005 — 2. Lifecycle

Original source lines 22–30. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Lifecycle

```text
ACTIVE → SUSPENDED → ACTIVE          (reversible; SaaS action)
ACTIVE|SUSPENDED → OFFBOARDING → TERMINATED   (checklist-gated; one-way)
```

**Suspension semantics (normative):** new checkout sessions refused; new deposits/withdrawals uncreatable; **in-flight transactions continue their state machines to terminal** (the Spec §21 boundary generalized — suspension gates entry, never mutates flight); agent portal read-only banner mode (completions of already-submitted work permitted — mirrors `domains/02 §3` SUSPENDED philosophy at tenant scale); staff backoffice remains available (they must manage the wind-down); scheduled jobs continue (expiries, recovery, reconciliation — correctness doesn't pause). Interpretation fixed here and flagged: tenant suspension ≠ freeze-everything; it is entry-gating plus operational continuity.


---

<a id="src039-s006"></a>

## SRC039-S006 — 3. Onboarding pipeline (normative sequence)

Original source lines 31–34. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Onboarding pipeline (normative sequence)

`saas.tenants.*` create → identity/currency/timezone (currency immutable post-creation in V1 — one operating currency, Spec §4.2) → **seeding transaction**: protected withdrawal reasons (5, `domains/11 §7`), default reason templates, settings defaults, method catalog adoption skeleton, grant boundary baseline, branding defaults plus report-checkpoint bootstrap (`domains/20 §2.9`, `database/02 §5.19`) → **verification response** enumerates seeded artifacts (`api/03 §2`) → iframe config (origins) → provider integration setup + certification gate → staff users/roles → first agents → activation checklist (Health Center green on: seeds verified, ≥1 certified integration, ≥1 boundary-granted admin) → ACTIVE. Partial onboarding is resumable; nothing player-facing works pre-ACTIVE.


---

<a id="src039-s007"></a>

## SRC039-S007 — 4. Settings model

Original source lines 35–38. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Settings model

Typed financially-relevant settings (`database/02 §6`: expiry seconds, SLA seconds, max_reassignments, presence thresholds, player caps, limits defaults) with **history table + snapshot consumption**: live transactions use values snapshotted at their binding moments (expiry duration at assignment — Spec §12.6 — max_reassignments at creation), so settings edits never retro-affect flight. Every edit audited with before/after; financially-relevant edits are dangerous-classed.


---

<a id="src039-s008"></a>

## SRC039-S008 — 5. Branding

Original source lines 39–42. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Branding

Structured fields + asset refs only (never raw HTML — Spec §37A.6 / `frontend/09 §2`); scoped to player iframe + agent portal theming; edits audited; asset uploads through Files pipeline with type/size constraints.


---

<a id="src039-s009"></a>

## SRC039-S009 — 6. Offboarding (checklist-gated, normative)

Original source lines 43–46. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Offboarding (checklist-gated, normative)

OFFBOARDING entered only with: zero non-terminal transactions (or explicit dispositions executed per family — frozen cases resolved, recovery cases closed via runbooks), **PendingReversal obligations dispositioned through `domains/06` and `domains/30`**: collect through Flow 23, or execute an approved full write-off only under a loss-allocation policy; where no policy exists, obligations remain recorded and the offboarding gate cannot silently mark them resolved, float accounts zeroed or residuals documented, exports delivered, retention plan confirmed (Spec §48.3: financial/audit history preserved per legal class — TERMINATED tenants' data is retained, access-restricted, never purged ahead of retention). TERMINATED: all surfaces off, data frozen read-only under SaaS legal-access controls.


---

<a id="src039-s010"></a>

## SRC039-S010 — 7. Authorization / Errors / Concurrency

Original source lines 47–50. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Authorization / Errors / Concurrency

All lifecycle ops SaaS realm (`security/03 §3`); checklist violations return itemized `VALIDATION_FAILED`; lifecycle CAS-guarded; seeding transaction idempotent (re-run completes missing artifacts only).


---

<a id="src039-s011"></a>

## SRC039-S011 — 8. Observability / Tests

Original source lines 51–54. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Observability / Tests

Onboarding funnel metrics; suspension entry-gating verification (session-refusal + flight-continuity scenario test); seeding idempotency + verification contract; settings snapshot-consumption tests (edit mid-flight fixtures per family); offboarding checklist matrix incl. obligation-block; retention-freeze access tests. Acceptance: no tenant reaches ACTIVE without the checklist (gate test); no setting edit affects any bound in-flight value (generated per snapshot-consuming field).


---

<a id="src039-s012"></a>

## SRC039-S012 — 9. Dependencies

Original source lines 55–58. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Dependencies

`backend/07`, `database/02`, `domains/06/11`, `api/03`, `frontend/04`, `operations/01`.


---

<a id="src039-s013"></a>

## SRC039-S013 — 10. New feature lifecycle and retention

Original source lines 59–62. Mapping: document-level fallback. Review queue: E1.02, E1.03, E1.04, E1.06, E2.03, U1.01, U1.02, U1.03, U1.04, U1.05, U2.03, U14.12, U18.01. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. New feature lifecycle and retention

Tenant suspension/offboarding refuses new parent/sub-agent transfer drafts and confirmations. Recovery, statement publication/correction, debt review and guarded correction cases remain available to authorized staff under their own emergency and policy rules. Termination does not erase posted pairs, write-off evidence, external-recovery receipts or published statement revisions. Effective day windows and settings history remain available for reporting; no historical timezone is replaced by the tenant's latest value.
