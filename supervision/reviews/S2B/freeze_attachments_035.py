from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
own=Path(__file__).resolve().parent;out=own/'review-035';sha=lambda b:hashlib.sha256(b).hexdigest();assert not (out/'REPORT-MANIFEST.json').exists()
request_sha='b9fd559fe1c9593b054ab5f11b2e9fd17cf2eed57c2ac7d2852ff3de0a60125a';data=(out/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==request_sha;request=json.loads(data);assert len(request['files'])==1112
for r in request['files']:
 b=(out/'snapshot'/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
 if r['path'].startswith('frontend/'):assert sha((out/r['path']).read_bytes())==r['sha256']
v=json.loads((out/'VERIFICATION.json').read_bytes());assert v['result']=='PASS_SCOPED' and v['newFindings']==[]
(out/'BEFORE-FREEZE-IDENTITY.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':1112,'submitted_software_identities':156,'mismatches':[]},indent=2)+'\n',encoding='utf-8')
files=[]
for parent,dirs,names in os.walk(out):
 dirs[:]=[name for name in dirs if name not in {'node_modules','npm-cache','__pycache__'} and (name!='.vite' or Path(parent).name=='dist')];files.extend(Path(parent)/name for name in names)
files += [own/name for name in ['capture_attachments_035.py','run_attachments_035.py','run_attachment_probes_035.py','run_attachment_name_repair_035.py','verify_attachments_035.py','freeze_attachments_035.py']]
entries=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-UI-035','created_at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_task':'01a082f0-efb7-7212-9b0f-e44153dc2e62','request_manifest_sha256':request_sha,'result':'PASS_SCOPED','closed_findings':[],'new_findings':[],'scope':'Local funding attachment presenter; independent66unit242browser PASS, reviewer accessible-name assertion correction and producer selector LF-to-CRLF qualification preserved. No actual Auth/Files/finance/AT/device or stage acceptance.','stage_acceptance':'NOT_GRANTED','files':entries};(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
previous=json.loads((own/'FINAL-EVIDENCE-VERIFICATION-UI034.json').read_bytes())['reports'];checks=[]
for r in [{'manifest':'review-035/REPORT-MANIFEST.json'},*previous]:
 rel=r['manifest'];manifest=own/rel;digest=sha(manifest.read_bytes())
 if 'sha256' in r:assert digest==r['sha256']
 m=json.loads(manifest.read_bytes());base=own/'attribution-004' if rel.startswith('attribution-004/') else own;bad=[x['path'] for x in m['files'] if sha((base/x['path']).read_bytes())!=x['sha256']];assert not bad,(rel,bad);checks.append({'manifest':rel,'sha256':digest,'files':len(m['files']),'mismatches':bad})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'report_sha256':sha((out/'S2B-UI-035.md').read_bytes()),'manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'evidence_files':len(entries),'result':'ZERO_MISMATCHES'};(own/'FINAL-EVIDENCE-VERIFICATION-UI035.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='reports'},indent=2))
