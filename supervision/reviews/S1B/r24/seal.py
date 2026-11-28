from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=P/'supervision/requests/S1A/S1A-REQ-024';m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')=='da51f383ce8c87ad525354893e89743e7291a7c857155c39a77354b3df6b1956' and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r23';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'224_inputs_15code_182source_stable':True,'original_r23_indexed_evidence_preserved':True,'scope':'Inert lifecycle review only; all B workers completed'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ024 disabled lifecycle review; copied input trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0418.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
findings=['S1B-LFC-024-F01','S1B-LFC-024-F02']
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r24/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-024.md','REVIEW-EVIDENCE-SHA256.json']],'open_current_repair_findings':findings,'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ024 REVIEWED_WITH_FINDINGS at r24/S1B-REV-024.md. Two OPEN P2 findings: S1B-LFC-024-F01 immediate revoke still exposes TEARDOWN admin Channel grant (10 inert pending/new exchange counterexamples); S1B-LFC-024-F02 retained failed audit append sequence reused by cleanup (8 boundaries). Prior scoped closures remain intact. Original24 methods pass without skips; B896 grant cases/24allows,4orderly-admin/cleanup controls,10clock faults,3effect failures and16concurrent registry attempts pass. All B workers completed.

-224 inputs/15code/182source stable; previous12 code/source182 unchanged. All15 A24 histories preserve REQ023 prefixes; four A logs including failed initial run retained. r23 indexed evidence preserved.
- No actual material/native/socket/journal/DB/runtime qualification. Default issuance unavailable; full lifecycle audit/root/native/watchdog/persistent reconciliation missing. Source2.1.0 and bounded Kit1.0.1 active; candidate3.0.0-r3 NOT ADOPTED. G004-A/B/C, FX01–13, qualified roles/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates remain OPEN.
- Exact next action: retest frozen repair of these two controller findings when ready. Separate REQ025 native metadata manifest ba278daf9f456170226a0e2e566c0a90ddc050c33721683e39e7ebc474a0f113 queued; no unchanged full application/source/runtime repeat.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-024.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
