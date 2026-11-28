from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
own=Path(__file__).resolve().parent;out=own/'review-016';sha=lambda b:hashlib.sha256(b).hexdigest();assert not (out/'REPORT-MANIFEST.json').exists()
request_sha='c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13';data=(out/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==request_sha;request=json.loads(data);assert len(request['files'])==163
for r in request['files']:
 b=(out/'snapshot'/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
 if r['path'].startswith('frontend/'):assert b==(own/'review-015/snapshot'/r['path']).read_bytes()
files=[p for p in out.rglob('*') if p.is_file()]+[own/name for name in ['capture_inventory_016.py','verify_inventory_016.py','freeze_inventory_016.py']];entries=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-SEM-016','created_at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_task':'01a082f0-efb7-7212-9b0f-e44153dc2e62','request_manifest_sha256':request_sha,'result':'PASS_SCOPED_NAMED_FACT_INTERPRETATIONS_ONLY','fact_review_sha256':sha((out/'FACT-REVIEW.csv').read_bytes()),'confirmed_findings':[],'stage_acceptance':'NOT_GRANTED','files':entries};(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
previous=json.loads((own/'FINAL-EVIDENCE-VERIFICATION-UI015.json').read_bytes())['reports'];checks=[]
for rel in ['review-016/REPORT-MANIFEST.json',*[r['manifest'] for r in previous]]:
 manifest=own/rel;m=json.loads(manifest.read_bytes());base=own/'attribution-004' if rel.startswith('attribution-004/') else own;bad=[r['path'] for r in m['files'] if sha((base/r['path']).read_bytes())!=r['sha256']];assert not bad,(rel,bad);checks.append({'manifest':rel,'sha256':sha(manifest.read_bytes()),'files':len(m['files']),'mismatches':bad})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'report_sha256':sha((out/'S2B-SEM-016.md').read_bytes()),'manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'fact_review_sha256':record['fact_review_sha256'],'evidence_files':len(entries),'result':'ZERO_MISMATCHES'};(own/'FINAL-EVIDENCE-VERIFICATION-SEM016.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='reports'},indent=2))
