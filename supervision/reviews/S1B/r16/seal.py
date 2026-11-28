from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((R/'input-audit.json').read_text());source=P/'supervision/requests/S1A/S1A-REQ-016'
assert all(sha(source/f['path'])==f['sha256'] for f in m['files'])
copy=json.loads((R/'application-audit.json').read_text())['files'];assert {p.relative_to(R/'application').as_posix():sha(p) for p in (R/'application').rglob('*') if p.is_file()}==copy
(R/'final-preservation.json').write_text(json.dumps({'978_input_members_stable':True,'759_application_copy_stable':True,'scope':'Actual analysis ran only against B independent/cold_phpstan; no source application run'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ016 code/evidence review and isolated controls; application hashes separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0320.json';idx=S/'REVIEW-INDEX-20260909T0326.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r16/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-016.md','REVIEW-EVIDENCE-SHA256.json']],'open_findings':['S1B-E006-016-F01'],'preserved_source_closure':'S1B-SRC-014-F01 documentary only','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:26 UTC. REQ016 REVIEWED_WITH_FINDINGS at r16/S1B-REV-016.md, OPEN P3 S1B-E006-016-F01. Configured .phpstan-cache is counted as source input; actual cold PHPStan on B's one-class fixture passes with source unchanged but aggregate fails solely for generated resultCache.php. Narrow cache boundary fix requested; prior warm run remains accurate in its own scope.

-978 inputs/759 copied app stable;755 previously accepted files unchanged plus4 CI additions.12 original tests pass; independent failed/BLOCKED PostgreSQL, all-pass, input add/change/delete, invalid plans and preservation controls work. Actual PHPStan fixture run only, no full app or PostgreSQL. Both A actual runs/log hashes/inventories and311 tests/2744 assertions audited; empty migrations FAIL and5missing lanesBLOCKED.10 exact record prefixes (5A15 appends/5unchanged) verified.
- r15 source closure retained; source2.1.0 and bounded planning/Kit1.0.1 active. Candidate3.0.0 NOT ADOPTED, G004A/B/C,FX01–13, qualified roles/runtime/run authority, UI/hosted/incomplete substages OPEN. No material or stage acceptance.
- Exact next action: review REQ017 disabled candidate PRECHECK,217 members manifest e05e789f5ba6996afb51e4cd59da08e461494eeeadf9f8dd5c68b9d47aded0b0; mock discovery only, no Docker/runtime/material activity. Retest REQ016 narrow repair when frozen. No B test process running.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-016.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
