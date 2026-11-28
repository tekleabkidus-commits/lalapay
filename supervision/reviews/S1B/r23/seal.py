from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for req in ['S1A-REQ-022','S1A-REQ-023']:
 root=P/'supervision/requests/S1A'/req;m=json.loads((root/'files-manifest.json').read_text());assert all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r22';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'217base_24overlay_12code_182source_stable':True,'original_r22_indexed_evidence_preserved':True,'scope':'Inert/mocked retest only; bounded workers completed'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ023 narrow journal repair; copied source/code trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0409.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r23/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-023.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-AUD-022-F01'],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ023 PASS at r23/S1B-REV-023.md closes S1B-AUD-022-F01. All current repair findings have scoped closures. 217 base/24 overlay/12 code/182 source hashes stable; only three journal files change, other nine code/source182 unchanged. 16 original methods without skips pass. Three exact direct reentry faults return terminal errors with one callback/backend attempt and unchanged uncertain bytes; eight writers reject while notification is still active; Channel begin/finish now close once; 64 positive threaded records preserve sequence. All B workers completed. 15 A23 records preserve REQ022 prefixes; original r22 indexed evidence retained.

- No actual POSIX journal/fsync/material/runtime qualification. Full event catalog/controller/host durability/material/cleanup integration remains incomplete. Source2.1.0 and bounded Kit1.0.1 active; candidate3.0.0-r3 NOT ADOPTED. G004-A/B/C, FX01–13, qualified roles/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates remain OPEN.
- Exact next action: consume a new substantive immutable disabled lifecycle checkpoint. No pending repair or B process; do not repeat unchanged source/full application/runtime checks. One bounded peer wait may locate newly ready work; otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-023.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
