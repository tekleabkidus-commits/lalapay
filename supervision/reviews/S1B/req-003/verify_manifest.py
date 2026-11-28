"""Verify the immutable E0.01/E0.02 checkpoint; does not execute project code."""
import hashlib
import json
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parents[4]
SOURCE = PROJECT / 'supervision/requests/S1A/S1A-REQ-003'
OUT = Path(__file__).resolve().parent
EXPECTED = '18ce1690c58799bcd87871f44471d38ef71e1bf65132d5f11007909f2fd6d835'
raw_manifest = (SOURCE / 'files-manifest.json').read_bytes()
assert hashlib.sha256(raw_manifest).hexdigest() == EXPECTED
manifest = json.loads(raw_manifest)
seen = set()
errors = []
for item in manifest['files']:
    relative = item['path']
    name = PurePosixPath(relative)
    path = (SOURCE / relative).resolve()
    assert not name.is_absolute() and '..' not in name.parts and ':' not in relative and '\\' not in relative
    assert path.is_relative_to(SOURCE.resolve()) and relative not in seen
    seen.add(relative)
    raw = path.read_bytes()
    if len(raw) != item['bytes'] or hashlib.sha256(raw).hexdigest() != item['sha256']:
        errors.append(relative)
assert (SOURCE / 'files-manifest.json').read_bytes() == raw_manifest
result = {'at_utc': datetime.now(timezone.utc).isoformat(), 'request': 'S1A-REQ-003',
          'manifest_sha256': EXPECTED, 'verified_files': len(seen), 'errors': errors,
          'application_or_project_code_executed': False}
(OUT / 'manifest-audit.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
assert len(seen) == 856 and not errors
