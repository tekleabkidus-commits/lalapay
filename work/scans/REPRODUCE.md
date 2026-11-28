# Local reproduction and package inspection

First verify the immutable package with `python -B work/scans/verify_package.py <frozen-request-root> <zip-path>`. This is read-only and checks every member plus each15-record preserved prefix. `files-manifest.json`, FINAL-COMMANDS.json, FINAL-APPLICATION-DELTA.json and FINAL-EVIDENCE-SELECTION.json identify the final source versions and safe evidence. The first audit files remain preserved under their original names. Paths in original reports remain their original execution paths; they are not rewritten into a fictitious new run.

The reviewed runtime is Windows x64/Python3.14.3/PHP8.3.30/Composer2.9.5/Node24.14.1/npm11.11.0/Gitleaks8.30.1. The package contains the original identified scanner executable; alternatively the pinned installer verifies/downloads exactly that official release. Actual tool entrypoint hashes and versions are in each dependency execution. Application vendor files remain local and their7804-file identity joins accepted048's sealed list; isolated install metadata is included. No general offline package cache or independent runtime attestation is promised.

From a disposable copy with the identified approved source/frontend snapshot and existing reviewed application dependencies, run the fixed commands:

```text
python -B -m unittest discover -s application/tooling/security -p test_scan_policy.py -v
python -B -m unittest discover -s application/tooling/ci -p test_run_foundation.py -v
python -B application/tooling/security/scan_gates.py dependency_audit --workspace-root . --evidence-root work/scans/review-executions
python -B application/tooling/security/scan_gates.py secret_scan --workspace-root . --evidence-root work/scans/review-executions
python -B application/tooling/ci/run_foundation.py --workspace-root . --evidence-root evidence/e0/review
```

Dependency commands need public advisory/package access and create new script-disabled isolated installs; do not claim saved outputs are a fresh advisory lookup. The final saved-output interpretation is explicitly historical. For an available actual Git comparison, supply its exact existing --diff-base; never initialize/commit the application just to make this lane green. work/scans/run_controls.py instead creates an unmistakably synthetic isolated Git fixture with no remote and verifies actual clean/diff/history enforcement. Its generated token is never issued; raw values are not included in reports or the packet.

Expected current outcomes: dependency COMMAND_PASSED at the recorded fetches, secret BLOCKED for four missing scopes, Foundation BLOCKED/nonzero despite passing available commands. Unexpected failures must be preserved and investigated. Original secret FAIL is the documented verified checksum false positive; source versions and safe finding are included. The initial capture race occurred before any scanner child, not as a completed scan. Existing snapshots/capture helpers/logs remain immutable; new evidence always gets a fresh directory.

Final guards added after the integrated run affected four Python implementation/test files. Final10/14 focused tests, saved-output re-interpretation and final source scan cover them. The integrated373/3917 PHP suite belongs to its original captured application snapshot; no final-source or broader B-probe execution is retroactively claimed. No actual database or hosted command is part of reproduction.
