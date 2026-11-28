from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-048'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest()
pin='865a5efc209a8c8e6722bd1b59c8ad090b2cc13b1c36cffcf45456d8a6b159e7';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==1245
for x in m['files']:assert sha(Q/x['path'])==x['sha256'] and ex(Q/x['path']).stat().st_size==x['bytes']
inputs=json.loads((R/'copied-inputs.json').read_text());assert len(inputs)==815 and all(sha(R/n)==h for n,h in inputs.items())
deps=json.loads((R/'dependency-copy.json').read_text())['files'];assert len(deps)==7804 and all(sha(R/'application/vendor'/x['path'])==x['sha256'] for x in deps)
commands=json.loads((R/'commands.json').read_text());exits=[0]*6;assert [x['exit_code'] for x in commands]==exits
assert all(not x['copied_application_inputs_changed'] and sha(R/'logs'/(x['label']+'.log'))==x['raw_log_sha256'] for x in commands)
obs=json.loads((R/'tenant-write-results.json').read_text());assert obs['pdo_calls']==0 and len(obs['cases'])==5 and all(x['rejected'] and not x['pretend_queries'] for x in obs['cases'].values())
finding={'id':'DBP047-F01','priority':2,'status':'CLOSED_SCOPED_048','summary':'Original five ordinary Eloquent mutation bypasses reject before SQL; independent adjacent grammar/protocol probes pass.'}
final=R/'final-preservation.json';assert not final.exists();final.write_text(json.dumps({'immutable048_files':1245,'copied_application_stable':815,'copied_dependencies_stable':7804,'B_command_exits':exits,'closed_current_repair_findings':[finding],'prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','authority':'PASS bounded mutation repair; no database/source/qualified/stage acceptance'},indent=2)+'\n',encoding='utf-8')
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','temp','cache'}]
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();e.write_text(json.dumps({'scope':'REQ048 independent repair review; original047 preserved; copied source/dependencies separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T2114.json';assert sha(prev)=='0b8295b26d7d767650e048f0c515d285f9a45e579916bd851322259b1a70263b';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r48/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-048.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'PASS_SCOPED_REPAIR','open_current_repair_findings':[],'closed_current_repair_findings':[finding],'prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text();status.write_text(f'''# S1B review status

Current checkpoint {now.strftime('%Y-%m-%d %H:%M UTC')}: REQ048 PASS within bounded ordinary Eloquent mutation repair. DBP047-F01 CLOSED_SCOPED_048 by independent retest; no new actionable finding. Report r48/S1B-REV-048.md SHA256 {sha(R/'S1B-REV-048.md')}. Original047 REPAIR REQUIRED history and all raw failures preserved. APP045-F01/F02 remain CLOSED_SCOPED_046, reconciled once in A59. Next A append may reconcile048 once.

Full380 tests/4594 assertions (unchanged B045/B047 probes), additional3 tests/30 assertions, PHPStan level8/architecture/standards and evidence audit PASS. Original five bypasses reject with no SQL. Additional returning/get-ID, limited schema-qualified mutations, rebound builder and batch/callback rejection checks use actual Laravel PostgreSQL grammar/pretend with zero PDO calls; ID return explicitly simulated. Six captured B commands all0, no copied source changes or B failures.

1245 frozen/815 application/7804 dependency files stable;10 author commands with3 retained failures/8145 input joins/256 blobs,3 approved source and3 actual framework joins,102 locked packages,1247 ZIP byte comparisons,1274 frozen047 and85 B047 evidence entries preserved. All15 exact A59 prefixes/single A60 verified. Latest index {idx.name} SHA256 {sha(idx)}; {len(rows)}-entry evidence seal {sha(e)}.

No DB/migration/material/credential/provider/worker/publisher/financial/hosted execution. All18 PG cases NOT_RUN/BLOCKED; source2.1.0/approved1.0.1 active and r3 NOT_ADOPTED; E0/E1/source/qualified/G004 A/B/C/D1/D3/N−1 gates remain open. A continues separate lead scan/CI package after scoped closure reconciliation. One bounded peer wait only; no idle suite or acknowledgment loop.

Earlier checkpoints (preserved):

'''+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-048.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
