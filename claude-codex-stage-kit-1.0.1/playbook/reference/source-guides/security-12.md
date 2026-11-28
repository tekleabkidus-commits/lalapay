# Source guide — security/12

Baseline version: **1.1.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/security/12-SECURE-SDLC.md](../baseline-2.1.0/docs-engineering/security/12-SECURE-SDLC.md). SHA-256: `39416375cf3ff3904bbef2d9f7c75700046b3c64e796cb77bf2bad9a3a192462`.

Primary planning allocation: [E0](../../engineering/E00/README.md). Consuming work packages: [E0.06](../../engineering/E00/E0.06/README.md), [E16.02](../../engineering/E16/E16.02/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC134-S001: Document preamble and metadata](#src134-s001)
- [SRC134-S002: SECURITY 12 — SECURE SDLC](#src134-s002)
- [SRC134-S003: Security integrated into the development lifecycle: gates, blocking rules, provenance](#src134-s003)
- [SRC134-S004: 1. The gated pipeline (security view of `infrastructure/11 §1`)](#src134-s004)
- [SRC134-S005: 2. Per-stage security content (normative)](#src134-s005)
- [SRC134-S006: 3. Blocking rules (normative)](#src134-s006)
- [SRC134-S007: 4. Provenance & change integrity](#src134-s007)
- [SRC134-S008: 5. Continuous posture](#src134-s008)
- [SRC134-S009: 6. Acceptance criteria](#src134-s009)
- [SRC134-S010: 7. Dependencies](#src134-s010)

<a id="src134-s001"></a>

## SRC134-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: security/12
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---


---

<a id="src134-s002"></a>

## SRC134-S002 — SECURITY 12 — SECURE SDLC

Original source lines 10–10. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# SECURITY 12 — SECURE SDLC

---

<a id="src134-s003"></a>

## SRC134-S003 — Security integrated into the development lifecycle: gates, blocking rules, provenance

Original source lines 11–17. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Security integrated into the development lifecycle: gates, blocking rules, provenance

**Classification:** NORMATIVE for the security gates and their blocking rules. Pipeline mechanics: `infrastructure/11` (owner); code-review specifics: `implementation/04`; this document owns the security half of the gate contents.
**Source requirements:** master prompt §36; Spec §37A.17–37A.19; `infrastructure/11 §1`.

---


---

<a id="src134-s004"></a>

## SRC134-S004 — 1. The gated pipeline (security view of `infrastructure/11 §1`)

Original source lines 18–27. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. The gated pipeline (security view of `infrastructure/11 §1`)

```text
PR → tests → SAST → dependency scan → secret scan → migration safety →
tenant-isolation tests → security tests → staging → DAST → concurrency/race
tests → provider certification (adapters) → approval → deploy
High/critical findings BLOCK at their stage, without a risk-acceptance override.
Only low-severity findings may use the signed, time-boxed process in §3.
```


---

<a id="src134-s005"></a>

## SRC134-S005 — 2. Per-stage security content (normative)

Original source lines 28–39. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Per-stage security content (normative)

- **SAST**: static analysis + the architecture/lint rules that are security-relevant (raw-HTML ban, raw-SQL flags, `env()`-outside-config, dispatch-in-closure, no-observer-writes, tenant-scope parity, secret-resolver single-path) — many "security" bugs are caught as architecture violations here.
- **Dependency scan**: advisory gating (`frontend/09 §8` + backend equivalent); lockfile integrity; postinstall-disabled CI installs.
- **Secret scan**: repo + diff + built-artifact scans (`security/09 §1`); any hit blocks + rotates.
- **Migration safety**: the `database/11 §4` lint (financial-table mutation ban, native-enum ban, float ban, phase discipline).
- **Tenant-isolation tests**: the `qa/07` suite from the `security/04 §3` inventory (gating).
- **Security tests**: `qa/09` (the `security/06 §2` class matrix) + authz matrices (`security/03 §9`).
- **DAST** (staging): the `security/10 §2` scanner mapping.
- **Concurrency/race**: `qa/06` + the `security/10 §3` harnesses run as gates for financial-touching changes.
- **Provider certification**: `domains/19 §9` for any adapter change.


---

<a id="src134-s006"></a>

## SRC134-S006 — 3. Blocking rules (normative)

Original source lines 40–43. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Blocking rules (normative)

High/critical security findings block; financial-integrity findings are critical-by-default; a failing tenant-isolation, race, or migration-safety test blocks regardless of severity label (these classes have no acceptable-risk tier — they're correctness). Risk-acceptance overrides exist only for genuinely low-severity findings, are signed by the security owner, time-boxed, and tracked to closure (`security/01 §5` residual register).


---

<a id="src134-s007"></a>

## SRC134-S007 — 4. Provenance & change integrity

Original source lines 44–47. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Provenance & change integrity

Signed commits/CI provenance on artifacts; CODEOWNERS on: financial core (`backend/04`, `database/03`), cross-tenant code (`backend/07 §8`), security configs, secret-resolver, migration lint, capability declarations — changes require owner review (the `backend/07 §8` / master-prompt §13 requirement operationalized). Financial-PR checklist (`implementation/04`) is a mandatory gate for `backend/03 §4` inventory changes.


---

<a id="src134-s008"></a>

## SRC134-S008 — 5. Continuous posture

Original source lines 48–51. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Continuous posture

Dependency advisories re-scanned on schedule (not just at PR — new CVEs against shipped deps alert); pentest findings feed the permanent suite (`security/10 §5`); the VERIFY register (`infrastructure/01 §3`) and residual register are reviewed each release train.


---

<a id="src134-s009"></a>

## SRC134-S009 — 6. Acceptance criteria

Original source lines 52–55. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Acceptance criteria

Every §2 stage wired and blocking per §3; CODEOWNERS covers the §4 list (audit); risk-acceptance process has zero untracked overrides; the four no-acceptable-risk classes (isolation, race, migration-safety, financial-integrity) provably cannot merge red (branch-protection + gate test).


---

<a id="src134-s010"></a>

## SRC134-S010 — 7. Dependencies

Original source lines 56–58. Mapping: document-level fallback. Review queue: E0.06, E16.02. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Dependencies

`infrastructure/11`, `implementation/03/04/06`, `qa/06/07/09`, `security/03/04/06/09/10`, `database/11`, `domains/19`.
