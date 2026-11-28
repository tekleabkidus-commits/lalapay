from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,platform
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-044';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='92b7f9990f6875df1a97cd00a68aa90551d1e29da3ba63a0d4da7f8d511928c0';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==280 and all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
for folder in (R,S/'r43'):
 c=json.loads((folder/'copied-inputs.json').read_text())
 for key,name in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(folder/name).as_posix():sha(p) for p in (folder/name).rglob('*') if p.is_file()}==c[key]
old=json.loads((S/'r43/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==24 and all(sha(S/'r43'/f['path'])==f['sha256'] and (S/'r43'/f['path']).stat().st_size==f['bytes'] for f in old['files'])
commands=json.loads((R/'commands.json').read_text());assert len(commands)==5 and all(c['exit_code']==0 and sha(R/'logs'/(Path(c['argv'][-1]).stem+'.log'))==c['raw_log_sha256'] for c in commands)
for name,status in [('independent-boundary-results.json','PASS_NO_EFFECT_BOUNDARY_CONTROLS'),('information-uncertainty-results.json','PASS_INFORMATION_AND_UNCERTAINTY_CONTROLS'),('foreign-boundary-results.json','PASS')]:assert json.loads((R/name).read_text())['status']==status
audit=json.loads((R/'evidence-audit.json').read_text());assert len(audit['all15_A55_prefixes'])==15 and len(audit['five_actual_source_body_joins'])==5 and audit['frozen043_members_preserved']==284
extra=json.loads((R/'watchdog044-freeze-verification.json').read_text())
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
final=R/'final-preservation.json';assert not final.exists();final.write_text(json.dumps({'request_members_stable':280,'copied_candidate_stable':58,'copied_source_stable':182,'prior_code_unchanged':55,'r43_evidence_preserved':24,'r43_B_copies_preserved':237,'commands_completed_exit0':5,'candidate_disposition':'PASS_BOUNDED_NO_EFFECT_JOURNAL_PREPARATION','new_findings':[],'B_test_or_evidence_helper_failures':0,'author_failed_command_retained':1,'B_runtime':{'executable':sys.executable,'version':sys.version,'platform':platform.platform()},'scope':'No actual scratch/writer/fsync/host/resource effects, broad suite or original/archive sweep.'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}]
e.write_text(json.dumps({'scope':'REQ044 bounded no-effect watchdog journal review; copied trees separately bound, original author failure retained','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T1839.json';assert sha(prev)=='48a17a54ca8895a9eafae724b851f039ebb561ab8c518121ed9a2d58f26d8820';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r44/'+n,'sha256':sha(R/n)} for n in ('S1B-REV-044.md','REVIEW-EVIDENCE-SHA256.json')],'disposition':'PASS_BOUNDED_NO_EFFECT_WATCHDOG_JOURNAL_PREPARATION','open_current_repair_findings':[],'previous_scoped_closures_retained':['WDG042-F01'],'source_adoption':'NOT_GRANTED','durable_writer_or_actual_host_authority':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';earlier=status.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ044 PASS within bounded no-effect journal preparation at r44/S1B-REV-044.md. No new actionable finding; WDG042-F01 remains closed at r43 scope. No durable writer/operational watchdog/source/qualified/stage acceptance.

- All26 focused methods and three independent helpers PASS; five captured B commands including provenance audit exit0. Independent four exact compositions,132 append exception cuts,132 append report cuts,220 clock cuts,6 admin deadline edges,2 expired recording cases;8 full256-target cases,24 bounds,38 scalar/16 structural denials,24 dual failures,3 bounded queues and32 foreign-key/14 foreign-value cases pass with zero foreign hooks.
- Author initial22 PASS, expanded26 one clock-boundary FAIL, final26 PASS separately retained and bound to actual inputs. Exact sole wall-start fix and two diffs verify;22 old method ASTs unchanged. B initial filename read error disclosed separately, no test/helper failure.
-280 immutable inputs,58 candidate/182 source copies stable;55 prior code unchanged.284 frozen043,24 r43 evidence and237 prior B copies preserved. Five source bodies and all15 A55 prefixes/full A55/A56 appends verified. No actual scratch/writer/fsync/host/resource operation or broad sweep/retest.
- Source2.1.0/approved Playbook and Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G004-A/B/C/FX01–13 and E0/UI/hosted/source/qualified gates OPEN; incomplete writer/actor/clock/full stream/recovery integration explicit.
- Next: A scoped reconciliation; B foundation exit assessment challenge as requested by lead. No automatic fixture-support extension. One bounded peer wait only.
- Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';status.write_text(top+earlier.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'report_sha256':sha(R/'S1B-REV-044.md'),'index':idx.name,'index_sha256':sha(idx),'evidence_entries':len(rows),'evidence_sha256':sha(e)},indent=2))
