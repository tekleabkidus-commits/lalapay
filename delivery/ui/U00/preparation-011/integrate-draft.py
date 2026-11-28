"""Integrate the final exercised agent copy inputs after a complete base preflight."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONTEND=ROOT/'frontend';prototype=OUT/'prototype-20260909T040951Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-010';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='3ae8a01492010a2ff7e1c4f1635de521ff848b20ca56a0180538d0d359e8f395':raise SystemExit('010 manifest mismatch')
before={}
for row in json.loads(mp.read_text())['files']:
 if sha(base/'snapshot'/row['path'])!=row['sha256']:raise SystemExit('010 snapshot changed')
 if row['path'].startswith('frontend/') and '/dist/' not in row['path']:
  if sha(ROOT/row['path'])!=row['sha256']:raise SystemExit('Live010 source changed')
  before[row['path'][9:]]=row['sha256']
if json.loads((prototype/'RESULTS.json').read_text())['status']!='PROTOTYPE_PASS_ONLY':raise SystemExit('Prototype not passed')
hashes=json.loads((prototype/'INPUT-MANIFEST.json').read_text());paths=[f'apps/agent-portal/src/{name}' for name in ['App.tsx','app-copy.ts','main.tsx','InteractionGallery.tsx','interaction-copy.ts']]+['tests/harness/dialog/AppCopyHarness.tsx']
for rel in paths:
 if sha(prototype/'inputs/frontend'/rel)!=hashes[rel]:raise SystemExit('Prototype source mismatch')
test=OUT/'draft/agent-copy.spec.ts'
if test.read_text()!=(prototype/'inputs/frontend/tests/browser/agent-copy.spec.ts').read_text().replace('127.0.0.1:4972','127.0.0.1:4320'):raise SystemExit('Canonical test text differs beyond ports')
for rel in paths:shutil.copyfile(prototype/'inputs/frontend'/rel,FRONTEND/rel)
shutil.copyfile(test,FRONTEND/'tests/browser/agent-copy.spec.ts')
if any(sha(FRONTEND/rel)!=hashes[rel] for rel in paths):raise SystemExit('Copied source mismatch')
(OUT/'INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseManifestSha256':sha(mp),'prototypeInputsSha256':sha(prototype/'INPUT-MANIFEST.json'),'before':{p:before.get(p) for p in paths},'after':{p:sha(FRONTEND/p) for p in paths},'canonicalTestSha256':sha(test),'testDifferences':'Canonical local port and newline serialization only; text otherwise matches final prototype.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prototypeByteIdenticalInputs':len(paths),'canonicalNewBrowserFile':sha(test),'dependencyAndSharedComponentChanges':0}))
