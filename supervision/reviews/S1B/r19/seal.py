from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];I=P/'supervision/requests/S1A/S1A-REQ-019'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((R/'input-audit.json').read_text());assert all(sha(I/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
(R/'final-preservation.json').write_text(json.dumps({'212inputs_6code_182source_stable':True,'scope':'B executed only inert parser/authorization/state/audit-spy controls'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ019 inert executable protocol review; copied source/code hashes separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0334.json';idx=S/'REVIEW-INDEX-20260909T0344.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r19/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-019.md','REVIEW-EVIDENCE-SHA256.json']],'open_findings':['S1B-FXP-019-F01','S1B-FXP-019-F02'],'prior_scoped_closures':'Retained','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:44 UTC. REQ019 REVIEWED_WITH_FINDINGS at r19/S1B-REV-019.md. OPEN P2 S1B-FXP-019-F01: four post-append audit/phase/deadline faults reject the inert response but retain an INERT_EXCHANGE_COMPLETED audit outcome. OPEN P3 S1B-FXP-019-F02: clock integer10**400 escapes as OverflowError in begin/finish without closure/callback and permits continuation after clock recovery. A has exact reproductions; narrow immutable repair requested.

-212inputs/6code/182source stable;3new protocol files only, precheck3/r3source182 unchanged.19original methods+64parser negatives+616grant matrix cases(18allows) pass. Four audit-outcome and2nonclosing-clock faults retained. All tests inert; no socket/store/crypto/material/DB/Docker/durable-audit action.15A18exact prefixes(5REQ018+10REQ017) and includedr17/r18report identities verified. B first negative draft used a valid correlationID; preserved/corrected B fixture only.
- All previous scoped closures remain retained. Source2.1.0 and bounded Kit1.0.1 active; candidate3.0.0-r3 NOT ADOPTED. Complete fixture implementation, qualified roles/runtime/run authority,G004A/B/C,FX01–13,SUP-G001–003 and incompleteE0/UI/hosted gates remain open. No stage acceptance.
- Exact next action: consume narrow protocol repair and retest original audit/clock controls with positive lifecycle cases. Review subsequent disjoint disabled object-frame/nonce preparation only when immutable input arrives. No pending B process or unchanged suite repetition.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-019.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
