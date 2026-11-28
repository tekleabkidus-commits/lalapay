"""Integrate only four exact targeted-passing files; normalize browser port only."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';RUN=OUT/'fixed-20260909T094147Z';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-029'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='93096c021136495d3ed2054a2cff1f65f9d6fd7bba27e3312184e358b1c9688a'
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert all(sha(ROOT/p)==h for p,h in base.items() if p.startswith('frontend/'))
result=json.loads((RUN/'RESULTS.json').read_text());assert result['status']=='PASS_TARGETED' and result['changedInputs']==[] and all(c['exitCode']==0 for c in result['commands'])
stats=json.loads((RUN/'repair-results.json').read_text())['stats'];assert stats['expected']==8 and stats['unexpected']==0 and stats['skipped']==0
resolution=json.loads((RUN/'PACKAGE-RESOLUTION.json').read_text());assert resolution['localSharedSourceSha256']==sha(OUT/'draft/packages/design-system/src/primitives.tsx') and '/consent-repair-030-fixed-' in resolution['resolved']
inputs=json.loads((RUN/'INPUT-MANIFEST.json').read_text());changes=[]
for rel in ['packages/design-system/src/primitives.tsx','tests/harness/dialog/main.tsx','tests/harness/dialog/ReviewCopyHarness.tsx','tests/browser/shared-review-copy.spec.ts']:
 draft=OUT/'draft'/rel;target=FRONT/rel;assert sha(draft)==inputs[rel];data=draft.read_bytes()
 if rel=='tests/browser/shared-review-copy.spec.ts':assert data.count(b':4999')==1;data=data.replace(b':4999',b':4320')
 before=sha(target) if target.exists() else None;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);changes.append({'path':'frontend/'+rel,'beforeSha256':before,'draftSha256':sha(draft),'afterSha256':sha(target),'differenceFromExecutedDraft':'4999-to4320 only' if rel=='tests/browser/shared-review-copy.spec.ts' else 'NONE'})
(OUT/'INTEGRATION.json').write_text(json.dumps({'base':'S2A-REQ-029','fixedRun':RUN.name,'files':changes,'changesBeyondFourFiles':[],'packageResolution':'Corrected local package junctions; initial fixed attempt did not load draft and is preserved as failed tooling qualification.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':changes}))
