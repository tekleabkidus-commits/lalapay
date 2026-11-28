from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,expected in [('S1A-REQ-031','e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7'),('S1A-REQ-032','e7455d7786127f7bc19f75d419985eaaa6d4a8c5e0989bbc0379493383c6d31d')]:
 root=P/'supervision/requests/S1A'/name;m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')==expected and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r31';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'241base_34overlay_31code_182source_stable':True,'original_r31_indexed_evidence_preserved':True,'scope':'Inert queued teardown repair; all B workers completed'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ032 narrow owner repair; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0610.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r32/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-032.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':['S1B-OWN-031-F01'],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ032 PASS at r32/S1B-REV-032.md closes S1B-OWN-031-F01. Exact2local/ci construction races now reject/revoke with pending claims.4queued pre/post-claim constructor-failure controls reject;4pre-create/orderly controls and2valid queued phase-transition teardowns pass.24focused original methods pass without skips. All current repair findings retain scoped closures; all B workers completed.

-241base/34overlay/31code/182source stable;only3owner files change, other28code/source182 unchanged.15A33 exact REQ031prefixes/all3Alogs retained including failed-before; original r31 indexed evidence and preservation proof unchanged.
- Inert metadata only; native subset/full cleanup and operational authority remain distinct. No actual material/native/fsync/socket/DB/resource action. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: consume separate bounded immutable complete-resource/recovery contract checkpoint; persistent ownership/watchdog/real cleanup remain missing. No unchanged full application/source/runtime suite. One bounded peer wait may locate new work, otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-032.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
