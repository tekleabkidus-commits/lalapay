# S1B-REV-050 — focused secret-scan repair retest

**Disposition: PASS within the immutable050 repair scope. SCN049-F01 and SCN049-F02 pass independent retest; closure is recommended pending the lead verification required by the recorded049 disposition. No new actionable finding.** Original049 remains historically REPAIR REQUIRED, with its reports, failures and disqualified control claims unchanged. Accepted048 is unchanged.

## Repair verified

**SCN049-F01:** the unchanged original B049 directory and Git probes now pass against the repaired wrapper and exact pinned Gitleaks8.30.1 executable. Before any native ignore, the directory, Git-history and stdin-diff scans retain genuine github-pat findings with native exit20. Adding the same synthetic native fingerprints now yields policy FAIL with `ignore_policy_failed=true` and `scanner_started=false`. Source and ignore bytes are preserved. No policy denial is labeled as detection.

The implementation checks native ignore entries at the directory/file-parent and Git/stdin working-directory locations and verifies its controlled ignore is an empty regular file. It repeats the checks after scanner execution and before accepting a zero-byte diff. Missing tools and malformed output remain failures. The four-path delta changes no scanner rule, ignore exception, CI runner or source policy. The documented stable-input assumption is accurate: before/after checks are not an atomic defense against a hostile concurrent filesystem actor.

**SCN049-F02:** actual stdin findings now retain `<stdin>`, `STDIN_STREAM_LINE`, the SHA256 of the bytes actually supplied and their observed stream line. The real Git diff probe retains a finding at patch-stream line7 with native exit20, rather than the old malformed-report reason. File/Git findings keep their existing nonempty path validation and original fingerprint format. The general parser still rejects an empty File without explicit stream context; this is intentional, so the original context-free F02 test is not falsely relabeled as an unchanged passing probe.

The new detection predicate requires an actual started scanner, native exit20, a consistent positive finding count and the expected rule, and excludes ignore-policy failures. The strengthened Git control requires this evidence for both negative modes. Its old status-only assertion was replaced in the current helper, while the original run and helper remain preserved. Caller-known stream identity supplies truthful location context without exposing matched values or inventing a source-file line.

## Independent execution

Six captured B commands all exit0 with unchanged823 copied application inputs. Exact commands and raw bytes are in `commands.json` and `logs/`.

| Check | Result |
| --- | --- |
| Final policy suite | 14 tests PASS |
| Unchanged B049 directory probe | PASS; genuine finding followed by preserving pre-scan policy denial |
| Unchanged B049 Git probe | PASS; real history/diff findings followed by preserving pre-scan denials |
| Additional independent boundaries | 28 checks PASS, including three actual native stdin streams |
| Fixed secret lane through unchanged runner | Expected BLOCKED/child exit2 retained; parent control PASS |
| Evidence/provenance/preservation audit | PASS |

Raw log SHA256 values for the original directory and Git retests are respectively `9c05596edcce964787f188f32988f1be4523b8f934363f89a50839f309089dc9` and `0d87ecad44a6767132799e119f09a1cbe1d8734087c64545505efff4c2008d1b`. The probes are byte-identical to their sealed B049 originals; their fixed descriptive text is historical, while each run's actual implementation is bound by its copied input list.

`probes/repair_boundaries.py` independently checks three real streams with different bytes/line positions, distinct stream-bound fingerprints, strict rejection of absent/invalid stream context, unchanged filesystem fingerprints, ten false-detection variants, real file-parent/directory/controlled-ignore denials before any command and a simulated controlled-file change after command return. It also checks that the original probes' pre-ignore FAILs contain real expected findings, while their later FAILs are policy denials. Its raw log SHA256 is `87d0ef1890cdfdc465721e0100d9bf54312f67900523f37e6b7c9a3af98c2d3b`.

The actual fixed secret lane passes22 nonempty copied-source partitions, four frozen039 artifact trees and the enhanced detection/native-ignore control. It remains BLOCKED for repository history, diff, current frontend build and intended backend release artifact. The unchanged runner preserves exit2/BLOCKED. Aggregate checks using that real result and a real ignore denial use explicitly synthetic peer-lane statuses; they do not claim those other lanes ran. Raw parent log SHA256: `ce2a516236121d3acdd43e457752a6099d2f03eec3c0df8dcc0ccd586c0635e4`.

