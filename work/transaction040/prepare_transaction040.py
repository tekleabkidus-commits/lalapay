"""Freeze explicit physical adapter inputs, preserved public scratch, source joins and prior identities."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,difflib
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(name,value):assert sha(read(name))==value,name
def dump(name,value):
    path=ROOT/name;assert not path.exists(),name;path.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-039'
check(base+'/files-manifest.json','b67503cbb43b09fe316b9e40a726e2413515f225644ad8010c626e12a0c7c7f1')
rows=json.loads(read(base+'/files-manifest.json'))['files'];joined={}
for row in rows:
    check(base+'/'+row['path'],row['sha256'])
    if row['path'].startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[row['path']]=row['sha256'];check(row['path'],row['sha256']);check('supervision/reviews/S1B/r39/'+row['path'],row['sha256'])
assert len(rows)==274 and len(joined)==228
report='supervision/reviews/S1B/r39/S1B-REV-039.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T0916.json'
evidence='supervision/reviews/S1B/r39/REVIEW-EVIDENCE-SHA256.json'
check(report,'c3f9b0d62324be1a347535ec4513a430deb3c4e57245059f0c61f5beca589af5')
check(index,'77d3831abfffd3057537281197546af6ef9475bd0dd3033bf70b7925926ecedb')
check(evidence,'06c67d71479d4e30e74dd85e94fda11b18be712fda6b4227bc9d624102e5d8e9')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r39/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/r39-acceptance-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
original=json.loads(read('evidence/documentation-1.0.1/before-sha256.json'));original_count=0
for root,items in original['roots'].items():
    for name,expected in items.items():check(root+'/'+name,expected);original_count+=1
held=json.loads(read('work/transaction039/PRESERVATION.json'))['held_archives']
for name,expected in held.items():check(name,expected)
note='work/persistent-registry/TRANSACTION-AND-RECOVERY-RESPONSIBILITIES.md'
check(note,'4a0a01c690950673c640d15de1233e11ab514a1483bf32802c32bcdc192e40d1')
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','11','12'):continue
    data=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(data),'body_sha256':sha(data)})
assert joins==json.loads(read('work/transaction039/PRESERVATION.json'))['owner_source_joins']
new=['candidate-fixture/'+name for name in ('transaction_filesystem.py','test_transaction_filesystem.py','TRANSACTION-FILESYSTEM.md')]
initial_code='work/transaction040/transaction_filesystem_initial.py';initial_test='work/transaction040/test_transaction_filesystem_initial.py'
assert read(initial_code)==read(new[0]),'No production repair occurred in this increment'
cases=[('20260909T093018-fixture-physical-transaction-initial-c9f6f3',initial_test,initial_code,16),
    ('20260909T093242-fixture-physical-public-scratch-a55df1','work/transaction040/public_scratch.py',new[0],7),
    ('20260909T093332-fixture-physical-transaction-final-1c6979',new[1],new[0],19)]
provenance=[];logs=[]
for stem,test,code,count in cases:
    names=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')];logs+=names;r=json.loads(read(names[0]))
    assert r['exit_code']==0;check(names[1],r['log_sha256'])
    provenance.append({'receipt':names[0],'log':names[1],'exit_code':0,'outcome':'PASS','methods_or_scratch_cases':count,
        'test_input':test,'test_sha256':sha(read(test)),'code_input':code,'code_sha256':sha(read(code))})
scratch_result='work/transaction040/public-scratch-20260909T093244264014Z/RESULTS.json'
scratch=json.loads(read(scratch_result));assert scratch['status']=='PASS' and len(scratch['cases'])==7
scratch_files=[scratch_result]
for case in scratch['cases']:
    directory=(ROOT/case['directory']).resolve();assert (ROOT/'work/transaction040').resolve() in directory.parents
    assert case['directory_sync']=='SIMULATED_NOT_EXECUTED' and case['locking']=='PROCESS_LOCAL_TEST_ONLY'
    assert case['pending_ownership'] and case['effect_authority']=='NONE' and case['admission_authority']=='NONE'
    assert len(case['files'])==6
    assert set(p.name for p in directory.iterdir())=={x['name'] for x in case['files']}
    for row in case['files']:
        name=case['directory']+'/'+row['name'];check(name,row['sha256']);assert len(read(name))==row['bytes'];scratch_files.append(name)
assert len(scratch_files)==43
diff='work/transaction040/test-expansion.diff';assert not (ROOT/diff).exists()
(ROOT/diff).write_text(''.join(difflib.unified_diff(read(initial_test).decode().splitlines(True),read(new[1]).decode().splitlines(True),
    fromfile=initial_test,tofile=new[1])),encoding='utf-8')
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'request039_members_verified':len(rows),'accepted_candidate_files_unchanged':46,
    'source_files_unchanged':182,'B_code_source_copies_verified':228,'r39_evidence_entries_verified':len(entries),
    'protected_original_files_verified':original_count,'held_archives':held,'pre_A48_live_records':live,'owner_source_joins':joins,
    'new_files':[{'path':name,'sha256':sha(read(name))} for name in new],'actual_command_evidence':provenance,
    'public_scratch_result':scratch_result,'public_scratch_files_verified':42,'public_scratch_directories':7,
    'scope':'Linux adapter simulated and Windows guard denied before I/O; separate actual Windows synthetic public bytes only. Directory sync simulated, locks process-local. No actual Linux/crash/fixture or operational authority.'}
dump('work/transaction040/PRESERVATION.json',receipt)
extra=[report,index,evidence,note,'work/persistent-registry/NEXT-START-RECONCILIATION.md','work/transaction039/reconcile_r39.py',
    'work/fixture_transaction_review_reconciliation.md','evidence/e0/resumed/r39-acceptance-reconciliation.json',
    'work/transaction040/prepare_transaction040.py','work/transaction040/PRESERVATION.json',initial_code,initial_test,
    'work/transaction040/public_scratch.py',diff,'work/run_e0.py']
files=sorted(set(list(joined)+new+logs+scratch_files+extra))
dump('work/transaction040/selection040.json',{'base_request':'S1A-REQ-039 accepted r39;46 prior candidate and182 source unchanged','files':files})
print(json.dumps({'status':'PASS','request039':len(rows),'prior_code':46,'source':182,'B_copies':228,'r39_evidence':len(entries),
    'originals':original_count,'live':len(live),'source_joins':len(joins),'scratch_files':42,'selected':len(files)}))
