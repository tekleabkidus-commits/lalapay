from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-035';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(Q/'files-manifest.json')=='ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d'
m=json.loads((Q/'files-manifest.json').read_text());assert all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','9.3','11','12'):
  content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'section_utf8_bytes':len(content),'section_sha256':hashlib.sha256(content).hexdigest()})
assert joins==json.loads((Q/'work/persistent-registry/PRESERVATION.json').read_text())['owner_source_joins']
scratch=list((R/'evidence/registry-fs-tests').glob('*/RESULTS.json'));assert len(scratch)==1
a=json.loads(scratch[0].read_text())
for f in a['files']:assert sha(R/f['path'])==f['sha256'] and (R/f['path']).stat().st_size==f['bytes']
old=S/'r34';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert all(sha(old/f['path'])==f['sha256'] for f in oldindex['files'])
(R/'final-preservation.json').write_text(json.dumps({'267request_40code_182source_stable':True,'original_r34_indexed_evidence_preserved':True,'five_actual_source_body_joins':joins,'all_six_B_public_scratch_journals_stable':True,'all_B_workers_completed':True,'linux_target_qualification':'NOT_RUN'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}];e.write_text(json.dumps({'scope':'REQ035 independent defect review and authorized public-only scratch; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
findings=['S1B-REG-035-F01','S1B-REG-035-F02','S1B-REG-035-F03'];now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0642.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r35/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-035.md','REVIEW-EVIDENCE-SHA256.json']],'disposition':'REPAIRS_REQUIRED','open_current_repair_findings':findings,'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ035 REPAIRS REQUIRED at r35/S1B-REV-035.md. Three P2 findings: REG035F01 foreign dictionary keys return unreplayable receipts (30 cases); F02 blocking existing FIFO open before type check; F03 parent-only filesystem eligibility permits unsupported existing-file filesystem (actual helper simulated3 cases). Earlier findings retain scoped closures. All21 portable/10 simulated methods pass. B4845 byte-prefix/50 malformed-position/24 write-fault/9 queued-failure controls pass; exact author public Windows scratch exercise rerun only under B, six journals retained and one-of-two exclusive create verified. All workers finish. No actual Linux qualification.

- All267 immutable inputs/40 code/182 source stable;34 accepted files unchanged;15 A38 exact A37 prefixes.3463 protected originals/four held archive identities/REQ033241/REQ03460/r34 evidence preserved. Five actual source-body joins verified.
- Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. G004-A/B/C, FX01–13, real qualified reviewers/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates OPEN. No operational material or resource action. Public scratch writes only; no delete, archive or unchanged full suite.
- Next: narrow immutable repair and exact counterexample retest. A may prepare independent future catalog/trusted-tip/recovery responsibilities outside these frozen files. One bounded peer wait, then resume on input.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-035.md'),'index':idx.name,'index_sha256':sha(idx),'open_findings':findings},indent=2))
