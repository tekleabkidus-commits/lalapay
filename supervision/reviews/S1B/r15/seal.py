from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate','baseline','temp','work','cache'}]
e.write_text(json.dumps({'scope':'REQ015 documentary/static repair review; copied trees independently bound in package-audit.json','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0304.json';idx=S/'REVIEW-INDEX-20260909T0320.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r15/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-015.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-SRC-014-F01'],'open_current_reported_repair_findings':[],'Q01':'SUP010 encrypted-store/root-key proposal reviewed; qualified conformance pending','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:20 UTC. REQ015 PASS at r15/S1B-REV-015.md closes S1B-SRC-014-F01 at proposal/documentary scope. Persistent bounded sequential resolution supports four provisioning reads and reconnect; disjoint native lease/harness profiles explicitly require actual compatibility qualification. All current reported repair findings have scoped closures; no stage or source acceptance.

-610 input members/182 ZIP and tree/172 baseline/181 r2 stable.21 focused without skips,23 original,3 literal,18 static and mechanical checks pass. Independent local/ci sequence, phase sealing, sender/pipeline/limit and native custody metadata traces pass.25 mappings and15 exact A14 prefixes verified. Encryption projection and owner9.1/9.2 unchanged;3,463 originals and5 archives preserved. No operational material, crypto, socket, process-launch, DB or application run.
- Source2.1.0 and bounded planning/Kit1.0.1 remain active;3.0.0 candidate NOT ADOPTED. Qualified roles, actual implementation/runtime/run review, FX01–13 and G004-A/B/C remain OPEN/PENDING. Hosted, UI, incomplete substages and SUP-G001–003 remain open.
- Exact next action: REQ016 has arrived separately,978 immutable files manifest6f72e58db56132f2f2da33b0ade4b2958faa7c6ee1d4a884be9a6704fcc3b480. Review four-file local E0.06 runner addition, actual evidence honesty and independent synthetic aggregation/error cases; no unchanged full application suite or PostgreSQL run. No B test process currently running.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-015.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
