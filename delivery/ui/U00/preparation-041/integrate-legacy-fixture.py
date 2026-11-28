from pathlib import Path
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
run=OUT/'legacy-prototype-20260909T213619Z';r=json.loads((run/'RESULTS.json').read_text());stats=json.loads((run/'repair-results.json').read_text())['stats'];inputs=json.loads((run/'INPUT-MANIFEST.json').read_text())
assert r['status']=='PASS_TARGETED' and not r['changedInputs'] and stats['expected']==1 and stats['unexpected']==0 and len(inputs)==142
p=FRONT/'tests/harness/dialog/TypedHarness.tsx';draft=OUT/'draft/tests/harness/dialog/TypedHarness.tsx';prep=json.loads((OUT/'LEGACY-FIXTURE-REPAIR.json').read_text());assert sha(p)==prep['beforeSha256'] and sha(draft)==prep['afterSha256']==inputs['tests/harness/dialog/TypedHarness.tsx']
assert not (OUT/'INTEGRATION-SUPPLEMENT.json').exists();p.write_bytes(draft.read_bytes())
(OUT/'INTEGRATION-SUPPLEMENT.json').write_text(json.dumps({'sourceRun':run.name,'path':p.relative_to(ROOT).as_posix(),'beforeSha256':prep['beforeSha256'],'afterSha256':sha(p),'change':'One asOf attribute on synthetic stale copy fixture; exact draft. No browser assertion or product-source change.','finalDelta':'5files:3modified2new;142inputs','dist':'still036'},indent=2)+'\n',encoding='utf-8')
text='First canonical20260909T212511Z had five checks PASS then253browserPASS/1FAIL (existing shared-copy fixture omitted stale observation, creating a second Unavailable label/strict selector failure; later copy assertions unreached). It is preserved as INCOMPLETE_OR_FAILED, exit1/no input drift,142 original inputs archived from its isolated checkout. No full-pass or unexplained timeout claim. One explicit illustrative asOf attribute added to TypedHarness, original typed-confirmation.spec.ts assertions unchanged. Targeted legacy-prototype213619Z142inputs/type/boundary/affected1PASS21:36:25.491869–21:36:31.834057UTC; runtime-only4320→4991 test translation retained. Supplement integrates only that fixture; final5file delta3modified2new,142inputs. Original Metric9FAIL→9PASS→undefined-case9PASS and images/source/B040858+lead/current037–040 artifacts/old qualifications remain. Live dist still036. Second full canonical not yet started;4870 untouched.'
(OUT/'SECOND-PROGRESS.md').write_text(text+'\n',encoding='utf-8');base=json.loads((OUT/'PRE-CANONICAL-CONTINUITY.json').read_text());rows=[];now=datetime.datetime.now(datetime.timezone.utc).isoformat()
for row in base['records']:
 record=ROOT/row['path'];before=record.read_bytes();assert sha(record)==row['sha256']
 with record.open('a',encoding='utf-8') as f:f.write('\n\n## Actual041 legacy fixture follow-up — '+now+'\n\n'+text+'\n')
 rows.append({'path':row['path'],'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(record)})
(OUT/'PRE-SECOND-CANONICAL-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'records':rows},indent=2)+'\n',encoding='utf-8');print('One fixture integrated; all10 actual follow-ups appended; second canonical pending.')
