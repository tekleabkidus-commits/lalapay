from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-016';request=root/'supervision/requests/S2A/S2A-REQ-016';sha=lambda b:hashlib.sha256(b).hexdigest()
expected='c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13';data=(request/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==expected;manifest=json.loads(data);assert len(manifest['files'])==163 and not out.exists();out.mkdir();seen=set();carry=[]
for r in manifest['files']:
 rel=Path(r['path']);assert not rel.is_absolute() and '..' not in rel.parts and r['path'] not in seen;seen.add(r['path']);b=(request/'snapshot'/rel).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'];p=out/'snapshot'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);assert sha(p.read_bytes())==r['sha256']
 if rel.parts[0]=='frontend':assert b==(own/'review-015/snapshot'/rel).read_bytes();carry.append({'path':r['path'],'sha256':sha(b),'equal_REQ015':True})
assert len(carry)==116
(out/'SNAPSHOT-MANIFEST.json').write_bytes(data);(out/'S2A-REQ-016.md').write_bytes((request.parent/'S2A-REQ-016.md').read_bytes());(out/'CAPTURE-RESULT.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':expected,'verified_files':163,'frontend_inputs_and_artifacts':carry,'software_tests':'NOT_RERUN_SOURCE_ONLY_CHECKPOINT'},indent=2)+'\n',encoding='utf-8');print('Verified163 request files;116 frontend source/artifact identities equal015.')
