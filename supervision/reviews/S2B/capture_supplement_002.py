from pathlib import Path
from datetime import datetime, timezone
import json, hashlib
own=Path(__file__).resolve().parent
root=own.parents[2]
src=root/'supervision/requests/S2A/S2A-REQ-002'
out=own/'review-002'
sha=lambda b:hashlib.sha256(b).hexdigest()
data=(src/'SNAPSHOT-MANIFEST.json').read_bytes()
assert sha(data)=='df176a085c9f6ccbffa30a9fb765f6e9b206d833ebc2637dda13a7a6e831ef0a'
assert not out.exists()
manifest=json.loads(data)
for row in manifest['files']:
    rel=Path(row['path']); assert not rel.is_absolute() and '..' not in rel.parts
    b=(src/'snapshot'/rel).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256'],rel
    dest=out/'snapshot'/rel; dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
    assert sha(dest.read_bytes())==row['sha256']
(out/'SNAPSHOT-MANIFEST.json').write_bytes(data)
(out/'S2A-REQ-002.md').write_bytes((src.parent/'S2A-REQ-002.md').read_bytes())
checks=[]
base=own/'review-001/snapshot'
for p in (out/'snapshot').rglob('*'):
    if not p.is_file():continue
    rel=p.relative_to(out/'snapshot'); prior=base/rel
    if prior.exists():checks.append({'path':rel.as_posix(),'append_only':p.read_bytes().startswith(prior.read_bytes())})
result={'captured_at_utc':datetime.now(timezone.utc).isoformat(),'files_verified':len(manifest['files']),'manifest_sha256':sha(data),'existing_files':checks}
assert all(r['append_only'] for r in checks)
(out/'CAPTURE-RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
