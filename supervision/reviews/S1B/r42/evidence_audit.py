from pathlib import Path
import sys,ast,difflib,hashlib,json,re,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-042';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_controller as w
proof=json.loads((Q/'work/watchdog042/PRESERVATION.json').read_text());cases=[]
for row in proof['actual_command_evidence']:
 receipt=json.loads((Q/row['receipt']).read_text());log=(Q/row['log']).read_text()
 assert sha(Q/row['test_input'])==row['test_sha256'] and sha(Q/row['code_input'])==row['code_sha256'] and sha(Q/row['log'])==receipt['log_sha256'] and receipt['exit_code']==row['exit_code']==0
 assert re.search(r'Ran '+str(row['test_methods'])+r' tests in ',log) and '\nOK\n' in log
 cases.append({**row,'argv':receipt['argv'],'cwd':receipt['cwd'],'platform':receipt['platform'],'raw_log_sha256':receipt['log_sha256']})
old=Q/'work/watchdog042/test_watchdog_controller_initial.py';new=R/'candidate-fixture/test_watchdog_controller.py'
delta=''.join(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),fromfile='work/watchdog042/test_watchdog_controller_initial.py',tofile='candidate-fixture/test_watchdog_controller.py'))
assert delta==(Q/'work/watchdog042/test-expansion.diff').read_text();(R/'independent-test-expansion.diff').write_text(delta,encoding='utf-8')
def methods(path):
 cls=next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.ClassDef) and n.name=='WatchdogTests')
 return {n.name:ast.dump(n,include_attributes=False) for n in cls.body if isinstance(n,ast.FunctionDef) and n.name.startswith('test_')}
first,last=methods(old),methods(new);assert len(first)==28 and len(last)==34 and all(last[k]==v for k,v in first.items())
assert (Q/'work/watchdog042/watchdog_controller_initial.py').read_bytes()==(R/'candidate-fixture/watchdog_controller.py').read_bytes()
imports=[]
for n in ast.walk(ast.parse((R/'candidate-fixture/watchdog_controller.py').read_text())):
 if isinstance(n,ast.Import):imports.extend(x.name for x in n.names)
 if isinstance(n,ast.ImportFrom):imports.append(n.module)
assert sorted(imports)==['dataclasses','hashlib','json','threading']
prefixes=[]
for row in proof['pre_A52_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
 prefixes.append({'path':row['path'],'A51_prefix_bytes':row['after_bytes'],'A51_prefix_sha256':row['after_sha256']})
assert len(prefixes)==15
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','11','12'):
  raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':hashlib.sha256(raw).hexdigest()})
assert joins==proof['owner_source_joins']==json.loads((R.parent/'r41/evidence-audit.json').read_text())['four_actual_source_body_joins']
assert w.OWNER_SHA256==sha(owner) and w.CONTRACT_SHA256==sha(R/'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json')
def assignment(path,name):
 tree=ast.parse(path.read_text());return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))
code=R/'candidate-fixture';phases=assignment(code/'protocol.py','PHASES');registry_phases=assignment(code/'registry_records.py','PHASES');assert 'TLS_VERIFIED' in phases and 'TLS_VERIFIED' in registry_phases
assert 'TLS_START → TLS_VERIFIED → PROVISION' in body and 'TLS_VERIFIED' not in (code/'watchdog_controller.py').read_text()
cleanup_common=assignment(code/'cleanup_contract.py','COMMON_ACTIONS');cleanup_modes=assignment(code/'cleanup_contract.py','MODE_ACTIONS');assert tuple(a for a,_ in w.ACTIONS)==cleanup_modes['ORDERLY']+tuple(a for a in cleanup_common if a not in ('verify-registered-ownership','retain-pending-recovery-status'))
assert assignment(code/'cleanup_contract.py','FAMILIES')==w.FAMILIES
previous=R.parent/'r41';idx=R.parent/'REVIEW-INDEX-20260909T1218.json';assert sha(idx)=='1d29e0843e2feed55d819f8d2dfb3db57aec15f168c73d446bf3d7d5153893c4'
for row in json.loads(idx.read_text())['reports_and_evidence']:assert sha(R.parent/row['path'])==row['sha256']
prior=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(prior['files'])==25 and all(sha(previous/f['path'])==f['sha256'] and (previous/f['path']).stat().st_size==f['bytes'] for f in prior['files'])
copies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==copies[key]
supplement=[]
for name in ('work/watchdog042/verify_frozen042.py','evidence/e0/resumed/watchdog042-freeze-verification.json','work/watchdog042/PRELIMINARY-WDG042-F01.md'):
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);supplement.append({'original_path':name,'copied_file':target.name,'sha256':sha(target)})
extra=json.loads((R/'watchdog042-freeze-verification.json').read_text());assert extra['manifest_sha256']=='cd4e10732ddd87e820466af12240ee2b16d9302e28a50987f85480aec4060408' and extra['frozen_and_current_members_verified']==274
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
result={'two_command_input_log_joins':cases,'production_initial_final_identical':True,'initial28_methods_unchanged_in_final34':True,'test_expansion_diff_verified':True,'controller_imports':imports,'all15_A51_prefixes':prefixes,'four_actual_source_body_joins':joins,'accepted_source_phases':phases,'accepted_registry_phases':registry_phases,'cleanup_action_order_matches_accepted_contract':True,'confirmed_finding':'WDG042-F01: actual active TLS_VERIFIED phase omitted by new observation parser','r41_evidence_preserved':25,'r41_B_copies_preserved':234,'supplemental_postfreeze_inputs':supplement,'transport_recovery_note_sha256':sha(Q/'work/watchdog042/RECOVERY-NOTE.md'),'transport_failure_status':'Supervisor-reported connection/compaction failure, not reproduced or a code/test failure.','read_navigation_note':'One preliminary rg invocation guessed lifecycle.py and native_lifecycle.py, which do not exist. rg --files then located run_lifecycle.py and native_metadata.py; relevant exact sources were read. No code or test failure occurred in that navigation.','scope':'Frozen no-effect watchdog review. No old original scratch read, new scratch/writer, actual host/Linux, unchanged broad suite or protected-original/archive sweep; prior r41/A51 scratch proof and B r35 broad proof retained.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'author_runs':[x['test_methods'] for x in cases],'source_joins':len(joins),'handoffs':len(prefixes),'prior_evidence':25,'prior_B_copies':234,'confirmed_finding':result['confirmed_finding'],'code_unchanged':True},indent=2))
