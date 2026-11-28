from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate','baseline','temp','work','cache'}]
e.write_text(json.dumps({'scope':'REQ014 proposal/static review; copied candidate/baseline/r1 hashes in package-audit.json','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0248.json';idx=S/'REVIEW-INDEX-20260909T0304.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r14/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-014.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-SRC-011-F01'],'open_findings':['S1B-SRC-014-F01'],'Q01':'SUP010 encrypted-store/root-key authoring correction reviewed; qualified conformance pending','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:04 UTC. REQ014 REVIEWED_WITH_FINDINGS at r14/S1B-REV-014.md: closes original SRC011-F01 documentary sender repair; SUP010/Q01 encrypted-store/root-key correction reviewed as proposal, qualified conformance pending. New OPEN P2 S1B-SRC-014-F01: one-request/one-FD/no-new-IPC contract cannot supply repeated resolver reads/reconnect or4 provisioning references; exact native PostgreSQL/initdb versus broker-aware client profiles needed. A confirmed and is authoring r3; preserve r2.

-602members/181ZIP+tree/172baseline verified;21focused+23original+3literal+14static checks pass.24actual doc_id/headings/hashes checked;15A13 records present (10recent snapshot prefixes+5held Kit archive prefixes).3463held originals,180r1 files and4held ZIPs unchanged. Additional metadata probes and exact channel-capacity inference retained. No crypto/key/password/DB/service/application run or stageacceptance.
- All currently reported application repair findings remain closed. Active source2.1.0 and bounded planning/Kit1.0.1 unchanged; candidateunadopted, qualifiedroles/runtimeimplementation/run authority andG004A/B/C OPEN. AllFX01–13 NOT_RUN. No B test process running.
- Exact next action: consume full immutable r3, retest SRC014-F01 repeated-request sequence/channel failure, per-message identity/phase/audit and exact native/harness/lease profiles; review any changed encryption fields/diffs/package/continuity; no unchanged app suite repetition.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-014.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
