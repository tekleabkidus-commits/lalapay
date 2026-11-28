# S1B-REV-049 — blocking scans and CI review

**Disposition: REPAIR REQUIRED. SCN049-F01 and SCN049-F02 are OPEN, priority P2.** The frozen package advances real local checks and correctly keeps Foundation BLOCKED, but its secret-scan boundary can report a suppressed finding as clean and its Git negative control can mistake a parser error for successful detection. No code was repaired by B. Accepted048 and DBP047-F01 CLOSED_SCOPED_048 remain unchanged.

## Findings

### SCN049-F01 — target-local ignores bypass the mandatory scan

Affected: `application/tooling/security/scan_gates.py:139` and the corresponding Git/stdin flags at line162.

The explicitly empty `--gitleaks-ignore-path` does not disable the pinned scanner's additional target-local ignore loading. B ran the unchanged wrapper with the exact pinned Gitleaks8.30.1 executable against an isolated never-issued token. The first directory scan returned FAIL with one finding. Adding that native fingerprint to the target's `.gitleaksignore`, without changing the token, produced **COMMAND_PASSED, zero findings**. B separately reproduced the same suppression for both actual Git history and stdin diff in a fresh unsigned synthetic repository: an untracked repository-local ignore file made both components clean.

This is the scanner behavior, not a forged report or a replacement command. The pinned upstream [Detector implementation](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/root.go#L295-L299) loads the target-local ignore in addition to the supplied ignore path. Its [stdin command](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/stdin.go#L26-L33) supplies an empty source path, so the working-directory ignore is relevant too. The current single-file metadata canary does not test this boundary. Existing overall missing-scope blockers do not make a falsely clean component acceptable.

Required repair: reject unauthorized native ignore inputs or use a verified isolation strategy across directory, artifact, Git-history and stdin working-directory paths; preserve source/history bytes and retain safe failure evidence. Validate the controlled ignore file as well. Prove the repaired behavior with the actual pinned executable, including clean and genuine finding controls. Do not delete project files or weaken scanner rules to obtain a pass.

Evidence:

- `probes/ignore_bypass.py`, `ignore-bypass-results.json`; failing raw log SHA256 `4f0b74cd469bc40c8847eb6e805bb0d87a5f4ec7649d1243b5c067fefd691470`.
- `probes/git_ignore_bypass.py`, `git-ignore-bypass-results.json`; failing raw log SHA256 `db2b29a951e399ed5125600ae3a63a06d3ae10035c4ce5a12980b5f3c5836bb8`.
- Native pre-ignore history and stdin invocations both returned20 with findings. The final049 diff parser initially classified the stdin report as invalid for the separate F02 reason; after ignore suppression, it accepted the empty native report as clean.

### SCN049-F02 — valid stdin findings are discarded and controls still claim success

Affected: `application/tooling/security/scan_policy.py:65` and the status-only negative expectations in `work/scans/run_controls.py`.

The final nonempty `File` check rejects valid output from Gitleaks `stdin`: the actual pinned scanner returns `File: ""`, a valid positive `StartLine`, a rule and native exit20 for a detected synthetic token. B independently observed one github-pat finding at stream line1; the parser instead raised `Malformed secret finding location`, and `scan_git_scopes` reported only `Invalid/incomplete diff scanner result` without the safe finding details.

The original real-Git control checks only the sequence of FAIL/PASS statuses. Running that unchanged control against final049 code still declared **actual-git-controls COMMAND_PASSED**, although both negative diff results were parser errors rather than interpreted findings. This is fail-closed at the scan gate, but it loses actionable evidence and falsely claims that the intended detection path was verified. The final post-integrated guard therefore was not adequately covered by the saved-output interpretation: the real workspace had no Git diff in that integrated run.

Required repair: use the caller's known stdin/stream context to project a truthful stream location, retaining strict file-location checks for file/Git sources. Require native finding evidence in actual Git negative controls; arbitrary failures, malformed reports and infrastructure errors must not count as successful seeded detection. Keep raw values private.

Evidence: `probes/stdin_finding.py`, `stdin-finding-results.json`; failing raw log SHA256 `c16c1c0585d7521cf386c27b5f1f382f1a6a52ccf3ce6d3f9b9ea27e990d45b2`. Safe native fields and the original control's two error reasons are retained. No token value is printed or included in these reports.

## Immutable scope and source review

- REQ049 manifest: 1,920 members, SHA256 `b92f92c522a3721b829ad620d8daea7cab86a7ac2506f972abbd7c919f3054f9`.
- ZIP: `outputs/LalaPay-E0-Blocking-Scans-CI-Checkpoint-049.zip`; 14,061,166 bytes, 1,922 unique members, SHA256 `6962e1475b3e3c9192b52a695cf972f45217453105fcfa6f1732b1c6d55ee8dd`.
- Freeze receipt SHA256 `286a40630582a5c62e2769b094464b02461e484c3d92b7f996f6a746f1c84c89`.
- B verified and copied every frozen member into a separate packet tree. All 823 application inputs remain unchanged throughout B's checks.

The complete 12-path delta contains eight new security/config files, changes to the fixed CI runner/tests/README and the public checksum metadata representation. B read the full changed implementations, tests, configuration and governing source bodies. PHP, SQL, tenant mutation/proof/logging implementations and dependency locks are unchanged from accepted048.

Six complete source bodies join the approved1.0.1 inventory and actual2.1.0 documentation: security12, security09, infrastructure11, frontend09, backend02 and database11. Security12 §2 governs the shared dependency/secret gates; frontend09 §8 adds frontend lock/install/bundle requirements. Backend02 §2 owns the layout/package rationale and §3 the worked skeleton; neither is an audit policy. The final corrected pointer is accurate. Full tenant/security, deployed, signed/CODEOWNERS and compatibility requirements remain open.

The fixed wrappers use actual script-disabled Composer/npm commands with isolated package-manager settings; they validate tool versions, locks and advisory result/exit consistency. All reported severities block without an exception. The proposed remote configuration remains outside `.github/workflows` with unresolved runner/bootstrap/owner inputs. Its inactive state is explicit. B also consulted the official [Composer CLI](https://getcomposer.org/doc/03-cli.md#audit), [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci/), [npm audit](https://docs.npmjs.com/cli/v11/commands/npm-audit/) and [versioned Gitleaks documentation](https://github.com/gitleaks/gitleaks/blob/v8.30.1/README.md) alongside the actual pinned runtime behavior.

## Independent results

Eight captured B commands have exits **[0,0,0,1,0,0,1,1]**. The three nonzero probes reproduce the two findings above; they are not preparation/helper errors. All raw logs and arguments are in `commands.json` and `logs/`.

| Check | Result and limit |
| --- | --- |
| Final policy suite | 10 tests PASS |
| Final Foundation runner suite | 14 tests PASS |
| Original actual scanner controls | Reported PASS; real source-token and npm advisory enforcement work, but Git diff control success is qualified by F02 |
| Independent copied-source baseline | 22 nonempty source partitions and four frozen frontend artifact trees pass; overall BLOCKED for history/diff/current frontend/backend artifacts |
| Independent nested-report controls | 69 cases PASS: unchanged saved reports, required-scope omissions, duplicates, unknown/empty values, wrong lane/acceptance/exit and out-of-run report paths |
| Independent ignore boundary probes | Directory and real Git/stdin bypasses reproduced; FAIL |
| Independent native stdin/control probe | Native finding misclassification and false control success reproduced; FAIL |
| Evidence/provenance audit | PASS, with findings left OPEN |

The source baseline uses only the 823 copied public application inputs, the 156 frozen frontend files and copied CI source. It does not reconstruct uncaptured environment material or establish a current frontend/backend build. Nested historical report pointers were explicitly rebased into B's separate test fixtures; original logs and report bytes remain unchanged. Fresh npm negative-control output is a new public advisory lookup for the deliberately old synthetic dependency, not a fresh clean application advisory scan. No broad PHP, migration or Foundation rerun was needed for this Python/tooling review.

## Evidence and preservation

`evidence-audit.json` verifies 13 author captures, **10,682 application-input joins**, **276 blobs (261 command-input versions +15 predecessor handoffs)**, two actual capture-helper versions and **174 scanner subprocess metadata records**. Retained public stdout/stderr hashes match; private scanner/diff output has hashes and safe projections, with raw content intentionally absent. Both installer executions join 102 Composer packages and 61 platform-present npm installed metadata entries to their locks. Actual npm audited population94 is a different count. The current7,804 application vendor files exactly match accepted048's sealed identity list; this is a present-time comparison, not signed runtime attestation.

Both saved application Composer/npm advisory results still parse as COMMAND_PASSED with the final parsers at their original fetch times. B verified all1,922 ZIP member bytes and the six source joins. The scanner executable/checksum identities match the pin; its archive checksum joins the included same-release checksum file. The original download archive was not repackaged or independently authenticated as a signed release.

The integrated run belongs to its exact earlier823-input snapshot: configured373 tests/3,917 assertions and available documentary/architecture/static/migration/dependency commands passed; the aggregate remains BLOCKED and the documentary child retains PASS_WITH_SKIPS. Exactly five paths changed afterward: four Python implementation/test files and one README. Their full diffs are preserved under `reviewed-diffs/`; no integrated result was retroactively attached to final bytes. The final source scan and focused tests cover their actual snapshots, subject to the findings above.

The original checksum false positive is accurately identified: all five original path/hash pairs equal the final separated representation and join real approved source bytes. No value or ignore rule was removed to repair that representation. All four author nonzero command outcomes remain retained: original secret FAIL, mandatory-gate integrated BLOCKED and two subsequent source BLOCKED runs. The separate pre-scanner capture race retains its original helper and narrative; no scanner child, input list or raw child log existed for that failed preparation. Its concurrency explanation remains author provenance, not a retrospectively observed B execution.

All1,245 frozen048 files, its original ZIP and all39 sealed B048 evidence entries are preserved. Each of15 frozen049 handoffs equals its complete A60 predecessor plus the identical single A61 append. That append reconciles DBP047-F01 CLOSED_SCOPED_048 once and preserves original047's historical REPAIR REQUIRED state. The earlier APP045 closures are not reopened or duplicated.

## Next action and unchanged gates

A received both concrete findings and is preparing a separate immutable repair. B has not reviewed or accepted that in-progress repair. Keep049, its original failures and this review immutable; retest both findings against the next frozen result. No additional broad suite or repeated acknowledgment is requested.

All18 actual PostgreSQL cases remain NOT_RUN/BLOCKED. Source2.1.0/approved Playbook and Kit1.0.1 remain active; candidate3.0.0-r3 is not adopted. SUP-G004 A/B/C, full E0.06/E0, qualified/hosted/security/current artifact/signed remote/health D1-D3/deployment-N−1 gates remain open. B performed only local review, public documentation/advisory access, pinned scanner execution and clearly isolated unsigned synthetic Git controls; no application Git commit, actual credential, database, financial, provider, worker/publisher or hosted operation occurred.
