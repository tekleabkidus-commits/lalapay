from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'INTEGRATION.json').exists();runs=[]
for p in OUT.glob('prototype-*'):
 if (p/'RESULTS.json').exists():
  r=json.loads((p/'RESULTS.json').read_text())
  if r['status']=='PASS_TARGETED':runs.append((p,r))
assert len(runs)==1;run,result=runs[0];assert not result['changedInputs'];stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['expected']==3 and stats['unexpected']==0
inputs=json.loads((run/'INPUT-MANIFEST.json').read_text());assert len(inputs)==140
files=[p for p in (OUT/'draft').rglob('*') if p.is_file()];assert len(files)==4;rows=[]
for p in files:
 rel=p.relative_to(OUT/'draft');assert sha(p)==inputs[rel.as_posix()];target=FRONT/rel;before=sha(target);data=p.read_bytes()
 if rel.as_posix()=='tests/browser/agent-copy.spec.ts':data=data.replace(b'4992',b'4320')
 target.write_bytes(data);rows.append({'path':target.relative_to(ROOT).as_posix(),'beforeSha256':before,'draftSha256':sha(p),'afterSha256':sha(target),'change':'Exact final draft except test4992-to4320'})
assert sha(FRONT/'packages/design-system/src/primitives.tsx')==inputs['packages/design-system/src/primitives.tsx']
(OUT/'INTEGRATION.json').write_text(json.dumps({'sourceRun':run.name,'files':rows,'inputCount':140,'primitiveSha256':inputs['packages/design-system/src/primitives.tsx']},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':4,'sourceRun':run.name,'sharedPrimitives':'UNCHANGED035','portTranslation':'4992-to4320 test only'}))
