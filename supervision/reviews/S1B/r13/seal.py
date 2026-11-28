from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
before=R.parent/'r12/probes'
assert all(sha(R/'probes'/p.relative_to(before))==sha(p) for p in before.rglob('*') if p.is_file())
rows=[]
for p in (P/'supervision/requests/S1A/S1A-REQ-013/delivery').rglob('EXECUTION.md'):
 rel=p.relative_to(P/'supervision/requests/S1A/S1A-REQ-013');q=P/'supervision/requests/S1A/S1A-REQ-012'/rel
 assert p.read_bytes().startswith(q.read_bytes());rows.append({'path':rel.as_posix(),'before_sha256':sha(q),'after_sha256':sha(p)})
(R/'preservation-supplement.json').write_text(json.dumps({'original13_probe_packages_byte_identical':True,'execution_appends':rows},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
files=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','temp'}]
e.write_text(json.dumps({'scope':'REQ013 narrow static retest; copied app bound by reconstructed-app-sha256.json','files':files},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0243.json';idx=S/'REVIEW-INDEX-20260909T0248.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r13/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-013.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-E004-012-F01','S1B-E004-012-F02','S1B-E004-012-F03'],'open_findings':['S1B-SRC-011-F01'],'source_Q01':'SUP010 authoring disposition; encrypted-store/root-key correction and qualified conformance pending','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 02:48 UTC. REQ013 PASS at r13/S1B-REV-013.md closes allthree S1B-E004-012-F01/F02/F03 findings.898base+12overlay verified;755app reconstructed with exactlythree changed files.30tests/fixtureCLI pass;13 originalSQL packages byte-preserved/retested,8oldmisses nowreject,INnegative stillrejects,3supported oldpositives+3newcontrols pass;oldnumericCHECK explicitlyunsupported. Missing/file/empty root JSON FAIL works. NoDB/TLS/encryption/wholeapp run. All input/copy hashes stable.

- All currently reported application repair findings have scoped closures. Original source-candidate sender-binding F01 remains OPEN; SUP010 answers Q01 for authoring but encrypted-store/root-key candidate correction and qualified conformance remain pending. Original REQ011/012 reports/ZIPs retained.
- Exact next action: receive A's complete frozen source r2; review protocol F01 plus all SUP010 owner/projection/crypto root/framing/nonce/audit/lifetime/cleanup/version/history/test/qualified gates. Candidate not yet supplied at checkpoint. No source adoption/material/qualifiedapproval/stageacceptance granted; active2.1.0 and bounded1.0.1 preserved; G004A/B/C and runtime/UI/hosted dependencies OPEN.
- No B test process running. Use substantive immutable revision; do not rerun unchanged app checks. Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-013.md'),'index':idx.name,'sha256':sha(idx)},indent=2))
