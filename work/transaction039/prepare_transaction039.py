"""Verify immutable identities and select the explicit public transaction checkpoint."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,difflib
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(data):return hashlib.sha256(data).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    out=ROOT/name;assert not out.exists(),name;out.write_bytes((json.dumps(value,indent=2)+'\n').encode())
joined={};counts={}
for number,expected in [('037','c59dd8f7855ef45ad981425e471e58c073a41a14e9c93114f0e78b51f142f342'),
                        ('038','492f512726cedf9585b1b52a8ac0fa65b4264199aa248f2ca6ba26bb78f40798')]:
    base='supervision/requests/S1A/S1A-REQ-'+number;check(base+'/files-manifest.json',expected)
    rows=json.loads(read(base+'/files-manifest.json'))['files'];counts[number]=len(rows)
    for row in rows:
        name=row['path'];check(base+'/'+name,row['sha256'])
        if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):joined[name]=row['sha256']
for name,expected in joined.items():check(name,expected);check('supervision/reviews/S1B/r38/'+name,expected)
assert len(joined)==225
original=json.loads(read('evidence/documentation-1.0.1/before-sha256.json'));original_count=0
for root,items in original['roots'].items():
    for name,expected in items.items():check(root+'/'+name,expected);original_count+=1
held=json.loads(read('work/persistent-registry/PRESERVATION.json'))['held_archives']
for name,expected in held.items():check(name,expected)
report='supervision/reviews/S1B/r38/S1B-REV-038.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T0830.json'
evidence='supervision/reviews/S1B/r38/REVIEW-EVIDENCE-SHA256.json'
check(report,'bd1e9e10f30f0c4504dece6eb0f47aafe4d471d38f8ba84d482191054683f1c2')
check(index,'bb2fd48f1b3536370c25b0863b5fb4d9654e0def863eef0a542358c4bf3e07dd')
check(evidence,'e66508d194196380649743830369fe1ecc1495b46cd623852f8daa08e5570651')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r38/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/r38-acceptance-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
note='work/persistent-registry/TRANSACTION-AND-RECOVERY-RESPONSIBILITIES.md'
check(note,'4a0a01c690950673c640d15de1233e11ab514a1483bf32802c32bcdc192e40d1')
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode('utf-8');sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','11','12'):continue
    content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(content),'body_sha256':sha(content)})
assert joins==json.loads(read('work/persistent-registry/CATALOG037-PRESERVATION.json'))['owner_source_joins']
new=['candidate-fixture/'+name for name in ('transaction_coordinator.py','test_transaction_coordinator.py','TRANSACTION-COORDINATOR.md')]
test_inputs=['work/transaction039/'+name for name in ('transaction_coordinator_initial.py','test_transaction_initial_failed.py',
    'test_transaction_core_repaired.py','test_transaction_expanded_passed.py','test_transaction_interrupt_before.py')]
cases=[('20260909T084723-fixture-transaction-core-tests-626334',1,test_inputs[1],test_inputs[0],10,'27 test-helper errors'),
    ('20260909T085304-fixture-transaction-core-repaired-dd7fa8',0,test_inputs[2],test_inputs[0],10,'PASS'),
    ('20260909T085523-fixture-transaction-expanded-tests-0c4ae4',0,test_inputs[3],test_inputs[0],22,'PASS'),
    ('20260909T085606-fixture-transaction-interrupt-before-c1080e',1,test_inputs[4],test_inputs[0],1,'4 process-control interruption failures'),
    ('20260909T085632-fixture-transaction-final-tests-af7be3',0,new[1],new[0],24,'PASS')]
logs=[];provenance=[]
for stem,expected,test,code,count,outcome in cases:
    paths=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')];logs+=paths
    receipt=json.loads(read(paths[0]));assert receipt['exit_code']==expected
    log=read(paths[1]).decode();assert f'Ran {count} test' in log
    provenance.append({'receipt':paths[0],'log':paths[1],'exit_code':expected,'outcome':outcome,'methods':count,
        'test_input':test,'test_sha256':sha(read(test)),'code_input':code,'code_sha256':sha(read(code))})
before=read(test_inputs[1]).decode().replace('def owner(', 'def create_owner(').replace('self.owner(', 'self.create_owner(')
assert before==read(test_inputs[2]).decode(),'Core repair must change only helper naming'
diffs=[]
for old,newer,name in [(test_inputs[1],test_inputs[2],'helper-repair.diff'),(test_inputs[0],new[0],'interrupt-repair.diff')]:
    dest='work/transaction039/'+name;assert not (ROOT/dest).exists()
    (ROOT/dest).write_text(''.join(difflib.unified_diff(read(old).decode().splitlines(True),read(newer).decode().splitlines(True),fromfile=old,tofile=newer)),encoding='utf-8')
    diffs.append(dest)
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'frozen_base_overlay_members':counts,'accepted_candidate_files_unchanged':43,
    'source_files_unchanged':182,'B_code_source_copies_verified':225,'protected_original_files_verified':original_count,
    'held_archives':held,'r38_evidence_entries_verified':len(entries),'pre_A46_live_records':live,'owner_source_joins':joins,
    'new_files':[{'path':name,'sha256':sha(read(name))} for name in new],'actual_command_evidence':provenance,
    'scope':'Proposed public transaction coordinator; owned-memory fault backend only. All actual storage/independent tip/watchdog/resource/recovery/source/run gates open.'}
dump('work/transaction039/PRESERVATION.json',receipt)
extra=[report,index,evidence,'work/transaction039/prepare_transaction039.py','work/transaction039/PRESERVATION.json',
    note,'work/persistent-registry/NEXT-START-RECONCILIATION.md','work/persistent-registry/reconcile_r38.py',
    'work/fixture_catalog_review_reconciliation.md','evidence/e0/resumed/r38-acceptance-reconciliation.json','work/run_e0.py']
files=sorted(set(list(joined)+new+logs+test_inputs+diffs+extra))
dump('work/transaction039/selection039.json',{'base_request':'S1A-REQ-037+038 accepted r38; all43 prior candidate files and182 source unchanged','files':files})
print(json.dumps({'status':'PASS','base_overlay':counts,'prior_code':43,'source':182,'B_copies':225,'r38_evidence':len(entries),
    'originals':original_count,'live':len(live),'source_joins':len(joins),'selected':len(files),'test_runs':len(cases)}))
