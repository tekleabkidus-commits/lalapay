from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
own=Path(__file__).resolve().parent;out=own/'review-040';sha=lambda b:hashlib.sha256(b).hexdigest();assert not (out/'REPORT-MANIFEST.json').exists()
request_sha='64014562769327eda247c8b686f8eb058b1ab3267a1e5566e9dba83c7235f64b';data=(out/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==request_sha;request=json.loads(data);assert len(request['files'])==840
for r in request['files']:
 b=(out/'snapshot'/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
 if r['path'].startswith('frontend/'):assert sha((own/'review-036/snapshot'/r['path']).read_bytes())==r['sha256']
v=json.loads((out/'VERIFICATION.json').read_bytes());assert v['result']=='PASS_SCOPED' and v['newFindings']==[]
(out/'BEFORE-FREEZE-IDENTITY.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':840,'submitted_software_identities':156,'mismatches':[]},indent=2)+'\n',encoding='utf-8')
files=[]
for parent,dirs,names in os.walk(out):
 dirs[:]=[name for name in dirs if name not in {'node_modules','npm-cache','__pycache__'} and (name!='.vite' or Path(parent).name=='dist')];files.extend(Path(parent)/name for name in names)
files += [own/name for name in ['capture_metrics_overlay_040.py','verify_metrics_overlay_040.py','freeze_metrics_overlay_040.py']]
entries=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-SRC-040','created_at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_task':'01a082f0-efb7-7212-9b0f-e44153dc2e62','request_manifest_sha256':request_sha,'result':'PASS_SCOPED','closed_findings':[],'new_findings':[],'scope':'Source-only SaaS metrics annotations for57 existing fields and4 actions/33 definitions;52 full contexts and416 inherited identities,three catalog rows. Current037 journeys,038debt,039funding and all156 software/build identities unchanged; no effective grants, commercial activation, runtime or stage acceptance.','stage_acceptance':'NOT_GRANTED','files':entries};(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
previous=json.loads((own/'FINAL-EVIDENCE-VERIFICATION-SRC039.json').read_bytes())['reports'];checks=[]
for r in [{'manifest':'review-040/REPORT-MANIFEST.json'},*previous]:
 rel=r['manifest'];manifest=own/rel;digest=sha(manifest.read_bytes())
 if 'sha256' in r:assert digest==r['sha256']
 m=json.loads(manifest.read_bytes());base=own/'attribution-004' if rel.startswith('attribution-004/') else own;bad=[x['path'] for x in m['files'] if sha((base/x['path']).read_bytes())!=x['sha256']];assert not bad,(rel,bad);checks.append({'manifest':rel,'sha256':digest,'files':len(m['files']),'mismatches':bad})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'report_sha256':sha((out/'S2B-SRC-040.md').read_bytes()),'manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'evidence_files':len(entries),'result':'ZERO_MISMATCHES'};(own/'FINAL-EVIDENCE-VERIFICATION-SRC040.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='reports'},indent=2))
