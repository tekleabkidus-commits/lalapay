from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=P/'supervision/requests/S1A/S1A-REQ-028';m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')=='472e16c8dab6a8e8f0b7b2682631002ca29a37ea7eb1eaf5b5ee61328d96fcfe' and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r27';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
(R/'owner-mapping.json').write_text(json.dumps({'owner':owner.relative_to(R).as_posix(),'sha256':sha(owner),'sections_checked':['8 closed generation and recipient bindings','9 audit metadata/custody/uncertainty','9.1 object identity and nonce','9.2 root and crypto operation phases','9.3 socket/native separation and launch evidence','10 ordered phases','11 cleanup exact resources/pending residue'],'scope':'Proposed frozen r3 owner only; not adopted source or operational proof'},indent=2)+'\n',encoding='utf-8')
(R/'final-preservation.json').write_text(json.dumps({'226inputs_21code_182source_stable':True,'original_r27_indexed_evidence_preserved':True,'scope':'Stateless inert catalog only'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ028 stateless catalog; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0503.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r28/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-028.md','REVIEW-EVIDENCE-SHA256.json']],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ028 PASS in stateless inert scope at r28/S1B-REV-028.md. No new finding; all current repair findings retain scoped closures.17 original methods pass without skips.5652 independent grant/generation/root/native/outcome cases match;172event+13context subclass cases reject without equality calls,12malformed frames and resource6/64/65/frame4096/4097 controls pass.18schema canonical roundtrips/emitter denials pass. Owner security09 sections8–11 mapped. No B process remains.

-226inputs/21code/182source stable;previous18code matchREQ025+accepted026/027.15A28 exact REQ027prefixes/bothAlogs preserved; original r27 indexed evidence preserved.
- Stateless bytes only; no durable audit/producer integration, stateful authorization or actual material/native/runtime. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: receive bounded immutable producer/catalog/journal compatibility checkpoint preserving original meanings, actor/owner and missing phase/PID fields, attempt IDs and journalglobal IDs. Preparation note outside028 not implicitly approved. No unchanged full application/source/runtime suite. One bounded peer wait may locate new work, otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-028.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
