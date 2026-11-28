"""Reconcile the already-copied overlay after the canonical test byte guard caught CRLF normalization."""
from pathlib import Path
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-008';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='18ea22284d80521ac2f499c7212d2b5d1bf5601725dc4dcd1e5bbeb3aa4f21a3':raise SystemExit('008 manifest changed')
before={}
for row in json.loads(mp.read_text())['files']:
 if sha(base/'snapshot'/row['path'])!=row['sha256']:raise SystemExit('008 immutable input changed')
 if row['path'].startswith('frontend/') and '/dist/' not in row['path']:before[row['path'][9:]]=row['sha256']
prototype=OUT/'prototype-20260909T033433Z'
paths=['packages/design-system/src/primitives.tsx','packages/design-system/src/component-copy.tsx','packages/design-system/src/TypedConfirmationDialog.tsx','packages/design-system/src/index.ts','apps/backoffice/src/ConfirmationExamples.tsx','apps/backoffice/src/confirmation-copy.ts','apps/backoffice/src/main.tsx','tests/harness/dialog/TypedHarness.tsx','tests/harness/dialog/main.tsx']
hashes=json.loads((prototype/'INPUT-MANIFEST.json').read_text())
for rel in paths:
 if sha(ROOT/'frontend'/rel)!=hashes[rel] or sha(prototype/'inputs/frontend'/rel)!=hashes[rel]:raise SystemExit('Prototype mismatch: '+rel)
for rel,h in before.items():
 if rel not in paths and sha(ROOT/'frontend'/rel)!=h:raise SystemExit('Unexpected008 input delta: '+rel)
test=ROOT/'frontend/tests/browser/typed-confirmation.spec.ts';draft=OUT/'draft/typed-confirmation.spec.ts'
if test.read_text()!=draft.read_text():raise SystemExit('Canonical test text mismatch')
if test.read_text()!=(prototype/'inputs/frontend/tests/browser/typed-confirmation.spec.ts').read_text().replace('127.0.0.1:4951','127.0.0.1:4311').replace('127.0.0.1:4952','127.0.0.1:4320'):raise SystemExit('Prototype test differs beyond ports/newlines')
record={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseManifestSha256':sha(mp),'prototypeInputsSha256':sha(prototype/'INPUT-MANIFEST.json'),'before':{p:before.get(p) for p in paths},'after':{p:sha(ROOT/'frontend'/p) for p in paths},'browserTestSha256':sha(test),'draftBrowserTestSha256':sha(draft),'browserTextIdentity':'equal except canonical ports and Windows CRLF serialization','retainedFailure':'integrate-draft.py copied overlay then exited1 because byte guard compared CRLF test to LF draft. Orchestration subsequently started full verification before inspecting that exit. This reconciliation verifies actual copied inputs; it does not relabel the failed guard as passing. No application bytes differ from exercised prototype.','B008Retest':'PENDING_FINAL_DISPOSITION','status':'INTEGRATED_FULL_SUITE_RUNNING'}
(OUT/'INTEGRATION.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'verifiedPrototypeInputs':len(paths),'other008InputsUnchanged':len(before)-sum(p in before for p in paths),'canonicalTestTextMatches':True,'sourceMutationsThisReconciliation':0}))
