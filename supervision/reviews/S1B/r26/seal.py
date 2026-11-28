from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,expected in [('S1A-REQ-024','da51f383ce8c87ad525354893e89743e7291a7c857155c39a77354b3df6b1956'),('S1A-REQ-026','3aa4271ef9904612dafc18ae9467dd2ce72a9681402c98a6a762b27518c8ebdd')]:
 root=P/'supervision/requests/S1A'/name;m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')==expected and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
for name in ('r24','r25'):
 old=S/name;oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'224base_24overlay_15code_182source_stable':True,'original_r24_r25_indexed_evidence_preserved':True,'scope':'Inert lifecycle repair only'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ026 lifecycle repair; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0455.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r26/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-026.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-LFC-024-F01','S1B-LFC-024-F02'],'open_current_repair_findings':['S1B-NAT-025-F01','S1B-NAT-025-F02'],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ026 PASS at r26/S1B-REV-026.md closes S1B-LFC-024-F01/F02. Exact10 revoked-admin cases now deny/close without sequence advancement;8 original uncertain appends preserve prior payloads and unique IDs.29 original methods,6orderly-admin/cleanup controls, before-retention gap,3repeated cleanup faults and last-ID exhaustion controls pass. Native findings S1B-NAT-025-F01/F02 remain OPEN.

-224base/24overlay/15code/182source stable;only3 lifecycle files change, other12code/source182 unchanged.15A26 exact REQ025 prefixes retained; original r24/r25 indexed evidence preserved. No B process remains.
- No actual material/native/journal/socket/DB/runtime qualification. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: consume frozen native repair of audit IDs and nested ResourceIdentity validation, replay exact r25 cases. No unchanged full application/source/runtime repeat.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-026.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
