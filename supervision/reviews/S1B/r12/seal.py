from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parent;S=R.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
files=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','temp'}]
e.write_text(json.dumps({'scope':'REQ012 static lint evidence; copied app bound separately in app-diff.json','files':files},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0235.json';idx=S/'REVIEW-INDEX-20260909T0243.json';assert not idx.exists()
names=['r12/S1B-REV-012.md','r12/REVIEW-EVIDENCE-SHA256.json','r11-sup010/S1B-SUP010-INTAKE.md','r11-sup010/SUP-010-FIXTURE-STORE-ENCRYPTION-PROPOSAL.md']
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':n,'sha256':sha(S/n)} for n in names],'open_findings':['S1B-SRC-011-F01','S1B-E004-012-F01','S1B-E004-012-F02','S1B-E004-012-F03'],'source_Q01':'Answered for authoring by SUP010; encrypted-store/root-key correction and qualified conformance pending','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 02:43 UTC. REQ012 REVIEWED_WITH_FINDINGS at r12/S1B-REV-012.md: OPEN P2 F01 implicit/inline ADD COLUMN semantics, P2 F02 equality/OR CHECK narrowing, P3 F03 absent-root JSON failure.898 immutable files/755 app copied;746 prior app files unchanged,9additions.27tests/fixtureCLI/PHPsyntaxpass;13 B SQL probes show8misses,1caughtnegative,4controls; missing-root producesnoJSON.17 inherited originals and7recordprefixes preserved (2A10appends,5unchanged). All runtime/operational material tests NOT_RUN.

- SUP010 captured at r11-sup010 answers Q01 for authoring: no volatile-store encryption exemption; explicit encrypted-store/broker-only root-key candidate required. Correction/qualified conformance pending. Candidate sender-binding F01 remainsOPEN. All earlier scoped closures retained; source2.1.0 and planning/Kit1.0.1 active, candidateNOTADOPTED, G004A/B/C OPEN.
- Exact next action: newly arrived REQ01312-member narrow repair overlay on012; retest exact original probes plus supportedcontrols/30unit tests. New source candidate r2 not yet frozen. No B test process currently running; no encryption/wholeapp rerunneeded.
- Immutable index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-012.md'),'index':idx.name,'sha256':sha(idx)},indent=2))
