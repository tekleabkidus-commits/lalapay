from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,expected in [('S1A-REQ-035','ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d'),('S1A-REQ-036','a9ed1f4a964834c16f4455979b915f108acde3833b2848ee011d9b4822658bb1')]:
 root=P/'supervision/requests/S1A'/name;m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')==expected and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r35';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(oldindex['files'])==34 and all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
oldcopies=json.loads((old/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(old/folder).as_posix():sha(p) for p in (old/folder).rglob('*') if p.is_file()}==oldcopies[key]
for name in ['counterexamples.py','additional_controls.py']:assert sha(R/('original_'+name))==sha(old/name)
(R/'final-preservation.json').write_text(json.dumps({'267base_46overlay_40code_182source_stable':True,'original_r35_indexed_evidence_preserved':34,'original_r35_code_source_copies_preserved':222,'original_counterexample_scripts_retained_verbatim':True,'all_B_workers_finished':True,'actual_Linux_qualification':'NOT_RUN'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}];e.write_text(json.dumps({'scope':'REQ036 three narrow repairs; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0724.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists();closed=['S1B-REG-035-F01','S1B-REG-035-F02','S1B-REG-035-F03']
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r36/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-036.md','REVIEW-EVIDENCE-SHA256.json']],'closed_findings':closed,'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ036 PASS at r36/S1B-REV-036.md closes REG035F01/F02/F03. All current repair findings retain scoped closures. Original30 key cases reject with zero equality and no append/receipt; exact FIFO barrier is not entered and rejection precedes lock; original actual-file helper cases reject.32 mixed representation runs/3 header-key/40 file matrix (4 valid,36 rejected) controls pass.23 portable+13 simulated methods and original4845 prefix/50 malformed/24 write-fault/9 queued-failure controls pass. All workers finish; actual Linux qualification NOT_RUN.

- All267 base/46 overlay/40 code/182 source stable;only5 files change,35 other code unchanged.15 A40 original/intermediate prefixes preserved. All6 A logs retained with false-pass FIFO assertion history and uncaptured-intermediate limitation disclosed.34 r35 evidence/222 B copies/original public scratch preserved.
- Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. G004-A/B/C, FX01–13, qualified reviewers/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates OPEN. No new public scratch/actual Linux/material/resource action or unchanged full suite/archive.
- Next: separately bounded immutable catalog/trusted-tip/recovery checkpoint if lead-selected. One bounded peer wait, then resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-036.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
