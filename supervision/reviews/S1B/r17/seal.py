from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];I=P/'supervision/requests/S1A/S1A-REQ-017'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((R/'input-audit.json').read_text());assert all(sha(I/f['path'])==f['sha256'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
commands=[]
for name,exitcode in [('20260909T031906-fixture-precheck-tests-7d81b1',0),('20260909T031929-fixture-precheck-readonly-dd9f2e',2)]:
 root=I/'evidence/e0/resumed/commands';meta=json.loads((root/(name+'.json')).read_text());assert meta['exit_code']==exitcode and meta['log_sha256']==sha(root/(name+'.log'));commands.append({'name':name,'exit_code':exitcode,'metadata_sha256':sha(root/(name+'.json')),'raw_log_sha256':sha(root/(name+'.log'))})
(R/'final-preservation.json').write_text(json.dumps({'217inputs_3code_182candidate_stable':True,'author_command_wrappers_verified':commands,'B_discovery':'Mocked only; no actual Docker invocation'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists()
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ017 disabled precheck review with mocked discovery; copied input tree hashes separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
prev=S/'REVIEW-INDEX-20260909T0326.json';idx=S/'REVIEW-INDEX-20260909T0330.json';assert not idx.exists()
idx.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r17/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-017.md','REVIEW-EVIDENCE-SHA256.json']],'REQ017':'PASS disabled metadata scope only','open_findings':['S1B-E006-016-F01'],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8')
top=f'''# S1B review status

Current checkpoint: 2026-09-09 03:30 UTC. REQ017 PASS at r17/S1B-REV-017.md for disabled metadata preparation only.217 inputs,182 candidate files equal r15,3 code/document files stable.9 original+13 independent controls pass with every Docker/discovery subprocess mocked. Both actual A captures match reviewed code and raw logs, remain exit2/NOT_READY_ISSUANCE_DISABLED with12 controlsNOT_VERIFIED.15A16 exact prefixes retained(10REQ016+5REQ015). No B Docker/runtime/material action.

- S1B-E006-016-F01 remains the sole current open repair finding: cold PHPStan cache falsely counted as source drift; A has exact repro and narrow repair request. All prior scoped closures retained. Full fixture implementation beyond PRECHECK still missing and unqualified.
- Source2.1.0 and bounded Kit1.0.1 active; candidate3.0.0-r3 NOT ADOPTED. Qualified roles/implementation/runtime/run authority, G004A/B/C,FX01–13, SUP-G001–003 and incomplete E0/UI/hosted gates remain open. No stage acceptance.
- Exact next action: consume A's immutable PHPStan-cache repair and retest original cold control plus warm cache/source mutation cases; independently review subsequent bounded disabled fixture preparation when supplied. No unchanged full application suite or actual Docker/DB/material execution required. No B test process running.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

'''
p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-017.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
