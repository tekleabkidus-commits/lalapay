from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
input=json.loads((R/'input-audit.json').read_text())
for name,m in [('S1A-REQ-018',input['overlay']),('S1A-REQ-016',json.loads((P/'supervision/requests/S1A/S1A-REQ-016/files-manifest.json').read_text()))]:assert all(sha(P/'supervision/requests/S1A'/name/f['path'])==f['sha256'] for f in m['files'])
copy=json.loads((R/'application-audit.json').read_text())['files'];assert {p.relative_to(R/'application').as_posix():sha(p) for p in (R/'application').rglob('*') if p.is_file()}==copy
old=S/'r16';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'978base_151overlay_759app_stable':True,'all_original_r16_indexed_evidence_preserved':True,'original_r16_evidence_index_sha256':sha(old/'REVIEW-EVIDENCE-SHA256.json')},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ018 narrow cache repair; copied application tree separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0330.json';idx=S/'REVIEW-INDEX-20260909T0334.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r18/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-018.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-E006-016-F01'],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:34 UTC. REQ018 PASS at r18/S1B-REV-018.md closes S1B-E006-016-F01. All currently reported repair findings have scoped closure evidence.978base/151overlay/759copied app stable; exactly3changed files and756others unchanged.13original tests pass; actual PHPStan with exact original B cold fixture and warm cache pass, real config/source/nested-cache source mutations stillFAIL. All other9 lanes synthetic; no fullapp/DB/Docker/runtime/material qualification. A's3controls/logs and5A17prefixes verified; all original r16 indexed evidence retained.

- r15 source-proposal closure and r17 disabled metadata-precheck PASS remain scoped. Full material-bearing fixture implementation is still missing; actual foundation run retains empty-migrationFAIL and5BLOCKED lanes. Source2.1.0 and bounded Kit1.0.1 active, candidate3.0.0-r3 NOT ADOPTED; G004A/B/C,FX01–13, qualifiedroles/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates remain open. No stage acceptance.
- Exact next action: consume a substantive new immutable checkpoint for disabled fixture or other authorized dependency-ready preparation. No pending repair or B process; do not repeat unchanged full app tests. One bounded peer wait may locate a newly ready checkpoint; otherwise resume on new input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-018.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
