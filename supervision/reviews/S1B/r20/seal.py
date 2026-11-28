from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for req in ['S1A-REQ-019','S1A-REQ-020']:
 root=P/'supervision/requests/S1A'/req;m=json.loads((root/'files-manifest.json').read_text());assert all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r19';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'212base_23overlay_6code_182source_stable':True,'original_r19_indexed_evidence_preserved':True},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ020 inert protocol repair; copied source/code hashes separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0344.json';idx=S/'REVIEW-INDEX-20260909T0352.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r20/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-020.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-FXP-019-F01','S1B-FXP-019-F02'],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:52 UTC. REQ020 PASS at r20/S1B-REV-020.md closes S1B-FXP-019-F01/F02.21 original methods pass;4 original retaining-audit faults now retain pending-validation events with terminal denial,16 invalid-clock controls close permanently,7 invalid launches reject safely,139 positive inert exchanges pass.212base/23overlay/6code/182source stable;3protocol files changed, precheck3/source182 unchanged.15A19exact prefixes and originalr19 indexed evidence preserved. All current repair findings have scoped closures.

- No kernel/socket/store/crypto/material/durable-audit/DB/runtime qualification. Source2.1.0 and bounded Kit1.0.1 active; candidate3.0.0-r3 NOT ADOPTED; complete fixture implementation, qualified roles/runtime/run authority, G004A/B/C,FX01–13,SUP-G001–003 and incompleteE0/UI/hosted gates OPEN.
- Exact next action: review newly received REQ021 object-format/nonce primitives,213inputs manifestb26232ea3f3d4f3d352599c843556c1b46d0c683ca31f7aa83583e4a12c45b9e. Keep parser-valid/unverified bytes and single-process counter evidence distinct from AEAD/authentication/root association. No actual crypto/runtime/material run authorized or needed. No B process running.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-020.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
