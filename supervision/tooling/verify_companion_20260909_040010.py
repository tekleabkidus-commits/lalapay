"""Read-only archive and preservation verification; never extract or execute captured files."""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile

root = Path(__file__).resolve().parents[2]
archive = root / 'outputs/LalaPay-1.0.1-Live-Handoffs-and-Validation-20260909T040010.zip'
output = root / 'supervision/monitoring/LIVE-COMPANION-20260909T040010-identity.json'
assert not output.exists(), 'Never replace earlier evidence.'
sha = lambda data: hashlib.sha256(data).hexdigest()
result = {'checked_at_utc': datetime.now(timezone.utc).isoformat(), 'archive': archive.relative_to(root).as_posix(), 'sha256': sha(archive.read_bytes()), 'bytes': archive.stat().st_size, 'errors': [], 'scope': 'Lead archive identity, review-manifest joins and 268 live-record preservation checks. No code/test/runtime/source adoption or full-stage acceptance. Captured files may precede later workspace changes.', 'lead_tooling_notes': ['The initial metadata print was oversized and truncated because nested lists were not summarized. A subsequent bounded print assumed an index list was a dictionary and exited before remaining reads. Corrected inspection and this verification do not change any producer or review file.']}
errors = result['errors']
expected_hash = 'c6c0f11d998f3f64fdc1d5cd59cd9d86ff922271823a7aff96b81f53a2a00d0a'
if result['sha256'] != expected_hash or result['bytes'] != 110287843:
    errors.append('Archive hash or byte count differs from the received receipt.')

try:
    with zipfile.ZipFile(archive) as captured:
        names = captured.namelist()
        result['archive_members'] = len(names)
        assert len(names) == 7512 and len(set(names)) == len(names)
        assert len({name.casefold() for name in names}) == len(names)
        for name in names:
            assert name and '\\' not in name and ':' not in name
            path = PurePosixPath(name)
            assert not path.is_absolute() and '..' not in path.parts
        manifest = json.loads(captured.read('COMPANION-MANIFEST.json'))
        entries = manifest['files']
        assert len(entries) == 7510
        expected = {row['path']: row for row in entries}
        assert len(expected) == len(entries)
        assert set(names) - set(expected) == {'COMPANION-MANIFEST.json', 'START-HERE.md'}
        assert not set(expected) - set(names)
        hashes = {}
        for row in entries:
            data = captured.read(row['path'])  # ZIP CRC is checked by this read.
            digest = sha(data)
            assert type(row['bytes']) is int and len(data) == row['bytes'], row['path']
            assert digest == row['sha256'], row['path']
            hashes[row['path']] = digest
        result['manifest_entries_verified'] = len(hashes)

        pins = json.loads((root / 'supervision/REFERENCE-ADOPTION-VERIFICATION.json').read_text(encoding='utf-8'))
        approved = {row['archive']: row['archive_sha256'] for row in pins['packages']}
        approved['LalaPay-2.1.0-Updated-Documentation.zip'] = pins['source_sha256']
        assert manifest['held_archive_hashes_unchanged'] == approved
        result['held_archives_verified'] = {}
        for name, digest in approved.items():
            actual = sha((root / 'outputs' / name).read_bytes())
            assert actual == digest, name
            result['held_archives_verified'][name] = actual

        comparison = manifest['live_comparison_to_approved_archive']
        assert len(comparison) == manifest['live_record_count'] == 268
        assert len({row['path'] for row in comparison}) == 268
        dispositions = Counter()
        with zipfile.ZipFile(root / 'outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip') as baseline:
            for row in comparison:
                old = baseline.read('LalaPay-Claude-Codex-Stage-Kit-1.0.1/' + row['path'])
                current = captured.read('claude-codex-stage-kit-1.0.1/' + row['path'])
                assert sha(old) == row['archive_sha256'] and sha(current) == row['current_sha256'], row['path']
                assert current.startswith(old), row['path']
                actual = 'BYTE_IDENTICAL' if current == old else 'EXACT_PREFIX_PLUS_APPENDS'
                assert actual == row['disposition'], row['path']
                dispositions[actual] += 1
        result['live_records_verified'] = len(comparison)
        result['actual_live_prefix_comparison'] = dict(dispositions)

        indexed = manifest['indexed_review_evidence']
        assert len(indexed) == 8725
        cached_manifests = {}
        for row in indexed:
            assert hashes[row['captured_path']] == row['sha256'], row['captured_path']
            name = row['manifest']
            if name not in cached_manifests:
                declared = json.loads(captured.read(name))['files']
                table = {entry['path']: entry['sha256'] for entry in declared}
                assert len(table) == len(declared), name
                cached_manifests[name] = table
            assert cached_manifests[name][row['declared_path']] == row['sha256'], row
        result['indexed_review_evidence_verified'] = len(indexed)
        result['distinct_review_manifest_paths'] = len(cached_manifests)
        result['original_files_unchanged_producer_assertion'] = manifest['original_files_unchanged']
        result['original_file_assertion_limit'] = 'The separate 3,463-original-file inventory was not independently replayed here. The three approved archives and all 268 captured live prefixes were independently checked.'
        result['snapshot_cutoff_utc'] = manifest['at_utc']
    assert sha(archive.read_bytes()) == result['sha256'], 'Archive changed during verification.'
except (OSError, AssertionError, KeyError, ValueError, TypeError, zipfile.BadZipFile) as error:
    errors.append({'error_type': type(error).__name__, 'error': str(error)})
result['identity_result'] = 'FAIL' if errors else 'PASS'
with output.open('x', encoding='utf-8') as destination:
    json.dump(result, destination, indent=2, ensure_ascii=False)
    destination.write('\n')
print(json.dumps({key: result.get(key) for key in ['identity_result', 'archive_members', 'manifest_entries_verified', 'live_records_verified', 'actual_live_prefix_comparison', 'indexed_review_evidence_verified', 'errors']}))
raise SystemExit(1 if errors else 0)
