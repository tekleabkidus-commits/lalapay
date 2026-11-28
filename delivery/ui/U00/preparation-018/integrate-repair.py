from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-017'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='bed17e3905fda9cad7ec8f2b3e9cd2647afb7d1efb2bb2e637b4742477ec71d3'
assert all(sha(BASE/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
baseline=OUT/'baseline-20260909T061028Z';result=json.loads((baseline/'RESULTS.json').read_text());assert not result['changedInputs'] and result['commands'][0]['exitCode']==0 and result['commands'][1]['exitCode']==1
text=(baseline/'02-stdout.log').read_text();assert '2 failed' in text and text.count('Received: checked')==2
rows=json.loads((OUT/'DRAFT-IDENTITY.json').read_text())['files'];assert len(rows)==2
for row in rows:
 assert sha(FRONT/row['path'])==row['beforeSha256'] and sha(OUT/'draft'/row['path'])==row['draftSha256']
 if row['path'].endswith('WithdrawalExamples.tsx'):assert sha(baseline/'inputs/frontend'/row['path'])==row['beforeSha256']
 else:assert (OUT/'draft'/row['path']).read_text()==(baseline/'inputs/frontend'/row['path']).read_text().replace('127.0.0.1:4990','127.0.0.1:4320')
for row in rows:shutil.copyfile(OUT/'draft'/row['path'],FRONT/row['path'])
(OUT/'INTEGRATION.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'files':rows,'baselineResultsSha256':sha(baseline/'RESULTS.json'),'baseline':'Two new assertions fail on retained checked consent in unchanged017; no other software checks claimed for baseline.','change':'One rendered bank copy value added to reviewed context; two issue/claim change/revert/equal/unrelated cases appended. No prior assertion removed.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':len(rows)}))
