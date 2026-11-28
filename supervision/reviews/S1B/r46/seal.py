from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-046'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest()
pin='90b69617071b9ca841fd32a612e60b1987a0f413a81441c7e6aee1ce303c16b9';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==8865
for x in m['files']:assert sha(Q/x['path'])==x['sha256'] and ex(Q/x['path']).stat().st_size==x['bytes']
inputs=json.loads((R/'copied-inputs.json').read_text());assert len(inputs)==776 and all(sha(R/n)==h for n,h in inputs.items())
deps=json.loads((R/'dependency-copy.json').read_text())['files'];assert len(deps)==7804 and all(sha(R/'application/vendor'/x['path'])==x['sha256'] for x in deps)
commands=json.loads((R/'commands.json').read_text());assert len(commands)==7 and all(x['exit_code']==0 and not x['copied_application_inputs_changed'] and sha(R/'logs'/(x['label']+'.log'))==x['raw_log_sha256'] for x in commands)
obs=json.loads((R/'independent-boundary-results.json').read_text());assert all(not x['event_received_raw_marker_and_authorization'] and not x['formatted_sink_contains_marker'] for x in obs['post_format_message_logged_event'])
assert [x['exit_code'] for x in json.loads((R/'public-example-control/commands.json').read_text())]==[1,0]
findings=[{'id':n,'priority':2,'status':'CLOSED','resolved_by':'S1B-REV-046 independent retest'} for n in ('APP045-F01','APP045-F02')]
final=R/'final-preservation.json';assert not final.exists();final.write_text(json.dumps({'immutable046_files':8865,'copied_application_stable':776,'copied_dependencies_stable':7804,'B_parent_commands':7,'B_parent_exits':[0]*7,'expected_negative_child_exit':1,'restored_child_exit':0,'findings':findings,'authority':'Bounded application repair PASS only; original045 and all source/DB/qualified/stage limits preserved'},indent=2)+'\n',encoding='utf-8')
rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'application','implementation-playbook-1.0.1','temp','cache'}]
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();e.write_text(json.dumps({'scope':'REQ046 independent repair retest; application/dependency copies separately hash-bound; raw expected-negative retained','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T2002.json';assert sha(prev)=='0d5df8fd42a289217a77e84b0f7aa0b80371f773930e8dfeab297a287581712c';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r46/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-046.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'PASS_BOUNDED_APPLICATION_REPAIR','findings':findings,'open_current_repair_findings':[],'r44_acceptance':'SCOPED_NO_EFFECT_PREPARATION_RECONCILED_A57','fex03':{'path':'fex03/review.md','sha256':sha(S/'fex03/review.md'),'scope':'Routine lead design disposition separate from execution/qualified gates'},'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text();status.write_text(f'''# S1B review status

Current checkpoint {now.strftime('%Y-%m-%d %H:%M UTC')}: REQ046 PASS within bounded application repair. APP045-F01/F02 CLOSED by independent retest; no new actionable finding. Report r46/S1B-REV-046.md SHA256 {sha(R/'S1B-REV-046.md')}. Original045 REPAIR REQUIRED history and failures unchanged; next A append may reconcile046 once.

352 tests/4031 assertions and unchanged B045 probe PASS; additional5 tests/1026 assertions PASS across144 typed event records/four channels, eight levels and foreign conversion/threshold controls. Missing public example expected exit1/63 assertions, restored exit0/72; no warnings. Static/architecture/standards PASS. Seven captured B parent commands0; source776/dependency7804 copies stable.

8865 immutable members, all8869 ZIP members, ten author776-input snapshots, seventeen approved source joins, nine framework joins,102 locked packages and all15 exact A57 prefixes/single A58 verified. Original2373 frozen045/51 B045 evidence and28 FEX03 evidence preserved. Windows recovery final bytes/single append verified; original partial-count/exception chronology remains author provenance. Main index {idx.name} SHA256 {sha(idx)}; evidence entries{len(rows)} SHA256 {sha(e)}.

No DB/migration/credential/provider/worker/financial/hosted action. Physical sink-failure escape, full catalog/security/paging/persisted correlation and E0/source/qualified/G004 A/B/C remain open. FEX03 design review complete; lead dispatched separate context-first/test-only proof authoring. No idle suite or new fixture-support chain.

Earlier checkpoints (preserved):

'''+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-046.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
