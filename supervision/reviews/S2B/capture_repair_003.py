from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,difflib,sys
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'retest-003'
request=root/'supervision/requests/S2A/S2A-REQ-003';expected=sys.argv[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
data=(request/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==expected
assert not (out/'CAPTURE-RESULT.json').exists()
manifest=json.loads(data);changes=[];diffs=[]
for row in manifest['files']:
 rel=Path(row['path']);assert not rel.is_absolute() and '..' not in rel.parts
 b=(request/'snapshot'/rel).read_bytes();assert sha(b)==row['sha256'] and len(b)==row['bytes'],rel
 dest=out/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b);assert sha(dest.read_bytes())==row['sha256']
 old=own/'review-002/snapshot'/rel
 if not old.exists():old=own/'review-001/snapshot'/rel
 prior=old.read_bytes() if old.exists() else None
 changes.append({'path':rel.as_posix(),'state':'UNCHANGED' if b==prior else 'CHANGED' if prior is not None else 'ADDED','previous_sha256':sha(prior) if prior is not None else None,'new_sha256':sha(b),'append_only':b.startswith(prior) if prior is not None else None})
 if rel.parts[0]=='frontend':
  target=out/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
  if '/dist/' not in rel.as_posix() and b!=prior:
   try:diffs.append(''.join(difflib.unified_diff((prior or b'').decode('utf-8').splitlines(True),b.decode('utf-8').splitlines(True),fromfile='BASE/'+rel.as_posix(),tofile='REQ003/'+rel.as_posix())))
   except UnicodeDecodeError:pass
(out/'SNAPSHOT-MANIFEST.json').write_bytes(data)
(out/'S2A-REQ-003.md').write_bytes((request.parent/'S2A-REQ-003.md').read_bytes())
(out/'SOURCE-DELTA.diff').write_text('\n'.join(diffs),encoding='utf-8')
result={'captured_at_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':expected,'verified_files':len(changes),'base':'REQ001+REQ002','files':changes}
(out/'CAPTURE-RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'manifest_sha256':expected,'verified_files':len(changes),'frontend_source_changes':[r for r in changes if r['path'].startswith('frontend/') and '/dist/' not in r['path']]},indent=2))