No PHP, dependency/advisory, migration or full Foundation suite was rerun for this four-file Python/tooling repair. The earlier049 integrated373/3917 application result retains its original snapshot and limits. B's source copy contains public captured inputs only, not reconstructed environment material.

## Identity, evidence and history

- REQ050 manifest: **2,020 members**, SHA256 `39d0540887ef5943ee1f5df05d7bb85b2bb15183797019ff073048e3862db7aa`.
- ZIP: `outputs/LalaPay-E0-Secret-Scan-Repair-Checkpoint-050.zip`; **13,651,134 bytes /2,022 unique members**, SHA256 `8d9fa7c0a2e0732bf46b1a1b3344f49871f8ab717e63e4e871a619e9c800b8ea`.
- Freeze receipt SHA256 `cbdc8ab898682b0ddaeb48842fecbb3b3b28ea32f31bcb44eb1e2d117830e82d`.

B verified and copied every frozen member, reviewed the complete four-file delta and byte-compared every ZIP member. The823 application inputs differ from049 only in scan_gates.py, scan_policy.py, test_scan_policy.py and their README. PHP/SQL/locks/CI runner, toolchain pins, source and frontend inputs are unchanged.

The six governing source bodies retain their exact approved-inventory/original2.1.0 identities. The included upstream root.go/stdin.go/license identities match their retrieval records; their loader and stdin behavior agrees with the already inspected pinned implementation and the actual scanner counterexamples. This is not independent binary-build or signing attestation. Gitleaks executable SHA256 remains `17157e2ee8b76fc8b1d8bee607a250e34b8a8023c8bc81822d4b5ee4d78fcb7c`; all156 frozen frontend files remain bound to the owner-provided manifest.

`evidence-audit.json` verifies all12 author captures and **9,876 application-input joins**, all **275 blobs (260 input versions +15 predecessor handoffs)**, one capture-helper version and both failed reproductions. The first823-input reproduction exactly equals frozen049. Every intermediate application difference stays within the four reviewed paths; final Git/policy/secret-lane commands match the final inputs. Extra helper versions and raw command logs remain individually bound.

Both original failures were read and verified: F01's token becomes clean under a native ignore before repair; F02's real empty-File stdin finding is rejected before repair. The first F01-phase Git control recorded PASS despite the F02 parser failure. `PROOF-DISPOSITIONS.json` explicitly marks that stdin detection proof NOT ESTABLISHED; its actual native-ignore/root-denial observations remain separately qualified. The final control requires actual exit20/expected findings and correct stream identity. B verified both historical and final records plus the exact helper strengthening; no old PASS string or failure was rewritten. B encountered no test/helper failure in this retest.

Preservation covers all **1,920 frozen049 members**, its exact original ZIP and all **354 sealed B049 evidence entries**. B also verified65 separately bound original B synthetic-input identities and70 author synthetic-input identities against their retained local bytes. Those raw never-issued inputs/Git objects are excluded from safe exported reports; their identities and safe observations are retained.

Every one of15 frozen050 handoffs equals its complete A61 predecessor plus the identical single A62 append. A62 correctly reconciles both B049 findings and the lead's REPAIR REQUIRED disposition once, leaving them pending at capture. It does not duplicate accepted048 or earlier closures. This review provides the independent passing retest for the lead's remaining verification and the next authorized scoped reconciliation.

## Remaining limits and handoff

The recorded lead disposition requires independent retest **and lead verification** before closure. Independent retest is now complete; send this exact report and seal to the lead for that remaining step. No further source repair or broad rerun is requested by B, and no new repair finding remains after this scoped retest.

Full E0.06/E0, all18 actual PostgreSQL cases, SUP-G004 A/B/C, qualified/hosted/security/current-artifact/signed-remote/CODEOWNERS/health D1-D3/deployment-N−1 requirements remain open. Source2.1.0 and approved Playbook/Kit1.0.1 remain active; candidate3.0.0-r3 remains not adopted. B performed only isolated local scanner/test/evidence work and synthetic unsigned Git controls; no actual credential, database, application Git commit, provider, financial, worker/publisher, hosted or deployment operation occurred.
