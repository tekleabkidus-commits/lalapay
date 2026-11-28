from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def sha(data):return hashlib.sha256(data).hexdigest()
base=ROOT/'supervision/requests/S1A/S1A-REQ-037'
assert sha((base/'files-manifest.json').read_bytes())=='c59dd8f7855ef45ad981425e471e58c073a41a14e9c93114f0e78b51f142f342'
rows=json.loads((base/'files-manifest.json').read_bytes())['files'];n=0
for row in rows:
    name=row['path'];assert sha((base/name).read_bytes())==row['sha256'],name
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        assert sha((ROOT/name).read_bytes())==row['sha256'],name;n+=1
assert n==225
live=json.loads((ROOT/'evidence/e0/resumed/r36-acceptance-reconciliation.json').read_bytes())['live']
entry_path='work/fixture_catalog_followon_preparation.md';entry=(ROOT/entry_path).read_text(encoding='utf-8')
out=ROOT/'evidence/e0/resumed/catalog-followon-preparation.json';assert not out.exists();records=[]
for row in live:
    name=row['path'];path=ROOT/name;before=path.read_bytes();assert before.startswith((base/name).read_bytes())
    assert b'E0-CHG-A43' not in before
    with path.open('a',encoding='utf-8') as stream:stream.write('\n\n'+entry.rstrip()+'\n')
    after=path.read_bytes();assert after.startswith(before)
    records.append({'path':name,'before_bytes':len(before),'before_sha256':sha(before),'after_bytes':len(after),'after_sha256':sha(after)})
note='work/persistent-registry/TRANSACTION-AND-RECOVERY-RESPONSIBILITIES.md'
out.write_bytes((json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'req037_frozen_members_verified':len(rows),
    'current_candidate_source_members_unchanged':n,'live_prefixes_preserved':len(records),'live':records,'entry':entry_path,
    'entry_sha256':sha((ROOT/entry_path).read_bytes()),'preparation':note,'preparation_sha256':sha((ROOT/note).read_bytes()),
    'scope':'DOCUMENTARY_PREPARATION_ONLY_REQ037_REVIEW_PENDING'},indent=2)+'\n').encode())
print(json.dumps({'frozen':len(rows),'current_code_source':n,'live_prefixes':len(records),'scope':'Documentary preparation only'}))
