from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';p=FRONT/'tests/harness/dialog/TypedHarness.tsx';target=OUT/'draft/tests/harness/dialog/TypedHarness.tsx'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
first=OUT/'20260909T212511Z';r=json.loads((first/'RESULTS.json').read_text());assert r['status']=='INCOMPLETE_OR_FAILED' and not r['changedInputs'] and [c['exitCode'] for c in r['commands']]==[0,0,0,0,0,1]
assert '253 passed' in (first/'06-stdout.log').read_text() and '1 failed' in (first/'06-stdout.log').read_text()
inputs=json.loads((first/'INPUT-MANIFEST.json').read_text());work=FRONT/'.verification/preparation-041-20260909T212511Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;dest=first/'inputs/frontend'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,dest)
old=p.read_bytes();before=b'<Metric label="Stale example" amount="0.00" currency="ETB" state="STALE" basis="Supplied example basis"/>';after=before.replace(b'/>',b' asOf="Illustrative saved observation: 09 September 2026, 20:00 UTC"/>')
assert old.count(before)==1 and not target.exists();target.write_bytes(old.replace(before,after))
(OUT/'LEGACY-FIXTURE-REPAIR.json').write_text(json.dumps({'failedCanonical':'20260909T212511Z','sourceInputsArchived':len(inputs),'firstCanonical':'253PASS1FAIL; existing copy test strict selector sees2Unavailable labels because stale fixture omitted observation context. Later stale/remaining copy assertions unreached. Not an unexplained timeout or fullPASS.','path':'tests/harness/dialog/TypedHarness.tsx','beforeSha256':sha(p),'afterSha256':sha(target),'change':'One asOf attribute on synthetic stale fixture; original typed-confirmation.spec.ts assertions unchanged. No actual source timestamp claim.','beforeCRLF':old.count(b'\r\n'),'afterCRLF':target.read_bytes().count(b'\r\n')},indent=2)+'\n',encoding='utf-8');print('First failed canonical142inputs archived; one stale harness observation attribute prepared.')
