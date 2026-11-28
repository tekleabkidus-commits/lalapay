"""Read-only S1A-REQ-002 identity and reported evidence audit."""
import hashlib
import json
import zipfile
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'supervision/requests/S1A/S1A-REQ-002'
OUT = Path(__file__).resolve().parent
manifest_bytes = (SOURCE / 'files-manifest.json').read_bytes()
expected = 'f93c0ca2918cf8d8953cbc156684825fe2974c67dd1b5068d838096a1fdc4bb9'
assert hashlib.sha256(manifest_bytes).hexdigest() == expected
manifest = json.loads(manifest_bytes)
inputs = {}
errors = []
for item in manifest['files']:
    relative = item['path']
    name = PurePosixPath(relative)
    path = (SOURCE / relative).resolve()
    assert not name.is_absolute() and '..' not in name.parts and ':' not in relative and '\\' not in relative
    assert path.is_relative_to(SOURCE.resolve())
    assert relative not in inputs
    raw = path.read_bytes()
    assert len(raw) == item['bytes'] and hashlib.sha256(raw).hexdigest() == item['sha256'], relative
    inputs[relative] = raw
assert len(inputs) == 87
archive_path = ROOT / 'outputs/LalaPay-2.1.0-Updated-Documentation.zip'
archive_bytes = archive_path.read_bytes()
assert hashlib.sha256(archive_bytes).hexdigest() == '5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552'
source_identity = json.loads(inputs['delivery/engineering/E00/source-identity.json'])
with zipfile.ZipFile(archive_path) as archive:
    members = {n: archive.read(n) for n in archive.namelist() if not n.endswith('/')}
assert set(source_identity['files']) == set(members)
assert len(members) == 172
for name, digest in source_identity['files'].items():
    assert hashlib.sha256(members[name]).hexdigest() == digest, name
records = []
for name, raw in inputs.items():
    if '/commands/' not in name or not name.endswith('.json'):
        continue
    record = json.loads(raw)
    records.append({'path': name, 'sha256': hashlib.sha256(raw).hexdigest(),
                    'exit_code': record['exit_code'], 'argv': record['argv'],
                    'started': record['started_at_utc'], 'finished': record['finished_at_utc'],
                    'has_application_snapshot': bool(record.get('application_sha256')),
                    'has_authoring_snapshot': bool(record.get('authoring_snapshot'))})
    assert record['finished_at_utc'] >= record['started_at_utc'], name
e0_integrated = inputs['evidence/e0/resumed/commands/20260908T213046-e002-integrated-921084.log'].decode('utf-8')
assert 'OK (107 tests, 2050 assertions)' in e0_integrated
static = inputs['evidence/e0/resumed/commands/20260908T212554-e002-static-all-retest-c298a7.log'].decode('utf-8')
assert '51/51' in static and '[OK] No errors' in static
architecture = json.loads(inputs['evidence/e0/resumed/commands/20260908T213049-e002-architecture-4315a1.log'])
assert architecture['violations'] == []
# This referenced historical report is outside A's 87-file snapshot. Capture and
# hash it separately; reading reported results is not independently rerunning tests.
extra_name = 'evidence/e0/E0.01/20260908T211718Z-6daf4704d329411ba27e5012fcf421a6/run.json'
extra_bytes = (ROOT / extra_name).read_bytes()
extra = json.loads(extra_bytes)
assert extra['result'] == 'PASS_WITH_SKIPS'
assert [c['tests_run'] for c in extra['commands'] if c['tests_run'] is not None] == [23, 3]
(OUT / 'e001-referenced-run.json').write_bytes(extra_bytes)
summary = {
    'at_utc': datetime.now(timezone.utc).isoformat(), 'manifest_sha256': expected,
    'snapshot_files_verified': len(inputs), 'source_identity_matches_original_archive_files': len(members),
    'command_records': records, 'failed_command_records': [r['path'] for r in records if r['exit_code'] != 0],
    'reported_e001_test_counts': [23, 3], 'reported_e001_result': extra['result'],
    'referenced_e001_report_outside_snapshot': {'path': extra_name, 'sha256': hashlib.sha256(extra_bytes).hexdigest()},
    'reported_e002_phpunit': '107 tests, 2050 assertions', 'reported_e002_static': '51/51, no errors',
    'reported_e002_ast': 'no violations',
    'scope': 'Identity and consistency of reported evidence only; no application test or correctness claim',
    'errors': errors,
}
assert (ROOT / extra_name).read_bytes() == extra_bytes
assert archive_path.read_bytes() == archive_bytes
assert (SOURCE / 'files-manifest.json').read_bytes() == manifest_bytes
assert all((SOURCE / name).read_bytes() == raw for name, raw in inputs.items())
summary['all_inputs_stable_after'] = True
(OUT / 'snapshot-audit.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k not in {'command_records'}}, indent=2))
