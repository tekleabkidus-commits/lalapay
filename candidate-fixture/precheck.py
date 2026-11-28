"""Read-only runtime discovery for an unadopted fixture proposal. Issuance stays disabled."""
from datetime import datetime, timezone
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import uuid

import pg_host_probe

CONTRACT_SHA256 = 'f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5'
OWNER_SHA256 = 'f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e'
IMAGE_ID = 'sha256:18cfe3ef5e6815560c98237d6216d1e5119702fb0f3894c8785dd58b8bbe5d73'
INFO_FORMAT = '{"ServerVersion":{{json .ServerVersion}},"OperatingSystem":{{json .OperatingSystem}},"OSType":{{json .OSType}},"Architecture":{{json .Architecture}},"KernelVersion":{{json .KernelVersion}},"CgroupVersion":{{json .CgroupVersion}},"SecurityOptions":{{json .SecurityOptions}}}'
IMAGE_FORMAT = '{"Id":{{json .Id}},"RepoDigests":{{json .RepoDigests}},"Created":{{json .Created}},"Os":{{json .Os}},"Architecture":{{json .Architecture}}}'
REQUIRED_CONTROLS = {
    'source_adoption_and_qualified_quorum': 'NOT_GRANTED; exact architecture/security roles and DB-owner review required.',
    'exact_material_bearing_run_authority': 'NOT_GRANTED; no issuance flag or implicit approval input exists.',
    'runner_image_and_libraries': 'Base-image metadata observed only; launcher/harness, PostgreSQL/libpq/OpenSSL binaries and providers not inspected or qualified.',
    'network_mount_pid_tmpfs_isolation': 'Not created or tested; daemon metadata does not prove workload isolation.',
    'swap_core_hibernation_trace_exclusion': 'No verified host guarantee; WSL2/host memory policy requires qualified evidence.',
    'launch_uid_pidfd_capability_binding': 'Launcher not implemented or executed; exact process identity and capability behavior unverified.',
    'persistent_broker_protocol': 'No broker socket opened; native and harness profiles remain unqualified.',
    'native_lease_launch_profiles': 'No native process, lease or child tree launched; binary/syscall compatibility unverified.',
    'encrypted_store_and_root_custody': 'No cryptographic material or store created; actual implementation/known-answer/tamper tests pending.',
    'durable_audit_before_release': 'No material-bearing audit sink created; durable fsync/permission/failure behavior unqualified.',
    'watchdog_cleanup_and_recovery': 'No fixture resources or watchdog started; real expiry/cleanup/restart evidence pending.',
    'tls_roles_and_database_behaviour': 'No TLS/certificate/password/verifier/database activity; FX01–13 remain NOT_RUN.',
}


class FixtureExecutionDisabled(RuntimeError):
    pass


def issue_material(*args, **kwargs):
    """There is intentionally no implementation or caller-controlled enable switch."""
    raise FixtureExecutionDisabled('Source adoption, qualified run authority and implementation are absent; issuance disabled.')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify_candidate(candidate):
    contract_path = candidate / 'FIXTURE-CONTRACT.json'
    owner_path = candidate / 'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
    contract_bytes, owner_bytes = contract_path.read_bytes(), owner_path.read_bytes()
    if sha(contract_bytes) != CONTRACT_SHA256 or sha(owner_bytes) != OWNER_SHA256:
        raise ValueError('Candidate identity differs from the exact reviewed-input proposal; update requires a new review.')
    contract = json.loads(contract_bytes)
    if (contract['status'] != 'NOT_ADOPTED' or contract['qualified_approvals'] != []
            or contract['gates'] != {f'SUP-G004-{letter}': 'OPEN' for letter in 'ABC'}
            or contract['owner_sha256'] != OWNER_SHA256):
        raise ValueError('Unexpected candidate authority state.')
    return {'candidate': '3.0.0-r3', 'security_owner_version': '2.0.0', 'source_status': 'NOT_ADOPTED',
            'contract_sha256': CONTRACT_SHA256, 'owner_sha256': OWNER_SHA256,
            'active_source_release': '2.1.0', 'source_or_runtime_acceptance': 'NOT_GRANTED'}


def inspect_command(label, argv, destination, *, env=None):
    row = {'label': label, 'argv': list(argv), 'started_at_utc': datetime.now(timezone.utc).isoformat()}
    raw = b''
    try:
        result = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20, check=False, env=env)
        raw = result.stdout
        row['exit_code'] = result.returncode
        row['status'] = 'OBSERVED_METADATA' if result.returncode == 0 else 'UNAVAILABLE'
        if result.returncode == 0:
            try:
                value = json.loads(raw)
                if not isinstance(value, dict):
                    raise ValueError('Object expected')
                row['metadata'] = value
            except (ValueError, UnicodeError):
                row.update(status='INVALID_OUTPUT', reason='Expected a JSON metadata object.')
    except subprocess.TimeoutExpired as error:
        raw = error.stdout or b''
        row.update(status='UNAVAILABLE', reason='Read-only command timed out.', exit_code=None)
    except OSError as error:
        row.update(status='UNAVAILABLE', error_type=type(error).__name__, exit_code=None)
    log = destination / (label + '.log')
    log.write_bytes(raw)
    row.update(log=log.name, log_sha256=sha(log.read_bytes()), log_hash_basis='Exact saved subprocess bytes',
               finished_at_utc=datetime.now(timezone.utc).isoformat())
    return row


