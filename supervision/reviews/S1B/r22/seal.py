from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];I=P/'supervision/requests/S1A/S1A-REQ-022'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((R/'input-audit.json').read_text());assert all(sha(I/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
(R/'final-preservation.json').write_text(json.dumps({'217inputs_12code_182source_stable':True,'scope':'Memory backend/threads and isolated fakeOS only; native Windows rejected before open; bounded test subprocesses exited'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ022 journal review and inert deadlock repro; copied input trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0357.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r22/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-022.md','REVIEW-EVIDENCE-SHA256.json']],'open_findings':['S1B-AUD-022-F01'],'prior_scoped_closures':'Retained','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ022 REVIEWED_WITH_FINDINGS at r22/S1B-REV-022.md. OPEN P2 S1B-AUD-022-F01: on_failure is invoked under non-reentrant journal lock; callback append to already-disabled journal self-deadlocks. Direct and Channel→Journal inert reproductions retain1backendattempt/1callback; Channel.begin cannot return or close. B daemon workers ended with their bounded subprocesses; no B process remains. A has exact repro/repair recommendation.

-217inputs/12code/182source stable;3newjournal files only.13original methods without skips,26event negatives,5clock controls,64records/8threads, uint64 exhaustion,3uncertain-append and7mockPOSIXconstructor/partial-write controls pass; normal2-recordChannel exchange passes. ActualWindows guard rejects beforeopen. No actualLinuxjournal/fsync/material/DB/runtime.15A21exact prefixes preserved. A22 companion archive announced outside022scope; not independently re-audited.
- Prior r20/r21 and earlier scoped closures retained. Full eventcatalog/controller/hostdurability/material/runtime/cleanup qualification missing. Source2.1.0 and boundedKit1.0.1active,candidate3.0.0-r3 NOT ADOPTED; G004A/B/C,FX01–13,qualifiedroles/implementation/runtime/run authority,SUP-G001–003,incompleteE0/UI/hostedgatesOPEN.
- Exact next action: consume narrow immutable locking/notification repair; retest direct andChannel reentry, terminal/callback counts, uncertain bytes and concurrent writers. Review later disjoint disabled module only when frozen. No unchanged source/fullapp/runtime repeat.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-022.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
