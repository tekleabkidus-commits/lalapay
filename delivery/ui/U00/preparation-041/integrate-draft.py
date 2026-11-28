from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-040'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'INTEGRATION.json').exists()
run=OUT/'prototype-20260909T212226Z';result=json.loads((run/'RESULTS.json').read_text());stats=json.loads((run/'repair-results.json').read_text())['stats'];inputs=json.loads((run/'INPUT-MANIFEST.json').read_text())
assert result['status']=='PASS_TARGETED' and not result['changedInputs'] and stats['expected']==9 and stats['unexpected']==0 and len(inputs)==142
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='64014562769327eda247c8b686f8eb058b1ab3267a1e5566e9dba83c7235f64b'
files=[p for p in (OUT/'draft').rglob('*') if p.is_file()];assert len(files)==4;rows=[]
for p in files:
 rel=p.relative_to(OUT/'draft');target=FRONT/rel;before=sha(target) if target.exists() else None;assert before==base.get(target.relative_to(ROOT).as_posix()) and sha(p)==inputs[rel.as_posix()]
 data=p.read_bytes()
 if rel.as_posix()=='tests/browser/metric-context.spec.ts':assert data.count(b'4991')==1;data=data.replace(b'4991',b'4320')
 target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);rows.append({'path':target.relative_to(ROOT).as_posix(),'beforeSha256':before,'draftSha256':sha(p),'afterSha256':sha(target),'bytes':len(data),'CRLF':data.count(b'\r\n'),'LF':data.count(b'\n'),'change':'Exact final draft; test URL4991-to4320 only'})
assert sum(r['beforeSha256'] is None for r in rows)==2 and sha(FRONT/'packages/design-system/src/primitives.tsx')=='4be8a3fb9e880695a0bdbc69c351cdea5bf518ed65c598a176c74c9aa8974bf3'
(OUT/'INTEGRATION.json').write_text(json.dumps({'sourceRun':run.name,'inputCount':142,'files':rows,'sourceOnly040Unchanged':True,'distStill036':True},indent=2)+'\n',encoding='utf-8');print(json.dumps({'integratedFiles':4,'modified':2,'new':2,'sourceRun':run.name,'dist':'unchanged036'}))
