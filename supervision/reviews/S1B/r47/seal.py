from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-047'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest()
pin='2fdfa12b0a02c81b0c530ca49d070e95b569821a1ba5d7c29a64a1ce8bce1eae';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==1274
for x in m['files']:assert sha(Q/x['path'])==x['sha256'] and ex(Q/x['path']).stat().st_size==x['bytes']
inputs=json.loads((R/'copied-inputs.json').read_text());assert len(inputs)==812 and all(sha(R/n)==h for n,h in inputs.items())
deps=json.loads((R/'dependency-copy.json').read_text())['files'];assert len(deps)==7804 and all(sha(R/'application/vendor'/x['path'])==x['sha256'] for x in deps)
commands=json.loads((R/'commands.json').read_text());exits=[0,1,0,0,0,0,0,0,0,1,0];assert [x['exit_code'] for x in commands]==exits
assert all(not x['copied_application_inputs_changed'] and sha(R/'logs'/(x['label']+'.log'))==x['raw_log_sha256'] for x in commands)
obs=json.loads((R/'tenant-write-results.json').read_text());assert obs['pdo_calls']==0 and len(obs['cases'])==5 and all(not x['rejected'] and x['pretend_queries'] for x in obs['cases'].values())
finding={'id':'DBP047-F01','priority':2,'status':'OPEN','summary':'Ordinary Eloquent bulk writes and existing-model increment bypass saving/deleting tenant ownership guards.'}
final=R/'final-preservation.json';assert not final.exists();final.write_text(json.dumps({'immutable047_files':1274,'copied_application_stable':812,'copied_dependencies_stable':7804,'B_command_exits':exits,'findings':[finding],'prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','authority':'REPAIR REQUIRED; no database/source/qualified/stage acceptance'},indent=2)+'\n',encoding='utf-8')
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','temp','cache'}]
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();e.write_text(json.dumps({'scope':'REQ047 independent source/application review; raw defect and reviewer audit failure preserved; copied source/dependencies separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T2029.json';assert sha(prev)=='a5a8405fc86edce2286d068bde2a693d2ce8e202fcb1ad7e4670ceed3b19571e';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r47/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-047.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'REPAIR_REQUIRED','open_current_repair_findings':[finding],'prior_APP045_F01_F02':'CLOSED_SCOPED_046_RECONCILED_A59','source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text();status.write_text(f'''# S1B review status

Current checkpoint {now.strftime('%Y-%m-%d %H:%M UTC')}: REQ047 REPAIR REQUIRED. DBP047-F01/P2 ordinary Eloquent bulk insert/insertOrIgnore/upsert/tenant reassignment and existing foreign model increment bypass tenant guards. Five actual PostgreSQL-grammar pretend SQL captures, zero PDO calls;1 test2 assertions1 failure. Report r47/S1B-REV-047.md SHA256 {sha(R/'S1B-REV-047.md')}. APP045-F01/F02 remain CLOSED_SCOPED at046, reconciled once in all15 A59 entries.

Full372 tests/4332 assertions PASS; independent proof/loader failure3 tests67 assertions,34 migration tests/four lints,51 independent static negatives and static/architecture/standards PASS. Eleven B captures exits{exits}; second failure is retained B audit-count error corrected separately (245 input blobs plus15 prior handoffs). Separate PowerShell correction one-liner failed before execution, disclosed. No source input changed.

1274 frozen/812 copied app/7804 dependency files stable;16 author commands/12948 input joins/260 blobs,17 approved source joins plusapi09,102 lock packages,1276 ZIP members and all15 exact A58 prefixes/single A59 verified.8865 frozen046/58 B046/51 B045/28 FEX03 evidence preserved. Latest index {idx.name} SHA256 {sha(idx)}; {len(rows)}-entry evidence seal {sha(e)}.

No DB/migration/material/credential/provider/worker/publisher/financial/hosted execution. All18 PG cases NOT_RUN/BLOCKED and E0/E1/source/qualified/G004 A/B/C/D1/D3/N−1 gates open. Confirmed defect sent A/lead; await separate immutable repair. No idle suite, repeated acknowledgment or fixture-support chain.

Earlier checkpoints (preserved):

'''+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-047.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
