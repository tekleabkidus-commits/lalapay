from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];I=P/'supervision/requests/S1A/S1A-REQ-021'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((R/'input-audit.json').read_text());assert all(sha(I/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
(R/'final-preservation.json').write_text(json.dumps({'213inputs_9code_182source_stable':True,'scope':'Inert parser/AAD and local allocator threads; no real key/AEAD/authenticated result'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ021 object primitives; copied source/code hashes separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0352.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r21/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-021.md','REVIEW-EVIDENCE-SHA256.json']],'REQ021':'PASS inert structural/single-process allocator scope','open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ021 PASS at r21/S1B-REV-021.md for unverified object/AAD and single-process allocator primitives.213inputs/9code/182source stable;3newfiles only, precheck/protocol6/source182 unchanged.14original methods,18independent exactAAD records,123negative structural/binding cases and bounds/redaction/unavailable-crypto controls pass.8Bthreads/128attempts yield32unique counters1–32 and96denials; disable/exhaustion/copy restrictions work.15A20exact prefixes retained. B corrected a17-byte inert marker setup error; original draft retained. No actual crypto/root/authentication/material/runtime evidence.

- All current repair findings closed in scope, including r20protocol repair. Sealed registry/object lifecycle/root association/AEAD/durableaudit/native/cleanup integration still missing. Source2.1.0 and bounded Kit1.0.1 active; candidate3.0.0-r3 NOT ADOPTED; G004A/B/C,FX01–13,qualifiedroles/code/runtime/run authority,SUP-G001–003 and incompleteE0/UI/hosted gates OPEN.
- Exact next action: receive a substantive immutable disabled lifecycle/audit checkpoint. No B process or pending repair; do not repeat unchanged source/fullapp/runtime checks. One bounded peer wait may locate newly ready work, otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-021.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
