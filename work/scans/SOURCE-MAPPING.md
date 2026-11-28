# Verified source clauses for this package

The six complete source bodies listed in SOURCE-IDENTITIES.json were compared byte-for-byte with both the approved Playbook inventory and original documentation tree. Section titles and contents were read before selecting the implementation. No source2.1.0 file was edited.

| Source clause | Actual contents and implementation consequence |
| --- | --- |
| security/12 sections1–2 | Pipeline security gates; static, dependency/lock and script-disabled installs; repository/diff/built-artifact secret scans; migration/isolation/security obligations. Composer/npm/Gitleaks provide actual commands. Missing Git/artifact/database/security scope stays blocked. |
| security/12 section3 | Severity/correctness blocking and signed time-limited low-risk exceptions. All findings block in this implementation because no exception was supplied; no invented severity downgrade. |
| security/12 section4 | Signed changes/build provenance, CODEOWNERS and owner review for sensitive changes. Local hashes are not those approvals. Proposed CI remains inactive pending real ownership and provenance. |
| security/09 section1 | Secret references only; material cannot enter database/config/log/code/client bundles. Scanner output projects safe locations; the verified public checksum is a documented false positive, not a secret exemption. |
| frontend/09 section8 | Pinned frontend dependencies, advisory checks, bundled/self-hosted assets, checkout bundle review and disabled lifecycle scripts. Frozen owner inputs and actual npm controls cover the available subset; no current UI release claim. |
| backend/02 sections2–3 | Section2 explains top-level layout and module folders over separate Composer packages. Section3 is the worked per-module skeleton. Neither provides a separate audit policy; shared security/12 section2 governs backend dependency auditing. No backend policy was invented from a filename. |
| infrastructure/11 sections1/4/6 | Required deployment pipeline, application rollback with forward-only schema, branch/acceptance checks. All ten Foundation lanes remain visible; database/remote/deployed rehearsal is not replaced by local source checks. |
| database/11 sections4/6–8 | Migration/static and execution/compatibility evidence obligations. Four real migration files are linted; all18 actual PostgreSQL cases remain NOT_RUN/BLOCKED. |

Current tasks advanced are E0.06's actual scan/enforcement and orchestration preparation (AC01, DEL01/02/04, STEP02/03/06, AC02/05 as applicable). This mapping does not close complete acceptance clauses whose source-required scope remains absent. Approved Playbook/Kit mapping corrections for F-001/F-002/F-004 and F-003 reuse clarification remain unchanged in their adopted1.0.1 packages.
