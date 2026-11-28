from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, difflib, shutil

own = Path(__file__).resolve().parent
root = own.parents[2]
out = own / 'review-005'
assert not (out / 'CAPTURE-RESULT.json').exists(), 'Do not repeat completed capture'
out.mkdir(exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()
captures = []
for name, expected, dest_name in [
    ('S2A-REQ-005', 'cf4e5747c281539c4f8349213533d50f4f9daf4f4bf3a1684b8525774df0b10e', 'snapshot'),
    ('S2A-REQ-005-ADDENDUM', '52af19ae4020dad888e1258665f98bdd078481d8816b987f1e30a7a4e98d17b9', 'addendum'),
]:
    request = root / 'supervision/requests/S2A' / name
    manifest_bytes = (request / 'SNAPSHOT-MANIFEST.json').read_bytes()
    assert sha(manifest_bytes) == expected
    manifest = json.loads(manifest_bytes)
    paths = set()
    for row in manifest['files']:
        rel = Path(row['path'])
        assert not rel.is_absolute() and '..' not in rel.parts and row['path'] not in paths
        paths.add(row['path'])
        data = (request / manifest['snapshotRoot'] / rel).read_bytes()
        assert len(data) == row['bytes'] and sha(data) == row['sha256'], row['path']
        target = out / dest_name / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        assert sha(target.read_bytes()) == row['sha256']
        if dest_name == 'snapshot' and rel.parts[0] == 'frontend' and 'dist' not in rel.parts:
            target = out / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    (out / (name + '-MANIFEST.json')).write_bytes(manifest_bytes)
    captures.append({'request': name, 'manifest_sha256': expected, 'files': len(paths), 'result': 'VERIFIED'})

(out / 'S2A-REQ-005.md').write_bytes((root / 'supervision/requests/S2A/S2A-REQ-005.md').read_bytes())
base = own / 'retest-003/snapshot'
delta = []
diffs = []
current = json.loads((out / 'S2A-REQ-005-MANIFEST.json').read_bytes())
for row in current['files']:
    rel = row['path']
    if not rel.startswith('frontend/') or '/dist/' in rel:
        continue
    data = (out / 'snapshot' / rel).read_bytes()
    prior_path = base / rel
    prior = prior_path.read_bytes() if prior_path.exists() else None
    state = 'UNCHANGED' if data == prior else 'ADDED' if prior is None else 'CHANGED'
    delta.append({'path': rel, 'state': state, 'old_sha256': sha(prior) if prior is not None else None, 'sha256': sha(data)})
    if state != 'UNCHANGED':
        diffs.append(''.join(difflib.unified_diff((prior or b'').decode().splitlines(True), data.decode().splitlines(True), fromfile='REQ003/'+rel, tofile='REQ005/'+rel)))

# Required sibling frozen unit-test source, present in the actual packet.
catalog = Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
(out / catalog).parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(out / 'snapshot' / catalog, out / catalog)
(out / 'SOURCE-DELTA.diff').write_text('\n'.join(diffs), encoding='utf-8')
result = {'captured_at_utc': datetime.now(timezone.utc).isoformat(), 'captures': captures, 'frontend_inputs': len(delta), 'frontend_delta': delta}
(out / 'CAPTURE-RESULT.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'captures': captures, 'frontend_inputs': len(delta), 'changes': [r for r in delta if r['state'] != 'UNCHANGED']}, indent=2))
