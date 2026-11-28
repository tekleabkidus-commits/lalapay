from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
R=Path(__file__).resolve().parent;S=R.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate','baseline','work','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ011 documentary review, excludes copied inputs already bound by comparison.json; model/runtime distinction retained','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0221.json'
idx=S/'REVIEW-INDEX-20260909T0235.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports':[{'path':'r11/S1B-REV-011.md','sha256':sha(R/'S1B-REV-011.md')},{'path':'r11/REVIEW-EVIDENCE-SHA256.json','sha256':sha(e)}],'open_findings':['S1B-SRC-011-F01'],'open_source_interpretations':['S1B-SRC-011-Q01'],'previous_closures':'Unchanged; retained in prior indexes','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text(encoding='utf-8')
new=f'''# S1B review status

Current checkpoint: 2026-09-09 02:35 UTC. REQ011 REVIEWED_WITH_FINDINGS at r11/S1B-REV-011.md. All775 immutable members,180 ZIP/tree bytes and172 predecessor files verified;21 focused+23 original+3 adapted+9 static checks pass, unchanged inputs confirmed. All3463 held original files and approved archives preserved. Seven immutable execution record prefixes preserved; eight kit records absent from this snapshot are not re-reviewed.

- OPEN P2 S1B-SRC-011-F01: connection-time SO_PEERCRED does not establish actual request sender after descriptor transfer. A preparing exact per-message protocol revision; qualified kernel/runtime evidence remains blocked. This is a candidate design defect, not an implemented bypass. Source interpretation S1B-SRC-011-Q01 (Spec37.3 encryption versus volatile store) sent to supervisor; no inferred exemption.
- No current application repair finding reopened. Previous proposal textual closures remain closed. Source2.1.0 and bounded planning/Kit1.0.1 remain active; candidate3.0.0 NOT ADOPTED. SUP-G004-A/B/C and all actual FX01–12, incomplete substages/UI/runtime/hosted gates remain OPEN. No material/services or qualified approvals issued.
- Exact next action: review REQ012's898-member static E0.04 migration lint separately, then retest exact repaired candidate once submitted; no unchanged encryption/full app rerun. No B test process is running.
- Immutable index: {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
status.write_text(new+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-011.md'),'index':idx.name,'sha256':sha(idx)},indent=2))
