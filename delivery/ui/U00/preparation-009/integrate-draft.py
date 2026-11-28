"""Integrate exercised typed/copy bytes after verifying immutable008 and prototype inputs."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONTEND=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-008';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='18ea22284d80521ac2f499c7212d2b5d1bf5601725dc4dcd1e5bbeb3aa4f21a3':raise SystemExit('008 manifest identity mismatch')
for row in json.loads(mp.read_text())['files']:
 if sha(base/'snapshot'/row['path'])!=row['sha256']:raise SystemExit('Immutable008 changed')
 if row['path'].startswith('frontend/') and '/dist/' not in row['path'] and sha(ROOT/row['path'])!=row['sha256']:raise SystemExit('Live frontend diverged from008')
prototype=OUT/'prototype-20260909T033433Z'
if json.loads((prototype/'RESULTS.json').read_text())['status']!='PROTOTYPE_PASS_ONLY':raise SystemExit('Prototype did not pass')
paths=['packages/design-system/src/primitives.tsx','packages/design-system/src/component-copy.tsx','packages/design-system/src/TypedConfirmationDialog.tsx','packages/design-system/src/index.ts','apps/backoffice/src/ConfirmationExamples.tsx','apps/backoffice/src/confirmation-copy.ts','apps/backoffice/src/main.tsx','tests/harness/dialog/TypedHarness.tsx','tests/harness/dialog/main.tsx']
hashes=json.loads((prototype/'INPUT-MANIFEST.json').read_text());before={}
for rel in paths:
 source=prototype/'inputs/frontend'/rel
 if sha(source)!=hashes[rel]:raise SystemExit('Prototype source identity mismatch: '+rel)
 before[rel]=sha(FRONTEND/rel) if (FRONTEND/rel).exists() else None
for rel in paths:shutil.copyfile(prototype/'inputs/frontend'/rel,FRONTEND/rel)
test=FRONTEND/'tests/browser/typed-confirmation.spec.ts';test.write_text((prototype/'inputs/frontend/tests/browser/typed-confirmation.spec.ts').read_text().replace('127.0.0.1:4951','127.0.0.1:4311').replace('127.0.0.1:4952','127.0.0.1:4320'),encoding='utf-8')
if sha(test)!=sha(OUT/'draft/typed-confirmation.spec.ts'):raise SystemExit('Canonical test differed beyond prototype ports')
for rel in paths:
 if sha(FRONTEND/rel)!=hashes[rel]:raise SystemExit('Integration identity mismatch')
(OUT/'INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseManifestSha256':sha(mp),'prototypeInputsSha256':sha(prototype/'INPUT-MANIFEST.json'),'before':before,'after':{rel:sha(FRONTEND/rel) for rel in paths},'browserTestSha256':sha(test),'prototypeOnlyChangesExcluded':['alternate ports','prototype Playwright config'],'B008Retest':'PENDING_FINAL_DISPOSITION; original failing probes passed per B update','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print('Integrated nine exact prototype inputs and canonical browser test; preserved immutable008. No dependency or collection change.')
