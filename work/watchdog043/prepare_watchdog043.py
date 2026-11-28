from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    path=ROOT/name;assert not path.exists(),name;path.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-042'
check(base+'/files-manifest.json','cd4e10732ddd87e820466af12240ee2b16d9302e28a50987f85480aec4060408')
changed=['candidate-fixture/'+n for n in ('watchdog_controller.py','test_watchdog_controller.py','WATCHDOG-CONTROLLER.md')]
rows=json.loads(read(base+'/files-manifest.json'))['files'];joined=[];unchanged=[]
for row in rows:
    name=row['path'];check(base+'/'+name,row['sha256'])
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined.append(name);check('supervision/reviews/S1B/r42/'+name,row['sha256'])
        if name not in changed:check(name,row['sha256']);unchanged.append(name)
assert len(rows)==274 and len(joined)==237 and len(unchanged)==234
report='supervision/reviews/S1B/r42/S1B-REV-042.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T1823.json'
evidence='supervision/reviews/S1B/r42/REVIEW-EVIDENCE-SHA256.json'
check(report,'7add16a48563e13d4efa4e2fcb153f0af05d980de8451b1cc4b3e1241c7ba273')
check(index,'22d45f9806d99aaffcff213af20daccf5ae3b98fd62fd610bb099274eedcc737')
check(evidence,'4f71ca17f73e4d54510e4d371e92b9046854c592bb52851ad1b290715aa1a11b')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r42/'+row['path'],row['sha256'])
assert len(entries)==29
live=json.loads(read('evidence/e0/resumed/r42-review-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
dispatch='supervision/dispatches/E0-watchdog-phase-repair-043.md'
check(dispatch,'4fef5ab993a8e565cad8b5d66dd8ae6056508d770182d03e05f97139efbb82a0')
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','10','11','12'):continue
    raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':sha(raw)})
assert [r for r in joins if r['section']!='10']==json.loads(read('work/watchdog042/PRESERVATION.json'))['owner_source_joins']
old=read(base+'/'+changed[0]);new=read(changed[0])
before=b"'INITDB','TLS_START','PROVISION','TEST','TEARDOWN','CLEANUP_PENDING'"
after=b"'INITDB','TLS_START','TLS_VERIFIED','PROVISION','TEST','TEARDOWN','CLEANUP_PENDING'"
assert old.count(before)==1 and old.replace(before,after)==new
def methods(raw):
    tree=ast.parse(raw);cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='WatchdogTests')
    return {x.name:ast.dump(x) for x in cls.body if isinstance(x,ast.FunctionDef) and x.name.startswith('test_')}
old_methods=methods(read(base+'/'+changed[1]));final_methods=methods(read(changed[1]))
assert len(old_methods)==34 and len(final_methods)==37 and all(final_methods[k]==v for k,v in old_methods.items())
diffs=[]
for name in changed:
    diff='work/watchdog043/'+Path(name).name+'.diff';assert not (ROOT/diff).exists()
    (ROOT/diff).write_text(''.join(difflib.unified_diff(read(base+'/'+name).decode().splitlines(True),read(name).decode().splitlines(True),
        fromfile=base+'/'+name,tofile=name)),encoding='utf-8');diffs.append(diff)
repro='work/watchdog043/unchanged042-reproduction.json';r=json.loads(read(repro))
assert r['status']=='DEFECT_REPRODUCED_NOT_CANDIDATE_PASS' and len(r['cases'])==198
assert sum(not x['matches'] for x in r['cases'])==18 and len(r['permanent_block_cases'])==4
old_inputs=[]
for row in r['input_files']:check(row['path'],row['sha256']);old_inputs.append(row['path'])
cases=[('20260909T182738-watchdog043-unchanged042-reproduction-cf58ae','work/watchdog043/reproduce042.py',base+'/'+changed[0],'DEFECT_REPRODUCED_NOT_CANDIDATE_PASS'),
    ('20260909T182845-watchdog043-final-repair-017646',changed[1],changed[0],'PASS_37_METHODS')]
logs=[];provenance=[]
for stem,test,code,outcome in cases:
    names=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')];logs+=names;receipt=json.loads(read(names[0]))
    assert receipt['exit_code']==0;check(names[1],receipt['log_sha256'])
    provenance.append({'receipt':names[0],'log':names[1],'exit_code':0,'outcome':outcome,
        'test_input':test,'test_sha256':sha(read(test)),'code_input':code,'code_sha256':sha(read(code))})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','request042_frozen_members_verified':274,
    'current_unchanged_candidate_files':52,'source_files_unchanged':182,'B_original_candidate_source_copies_verified':237,
    'r42_evidence_entries_verified':29,'pre_A54_live_records':live,'owner_source_joins':joins,
    'controller_change':'Exactly one addition of TLS_VERIFIED to the closed phase tuple; all other bytes identical',
    'prior_34_test_methods_unchanged':True,'added_methods':3,'unchanged042_reproduction':repro,
    'actual_command_evidence':provenance,'changed_files':[{'path':n,'before_sha256':sha(read(base+'/'+n)),'after_sha256':sha(read(n))} for n in changed],
    'source_phase_files':[{'path':n,'sha256':sha(read(n))} for n in ('candidate-fixture/protocol.py','candidate-fixture/registry_records.py',owner)],
    'scope':'Bounded phase repair only, no actual resource/host enforcement/authority; finding awaits B closure; no broad sweep or archive rebuild.'}
dump('work/watchdog043/PRESERVATION.json',result)
extra=[report,index,evidence,dispatch,base+'/files-manifest.json','work/watchdog043/reproduce042.py',repro,
    'work/watchdog043/prepare_watchdog043.py','work/watchdog043/PRESERVATION.json','work/watchdog042/RECOVERY-NOTE.md',
    'work/watchdog042/PRELIMINARY-WDG042-F01.md','work/watchdog042/reconcile_r42.py','work/fixture_watchdog_review_reconciliation.md',
    'evidence/e0/resumed/r42-review-reconciliation.json','work/watchdog042/PRESERVATION.json','work/run_e0.py',
    'supervision/reviews/S1B/r42/phase_compatibility_probe.py','supervision/reviews/S1B/r42/phase-compatibility-results.json']
files=sorted(set(joined+old_inputs+extra+logs+diffs))
dump('work/watchdog043/selection043.json',{'base_request':'S1A-REQ-042 WDG042-F01 repair; all earlier frozen evidence retained','files':files})
print(json.dumps({'status':'PASS','frozen042':274,'unchanged_code':52,'source':182,'B_copies':237,'r42_evidence':29,
    'live':len(live),'source_joins':len(joins),'single_controller_token_addition':True,'unchanged_methods':34,'selected':len(files)}))
