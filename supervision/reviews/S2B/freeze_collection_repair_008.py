from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
own=Path(__file__).resolve().parent;out=own/'retest-008';sha=lambda b:hashlib.sha256(b).hexdigest();assert not (out/'REPORT-MANIFEST.json').exists()
files=[]
for parent,dirs,names in os.walk(out):
 dirs[:]=[name for name in dirs if name not in {'node_modules','npm-cache','.vite','__pycache__'}];files.extend(Path(parent)/name for name in names)
files += [own/name for name in ['capture_collection_repair_008.py','run_collection_repair_008.py','run_collection_probes_008.py','run_collection_cancellation_008.py','run_collection_cancellation_02_008.py','run_collection_cancellation_03_008.py','run_collection_cancellation_04_008.py','verify_collection_repair_008.py','freeze_collection_repair_008.py']]
rows=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-UI-008','created_at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_task':'01a082f0-efb7-7212-9b0f-e44153dc2e62','request_manifest_sha256':'18ea22284d80521ac2f499c7212d2b5d1bf5601725dc4dcd1e5bbeb3aa4f21a3','result':'PASS_SCOPED','open_findings':[],'closed_findings':['S2B-UI-007-F01','S2B-UI-007-F02'],'stage_acceptance':'NOT_GRANTED','excluded_runtime_dependencies':['node_modules','npm-cache','.vite','__pycache__'],'files':rows}
(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8');checks=[]
for rel,base in [('retest-008/REPORT-MANIFEST.json',own),('review-007/REPORT-MANIFEST.json',own),('retest-006/REPORT-MANIFEST.json',own),('review-005/REPORT-MANIFEST.json',own),('review-004/REPORT-MANIFEST.json',own),('retest-003/REPORT-MANIFEST.json',own),('review-001/REPORT-MANIFEST.json',own),('attribution-004/REPORT-MANIFEST.json',own/'attribution-004')]:
 manifest=own/rel;data=json.loads(manifest.read_bytes());bad=[row['path'] for row in data['files'] if sha((base/row['path']).read_bytes())!=row['sha256']];assert not bad,(rel,bad);checks.append({'manifest':rel,'sha256':sha(manifest.read_bytes()),'files':len(data['files']),'mismatches':bad})
assert sha((out/'SNAPSHOT-MANIFEST.json').read_bytes())==record['request_manifest_sha256']
report_hash=sha((out/'S2B-UI-008.md').read_bytes());manifest_hash=sha((out/'REPORT-MANIFEST.json').read_bytes());verification={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'report_sha256':report_hash,'manifest_sha256':manifest_hash,'request_files_included':708,'result':'ZERO_MISMATCHES'}
(own/'FINAL-EVIDENCE-VERIFICATION-UI008.json').write_text(json.dumps(verification,indent=2)+'\n',encoding='utf-8');print(json.dumps({'report_sha256':report_hash,'manifest_sha256':manifest_hash,'evidence_files':len(rows),'checks':checks},indent=2))
