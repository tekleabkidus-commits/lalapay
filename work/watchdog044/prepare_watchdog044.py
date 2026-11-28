from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    path=ROOT/name;assert not path.exists(),name;path.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-043'
check(base+'/files-manifest.json','c8418fed0ad43a18880dfa3750acf24e7fa6bdf52c1390ca530904cd47cc7ca1')
rows=json.loads(read(base+'/files-manifest.json'))['files'];joined={}
for row in rows:
    name=row['path'];check(base+'/'+name,row['sha256'])
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];check(name,row['sha256']);check('supervision/reviews/S1B/r43/'+name,row['sha256'])
assert len(rows)==284 and len(joined)==237
report='supervision/reviews/S1B/r43/S1B-REV-043.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T1839.json'
evidence='supervision/reviews/S1B/r43/REVIEW-EVIDENCE-SHA256.json'
check(report,'3b5f5a9036ecddc6ede0e240e5d65ebc58d441b0fa565e8503992b24130eef40')
check(index,'48a17a54ca8895a9eafae724b851f039ebb561ab8c518121ed9a2d58f26d8820')
check(evidence,'a1eefcee063a21cc70726fccf64884bc35fd366be8ebd964ce1809699286e046')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r43/'+row['path'],row['sha256'])
assert len(entries)==24
live=json.loads(read('evidence/e0/resumed/r43-acceptance-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
dispatch='supervision/dispatches/E0-watchdog-intent-journal-044.md'
check(dispatch,'e5b0176769f02cbc4be33d498904e45ac17a7ef0de11e83102145d553400b441')
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','10','11','12'):continue
    raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':sha(raw)})
assert joins==json.loads(read('work/watchdog043/PRESERVATION.json'))['owner_source_joins']
new=['candidate-fixture/'+n for n in ('watchdog_journal.py','test_watchdog_journal.py','WATCHDOG-JOURNAL.md')]
initial_code='work/watchdog044/watchdog_journal_initial.py';initial_test='work/watchdog044/test_watchdog_journal_initial.py'
expanded_test='work/watchdog044/test_watchdog_journal_pre_clock_fix.py'
assert read(expanded_test)==read(new[1])
old_line=b"        if clock['epoch_id']!=self._run['clock_epoch_id'] or clock['monotonic_ns']<self._run['started_monotonic_ns']:raise ValueError()"
new_line=b"        if (clock['epoch_id']!=self._run['clock_epoch_id'] or clock['monotonic_ns']<self._run['started_monotonic_ns']\n            or clock['unix_ms']<self._run['started_unix_ms']):raise ValueError()"
assert read(initial_code).count(old_line)==1 and read(initial_code).replace(old_line,new_line)==read(new[0])
def methods(raw):
    tree=ast.parse(raw);cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='JournalTests')
    return {x.name:ast.dump(x) for x in cls.body if isinstance(x,ast.FunctionDef) and x.name.startswith('test_')}
old,final=methods(read(initial_test)),methods(read(new[1]));assert len(old)==22 and len(final)==26
assert all(final[k]==v for k,v in old.items())
diffs=[]
for first,last,label in ((initial_code,new[0],'clock-repair.diff'),(initial_test,new[1],'test-expansion.diff')):
    name='work/watchdog044/'+label;assert not (ROOT/name).exists()
    (ROOT/name).write_text(''.join(difflib.unified_diff(read(first).decode().splitlines(True),read(last).decode().splitlines(True),
        fromfile=first,tofile=last)),encoding='utf-8');diffs.append(name)
cases=[('20260909T184923-watchdog044-initial-8a0b35',initial_test,initial_code,22,0,'PASS'),
    ('20260909T185051-watchdog044-expanded-before-clock-fix-756361',expanded_test,initial_code,26,1,'FAIL_ONE_CONFIRMED_INITIAL_WALL_CLOCK_BOUNDARY'),
    ('20260909T185106-watchdog044-final-06636e',new[1],new[0],26,0,'PASS')]
logs=[];provenance=[]
for stem,test,code,count,exit_code,outcome in cases:
    names=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')];logs+=names;r=json.loads(read(names[0]))
    assert r['exit_code']==exit_code;check(names[1],r['log_sha256']);assert f'Ran {count} tests' in read(names[1]).decode()
    if exit_code:assert 'FAILED (failures=1)' in read(names[1]).decode()
    provenance.append({'receipt':names[0],'log':names[1],'exit_code':exit_code,'outcome':outcome,'test_methods':count,
        'test_input':test,'test_sha256':sha(read(test)),'code_input':code,'code_sha256':sha(read(code)),
        'actual_controller_input':'candidate-fixture/watchdog_controller.py','actual_controller_sha256':joined['candidate-fixture/watchdog_controller.py'],
        'test_seams_input':'candidate-fixture/test_watchdog_controller.py','test_seams_sha256':joined['candidate-fixture/test_watchdog_controller.py']})
imports=[]
for node in ast.walk(ast.parse(read(new[0]))):
    if isinstance(node,ast.Import):imports += [x.name for x in node.names]
    if isinstance(node,ast.ImportFrom):imports.append(node.module)
assert sorted(imports)==['dataclasses','hashlib','json','threading','watchdog_controller']
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','request043_frozen_members_verified':284,
    'accepted_candidate_files_unchanged':55,'source_files_unchanged':182,'B_code_source_copies_verified':237,
    'r43_evidence_entries_verified':24,'pre_A56_live_records':live,'owner_source_joins':joins,'adapter_imports':imports,
    'prior_22_test_methods_unchanged':True,'expanded_and_final_test_inputs_identical':True,
    'initial_to_final_code_change':'Only reject first wall observation before original wall start; failing26-method run retained',
    'new_files':[{'path':n,'sha256':sha(read(n))} for n in new],'actual_command_evidence':provenance,
    'scope':'Actual unchanged043 controller plus new explicit memory-only test append/action integration; no legacy widening/real writer/fsync/host/resource action/qualified authority.'}
dump('work/watchdog044/PRESERVATION.json',result)
extra=[report,index,evidence,dispatch,'work/watchdog043/PRESERVATION.json','work/watchdog043/reconcile_r43.py',
    'work/fixture_watchdog_phase_review_reconciliation.md','evidence/e0/resumed/r43-acceptance-reconciliation.json',
    'work/watchdog044/prepare_watchdog044.py','work/watchdog044/PRESERVATION.json',initial_code,initial_test,expanded_test,'work/run_e0.py']
files=sorted(set(list(joined)+new+extra+logs+diffs))
dump('work/watchdog044/selection044.json',{'base_request':'S1A-REQ-043 accepted r43;55 prior candidate/182 source unchanged','files':files})
print(json.dumps({'status':'PASS','frozen043':284,'unchanged_code':55,'source':182,'B_copies':237,'r43_evidence':24,
    'live':len(live),'source_joins':5,'captured_commands':3,'retained_failed_commands':1,'selected':len(files)}))
