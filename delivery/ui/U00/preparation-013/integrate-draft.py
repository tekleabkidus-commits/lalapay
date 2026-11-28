"""Preflight immutable012 and exact helper prototype inputs before integration."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONTEND=ROOT/'frontend';prototype=OUT/'prototype-20260909T043038Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-012';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='371c32f59d774fa4b5ba1913c83a96aeea9904d2919b08ff62da0dd64f9736cc':raise SystemExit('012 manifest mismatch')
before={}
for row in json.loads(mp.read_text())['files']:
 if sha(base/'snapshot'/row['path'])!=row['sha256']:raise SystemExit('012 snapshot changed')
 if row['path'].startswith('frontend/') and '/dist/' not in row['path']:
  if sha(ROOT/row['path'])!=row['sha256']:raise SystemExit('Live012 source changed')
  before[row['path'][9:]]=row['sha256']
if json.loads((prototype/'RESULTS.json').read_text())['status']!='PROTOTYPE_PASS_ONLY':raise SystemExit('Prototype not passed')
rows=sum([json.loads((OUT/name).read_text())['files'] for name in ['HELPER-DRAFT-IDENTITY.json','ADAPTER-DRAFT-IDENTITY.json']],[])
paths=[row['source'][9:] for row in rows]+['tests/helper-copy.test.ts'];hashes=json.loads((prototype/'INPUT-MANIFEST.json').read_text())
for rel in paths:
 if sha(prototype/'inputs/frontend'/rel)!=hashes[rel]:raise SystemExit('Prototype source mismatch')
app=(prototype/'inputs/frontend/apps/agent-portal/src/App.tsx').read_text()
if "setNotice('updated')" not in app or "{notice?t(notice):''}" not in app:raise SystemExit('Adapter lacks semantic-notice repair')
for rel in paths:shutil.copyfile(prototype/'inputs/frontend'/rel,FRONTEND/rel)
test=OUT/'draft/tests/browser/helper-copy.spec.ts';shutil.copyfile(test,FRONTEND/'tests/browser/helper-copy.spec.ts')
if any(sha(FRONTEND/rel)!=hashes[rel] for rel in paths):raise SystemExit('Copied source mismatch')
(OUT/'INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseManifestSha256':sha(mp),'prototypeInputsSha256':sha(prototype/'INPUT-MANIFEST.json'),'before':{p:before.get(p) for p in paths},'after':{p:sha(FRONTEND/p) for p in paths},'canonicalBrowserTestSha256':sha(test),'testDeltaAfterPrototype':'Canonical port/newline serialization plus actual offscreen skip-link geometry and viewport screenshot additions; application/helper/unit bytes are exact prototype copies.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'exactPrototypeInputs':len(paths),'newBrowserFile':sha(test),'dependenciesChanged':False,'semanticNoticeRepairPreserved':True}))