def discover(destination):
    executable = shutil.which('docker')
    if executable is None:
        return {'docker_client': {'status': 'UNAVAILABLE'}, 'observations': []}
    client = Path(executable).resolve()
    rows = [inspect_command('daemon', (str(client), 'info', '--format', INFO_FORMAT), destination),
            inspect_command('existing-image', (str(client), 'image', 'inspect', IMAGE_ID, '--format', IMAGE_FORMAT), destination)]
    return {'docker_client': {'path': str(client), 'sha256': sha(client.read_bytes())},
            'observations': rows,
            'requested_existing_image_id': IMAGE_ID,
            'inspection_boundary': 'Read-only info and existing-image metadata only. No pull/run/create/exec/start or container/volume/network mutation.'}


def precheck(candidate, evidence_root, *, probe_host_controls=False):
    candidate = candidate.resolve(strict=True)
    identity = verify_candidate(candidate)
    workspace = Path(__file__).resolve().parents[1]
    evidence_root = evidence_root.resolve()
    protected = [candidate, workspace / 'documentation', workspace / 'application', workspace / 'candidate-fixture',
                 workspace / 'implementation-playbook-1.0.0', workspace / 'implementation-playbook-1.0.1',
                 workspace / 'claude-codex-stage-kit-1.0.0', workspace / 'claude-codex-stage-kit-1.0.1']
    if any(evidence_root == root or root in evidence_root.parents for root in protected):
        raise ValueError('Evidence cannot be placed inside source, code or live planning inputs.')
    destination = evidence_root / (datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:8])
    destination.mkdir(parents=True, exist_ok=False)
    observations = discover(destination)
    report = {'schema_version': 1, 'at_utc': datetime.now(timezone.utc).isoformat(),
              'status': 'NOT_READY_ISSUANCE_DISABLED', 'exit_code': 2, 'candidate_identity': identity,
              'precheck_code_sha256': sha(Path(__file__).read_bytes()),
              'host': {'system': platform.system(), 'release': platform.release(), 'machine': platform.machine(),
                       'python': sys.version, 'python_executable': sys.executable},
              'runtime_discovery': observations,
              'required_controls': {key: {'status': 'NOT_VERIFIED', 'reason': reason} for key, reason in REQUIRED_CONTROLS.items()},
              'fixture_execution': 'DISABLED', 'operational_material_generated': False,
              'fixture_process_or_service_started': False,
              'read_only_cli_invocations_attempted': len(observations['observations']),
              'read_only_cli_processes_completed': sum(row.get('exit_code') is not None for row in observations['observations']),
              'qualified_approval': 'NOT_GRANTED', 'G004_A_B_C': 'OPEN',
              'next': 'Review exact disabled code and observed metadata, supply qualified host guarantees and implement/review remaining controls before any separate material-bearing run request.'}
    if probe_host_controls:
        report['pg17_host_probe'] = pg_host_probe.collect(destination, inspect_command)
        report['pg17_host_probe_code_sha256'] = sha(Path(pg_host_probe.__file__).read_bytes())
        report['required_controls']['network_mount_pid_tmpfs_isolation']['reason'] = (
            'The separate pg17_host_probe records process-local indicators. Full fixture isolation remains unverified.')
        report['required_controls']['swap_core_hibernation_trace_exclusion']['reason'] = (
            'Container limits and visible swap entries do not attest host swap, dump, hibernation or tracing policy.')
    # Never interpret daemon availability, image presence or a model PASS as qualification.
    verify_candidate(candidate)
    (destination / 'precheck.json').write_bytes((json.dumps(report, indent=2) + '\n').encode())
    return report, destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--candidate-root', type=Path, required=True)
    parser.add_argument('--evidence-root', type=Path, required=True)
    parser.add_argument('--probe-pg17-host-controls', action='store_true',
                        help='Inspect a disposable nonmaterial process on the pinned local Linux PostgreSQL image.')
    args = parser.parse_args()
    try:
        report, destination = precheck(args.candidate_root, args.evidence_root, probe_host_controls=args.probe_pg17_host_controls)
    except (ValueError, OSError, KeyError) as error:
        print(json.dumps({'status': 'FAIL', 'error_type': type(error).__name__, 'fixture_execution': 'DISABLED'}))
        return 1
    print(json.dumps({'status': report['status'], 'report': str(destination / 'precheck.json')}))
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
