from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=P/'supervision/requests/S1A/S1A-REQ-030';m=json.loads((root/'files-manifest.json').read_text());assert sha(root/'files-manifest.json')=='661141f14e1e32b16da148100451e516de7149920d4ba8b842bb872fa871aad2' and all(sha(root/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r29';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'233inputs_28code_182source_stable':True,'original_r29_indexed_evidence_preserved':True,'scope':'Pure prepared composition metadata; no operational runtime'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ030 profile review; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0536.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r30/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-030.md','REVIEW-EVIDENCE-SHA256.json']],'open_current_repair_findings':[],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ030 PASS in pure metadata scope at r30/S1B-REV-030.md. No new finding; all current repair findings retain scoped closures.17original methods pass;2lossless profiles,64permutations,20independently valid join negatives,30coherent changed-pin fingerprints and15new scalar-type controls pass. Exact65536-byte output accepted; next root increment rejected. Valid/forged/absent prepared values cannot enable unavailable runtime.

-233inputs/28code/182source stable;previous25code/source182 unchanged.15A31 exact REQ029prefixes/bothAlogs and original r29 indexed evidence preserved. No B process remains.
- Pure declarations only; no controller/journal/registry/operational runtime, real artifacts or full cleanup evidence. Source2.1.0/bounded Kit1.0.1 active; r3 NOT ADOPTED. G004-A/B/C,FX01–13,qualified reviewers/implementation/runtime/run authority,SUP-G001–003 and incomplete E0/UI/hosted gates OPEN.
- Exact next action: consume bounded immutable sole-instance/composition/cleanup wiring checkpoint, preserving no-authority and no-whole-run-destruction boundaries. No unchanged full application/source/runtime suite. One bounded peer wait may locate new work, otherwise resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-030.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
