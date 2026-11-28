from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=P/'supervision/requests/S1A/S1A-REQ-025';m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')=='ba278daf9f456170226a0e2e566c0a90ddc050c33721683e39e7ebc474a0f113' and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r24';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'222_inputs_18code_182source_stable':True,'original_r24_indexed_evidence_preserved':True,'scope':'Inert native metadata only; all B workers completed'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ025 native metadata review; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0449.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
findings=['S1B-LFC-024-F01','S1B-LFC-024-F02','S1B-NAT-025-F01','S1B-NAT-025-F02']
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r25/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-025.md','REVIEW-EVIDENCE-SHA256.json']],'open_current_repair_findings':findings,'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ025 REVIEWED_WITH_FINDINGS at r25/S1B-REV-025.md. Two new OPEN P2: S1B-NAT-025-F01 audit sequence reuse after uncertain append (14 local/ci cases); S1B-NAT-025-F02 unchecked nested ResourceIdentity scalars execute custom equality, accepting15 foreign lease/process/removal identities. All15 plain wrong-value controls reject. Both REQ024 findings remain pending exact REQ026 retest. Original28 native methods pass, two full metadata paths/9exact removals and12-thread one-use/uint64 guards pass; all B workers completed.

-222inputs/18code/182source stable; previous15code/source182 unchanged.15A25 exact prefixes and both A test logs retained; original r24 indexed evidence preserved.
- No material/native/kernel/filesystem/DB/runtime operation or qualification. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: REQ026 lifecycle overlay24 manifest3aa4271ef9904612dafc18ae9467dd2ce72a9681402c98a6a762b27518c8ebdd, replay exact r24 counterexamples; then consume frozen native repair. No unchanged full application/source/runtime suite.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-025.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
