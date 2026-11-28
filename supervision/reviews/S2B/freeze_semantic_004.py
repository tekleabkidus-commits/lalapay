from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
own=Path(__file__).resolve().parent;out=own/'review-004';sha=lambda b:hashlib.sha256(b).hexdigest()
assert not (out/'REPORT-MANIFEST.json').exists()
files=[p for p in out.iterdir() if p.is_file()]+[own/n for n in ['capture_semantic_004.py','verify_semantic_004.py','finish_semantic_004_review.py','freeze_semantic_004.py']]
rows=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-SEM-004','created_at_utc':datetime.now(timezone.utc).isoformat(),'request_manifest_sha256':'53b4da0bd37bb0dd90aa2e8bf335c76b096e5d59b466ceeb312295ef052d700d','result':'PASS_SCOPED_NAMED_FACT_INTERPRETATIONS','confirmed_findings':0,'unit_completeness':'NOT_ACCEPTED','stage_acceptance':'NOT_GRANTED','files':rows}
(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
checks=[]
for m,base in [(out/'REPORT-MANIFEST.json',own),(own/'retest-003/REPORT-MANIFEST.json',own),(own/'review-001/REPORT-MANIFEST.json',own)]:
 d=json.loads(m.read_text(encoding='utf-8'));bad=[r['path'] for r in d['files'] if sha((base/r['path']).read_bytes())!=r['sha256']];assert not bad
 checks.append({'manifest':m.relative_to(own).as_posix(),'manifest_sha256':sha(m.read_bytes()),'files':len(d['files']),'mismatches':bad})
request=json.loads((out/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'));bad=[r['path'] for r in request['files'] if sha((out/'snapshot'/r['path']).read_bytes())!=r['sha256']];assert not bad
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'request_files_reverified':len(request['files']),'request_mismatches':bad}
(own/'FINAL-EVIDENCE-VERIFICATION-SEM004.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'report_sha256':sha((out/'S2B-SEM-004.md').read_bytes()),'manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'evidence_files':len(rows),'verification':result},indent=2))
