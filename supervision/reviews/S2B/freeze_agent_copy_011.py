from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
own=Path(__file__).resolve().parent;out=own/'review-011';sha=lambda b:hashlib.sha256(b).hexdigest();assert not (out/'REPORT-MANIFEST.json').exists()
request_sha='e97ead093f85e5daad046cc5bee937eb5d7910a21efd378b3b3a0026263330f1'
request_bytes=(out/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(request_bytes)==request_sha
request=json.loads(request_bytes);assert len(request['files'])==806
for row in request['files']:
 b=(out/'snapshot'/row['path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256'],row['path']
frontend=[row for row in request['files'] if row['path'].startswith('frontend/')];assert len(frontend)==106
for row in frontend:
 b=(out/row['path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256'],row['path']
(out/'BEFORE-FREEZE-IDENTITY.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_manifest_sha256':request_sha,'request_snapshot_files':806,'frontend_source_and_artifact_files':106,'mismatches':[]},indent=2)+'\n',encoding='utf-8')
files=[]
for parent,dirs,names in os.walk(out):
 dirs[:]=[name for name in dirs if name not in {'node_modules','npm-cache','.vite','__pycache__'}];files.extend(Path(parent)/name for name in names)
files += [own/name for name in ['capture_agent_copy_011.py','run_agent_copy_011.py','run_agent_copy_probes_011.py','verify_agent_copy_011.py','freeze_agent_copy_011.py']]
rows=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-UI-011','created_at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_task':'01a082f0-efb7-7212-9b0f-e44153dc2e62','request_manifest_sha256':request_sha,'result':'CHANGES_REQUESTED','open_findings':['S2B-UI-011-F01'],'stage_acceptance':'NOT_GRANTED','excluded_runtime_dependencies':['node_modules','npm-cache','.vite','__pycache__'],'files':rows}
(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8');checks=[]
for rel,base in [('review-011/REPORT-MANIFEST.json',own),('review-010/REPORT-MANIFEST.json',own),('review-009/REPORT-MANIFEST.json',own),('retest-008/REPORT-MANIFEST.json',own),('review-007/REPORT-MANIFEST.json',own),('retest-006/REPORT-MANIFEST.json',own),('review-005/REPORT-MANIFEST.json',own),('review-004/REPORT-MANIFEST.json',own),('retest-003/REPORT-MANIFEST.json',own),('review-001/REPORT-MANIFEST.json',own),('attribution-004/REPORT-MANIFEST.json',own/'attribution-004')]:
 manifest=own/rel;data=json.loads(manifest.read_bytes());bad=[row['path'] for row in data['files'] if sha((base/row['path']).read_bytes())!=row['sha256']];assert not bad,(rel,bad);checks.append({'manifest':rel,'sha256':sha(manifest.read_bytes()),'files':len(data['files']),'mismatches':bad})
report_hash=sha((out/'S2B-UI-011.md').read_bytes());manifest_hash=sha((out/'REPORT-MANIFEST.json').read_bytes());verification={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'report_sha256':report_hash,'manifest_sha256':manifest_hash,'request_files_included':806,'result':'ZERO_MISMATCHES'}
(own/'FINAL-EVIDENCE-VERIFICATION-UI011.json').write_text(json.dumps(verification,indent=2)+'\n',encoding='utf-8');print(json.dumps({'report_sha256':report_hash,'manifest_sha256':manifest_hash,'evidence_files':len(rows),'checks':checks},indent=2))
