"""Append all15 live E0 records and freeze a new explicit bounded candidate request."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('request'); p.add_argument('entry'); p.add_argument('selection')
a = p.parse_args()
target = ROOT / 'supervision/requests/S1A' / a.request
if target.exists(): raise RuntimeError('Immutable request already exists')
selected = json.loads((ROOT / a.selection).read_text(encoding='utf-8'))
paths = ['delivery/engineering/E00/EXECUTION.md', 'claude-codex-stage-kit-1.0.1/CONTINUITY-REGISTER.md',
         'claude-codex-stage-kit-1.0.1/engineering/E00/SESSION-HANDOFF.md']
for i in range(1, 7):
    paths += [f'delivery/engineering/E00/E0.0{i}/EXECUTION.md',
              f'claude-codex-stage-kit-1.0.1/engineering/E00/E0.0{i}/SESSION-HANDOFF.md']
before = {name: (ROOT / name).read_bytes() for name in paths}
entry = (ROOT / a.entry).read_text(encoding='utf-8')
for name in paths:
    with (ROOT / name).open('a', encoding='utf-8') as f: f.write('\n\n' + entry.rstrip() + '\n')
for name in paths:
    assert (ROOT / name).read_bytes().startswith(before[name]), name
names = set(selected['files'] + paths + [a.entry, a.selection, 'work/freeze_fixture_increment.py'])
blobs = {name: (ROOT / name).read_bytes() for name in sorted(names)}
target.mkdir()
rows = []
for name, data in blobs.items():
    dest = target / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    rows.append({'path': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
assert all((ROOT / name).read_bytes() == data for name, data in blobs.items())
manifest = {'request': a.request, 'at_utc': datetime.now(timezone.utc).isoformat(),
            'branch': 'main', 'HEAD': None, 'base_request': selected.get('base_request'),
            'live_prefixes_preserved': len(paths), 'files': rows}
out = target / 'files-manifest.json'
out.write_bytes((json.dumps(manifest, indent=2) + '\n').encode('utf-8'))
print(json.dumps({'files': len(rows), 'manifest_sha256': hashlib.sha256(out.read_bytes()).hexdigest(),
                  'live_prefixes_preserved': len(paths)}))
