"""Observe existing public file bytes and saved discovery evidence; create no runtime/profile."""
from datetime import datetime, timezone
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEST = Path(__file__).resolve().parent / 'PUBLIC-ARTIFACT-INVENTORY.json'
assert not DEST.exists(), 'Keep earlier inventories immutable'
def sha(data): return hashlib.sha256(data).hexdigest()
captured = {}
def file_identity(name, expected=None):
    data = (ROOT/name).read_bytes(); digest = sha(data)
    if expected is not None: assert digest == expected, name
    captured[name] = data
    return {'path':name,'bytes':len(data),'sha256':digest,'observation':'CURRENT_WORKSPACE_FILE_BYTES_ONLY'}

effective = {}
for request, expected in [('S1A-REQ-031','e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7'),
                          ('S1A-REQ-032','e7455d7786127f7bc19f75d419985eaaa6d4a8c5e0989bbc0379493383c6d31d')]:
    root = 'supervision/requests/S1A/'+request
    manifest_identity = file_identity(root+'/files-manifest.json', expected)
    for row in json.loads(captured[manifest_identity['path']])['files']:
        if row['path'].startswith('candidate-fixture/'):
            file_identity(root+'/'+row['path'], row['sha256'])
            effective[row['path']] = row
support_files = [file_identity(name,row['sha256']) for name,row in sorted(effective.items())]
assert len(support_files) == 31
owner = file_identity('candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md',
    'f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e')
contract = file_identity('candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json',
    'f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5')
report = file_identity('supervision/reviews/S1B/r32/S1B-REV-032.md',
    '27076de0c4db63bd4aa6eb9641ffed6c17e3fa5100fe67642b49590f6aa3c027')

def support(*names):
    paths = ['candidate-fixture/'+name for name in names]
    assert all(path in effective for path in paths)
    return paths
def group(role, paths, missing):
    return {'role':role,'actual_supporting_files':paths,'support_scope':'REVIEWED_PUBLIC_METADATA_OR_DISABLED_CODE_ONLY',
            'operational_artifact_state':'MISSING_OR_NOT_QUALIFIED','missing_concrete_public_artifacts':missing}
groups = [
    group('source-owner',[owner['path']],['Exact source adoption/change-control record with actual qualified architecture/security/database identities and decisions.']),
    group('fixture-contract',[contract['path']],['Exact authorized bounded run/variant/count/window manifest with actual code/runtime/profile identities.']),
    group('broker-code',support('protocol.py','run_lifecycle.py','producer_events.py','producer_journal.py','audit_catalog.py','composition_owner.py'),
        ['Operational SecretResolver/broker entrypoint and trusted launcher composition.',
         'Actual packet transport, audited generation/authentication/release/completion and fixed denial producers.',
         'Actual TLS/native/role orchestration plus complete shutdown and recovery wiring.']),
    group('crypto-library-provider',support('object_format.py','run_lifecycle.py'),
        ['Exact supported OpenSSL3 EVP library/provider/build/config file identities.',
         'Opaque root-custodian, CSPRNG/AES256GCM adapter, transient-buffer lifetime implementation and public known-answer test harness.']),
    group('runner-image',support('precheck.py'),
        ['Concrete isolated Linux qualification image/build manifest, base-to-final provenance and installed executable/library inventory.',
         'Exact runner/runtime configuration; previous base-image inspection is not this artifact.']),
    group('kernel-host-controls',support('precheck.py'),
        ['Kernel/host configuration and executable verification of namespace/network/mount/UID/capability/pidfd and no-swap/core/hibernation/trace controls.',
         'Exact host guarantees and unsupported-control refusal, including Windows-host/WSL2 memory constraints.']),
    group('postgres-initdb-binaries',support('native_metadata.py'),
        ['Exact PostgreSQL17/initdb/server executable and linked-library hashes.',
         'Public fixed initdb/server invocation/configuration, TLS-only authentication, settings and native child compatibility artifacts.']),
    group('libpq-client-binaries',support('protocol.py'),
        ['Actual PG17-compatible libpq/connector/harness executable/library hashes.',
         'Four public role-specific invocation/configuration artifacts including fixed endpoint, verify-full, GSS disable, timeouts and reconnect/custody lifecycle.']),
    group('broker-launch-profile',support('composition_profile.py','run_lifecycle.py'),
        ['Trusted launcher executable/public arguments and broker UID1100 profile artifacts with measured identity checks.']),
    group('four-client-profiles',support('protocol.py','composition_profile.py'),
        ['Four concrete executable/public-argument profiles for provision1103/migrate1104/runtime1105/readonly1106.',
         'Actual tested syscall/FD/elevation/IPC restrictions and fixed registration/admission artifacts, not only policy hashes.']),
    group('three-native-profiles',support('native_metadata.py','composition_profile.py'),
        ['Three concrete issuer/initdb/server public executable/argument/syscall/lineage profiles, with no broker descriptor.',
         'Fixed issuer operation and allowed initdb/server child compatibility evidence for the exact selected binaries.']),
    group('lease-adapter',support('native_metadata.py'),
        ['Resolver-integrated exclusive/no-follow lease publisher and exact descriptor/path/ancestor/mount/permission validator.',
         'Partial-acquisition records and exact family-before-lease removal/absence adapter.']),
    group('persistent-resource-registry',support('run_lifecycle.py','native_metadata.py','composition_owner.py'),
        ['Durable secret-free run/resource registration schema and transactional acquisition journal.',
         'Exact owner/resource/path identity verifier, retained seen-run identities, partial creation and crash consistency implementation.']),
    group('independent-watchdog',[],['Separate trusted host deadline/failure watchdog implementation, launcher/lifetime/configuration and exact resource-stop adapter.',
        'Evidence that broker/server/backend blockage and host interruption cannot bypass the original deadline.']),
    group('next-start-reconciler',[],['Startup reconciliation executable/configuration and safe persistent input contract.',
        'Exact old-run resource identity/absence checks, no root/mount/native resume, blocked fresh admission and retained corrective evidence.']),
    group('resource-absence-observer',support('native_metadata.py'),
        ['Real process/session/FD/network/mount/PID/trust/host observer adapters with exact registered identities and bounded uncertain/mismatch outcomes.',
         'Complete host-specific resource inventory beyond the native nine and five broker/harness declarations.']),
    group('audit-writer-recovery-contract',support('audit_journal.py','producer_journal.py','producer_events.py'),
        ['Actual sole-writer host sink configuration and runtime integration with creation/file/directory durability and permissions.',
         'Broker lifetime relative to final persisted evidence, independent later absence observation and crash/failed-audit recovery responsibility.',
         'Reviewed preservation path that never reactivates a failed original journal or fabricates broker-after-exit records.']),
]
assert len(groups) == len({g['role'] for g in groups}) == 17

