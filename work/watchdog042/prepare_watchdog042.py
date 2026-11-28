"""Bounded042 source/input preservation; never runs a resource or storage adapter."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    path=ROOT/name;assert not path.exists(),name;path.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-041'
check(base+'/files-manifest.json','546fd4126caff7c2fb0b8211e82d3aace68ca24f86c1973a59e6467a0a80acad')
rows=json.loads(read(base+'/files-manifest.json'))['files'];joined={}
for row in rows:
    name=row['path'];check(base+'/'+name,row['sha256'])
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];check(name,row['sha256']);check('supervision/reviews/S1B/r41/'+name,row['sha256'])
assert len(rows)==318 and len(joined)==234
report='supervision/reviews/S1B/r41/S1B-REV-041.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T1218.json'
evidence='supervision/reviews/S1B/r41/REVIEW-EVIDENCE-SHA256.json'
check(report,'4c1754d00fdf83853144bc8ee96cadbfa45508076bb8ffd4cb71872dcd14cbd3')
check(index,'1d29e0843e2feed55d819f8d2dfb3db57aec15f168c73d446bf3d7d5153893c4')
check(evidence,'26d61150ab520d458632115a8844249d9a343b1bc0f3e16414f98557d5bb9377')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r41/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/r41-acceptance-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
dispatch='supervision/dispatches/E0-watchdog-controller-preparation-042.md'
check(dispatch,'f356ce35525099ac9321c949350fb8efee49846cb59505676786ace5213dc6aa')
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','11','12'):continue
    raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':sha(raw)})
assert joins==json.loads(read('work/transaction041/PRESERVATION.json'))['owner_source_joins']
new=['candidate-fixture/'+name for name in ('watchdog_controller.py','test_watchdog_controller.py','WATCHDOG-CONTROLLER.md')]
initial_code='work/watchdog042/watchdog_controller_initial.py';initial_test='work/watchdog042/test_watchdog_controller_initial.py'
assert read(initial_code)==read(new[0])
cases=[('20260909T180608-fixture-watchdog-initial-662dec',initial_test,initial_code,28),
    ('20260909T180953-fixture-watchdog-final-34a76d',new[1],new[0],34)]
logs=[];provenance=[]
for stem,test,code,count in cases:
    names=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')];logs+=names;r=json.loads(read(names[0]))
    assert r['exit_code']==0;check(names[1],r['log_sha256']);assert f'Ran {count} tests' in read(names[1]).decode()
    provenance.append({'receipt':names[0],'log':names[1],'exit_code':0,'outcome':'PASS','test_methods':count,
        'test_input':test,'test_sha256':sha(read(test)),'code_input':code,'code_sha256':sha(read(code))})
def methods(raw):
    tree=ast.parse(raw);cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='WatchdogTests')
    return {x.name:ast.dump(x) for x in cls.body if isinstance(x,ast.FunctionDef) and x.name.startswith('test_')}
old,final=methods(read(initial_test)),methods(read(new[1]));assert len(old)==28 and len(final)==34
assert all(final[k]==v for k,v in old.items())
imports=[]
for node in ast.walk(ast.parse(read(new[0]))):
    if isinstance(node,ast.Import):imports += [x.name for x in node.names]
    if isinstance(node,ast.ImportFrom):imports.append(node.module)
assert sorted(imports)==['dataclasses','hashlib','json','threading']
diff='work/watchdog042/test-expansion.diff';assert not (ROOT/diff).exists()
(ROOT/diff).write_text(''.join(difflib.unified_diff(read(initial_test).decode().splitlines(True),read(new[1]).decode().splitlines(True),
    fromfile=initial_test,tofile=new[1])),encoding='utf-8')
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','request041_frozen_members_verified':len(rows),
    'accepted_candidate_files_unchanged':52,'source_files_unchanged':182,'B_code_source_copies_verified':234,
    'r41_evidence_entries_verified':len(entries),'pre_A52_live_records':live,'owner_source_joins':joins,
    'new_files':[{'path':name,'sha256':sha(read(name))} for name in new],'actual_command_evidence':provenance,
    'prior_28_test_methods_unchanged':True,'initial_final_controller_identical':True,'controller_imports':imports,
    'recovery_note':'work/watchdog042/RECOVERY-NOTE.md','broad_original_archive_sweep':'NOT_REPEATED_PRIOR040_PROOF_RETAINED',
    'old_public_scratch':'NOT_REREAD_OR_RERUN_NOT_A_042_INPUT_PRIOR041_AND_A51_PROOF_RETAINED',
    'scope':'Only supplied public reports and no-effect tests; no host watchdog, process/signal, resource removal, material, I/O adapter or qualified enforcement.'}
dump('work/watchdog042/PRESERVATION.json',receipt)
extra=[report,index,evidence,dispatch,'work/transaction041/reconcile_r41.py','work/transaction041/PRESERVATION.json',
    'work/fixture_retained_review_reconciliation.md','evidence/e0/resumed/r41-acceptance-reconciliation.json',
    'work/watchdog042/prepare_watchdog042.py','work/watchdog042/PRESERVATION.json',initial_code,initial_test,
    'work/watchdog042/RECOVERY-NOTE.md',diff,'work/run_e0.py']
files=sorted(set(list(joined)+new+logs+extra))
dump('work/watchdog042/selection042.json',{'base_request':'S1A-REQ-041 accepted r41;52 prior candidate/182 source unchanged','files':files})
print(json.dumps({'status':'PASS','request041_frozen':len(rows),'prior_code':52,'source':182,'B_copies':234,
    'r41_evidence':len(entries),'live':len(live),'source_joins':len(joins),'selected':len(files),'broad_sweep':'NOT_REPEATED'}))
