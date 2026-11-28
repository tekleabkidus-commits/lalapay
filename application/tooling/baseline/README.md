# E0.01 baseline verification

From the workspace root, install `application/tooling/baseline/requirements.lock.txt` into an isolated Python environment, then run:

```text
python -B application/tooling/baseline/verify_baseline.py --workspace-root .
```

The wrapper checks pinned root/package manifests, all 160 source documents, all 172 package files and byte equivalence with `outputs/LalaPay-2.1.0-Updated-Documentation.zip`. It then invokes the frozen verifier, its 23 regressions, and sibling `test_e001_literal_acceptance.py`. Original source bytes are checked again afterward. Durable evidence uses a new timestamp/UUID directory under `evidence/e0/E0.01`; isolated mutation copies use a separate short Temp directory recorded in run.json to avoid Windows path limits. Frozen documents and existing evidence are never replaced.

Use `--evidence-root PATH` to place those new run directories elsewhere. Supply `--previous-baseline PATH` only for an actual prior package with its own root manifest and original bytes. Without it, historical comparison is explicitly NOT_RUN and the result is PASS_WITH_SKIPS when all available checks pass. No editing skip flags are exposed. Missing archive, hash mismatch, dependency drift, failed commands, zero discovered probes or missing required regressions fail the lane. Additional unittest scripts can be supplied through repeatable `--acceptance-probe PATH`; the mandatory three-test sibling suite always runs first, with its count and hash recorded separately. Resolved duplicate paths run once. A passing extra cannot conceal a failed or empty mandatory suite.

Git identity is evidence metadata, separate from source hash integrity. An unavailable executable produces explicit UNAVAILABLE fields and a structured run.json, with PASS_WITH_SKIPS if the source/tests otherwise pass. Unexpected metadata errors produce structured FAIL and source-preservation evidence. No branch/revision is invented. This does not waive repository identity before an actual release/integration acceptance.

Run `python -B application/tooling/baseline/test_verify_baseline_orchestration.py` from the workspace with the same locked runtime for the ten wrapper regressions. Actual mandatory/frozen suites run on preserved source with short, isolated case directories. Intentional failing/empty probes and a child-environment missing Git PATH validate failure reporting. Outputs go to a fresh evidence/e0/wrapper directory; CI supplies its own evidence path. These wrapper tests are separate from the required26 documentary checks and from all application/runtime acceptance.

The workflow belongs at workspace `.github/workflows/documentation-baseline.yml`, with `application/`, `documentation/` and `outputs/` as siblings. Preserve frozen source bytes at checkout (including their actual line endings), or the pins correctly fail. Workflow configuration is not remote CI evidence. This lane verifies documentation, not the broader E0.06 CI, financial application behavior, human approval or deployment.

Action commit identities were resolved read-only from the official actions repositories with `git ls-remote` for checkout v4, setup-python v5 and upload-artifact v4. Exact dependency versions came from the supplied `work/.venv` environment. A fresh Linux install and hosted execution still require actual CI evidence.
