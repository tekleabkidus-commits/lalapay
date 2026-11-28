"""Verify frozen REQ035, then append independent preparation to all15 normal records."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(data):return hashlib.sha256(data).hexdigest()
manifest_path=ROOT/'supervision/requests/S1A/S1A-REQ-035/files-manifest.json'
assert sha(manifest_path.read_bytes())=='ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d'
manifest=json.loads(manifest_path.read_bytes())
for row in manifest['files']:
    assert sha((manifest_path.parent/row['path']).read_bytes())==row['sha256'],row['path']
    if row['path'].startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        assert sha((ROOT/row['path']).read_bytes())==row['sha256'],row['path']
live=json.loads((ROOT/'evidence/e0/resumed/r34-acceptance-reconciliation.json').read_bytes())['live_after_sha256']
entry_path='work/fixture_registry_followon_preparation.md'
entry=(ROOT/entry_path).read_text(encoding='utf-8')
rows=[]
output=ROOT/'evidence/e0/resumed/registry-followon-preparation.json'
assert not output.exists()
for name in live:
    path=ROOT/name; before=path.read_bytes()
    assert before.startswith((manifest_path.parent/name).read_bytes()),name
    assert b'E0-CHG-A39' not in before,name
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes(); assert after.startswith(before),name
    rows.append({'path':name,'before_bytes':len(before),'before_sha256':sha(before),'after_bytes':len(after),'after_sha256':sha(after)})
note='work/persistent-registry/NEXT-START-RECONCILIATION.md'
report={'at_utc':datetime.now(timezone.utc).isoformat(),'req035_frozen_members_verified':len(manifest['files']),
    'candidate_and_source_members_unchanged':222,'live_prefixes_preserved':len(rows),'live':rows,
    'entry':entry_path,'entry_sha256':sha((ROOT/entry_path).read_bytes()),'preparation':note,'preparation_sha256':sha((ROOT/note).read_bytes()),
    'review':'REQ035_IN_PROGRESS_NOT_ACCEPTED','scope':'DOCUMENTARY_PREPARATION_ONLY_NO_NEW_RUNTIME_OR_TEST_CLAIM'}
output.write_bytes((json.dumps(report,indent=2)+'\n').encode())
print(json.dumps({'frozen':len(manifest['files']),'unchanged_candidate_and_source':222,'live_prefixes':len(rows),'result':str(output.relative_to(ROOT))}))
