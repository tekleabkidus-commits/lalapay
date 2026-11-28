from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib,shutil
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-021';request=root/'supervision/requests/S2A/S2A-REQ-021';sha=lambda b:hashlib.sha256(b).hexdigest()
data=(request/'SNAPSHOT-MANIFEST.json').read_bytes();expected='7b17c70786b83c9d87089d976a05b4fba33c57fdb73885d1acd68c3f630fb628';assert sha(data)==expected;manifest=json.loads(data);assert len(manifest['files'])==715 and not (out/'CAPTURE-RESULT.json').exists();delta=[];diffs=[]
for r in manifest['files']:
 b=(out/'snapshot'/r['path']).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'] and b==(request/'snapshot'/r['path']).read_bytes();rel=Path(r['path'])
 if rel.parts[0]=='frontend' and 'dist' not in rel.parts:
  assert (out/rel).read_bytes()==b;before=own/'review-020/snapshot'/rel;old=before.read_bytes() if before.exists() else None;state='UNCHANGED' if old==b else 'ADDED' if old is None else 'CHANGED';delta.append({'path':r['path'],'state':state,'old_sha256':sha(old) if old is not None else None,'sha256':sha(b)})
  if state!='UNCHANGED':diffs.append(''.join(difflib.unified_diff((old or b'').decode().splitlines(True),b.decode().splitlines(True),fromfile='REQ020/'+r['path'],tofile='REQ021/'+r['path'])))
assert len(delta)==112 and sum(r['state']!='UNCHANGED' for r in delta)==20
source=json.loads((out/'snapshot/delivery/ui/U00/preparation-021/20260909T065203Z/SOURCE-INPUT.json').read_bytes());prior=own/'review-020/snapshot'/source['path'];assert sha(prior.read_bytes())==source['sha256'];target=out/source['path'];assert not target.exists();target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(prior,target)
(out/'SUPPLEMENTAL-TEST-INPUT.json').write_text(json.dumps({'source':source,'sourceBytesFrom':str(prior),'priorRequestManifestSha256':sha((own/'review-020/SNAPSHOT-MANIFEST.json').read_bytes()),'supplementalPath':source['path'],'qualification':'Not one of021 request715 entries; recovered byte-identical prior frozen test fixture at the exact SHA declared in021 SOURCE-INPUT.'},indent=2)+'\n',encoding='utf-8')
(out/'SNAPSHOT-MANIFEST.json').write_bytes(data);(out/'S2A-REQ-021.md').write_bytes((request.parent/'S2A-REQ-021.md').read_bytes());(out/'SOURCE-DELTA.diff').write_text('\n'.join(diffs),encoding='utf-8');(out/'CAPTURE-RESULT.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':expected,'verified_files':715,'frontend_inputs':112,'frontend_delta':delta,'supplemental_test_input':source},indent=2)+'\n',encoding='utf-8');print(json.dumps({'verified_files':715,'inputs':112,'changes':[r['path'] for r in delta if r['state']!='UNCHANGED'],'supplemental_test_fixture':source},indent=2))
