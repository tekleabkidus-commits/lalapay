---
doc_id: security/12
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---

# SECURITY 12 — SECURE SDLC
## Security integrated into the development lifecycle: gates, blocking rules, provenance

**Classification:** NORMATIVE for the security gates and their blocking rules. Pipeline mechanics: `infrastructure/11` (owner); code-review specifics: `implementation/04`; this document owns the security half of the gate contents.
**Source requirements:** master prompt §36; Spec §37A.17–37A.19; `infrastructure/11 §1`.

---

## 1. The gated pipeline (security view of `infrastructure/11 §1`)

```text
PR → tests → SAST → dependency scan → secret scan → migration safety →
tenant-isolation tests → security tests → staging → DAST → concurrency/race
tests → provider certification (adapters) → approval → deploy
High/critical findings BLOCK at their stage, without a risk-acceptance override.
Only low-severity findings may use the signed, time-boxed process in §3.
```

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

## 3. Blocking rules (normative)

High/critical security findings block; financial-integrity findings are critical-by-default; a failing tenant-isolation, race, or migration-safety test blocks regardless of severity label (these classes have no acceptable-risk tier — they're correctness). Risk-acceptance overrides exist only for genuinely low-severity findings, are signed by the security owner, time-boxed, and tracked to closure (`security/01 §5` residual register).

## 4. Provenance & change integrity

Signed commits/CI provenance on artifacts; CODEOWNERS on: financial core (`backend/04`, `database/03`), cross-tenant code (`backend/07 §8`), security configs, secret-resolver, migration lint, capability declarations — changes require owner review (the `backend/07 §8` / master-prompt §13 requirement operationalized). Financial-PR checklist (`implementation/04`) is a mandatory gate for `backend/03 §4` inventory changes.

## 5. Continuous posture

Dependency advisories re-scanned on schedule (not just at PR — new CVEs against shipped deps alert); pentest findings feed the permanent suite (`security/10 §5`); the VERIFY register (`infrastructure/01 §3`) and residual register are reviewed each release train.

## 6. Acceptance criteria

Every §2 stage wired and blocking per §3; CODEOWNERS covers the §4 list (audit); risk-acceptance process has zero untracked overrides; the four no-acceptable-risk classes (isolation, race, migration-safety, financial-integrity) provably cannot merge red (branch-protection + gate test).

## 7. Dependencies

`infrastructure/11`, `implementation/03/04/06`, `qa/06/07/09`, `security/03/04/06/09/10`, `database/11`, `domains/19`.
