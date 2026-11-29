"""Local E0.06 evidence orchestration; incomplete gates always return nonzero."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import re
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import uuid

REQUIRED = (
    'documentation', 'unit_feature', 'architecture', 'static_analysis',
    'migration_lint', 'postgresql_integration', 'dependency_audit',
    'secret_scan', 'security_tenant_tests', 'nonproduction_rehearsal',
)
IGNORED = {'vendor', 'node_modules', '.git', 'storage', 'cache', '.phpunit.cache', '__pycache__'}


@dataclass(frozen=True)
class Lane:
    name: str
    argv: tuple[str, ...] | None
    cwd: Path
    boundary: str
    blocked_reason: str | None = None
    timeout_seconds: float = 300
    scan_report: bool = False


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def save_json(path: Path, value: object) -> None:
    # Each run has an exclusive directory. Earlier runs are never replaced.
    path.write_bytes((json.dumps(value, indent=2) + '\n').encode('utf-8'))


def application_snapshot(app: Path) -> dict[str, str]:
    result = {}
    for directory, children, files in os.walk(app):
        children[:] = sorted(n for n in children if n not in IGNORED
                             and not (Path(directory) == app and n == '.phpstan-cache'))
        for name in sorted(files):
            if (name.startswith('.env') and name != '.env.example') or name.endswith(('.pyc', '.log')):
                continue
            path = Path(directory) / name
            result[path.relative_to(app).as_posix()] = sha(path.read_bytes())
    return result


def plan(workspace: Path, run_dir: Path, diff_base: str | None = None) -> list[Lane]:
    app = workspace / 'application'
    py = sys.executable
    php = shutil.which('php')
    def scan_lane(name: str, boundary: str) -> Lane:
        argv = (py, '-B', str(app / 'tooling/security/scan_gates.py'), name,
                '--workspace-root', str(workspace), '--evidence-root', str(run_dir / 'scans'))
        if name == 'secret_scan' and diff_base is not None:
            argv += ('--diff-base', diff_base)
        return Lane(name, argv, app, boundary, timeout_seconds=1800, scan_report=True)

    def php_lane(name: str, args: tuple[str, ...], boundary: str) -> Lane:
        return Lane(name, (php, *args) if php else None, app, boundary,
                    None if php else 'PHP executable unavailable; lane not executed.')

    return [
        Lane('documentation', (py, '-B', str(app / 'tooling/baseline/verify_baseline.py'),
             '--workspace-root', str(workspace), '--evidence-root', str(run_dir / 'documentation')),
             workspace, 'Pinned 2.1.0 bytes and documentary tests. Nested run.json retains historical-baseline/Git skips; exit zero is not source-comparison or release acceptance.'),
        php_lane('unit_feature', ('vendor/phpunit/phpunit/phpunit', '--cache-directory', str(run_dir / 'phpunit-cache'), '--do-not-cache-result', '--fail-on-warning', '--fail-on-notice', '--fail-on-deprecation', '--fail-on-phpunit-deprecation', '--log-junit', str(run_dir / 'unit-feature.xml')),
                 'Existing configured local unit/feature suites only; no PostgreSQL integration inferred.'),
        php_lane('architecture', ('tools/architecture/check.php',),
                 'Current bounded architecture rules; not a complete interprocedural or financial proof.'),
        php_lane('static_analysis', ('vendor/phpstan/phpstan/phpstan', 'analyse', '--memory-limit=1G', '--no-progress'),
                 'Current PHPStan configuration. Additional source-required security checks remain incomplete.'),
        Lane('migration_lint', (py, '-B', str(app / 'tooling/migrations/migration_lint.py'),
             str(app / 'database/migrations'), '--json', str(run_dir / 'migration-lint.json')),
             app, 'Actual four authored foundation migrations; lint only. Historical empty-directory failures remain preserved; no PostgreSQL execution inferred.'),
        Lane('postgresql_integration', None, app, 'Actual PostgreSQL role/constraint/transaction/rollback evidence.',
             'SUP-G004-A/B open; authenticated fixture and source adoption/qualified review pending. No database run.'),
        scan_lane('dependency_audit', 'Actual isolated script-disabled locked installs, Composer/npm advisories and seeded enforcement; no signed/remote provenance.'),
        scan_lane('secret_scan', 'Actual Gitleaks source/frozen frontend artifacts and seeded enforcement; repository/diff/current release scopes remain explicit blockers where unavailable.'),
        Lane('security_tenant_tests', None, app, 'Required tenant/authz/security suite at its real integration boundary.',
             'E2 and authenticated integration prerequisites incomplete; current resolver unit tests do not satisfy this lane.'),
        Lane('nonproduction_rehearsal', None, app, 'Deployed safe health/readiness and application rollback after EXPAND.',
             'Hosting VERIFY, target identity, actual migrations and deployment/rollback prerequisites unresolved.'),
    ]


def aggregate(results: list[dict], input_changes: list[str]) -> str:
    names = [r['name'] for r in results]
    if len(names) != len(REQUIRED) or set(names) != set(REQUIRED):
        return 'FAIL'
    if input_changes or any(r['status'] == 'FAIL' for r in results):
        return 'FAIL'
    if any(r['status'] != 'COMMAND_PASSED' for r in results):
        return 'BLOCKED'
    return 'COMMANDS_PASSED'


def check_backend_candidate(local, directory):
    """Reconcile a claimed clean scan with the files retained by this invocation."""
    if local['status'] != 'COMMAND_PASSED':
        return

    def evidence(relative):
        path = directory / relative
        if not path.is_file() or path.resolve(strict=True) != path:
            raise ValueError('Expected regular backend candidate evidence')
        return path

    def receipt(relative):
        return json.loads(evidence(relative).read_bytes())

    def successful_command(label):
        record = receipt(label + '.command.json')
        if type(record['exit_code']) is not int or record['exit_code'] != 0 or record['failure_type'] is not None:
            raise ValueError('Missing successful backend candidate command')
        return record

    successful_command('backend-candidate-build')
    successful_command('backend-local-candidate')
    scan = receipt('backend-local-candidate.result.json')
    clean = {'status': 'COMMAND_PASSED', 'scanner_started': True, 'scanner_exit_code': 0,
             'finding_count': 0, 'findings': []}
    for key, expected in clean.items():
        for record in (local, scan):
            if type(record[key]) is not type(expected) or record[key] != expected:
                raise ValueError('Missing clean backend scan')
    if local['name'] != 'backend-local-candidate':
        raise ValueError('Unexpected backend scanner receipt')
    build = receipt('backend-candidate/build/artifact.json')
    profile = json.loads((Path(__file__).resolve().parents[1] / 'security/toolchain.json').read_bytes())['backend_candidate']
    if (build != local['build'] or build['artifact'] != 'backend-runtime.tar.gz'
            or build['provenance'] != 'LOCAL_UNSIGNED' or build['image'] != profile['image']
            or build['distribution_provenance_sha256'] != profile['distribution_provenance_sha256']
            or type(build['production_packages']) is not int or build['production_packages'] < 1
            or type(local['regular_files']) is not int or local['regular_files'] < 1
            or not all(re.fullmatch('[0-9a-f]{40}', build[key]) for key in ('revision', 'application_tree'))
            or not re.fullmatch('[0-9a-f]{64}', build['composer_lock_sha256'])):
        raise ValueError('Invalid backend candidate build identity')
    for label, field in [('revision', 'revision'), ('final-revision', 'revision'), ('tree', 'application_tree')]:
        command_label = 'backend-candidate-' + label
        output = evidence(command_label + '.stdout').read_bytes()
        if (successful_command(command_label)['stdout_sha256'] != sha(output)
                or output.strip() != build[field].encode('ascii')):
            raise ValueError('Backend candidate differs from observed Git inputs')
    # The private Git lock command retains a digest of its exact output bytes.
    if successful_command('backend-candidate-lock')['stdout_sha256'] != build['composer_lock_sha256']:
        raise ValueError('Backend candidate differs from observed Composer lock')
    with evidence('backend-candidate/build/backend-runtime.tar.gz').open('rb') as archive:
        if hashlib.file_digest(archive, 'sha256').hexdigest() != build['artifact_sha256']:
            raise ValueError('Retained backend artifact differs from scanned candidate')


def check_frontend_candidate(local):
    apps = ('agent-portal', 'backoffice', 'saas-admin', 'iframe-checkout')
    rows = local['apps']
    if not isinstance(rows, list) or any(row['status'] == 'FAIL' for row in rows) and local['status'] != 'FAIL':
        raise ValueError('Frontend candidate masks a failed app')
    if local['status'] != 'COMMAND_PASSED':
        return
    build = local['build']
    if (build['provenance'] != 'LOCAL_UNSIGNED'
            or not all(re.fullmatch('[0-9a-f]{40}', build[key]) for key in ('revision', 'frontend_tree'))
            or not all(re.fullmatch('[0-9a-f]{64}', build[key]) for key in ('lock_sha256', 'node_archive_sha256'))
            or not re.fullmatch('sha256:[0-9a-f]{64}', build['image']) or build['tracked_files'] <= 0
            or not build['npm_content_sha512'] or not all(re.fullmatch('[0-9a-f]{128}', value)
                                                          for value in build['npm_content_sha512'])):
        raise ValueError('Missing frontend candidate build identity')
    steps = build['steps']
    if ([s['name'] for s in steps] != ['npm-ci', *apps] or
            any(s['exit_code'] != 0 or not re.fullmatch('[0-9a-f]{64}', s['log_sha256']) for s in steps)):
        raise ValueError('Missing successful offline build steps')
    if [row['name'] for row in rows] != ['frontend-local-' + app for app in apps]:
        raise ValueError('Incomplete frontend candidate application population')
    for row in rows:
        files = row['files']
        names = [member['path'] for member in files]
        if (row['status'] != 'COMMAND_PASSED' or row['scanner_started'] is not True
                or row['scanner_exit_code'] != 0 or row['finding_count'] != 0 or row['findings'] != []
                or sha(json.dumps(files, sort_keys=True, separators=(',', ':')).encode()) != row['files_sha256']
                or len(set(names)) != len(names) or not {'index.html', '.vite/manifest.json'}.issubset(names)
                or not any(name.startswith('assets/') and name.endswith('.js') for name in names)):
            raise ValueError('Missing clean scan or sealed frontend build members')
        for member in files:
            path = Path(member['path'])
            if (path.is_absolute() or '..' in path.parts or '\\' in member['path'] or not path.name
                    or type(member['bytes']) is not int or member['bytes'] < 0
                    or not re.fullmatch('[0-9a-f]{64}', member['sha256'])):
                raise ValueError('Invalid frontend candidate member identity')


def read_scan_result(lane: Lane, log: bytes, code: int, run_dir: Path) -> dict:
    """Validate the fixed scanner's nested result; exit zero alone is insufficient."""
    try:
        pointer = json.loads(log)
        report_path = Path(pointer['report']).resolve(strict=True)
        if not report_path.is_relative_to((run_dir / 'scans').resolve()):
            raise ValueError('Report outside this execution')
        raw = report_path.read_bytes()
        report = json.loads(raw)
        rows = report['results']
        if not isinstance(rows, list) or not rows or report['lane'] != lane.name or pointer['lane'] != lane.name:
            raise ValueError('Wrong or missing lane')
        names = [row['name'] for row in rows]
        statuses = [row['status'] for row in rows]
        if any(not isinstance(name, str) or not name for name in names):
            raise ValueError('Invalid scope name')
        if len(set(names)) != len(names) or any(s not in ('COMMAND_PASSED', 'FAIL', 'BLOCKED') for s in statuses):
            raise ValueError('Invalid results')
        status = 'FAIL' if 'FAIL' in statuses else ('BLOCKED' if 'BLOCKED' in statuses else 'COMMAND_PASSED')
        if report['status'] != status or pointer['status'] != status or code != {'COMMAND_PASSED': 0, 'FAIL': 1, 'BLOCKED': 2}[status]:
            raise ValueError('Exit/summary/result mismatch')
        if report['acceptance'] != 'NOT_GRANTED':
            raise ValueError('Invalid acceptance claim')
        if lane.name == 'secret_scan':
            for artifact in (row for row in rows if row['name'] in ('backend-built-artifact', 'current-frontend-build')):
                if artifact['status'] == 'COMMAND_PASSED':
                    raise ValueError('Missing qualified release identity')
                if not ('local_candidate' in artifact or 'intended_release' in artifact):
                    continue  # Pre-candidate receipts retain their original blocked status.
                local = artifact['local_candidate']['status']
                release = artifact['intended_release']['status']
                if local not in ('COMMAND_PASSED', 'FAIL', 'BLOCKED') or release != 'BLOCKED':
                    raise ValueError('Invalid candidate scan or release identity state')
                if artifact['status'] != ('FAIL' if local == 'FAIL' else 'BLOCKED'):
                    raise ValueError('Artifact summary masks a required outcome')
                if artifact['name'] == 'current-frontend-build':
                    check_frontend_candidate(artifact['local_candidate'])
                else:
                    check_backend_candidate(artifact['local_candidate'], report_path.parent)
        # Failed infrastructure may terminate early, but cannot become a complete clean lane.
        if status != 'FAIL':
            required = {'composer-lock-validation', 'composer-install', 'npm-ci', 'composer-audit', 'npm-audit', 'seeded-dependency-enforcement', 'frozen-frontend-comparison'} if lane.name == 'dependency_audit' else {
                'repository-history', 'diff', 'current-frontend-build', 'backend-built-artifact', 'seeded-secret-enforcement',
                'artifact-0', 'artifact-1', 'artifact-2', 'artifact-3'}
            if not required.issubset(names) or (lane.name == 'secret_scan' and not any(n.startswith('source-') for n in names)):
                raise ValueError('Required scope absent')
        return {'status': status, 'scan_report': str(report_path.relative_to(run_dir)),
                'scan_report_sha256': sha(raw), 'scan_results': rows}
    except (OSError, ValueError, KeyError, TypeError):
        return {'status': 'FAIL', 'reason': 'Missing, malformed, incomplete or inconsistent nested scan evidence.'}


