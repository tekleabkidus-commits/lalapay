"""Integrate only the exact passing source and browser-port-normalized test."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';RUN=OUT/'fixed-20260909T084014Z';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-025'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='2ecb486f0441e757949b9dfc3ec9cb8527749086df94ff1f9be60f444c07cdfc'
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert all(sha(ROOT/p)==h for p,h in base.items() if p.startswith('frontend/'))
result=json.loads((RUN/'RESULTS.json').read_text());assert result['status']=='PASS_TARGETED' and result['changedInputs']==[] and all(c['exitCode']==0 for c in result['commands'])
stats=json.loads((RUN/'repair-results.json').read_text())['stats'];assert stats['expected']==9 and stats['unexpected']==0 and stats['skipped']==0
inputs=json.loads((RUN/'INPUT-MANIFEST.json').read_text());changes=[]
for rel in ['apps/backoffice/src/OnBehalfExamples.tsx','tests/browser/on-behalf-copy-repair.spec.ts']:
 draft=OUT/'draft'/rel;target=FRONT/rel;assert sha(draft)==inputs[rel]
 data=draft.read_bytes()
 if rel.startswith('tests/'):
  assert data.count(b':4998')==1;data=data.replace(b':4998',b':4320');assert not target.exists()
 before=sha(target) if target.exists() else None;target.write_bytes(data);changes.append({'path':'frontend/'+rel,'beforeSha256':before,'draftSha256':sha(draft),'afterSha256':sha(target),'differenceFromExecutedDraft':'4998-to4320 only' if rel.startswith('tests/') else 'NONE'})
(OUT/'INTEGRATION.json').write_text(json.dumps({'base':'S2A-REQ-025','fixedRun':RUN.name,'files':changes,'changesBeyondTwoFiles':[]},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':changes}))
