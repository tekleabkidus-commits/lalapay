"""Read-only preservation audit, then write one new receipt/selection for REQ031."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def sha(data): return hashlib.sha256(data).hexdigest()
def read(name): return (ROOT / name).read_bytes()
def check(name, expected):
    data = read(name)
    assert sha(data) == expected, name
    return {'path': name, 'bytes': len(data), 'sha256': expected}

base = 'supervision/requests/S1A/S1A-REQ-030'
check(base + '/files-manifest.json', '661141f14e1e32b16da148100451e516de7149920d4ba8b842bb872fa871aad2')
manifest = json.loads(read(base + '/files-manifest.json'))
component_count = source_count = prefix_count = 0
for row in manifest['files']:
    name = row['path']
    check(base + '/' + name, row['sha256'])
    if name.startswith(('candidate-fixture/', 'candidate-documentation-3.0.0-r3/')):
        check(name, row['sha256'])
        component_count += name.startswith('candidate-fixture/')
        source_count += name.startswith('candidate-documentation-3.0.0-r3/')
    if name.endswith(('EXECUTION.md', 'SESSION-HANDOFF.md', 'CONTINUITY-REGISTER.md')):
        assert read(name).startswith(read(base + '/' + name)), name
        prefix_count += 1
assert (component_count, source_count, prefix_count) == (28, 182, 15)

protected = json.loads(read('evidence/documentation-1.0.1/before-sha256.json'))
original_count = 0
for root, files in protected['roots'].items():
    for name, expected in files.items():
        check(root + '/' + name, expected)
        original_count += 1

archives = []
for name, expected in {
    'LalaPay-Implementation-Playbook-1.0.1.zip': 'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b',
    'LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip': 'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d',
    'LalaPay-1.0.1-Live-Handoffs-and-Validation-20260909T040010.zip': 'c6c0f11d998f3f64fdc1d5cd59cd9d86ff922271823a7aff96b81f53a2a00d0a',
}.items():
    archives.append(check('outputs/' + name, expected))

review = 'supervision/reviews/S1B/r30'
report = check(review + '/S1B-REV-030.md', 'e4e9b09fdc9ae64c1d09226ba22b42c3ab8aa8711e50b583c80948b0e9b8cd45')
index = check('supervision/reviews/S1B/REVIEW-INDEX-20260909T0546.json', '3c8e10d7d4bcd3b48e997dc3127bdf43e3816a7c946ba61c8b79ce03b642a264')
review_rows = json.loads(read(review + '/REVIEW-EVIDENCE-SHA256.json'))['files']
for row in review_rows:
    result = check(review + '/' + row['path'], row['sha256'])
    assert result['bytes'] == row['bytes']

result = {'at_utc': datetime.now(timezone.utc).isoformat(), 'scope': 'READ_ONLY_HASH_AND_PREFIX_VERIFICATION',
          'req030_frozen_members': len(manifest['files']), 'prior_candidate_files_unchanged': component_count,
          'r3_source_members_unchanged': source_count, 'pre_A32_live_prefixes_preserved': prefix_count,
          'original_protected_files_unchanged': original_count, 'archives_unchanged': archives,
          'r30_report': report, 'r30_index': index, 'r30_evidence_entries_verified': len(review_rows),
          'note': 'No runtime/acceptance suite or archive creation; no later live append asserted inside the040010 companion.'}
out = ROOT / 'evidence/e0/resumed/composition-owner-preservation.json'
assert not out.exists(), 'Do not overwrite a prior preservation receipt'
out.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')

files = []
for root in ('candidate-fixture', 'candidate-documentation-3.0.0-r3'):
    files.extend(p.relative_to(ROOT).as_posix() for p in (ROOT / root).rglob('*')
                 if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc')
for stem in ('20260909T055516-fixture-composition-owner-tests-578105', '20260909T055613-fixture-composition-owner-boundaries-b44603'):
    files.extend('evidence/e0/resumed/commands/' + stem + suffix for suffix in ('.json', '.log'))
files += ['work/composition-wiring/PREPARATION.md', 'work/verify_fixture_owner_preservation.py',
          'evidence/e0/resumed/composition-owner-preservation.json', report['path'], index['path'], review + '/REVIEW-EVIDENCE-SHA256.json']
selection = ROOT / 'work/fixture_owner_selection.json'
assert not selection.exists(), 'Do not overwrite a prior selection'
selection.write_text(json.dumps({'base_request': 'S1A-REQ-030', 'files': sorted(files)}, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result))
