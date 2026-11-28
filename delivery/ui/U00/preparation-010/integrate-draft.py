"""Preflight every intended copy before mutating owned frontend inputs."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONTEND=ROOT/'frontend';prototype=OUT/'prototype-20260909T035159Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-009';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='2c20872775981c2cf60a978b504735da1c3e7bdfe4af3564401c47e49541770d':raise SystemExit('009 manifest mismatch')
before={}
for row in json.loads(mp.read_text())['files']:
 if sha(base/'snapshot'/row['path'])!=row['sha256']:raise SystemExit('009 snapshot changed')
 if row['path'].startswith('frontend/') and '/dist/' not in row['path']:
  if sha(ROOT/row['path'])!=row['sha256']:raise SystemExit('Live009 source changed')
  before[row['path'][9:]]=row['sha256']
if json.loads((prototype/'RESULTS.json').read_text())['status']!='PROTOTYPE_PASS_ONLY':raise SystemExit('Prototype not passed')
hashes=json.loads((prototype/'INPUT-MANIFEST.json').read_text());paths=[]
for app in ['backoffice','saas-admin','iframe-checkout']:
 paths.extend(f'apps/{app}/src/{name}' for name in ['App.tsx','app-copy.ts','main.tsx'])
paths.extend(['tests/harness/dialog/AppCopyHarness.tsx','tests/harness/dialog/main.tsx'])
for rel in paths:
 if sha(prototype/'inputs/frontend'/rel)!=hashes[rel]:raise SystemExit('Prototype source mismatch')
test=OUT/'draft/app-copy.spec.ts'
if '127.0.0.1:4962' in test.read_text():raise SystemExit('Canonical test has prototype port')
for rel in paths:shutil.copyfile(prototype/'inputs/frontend'/rel,FRONTEND/rel)
shutil.copyfile(test,FRONTEND/'tests/browser/app-copy.spec.ts')
if any(sha(FRONTEND/rel)!=hashes[rel] for rel in paths):raise SystemExit('Copied source identity mismatch')
(OUT/'INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseManifestSha256':sha(mp),'prototypeInputsSha256':sha(prototype/'INPUT-MANIFEST.json'),'before':{p:before.get(p) for p in paths},'after':{p:sha(FRONTEND/p) for p in paths},'canonicalTestSha256':sha(test),'testDeltaAfterPrototype':'Added open expanded-dialog axe, horizontal-overflow and screenshot assertions to existing three backoffice breakpoint cases; corrected final test title. Full default suite will exercise these additions.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prototypeByteIdenticalInputs':len(paths),'canonicalNewBrowserFile':sha(test),'dependencyAndSharedComponentChanges':0}))
