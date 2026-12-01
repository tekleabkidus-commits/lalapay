# Temporary local workflow verification

Use a disposable Linux environment for each operator and trusted, reviewed Git objects only. The runner creates separate full Git clones, virtual environments, home, temp and evidence directories for each job. Job code can access files available to the OS user. Use a credential-free VM or container for untrusted input. Retain the exact OS and interpreter build and the same verified wheels for reproduction. A change to any active workflow's bytes or an unknown workflow requires review of checkout, setup, commands, timeouts and artifact semantics.

## Replay

Use the existing full local Git repository containing the exact target. Fetch PR head and merge refs while they are available and retain their objects. Install CPython 3.14.3 with SQLite FTS5. Set REPO to the full checkout, TARGET to its 40-character test object and RUNNER to this version of replay.py. In a new private working directory run

```sh
umask 077
python3.14 -m venv driver
git -C "$REPO" show "$TARGET:application/tooling/baseline/requirements.lock.txt" > requirements.lock.txt
driver/bin/python -m pip download --only-binary=:all: -r requirements.lock.txt -d wheels
sha256sum wheels/* > wheels.sha256
driver/bin/python -m pip install --no-index --find-links wheels PyYAML==6.0.3
driver/bin/python "$RUNNER" --repo "$REPO" --commit "$TARGET" --wheels wheels --output attempt-01
(cd attempt-01 && sha256sum -c SHA256SUMS)
```

The reviewed workflow supplies the commands, step environment and job time limits. The runner uses local checkout and artifact retention, disables credential persistence and installs from the retained wheelhouse. Local Linux and Python versions are recorded for the jobs that use the runner's default Python on GitHub. Review every command result, nested test counts, skips and retained artifact. An interrupted run remains incomplete. Preserve failures and use a fresh output path for every attempt. A retry after a failed prerequisite can produce diagnostic results only. Raw logs and packets belong in private evidence storage.

## Work-package gates

Run the active workflows on each exact work-package commit, and verify the PR merge-test object separately. Keep the SQLite index and task packets tied to the docs review branch until integration. If the package uses requirements selected there, record both SHAs. Resolve candidate dispositions against the complete sources and the task acceptance criteria.

For Foundation changes use application/tooling/ci/README.md and the existing fixed Foundation runner with the actual diff base. Its proposed workflow is review-only. Preserve blocked lanes and its nonzero aggregate. For frontend changes use the locked project environment, frontend/package.json verification and the applicable Playwright suites, current artifacts and boundary/accessibility/device/locale evidence. Financial, tenant/security, dependency and secret scans, real PostgreSQL and deployment checks retain their existing source-defined scopes and owner prerequisites. Document applicability in each handoff.

A separate reviewer must obtain the same commits in an independent environment, verify runner, interpreter, workflow and wheel identities, run mandatory commands, compare test counts, substantive dispositions and deterministic packet hashes, and return their own evidence manifest. Different timestamps, paths and run IDs produce different evidence hashes. A same-host review must identify shared runtime dependencies. The supervisor retains the integration decision.

Record the hosted run ID, event, head, base/merge identity when applicable, workflow and attempt per outstanding run. On billing recovery rerun original runs on GitHub, verifying event and revision before and after. Preserve real failures. An expired or unavailable original run stays outstanding until an exact-commit hosted equivalent is verified. Record hosted job conclusions and artifacts separately. Keep PR #1 open through independent review, provenance and required integration checks.