def execute_lane(lane: Lane, run_dir: Path) -> dict:
    result = {'name': lane.name, 'scope': lane.boundary, 'cwd': str(lane.cwd),
              'argv': list(lane.argv) if lane.argv else None,
              'started_at_utc': datetime.now(timezone.utc).isoformat(),
              'status': 'BLOCKED', 'exit_code': None}
    if lane.argv is None:
        result['reason'] = lane.blocked_reason or 'No executable implementation supplied.'
    else:
        log = b''
        try:
            child = subprocess.run(lane.argv, cwd=lane.cwd, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, timeout=lane.timeout_seconds, check=False)
            log = child.stdout
            result['exit_code'] = child.returncode
            result['status'] = 'COMMAND_PASSED' if child.returncode == 0 else 'FAIL'
            if lane.scan_report:
                result.update(read_scan_result(lane, log, child.returncode, run_dir))
        except subprocess.TimeoutExpired as error:
            log = error.stdout or b''
            result.update(status='FAIL', reason='Command timeout; no successful completion recorded.')
        except OSError as error:
            # Do not serialize arbitrary exception text or environment contents.
            result.update(status='FAIL', reason='Command could not start or complete.', error_type=type(error).__name__)
        output = run_dir / (lane.name + '.log')
        output.write_bytes(log)
        result.update(log=output.name, log_bytes=len(log), log_sha256=sha(output.read_bytes()),
                      log_hash_basis='Exact saved subprocess stdout/stderr bytes; no decoding or newline normalization.')
    result['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
    return result


def run(workspace: Path, evidence_root: Path, diff_base: str | None = None) -> tuple[int, Path]:
    workspace = workspace.resolve(strict=True)
    app = workspace / 'application'
    if not (app / 'composer.lock').is_file():
        raise ValueError('Expected application/composer.lock in workspace.')
    # Evidence must not enter the application input snapshot or alter source inputs.
    evidence_root = evidence_root.resolve()
    protected = [app, workspace / 'documentation', workspace / 'implementation-playbook-1.0.1',
                 workspace / 'claude-codex-stage-kit-1.0.1']
    if any(evidence_root == p or p in evidence_root.parents for p in protected):
        raise ValueError('Evidence destination overlaps protected application/source/planning inputs.')
    run_dir = evidence_root / (datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:8])
    run_dir.mkdir(parents=True, exist_ok=False)
    before = application_snapshot(app)
    save_json(run_dir / 'application-before.json', before)
    lanes = plan(workspace, run_dir, diff_base)
    if tuple(lane.name for lane in lanes) != REQUIRED:
        raise ValueError('Fixed required lane plan is incomplete or reordered.')
    report = {'schema_version': 1, 'scope': 'LOCAL_FOUNDATION_ORCHESTRATION_ONLY',
              'started_at_utc': datetime.now(timezone.utc).isoformat(),
              'workspace': str(workspace), 'python': sys.version, 'platform': platform.platform(),
              'source_release': '2.1.0', 'source_identity_check': 'See actual documentation lane evidence.',
              'repository_revision': 'Not inferred; application-before.json hashes identify current inputs.',
              'required_lanes': list(REQUIRED), 'status': 'RUNNING', 'acceptance': 'NOT_GRANTED',
              'release_or_deployment_authorization': 'NONE', 'results': []}
    save_json(run_dir / 'run.json', report)
    for lane in lanes:
        report['results'].append(execute_lane(lane, run_dir))
        save_json(run_dir / 'run.json', report)
    after = application_snapshot(app)
    save_json(run_dir / 'application-after.json', after)
    changes = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
    report.update(status=aggregate(report['results'], changes), changed_application_inputs=changes,
                  finished_at_utc=datetime.now(timezone.utc).isoformat())
    save_json(run_dir / 'run.json', report)
    return (0 if report['status'] == 'COMMANDS_PASSED' else 1), run_dir


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace-root', type=Path, required=True)
    parser.add_argument('--evidence-root', type=Path, required=True)
    parser.add_argument('--diff-base', help='Exact available comparison commit; no default or inferred remote revision.')
    args = parser.parse_args()
    try:
        code, path = run(args.workspace_root, args.evidence_root, args.diff_base)
    except (OSError, ValueError) as error:
        print(json.dumps({'status': 'FAIL', 'error_type': type(error).__name__,
                          'reason': 'Invalid workspace/evidence location or evidence I/O failure; no acceptance.'}))
        return 1
    print(json.dumps({'exit_code': code, 'report': str(path / 'run.json')}))
    return code


if __name__ == '__main__':
    raise SystemExit(main())
