from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-034';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(Q/'files-manifest.json')=='ed5e33ca2d55870b25e3fd0057b705fdd202ab119855161a32f8f7450aa32d54'
m=json.loads((Q/'files-manifest.json').read_text())
for root in [Q,R/'inputs']:assert all(sha(root/f['path'])==f['sha256'] and (root/f['path']).stat().st_size==f['bytes'] for f in m['files'])
assert all(sha(P/row['path'])==row['sha256'] for row in json.loads((R/'reconstructed-builder-inputs.json').read_text()))
for n in ['cleanup_contract.py','test_cleanup_contract.py','CLEANUP-CONTRACT.md']:assert sha(P/'candidate-fixture'/n)==sha(S/'r33/candidate-fixture'/n)
old=S/'r33';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
a=json.loads((R/'inputs/work/runtime-artifacts/PUBLIC-ARTIFACT-INVENTORY.json').read_text());obs=a['saved_runtime_discovery'];matches=[]
for item,row in zip(obs['reported_daemon_and_image_metadata'],obs['raw_logs'],strict=True):
 raw=json.loads((R/'inputs'/row['path']).read_text());assert raw==item['metadata'];matches.append({'label':item['label'],'raw_log_sha256':row['sha256'],'content_equals_saved_metadata':True})
(R/'final-preservation.json').write_text(json.dumps({'all60_original_and_copied_members_stable':True,'all73_reconstructed_builder_inputs_stable':True,'all3_REQ033_files_stable':True,'r33_indexed_evidence_entries_preserved':len(oldindex['files']),'raw_log_content_comparison':matches},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0]!='inputs'];e.write_text(json.dumps({'scope':'REQ034 documentary public inventory; all60 copied inputs bound by input-audit manifest','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0639.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r34/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-034.md','REVIEW-EVIDENCE-SHA256.json']],'disposition':'PASS_DOCUMENTARY_INVENTORY_ONLY','open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ034 PASS for documentary inventory only at r34/S1B-REV-034.md. No new finding; all current repair findings retain scoped closures.60 immutable members/37 referenced identities/31 accepted support files/73 reconstructed builder inputs/15 A35 prefixes verified.17 operational groups remain missing or unqualified. Two historical raw logs agree with original20260909T031932 NOT_READY/exit2 metadata; no fresh runtime inspection is claimed. Three accepted REQ033 cleanup files and r33 indexed evidence unchanged.

- Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. G004-A/B/C, FX01–13, real qualified reviewers/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates OPEN. No runtime or material operation; no unchanged suite/archive repeated.
- Next: lead selects separately bounded preparation from concrete missing list; consume a new immutable checkpoint or substantive coordination. One bounded peer wait, then resume on input if none ready.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-034.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
