from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
own=Path(__file__).resolve().parent;out=own/'review-034';sha=lambda b:hashlib.sha256(b).hexdigest();assert not (out/'REPORT-MANIFEST.json').exists()
request_sha='a9bf53d6f412cb29482052ac25d15eb55e2814d629671e37b565516c0c1a3572';data=(out/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==request_sha;request=json.loads(data);assert len(request['files'])==1227
for r in request['files']:
 b=(out/'snapshot'/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
 if r['path'].startswith('frontend/'):assert sha((out/r['path']).read_bytes())==r['sha256']
v=json.loads((out/'VERIFICATION.json').read_bytes());assert v['result']=='PASS_SCOPED' and v['closedFinding']=='S2B-SRC-033-F01' and v['newFindings']==[]
(out/'BEFORE-FREEZE-IDENTITY.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':1227,'submitted_software_identities':150,'mismatches':[]},indent=2)+'\n',encoding='utf-8')
files=[]
for parent,dirs,names in os.walk(out):
 dirs[:]=[name for name in dirs if name not in {'node_modules','npm-cache','__pycache__'} and (name!='.vite' or Path(parent).name=='dist')];files.extend(Path(parent)/name for name in names)
files += [own/name for name in ['capture_dynamic_tabs_034.py','run_dynamic_tabs_034.py','run_tabs_probes_034.py','run_tabs_order_repair_034.py','retry_tabs_page_setup_034.py','verify_dynamic_tabs_034.py','freeze_dynamic_tabs_034.py']]
entries=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(files)]
record={'report':'S2B-UI-034','created_at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_task':'01a082f0-efb7-7212-9b0f-e44153dc2e62','request_manifest_sha256':request_sha,'result':'PASS_SCOPED','closed_findings':['S2B-SRC-033-F01'],'new_findings':[],'scope':'Local shared Tabs behavior and narrow player-journey source repair. Original227 browser passes/1 page setup timeout and narrow unchanged retry preserved. No actual authority/AT/device or stage acceptance.','stage_acceptance':'NOT_GRANTED','files':entries};(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
previous=json.loads((own/'FINAL-EVIDENCE-VERIFICATION-SRC033.json').read_bytes())['reports'];checks=[]
for r in [{'manifest':'review-034/REPORT-MANIFEST.json'},*previous]:
 rel=r['manifest'];manifest=own/rel;digest=sha(manifest.read_bytes())
 if 'sha256' in r:assert digest==r['sha256']
 m=json.loads(manifest.read_bytes());base=own/'attribution-004' if rel.startswith('attribution-004/') else own;bad=[x['path'] for x in m['files'] if sha((base/x['path']).read_bytes())!=x['sha256']];assert not bad,(rel,bad);checks.append({'manifest':rel,'sha256':digest,'files':len(m['files']),'mismatches':bad})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':checks,'report_sha256':sha((out/'S2B-UI-034.md').read_bytes()),'manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'evidence_files':len(entries),'result':'ZERO_MISMATCHES'};(own/'FINAL-EVIDENCE-VERIFICATION-UI034.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='reports'},indent=2))
