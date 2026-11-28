from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,expected in [('S1A-REQ-025','ba278daf9f456170226a0e2e566c0a90ddc050c33721683e39e7ebc474a0f113'),('S1A-REQ-027','464a570e6d0340eb4c83ee328bb88604581934538d634bc71a4a48639b466e9a')]:
 root=P/'supervision/requests/S1A'/name;m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')==expected and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
for name in ('r25','r26'):
 old=S/name;oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'222base_24overlay_18code_182source_stable':True,'original_r25_r26_indexed_evidence_preserved':True,'scope':'Inert native repair only'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ027 native repair; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0458.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r27/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-027.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-NAT-025-F01','S1B-NAT-025-F02'],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ027 PASS at r27/S1B-REV-027.md closes S1B-NAT-025-F01/F02. All current repair findings have scoped closures. Exact14 uncertain native audit cases preserve prior payloads/unique IDs;15 original foreign-resource cases deny.32 original methods,30additional identity controls,2full valid-copy paths,partial cleanup/gap/exhaustion controls pass. Zero custom equality calls in28additional custom-scalar controls. No B process remains.

-222base/24overlay/18code/182source stable;only3 native files change, other15code/source182 unchanged to REQ025 base. Lifecycle REQ026 remains separately reviewed.15A27 exact REQ026 prefixes and original r25/r26 indexed evidence preserved.
- No material/native/filesystem/socket/DB/runtime qualification or integrated audit/runtime. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: consume substantive immutable audit catalog checkpoint when ready; no unchanged full application/source/runtime suite. One bounded peer wait may locate new work; otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-027.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
