from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

own=Path(__file__).resolve().parent
root=own.parents[2]
request=root/'supervision/requests/S2A/S2A-REQ-001'
out=own/'review-001'
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest_bytes=(request/'SNAPSHOT-MANIFEST.json').read_bytes()
assert sha(manifest_bytes)=='fa9a1b0ced8cfb5d4877b97d4754bc51b276caaf0b0b869f67bf4b9a911139ef'
manifest=json.loads(manifest_bytes)
assert not (out/'CAPTURE-RESULT.json').exists()
rows=[]
for row in manifest['files']:
    rel=Path(row['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    data=(request/'snapshot'/rel).read_bytes()
    assert len(data)==row['bytes'] and sha(data)==row['sha256'],rel
    dest=out/'snapshot'/rel
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(data)
    assert sha(dest.read_bytes())==row['sha256']
    rows.append({'path':row['path'],'sha256':row['sha256'],'bytes':row['bytes']})
(out/'SNAPSHOT-MANIFEST.json').write_bytes(manifest_bytes)
(out/'S2A-REQ-001.md').write_bytes((request.parent/'S2A-REQ-001.md').read_bytes())
precheck=json.loads((own/'precheck-001/PRODUCER-INPUT-MANIFEST.json').read_text(encoding='utf-8'))
delta=[]
for rel,h in precheck.items():
    formal=out/'snapshot/frontend'/rel
    tested=own/'precheck-001/frontend'/rel
    if sha(formal.read_bytes())!=h or sha(tested.read_bytes())!=h:delta.append(rel)
assert not delta
result={'request':'S2A-REQ-001','captured_at_utc':datetime.now(timezone.utc).isoformat(),
        'manifest_sha256':sha(manifest_bytes),'copied_and_verified_files':len(rows),
        'verified_preliminary_test_code_matches':len(precheck),'code_delta':delta,
        'scope':'Snapshot identity and applicability of isolated preliminary code-test evidence only',
        'stage_acceptance':'NOT_GRANTED'}
(out/'CAPTURE-RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
