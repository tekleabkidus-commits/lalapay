from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=P/'supervision/requests/S1A/S1A-REQ-029';m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')=='964ad0a9bcfda61b688c3014dd6abd6b620d952c558dddc25188e872c6adc8ac' and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r28';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'233inputs_25code_182source_stable':True,'original_r28_indexed_evidence_preserved':True,'scope':'Inert lossless producer compatibility; all workers completed'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ029 compatibility review; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0509.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r29/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-029.md','REVIEW-EVIDENCE-SHA256.json']],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ029 PASS in inert lossless compatibility scope at r29/S1B-REV-029.md. No new finding; all current repair findings retain scoped closures.17original methods pass;220actual source events/2planes preserve meanings,12records across6sinks keep IDs distinct,4append/clock faults disable all6sinks.6writers reject while callback active;28actual shapes/454schema negatives pass.3Channel threads produce384ordered records/64requests each;2failed-sink cleanup controls stay pending. All B workers completed.

-233inputs/25code/182source stable;previous21code/source182 unchanged.15A30 exact REQ028prefixes/all3Alogs preserved; original r28 indexed evidence preserved.
- No actual backend/fsync/material/native/runtime operation. No sole-instance/run/registry or kernel/host qualification. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: consume bounded immutable sealed composition/profile metadata checkpoint; no real authority inference or unchanged full application/source/runtime suite. One bounded peer wait may locate new work, otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-029.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
