# Context integrity and CI boundaries

The new context-only workflow runs `python3 context/check_context.py`. It validates bounded navigation files, local links, active release/stage pointers and current evidence blob identities. It requires no secrets, application startup or third-party access and grants read-only repository permission. A passing check does not prove that the summaries are semantically correct, nor does it grant stage acceptance.

Local use from the root:
- `python3 context/check_context.py` — report missing/stale references and oversized summaries.
- `python3 context/check_context.py --show-anchors` — print current committed Git blob identities after reviewing new evidence. If an anchored source changes, reconcile the relevant summaries with the supervisor, then update the JSON identities. For evidence and index changes in one commit, use the proposed blob IDs from `git hash-object --path=<path> <path>` after verifying Git attributes and staged bytes. Never refresh hashes merely to silence a failure.

Existing application commands are in application/composer.json and frontend/package.json. The existing documentation-baseline workflow remains unchanged. Do not enable a broader hosted application or deployment pipeline until the existing E0 owner/runner/source/provenance and security gates are resolved. The engineering assessment specifies the required checks (documentation, PHP tests, architecture, PHPStan, migration lint, dependency/secret scans, actual tenant/security tests, history/diff/current artifacts, PostgreSQL, deployment/health/rollback). Frontend verification and browser tests remain separate from actual backend/device/AT/production qualification.

Do not invent CODEOWNERS handles or claim branch protection, application test success, remote signing, deployment or stage acceptance. The repository owner and supervisor must establish actual ownership, allowed runners and required checks.
