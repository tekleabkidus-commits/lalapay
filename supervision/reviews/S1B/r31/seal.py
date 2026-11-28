from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=P/'supervision/requests/S1A/S1A-REQ-031';m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')=='e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7' and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r30';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'241inputs_31code_182source_stable':True,'original_r30_indexed_evidence_preserved':True,'protected_originals_and_archives':'independently verified in protected-preservation.json','scope':'Inert owner review; all B workers completed'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ031 owner review; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0546.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r31/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-031.md','REVIEW-EVIDENCE-SHA256.json']],'open_current_repair_findings':['S1B-OWN-031-F01'],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ031 REVIEWED_WITH_FINDING at r31/S1B-REV-031.md. OPEN P2 S1B-OWN-031-F01: begin_teardown selects a no-op before locking when create has not assigned _run; queued call returns successfully after construction while graph stays active PRECHECK. Exact local/ci passive barrier repros complete; ordinary post-create PRECHECK teardown rejects. A confirmed and is preparing narrow repair.

-22focused original methods pass;4orderly/admin/subset controls,10swallowed reentry surfaces,4partial Channel-constructor boundaries and64-request cross-client exhaustion control pass. Whole-run cleanup stays unavailable/pending. All B workers completed.
-241inputs/31code/182source stable;previous28code/source182 unchanged.15A32 exact REQ030prefixes/bothAlogs and original r30 indexed evidence preserved. B independently rechecked3463protected originals and3held ZIP hashes; no archive/content re-audit or unchanged full suite.
- No actual material/native/fsync/socket/DB/runtime/resource action. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: consume narrow F01 repair and replay queued-during-create successful/failed construction plus real orderly controls. Complete operational cleanup/recovery remains separate.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-031.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
