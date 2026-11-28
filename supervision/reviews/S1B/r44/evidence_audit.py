from pathlib import Path
import ast,difflib,hashlib,json,re,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-044';B=Q.parent/'S1A-REQ-043'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/watchdog044/PRESERVATION.json').read_text());cases=[]
for row in proof['actual_command_evidence']:
 receipt=json.loads((Q/row['receipt']).read_text());log=(Q/row['log']).read_text()
 for key in ('test','code','actual_controller','test_seams'):assert sha(Q/row[key+'_input'])==row[key+'_sha256']
 assert sha(Q/row['log'])==receipt['log_sha256'] and receipt['exit_code']==row['exit_code']
 assert f"Ran {row['test_methods']} tests in " in log
 if row['exit_code']:assert 'FAILED (failures=1)' in log and 'FAIL: test_first_journal_wall_report_before_original_start_rejects' in log
 else:assert '\nOK\n' in log
 cases.append({**row,'argv':receipt['argv'],'raw_log_sha256':receipt['log_sha256']})
assert [x['exit_code'] for x in cases]==[0,1,0]
initial='work/watchdog044/watchdog_journal_initial.py';initial_test='work/watchdog044/test_watchdog_journal_initial.py';final='candidate-fixture/watchdog_journal.py';final_test='candidate-fixture/test_watchdog_journal.py'
diffs=[]
for before,after,label in ((initial,final,'clock-repair.diff'),(initial_test,final_test,'test-expansion.diff')):
 delta=''.join(difflib.unified_diff((Q/before).read_text().splitlines(True),(Q/after).read_text().splitlines(True),fromfile=before,tofile=after))
 assert delta==(Q/'work/watchdog044'/label).read_text();diffs.append({'path':label,'sha256':sha(Q/'work/watchdog044'/label)})
old_line=b"        if clock['epoch_id']!=self._run['clock_epoch_id'] or clock['monotonic_ns']<self._run['started_monotonic_ns']:raise ValueError()"
new_line=b"        if (clock['epoch_id']!=self._run['clock_epoch_id'] or clock['monotonic_ns']<self._run['started_monotonic_ns']\n            or clock['unix_ms']<self._run['started_unix_ms']):raise ValueError()"
assert (Q/initial).read_bytes().count(old_line)==1 and (Q/initial).read_bytes().replace(old_line,new_line)==(Q/final).read_bytes()
assert (Q/'work/watchdog044/test_watchdog_journal_pre_clock_fix.py').read_bytes()==(Q/final_test).read_bytes()
def methods(p):
 cls=next(n for n in ast.parse(p.read_text()).body if isinstance(n,ast.ClassDef) and n.name=='JournalTests')
 return {n.name:ast.dump(n) for n in cls.body if isinstance(n,ast.FunctionDef) and n.name.startswith('test_')}
old,last=methods(Q/initial_test),methods(Q/final_test);assert len(old)==22 and len(last)==26 and all(last[k]==v for k,v in old.items())
prefixes=[]
for row in proof['pre_A56_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
 prefixes.append({'path':row['path'],'A55_prefix_bytes':row['after_bytes'],'A55_prefix_sha256':row['after_sha256']})
assert len(prefixes)==15
body=(R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','10','11','12'):
  raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':hashlib.sha256(raw).hexdigest()})
assert joins==proof['owner_source_joins']==json.loads((R.parent/'r43/evidence-audit.json').read_text())['five_actual_source_body_joins']
previous=R.parent/'r43';idx=R.parent/'REVIEW-INDEX-20260909T1839.json';assert sha(idx)=='48a17a54ca8895a9eafae724b851f039ebb561ab8c518121ed9a2d58f26d8820'
for row in json.loads(idx.read_text())['reports_and_evidence']:assert sha(R.parent/row['path'])==row['sha256']
prior=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(prior['files'])==24 and all(sha(previous/f['path'])==f['sha256'] and (previous/f['path']).stat().st_size==f['bytes'] for f in prior['files'])
copies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==copies[key]
 assert all(sha(R/folder/name)==pin for name,pin in copies[key].items())
oldmanifest=json.loads((B/'files-manifest.json').read_text());assert len(oldmanifest['files'])==284 and all(sha(B/f['path'])==f['sha256'] and (B/f['path']).stat().st_size==f['bytes'] for f in oldmanifest['files'])
supplement=[]
for name in ('work/watchdog044/verify_frozen044.py','evidence/e0/resumed/watchdog044-freeze-verification.json'):
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);supplement.append({'original_path':name,'copied_file':target.name,'sha256':sha(target)})
extra=json.loads((R/'watchdog044-freeze-verification.json').read_text());assert extra['manifest_sha256']=='92b7f9990f6875df1a97cd00a68aa90551d1e29da3ba63a0d4da7f8d511928c0' and extra['frozen_and_current_members_verified']==280 and extra['retained_failed_commands']==1
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
result={'three_command_input_log_joins':cases,'sole_clock_repair_verified':True,'initial22_methods_unchanged_in_final26':True,'expanded_failed_and_final_tests_identical':True,'two_exact_diffs':diffs,'all15_A55_prefixes':prefixes,'five_actual_source_body_joins':joins,'r43_evidence_preserved':24,'r43_B_copies_preserved':237,'frozen043_members_preserved':284,'supplemental_postfreeze_inputs':supplement,'B_navigation_error':'Initial read guessed watchdog_intent_journal.py; file not found, then actual watchdog_journal.py read fully. No test/helper failure or overwritten evidence.','scope':'Lossless inert journal preparation only; one author code failure retained then fixed. No actual writer/fsync/host/resource actions, original scratch read or broad suite/archive sweep.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','author_exits':[x['exit_code'] for x in cases],'sole_clock_repair':True,'source_joins':5,'handoffs':15,'prior_evidence':24,'prior_B_copies':237,'frozen043':284}))
