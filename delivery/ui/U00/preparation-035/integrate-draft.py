from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';RUN=OUT/'prototype-20260909T193217Z';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-034'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'INTEGRATION.json').exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')=='a9bf53d6f412cb29482052ac25d15eb55e2814d629671e37b565516c0c1a3572'
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert all(sha(ROOT/p)==h for p,h in base.items() if p.startswith('frontend/'))
r=json.loads((RUN/'RESULTS.json').read_text());assert r['status']=='PASS_TARGETED' and not r['changedInputs'];stats=json.loads((RUN/'repair-results.json').read_text())['stats'];assert stats['expected']==14 and stats['unexpected']==stats['skipped']==0
resolution=json.loads((RUN/'PACKAGE-RESOLUTION.json').read_text());assert resolution['localSharedSourceSha256']==sha(FRONT/'packages/design-system/src/primitives.tsx') and '/funding-proof-035-prototype-' in resolution['resolved']
inputs=json.loads((RUN/'INPUT-MANIFEST.json').read_text());drafts=sorted(p for p in (OUT/'draft').rglob('*') if p.is_file());assert len(drafts)==8 and all(sha(p)==inputs[p.relative_to(OUT/'draft').as_posix()] for p in drafts)
changes=[]
for p in drafts:
 rel=p.relative_to(OUT/'draft');target=FRONT/rel;data=p.read_bytes();difference='NONE'
 if rel.as_posix()=='tests/browser/funding-proof.spec.ts':assert data.count(b':4993')==1;data=data.replace(b':4993',b':4320');difference='4993-to4320 only'
 before=sha(target) if target.exists() else None;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);changes.append({'path':'frontend/'+rel.as_posix(),'beforeSha256':before,'draftSha256':sha(p),'afterSha256':sha(target),'differenceFromExecutedDraft':difference})
(OUT/'INTEGRATION.json').write_text(json.dumps({'base':'S2A-REQ-034','targetedRun':RUN.name,'files':changes,'changesBeyondEightFiles':[],'localResolutionAsserted':True},indent=2)+'\n',encoding='utf-8');print(json.dumps({'integratedFiles':len(changes),'newFiles':sum(r['beforeSha256'] is None for r in changes)}))
