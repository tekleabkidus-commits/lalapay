"""Integrate only targeted-passing draft files, normalizing one browser port."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';RUN=OUT/'prototype-20260909T180229Z';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-031'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'INTEGRATION.json').exists();assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='c30e8a1e886b2c0f50f39d3fc072b7a2679acd7932d96b2c7b6ca4584796c27c'
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert all(sha(ROOT/p)==h for p,h in base.items() if p.startswith('frontend/'))
result=json.loads((RUN/'RESULTS.json').read_text());assert result['status']=='PASS_TARGETED' and result['changedInputs']==[] and all(c['exitCode']==0 for c in result['commands'])
stats=json.loads((RUN/'repair-results.json').read_text())['stats'];assert stats['expected']==35 and stats['unexpected']==0 and stats['skipped']==0
resolution=json.loads((RUN/'PACKAGE-RESOLUTION.json').read_text());assert resolution['localSharedSourceSha256']==sha(OUT/'draft/packages/design-system/src/primitives.tsx') and '/destination-reveal-032-prototype-' in resolution['resolved']
inputs=json.loads((RUN/'INPUT-MANIFEST.json').read_text());changes=[];drafts=sorted(p for p in (OUT/'draft').rglob('*') if p.is_file());assert len(drafts)==9
for draft in drafts:assert sha(draft)==inputs[draft.relative_to(OUT/'draft').as_posix()]
for draft in drafts:
 rel=draft.relative_to(OUT/'draft');target=FRONT/rel;data=draft.read_bytes()
 if rel.as_posix()=='tests/browser/destination-reveal.spec.ts':assert data.count(b':4995')==1;data=data.replace(b':4995',b':4320')
 before=sha(target) if target.exists() else None;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);changes.append({'path':'frontend/'+rel.as_posix(),'beforeSha256':before,'draftSha256':sha(draft),'afterSha256':sha(target),'differenceFromExecutedDraft':'4995-to4320 only' if rel.as_posix()=='tests/browser/destination-reveal.spec.ts' else 'NONE'})
(OUT/'INTEGRATION.json').write_text(json.dumps({'base':'S2A-REQ-031','targetedRun':RUN.name,'files':changes,'changesBeyondNineFiles':[],'localResolutionAsserted':True},indent=2)+'\n',encoding='utf-8');print(json.dumps({'integratedFiles':len(changes),'newFiles':sum(r['beforeSha256'] is None for r in changes)}))
