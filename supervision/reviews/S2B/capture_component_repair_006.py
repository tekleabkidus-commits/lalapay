from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,difflib,shutil
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'retest-006';request=root/'supervision/requests/S2A/S2A-REQ-006'
sha=lambda b:hashlib.sha256(b).hexdigest()
expected='a56001fe92fe1271473f98269f4f2001c09f340e15c4b5d4e229723bb34a894e'
data=(request/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==expected
manifest=json.loads(data);assert not out.exists();out.mkdir()
seen=set();delta=[];diffs=[]
for row in manifest['files']:
 rel=Path(row['path']);assert not rel.is_absolute() and '..' not in rel.parts and row['path'] not in seen;seen.add(row['path'])
 b=(request/'snapshot'/rel).read_bytes();assert sha(b)==row['sha256'] and len(b)==row['bytes']
 p=out/'snapshot'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);assert sha(p.read_bytes())==row['sha256']
 if rel.parts[0]=='frontend' and 'dist' not in rel.parts:
  p=out/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
  prior=own/'review-005/snapshot'/rel;old=prior.read_bytes() if prior.exists() else None
  state='UNCHANGED' if b==old else 'ADDED' if old is None else 'CHANGED'
  delta.append({'path':rel.as_posix(),'state':state,'old_sha256':sha(old) if old is not None else None,'sha256':sha(b)})
  if state!='UNCHANGED':diffs.append(''.join(difflib.unified_diff((old or b'').decode().splitlines(True),b.decode().splitlines(True),fromfile='REQ005/'+rel.as_posix(),tofile='REQ006/'+rel.as_posix())))
catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
(out/catalog).parent.mkdir(parents=True);shutil.copyfile(out/'snapshot'/catalog,out/catalog)
originals=[]
for rel in ['reviewer-harness/index.html','reviewer-harness/main.tsx','reviewer-serve.mjs','reviewer.playwright.config.ts','reviewer-tests/combobox-probes.spec.ts']:
 b=(own/'review-005/frontend'/rel).read_bytes();target=out/'frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
 originals.append({'path':rel,'sha256':sha(b),'identical_to_original_B_regression':True})
(out/'SNAPSHOT-MANIFEST.json').write_bytes(data)
(out/'S2A-REQ-006.md').write_bytes((request.parent/'S2A-REQ-006.md').read_bytes())
(out/'SOURCE-DELTA.diff').write_text('\n'.join(diffs),encoding='utf-8')
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':expected,'files_verified':len(seen),'frontend_inputs':len(delta),'frontend_delta':delta,'original_B_regression_inputs':originals}
(out/'CAPTURE-RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'manifest_sha256':expected,'files':len(seen),'frontend_inputs':len(delta),'changes':[r for r in delta if r['state']!='UNCHANGED'],'unchanged_B_inputs':originals},indent=2))