discovery_root = 'evidence/fixture-preparation/20260909T031931-38659fa7'
discovery_file = file_identity(discovery_root+'/precheck.json')
discovery = json.loads(captured[discovery_file['path']])
assert discovery['status'] == 'NOT_READY_ISSUANCE_DISABLED' and discovery['exit_code'] == 2
assert sha(captured['candidate-fixture/precheck.py']) == discovery['precheck_code_sha256']
observation_files = [file_identity(discovery_root+'/'+row['log'],row['log_sha256']) for row in discovery['runtime_discovery']['observations']]
saved_discovery = {'observation_time_utc':discovery['at_utc'],'scope':'SAVED_PAST_READ_ONLY_METADATA_NOT_CURRENT_RUNTIME_QUALIFICATION',
    'report':discovery_file,'raw_logs':observation_files,'reported_docker_client':discovery['runtime_discovery']['docker_client'],
    'reported_daemon_and_image_metadata':[{'label':r['label'],'metadata':r['metadata']} for r in discovery['runtime_discovery']['observations']],
    'postgres_libpq_openssl_actual_binary_identity':'NOT_INSPECTED_OR_QUALIFIED',
    'qualified_fixture_runner':'NOT_PROVIDED','fresh_discovery_run':False}
inventory = {'schema_version':1,'at_utc':datetime.now(timezone.utc).isoformat(),
    'purpose':'Concrete existing public support files and missing operational artifact responsibilities',
    'scope':'FILE_IDENTITY_INVENTORY_NOT_APPROVAL_OR_RUNTIME_MANIFEST','active_source':'2.1.0','active_kit':'1.0.1',
    'candidate_source_status':'NOT_ADOPTED','runtime_state':'UNAVAILABLE_NOT_CREATED','qualified_state':'NOT_GRANTED',
    'source_files':[owner,contract],'accepted_support_files':support_files,'accepted_owner_repair_report':report,
    'artifact_groups':groups,'saved_runtime_discovery':saved_discovery,
    'pending_cleanup_contract':'REQ033 exists separately; not imported, executed or used as authority by this inventory.',
    'missing_manifest_fields':['Actual chosen complete broker/native/client runtime build and executable/library/provider identities',
        'Actual public profile/config artifacts and effectful adapters','Complete observed resource/owner/path inventory and recovery contract',
        'Real qualified reviewer/approval identities and exact bounded run authorization'],
    'captured_inputs_stable_before_write':True,'tests_or_runtime_executions_performed':'NONE; read existing bytes and saved discovery only'}
assert all((ROOT/name).read_bytes() == data for name,data in captured.items())
DEST.write_text(json.dumps(inventory,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'output':DEST.relative_to(ROOT).as_posix(),'sha256':sha(DEST.read_bytes()),'accepted_support_files':len(support_files),
    'artifact_groups':len(groups),'saved_discovery_raw_logs_verified':len(observation_files),'stable_input_files':len(captured),
    'runtime_state':inventory['runtime_state'],'qualified_state':inventory['qualified_state']}))
