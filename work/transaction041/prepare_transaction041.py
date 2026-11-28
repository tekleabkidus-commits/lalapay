"""Bounded041 identity/provenance selection; no broad original/archive sweep or writer run."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    path=ROOT/name;assert not path.exists(),name;path.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-040'
check(base+'/files-manifest.json','856ae25889f61977c391d920ac1eeb3a9d3f1e914a91b07058538b375cacf1d9')
rows=json.loads(read(base+'/files-manifest.json'))['files'];joined={};scratch_files=[]
for row in rows:
    name=row['path'];check(base+'/'+name,row['sha256'])
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        joined[name]=row['sha256'];check(name,row['sha256']);check('supervision/reviews/S1B/r40/'+name,row['sha256'])
    if name.startswith('work/transaction040/public-scratch-'):
        check(name,row['sha256']);scratch_files.append(name)
assert len(rows)==313 and len(joined)==231 and len(scratch_files)==43
report='supervision/reviews/S1B/r40/S1B-REV-040.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T1133.json'
evidence='supervision/reviews/S1B/r40/REVIEW-EVIDENCE-SHA256.json'
check(report,'88f8af1f29db54d071fcf7b158645cc31eabd4637f47a6036b167061446a468c')
check(index,'6420db3e63fc78f75d3f665380ced323cf45142b060fff07da3cc32fbba091b4')
check(evidence,'aa8281a7be27cca7c0e09dbdc9240dc1e761683080a02486ac47f7b843c2e6b7')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r40/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/r40-acceptance-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
dispatch='supervision/dispatches/E0-retained-transaction-assessment-041.md'
check(dispatch,'d48aeb5d3919fd019d80af9bdc7f48acc4c1341ef702f8d6f7397a58c52bbd69')
note='work/persistent-registry/TRANSACTION-AND-RECOVERY-RESPONSIBILITIES.md'
check(note,'4a0a01c690950673c640d15de1233e11ab514a1483bf32802c32bcdc192e40d1')
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','11','12'):continue
    raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':sha(raw)})
assert joins==json.loads(read('work/transaction040/PRESERVATION.json'))['owner_source_joins']
new=['candidate-fixture/'+name for name in ('retained_transaction.py','test_retained_transaction.py','RETAINED-TRANSACTION.md')]
initial_code='work/transaction041/retained_transaction_initial.py';initial_test='work/transaction041/test_retained_transaction_initial.py'
assert read(initial_code)==read(new[0])
cases=[('20260909T115008-fixture-retained-decoder-initial-a29613',initial_test,initial_code,16),
    ('20260909T115231-fixture-retained-decoder-final-6bb31f',new[1],new[0],20),
    ('20260909T115237-fixture-retained-scratch-comparison-21e59c','work/transaction041/compare_retained_scratch.py',new[0],7)]
logs=[];provenance=[]
for stem,test,code,count in cases:
    names=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')];logs+=names;r=json.loads(read(names[0]))
    assert r['exit_code']==0;check(names[1],r['log_sha256'])
    provenance.append({'receipt':names[0],'log':names[1],'exit_code':0,'outcome':'PASS','methods_or_comparison_cases':count,
        'test_input':test,'test_sha256':sha(read(test)),'code_input':code,'code_sha256':sha(read(code))})
comparison='work/transaction041/scratch-read-comparison.json';comp=json.loads(read(comparison));assert comp['status']=='PASS'
assert len(comp['cases'])==7 and len(comp['original_files'])==42
for row in comp['original_files']:
    check(row['path'],row['sha256']);node=(ROOT/row['path']).stat()
    assert (node.st_dev,node.st_ino,node.st_size,node.st_mtime_ns)==(row['device'],row['inode'],row['bytes'],row['mtime_ns'])
def methods(raw):
    tree=ast.parse(raw);cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='RetainedTests')
    return {x.name:ast.dump(x) for x in cls.body if isinstance(x,ast.FunctionDef) and x.name.startswith('test_')}
old,final=methods(read(initial_test)),methods(read(new[1]));assert len(old)==16 and len(final)==20
assert all(final[k]==v for k,v in old.items())
diff='work/transaction041/test-expansion.diff';assert not (ROOT/diff).exists()
(ROOT/diff).write_text(''.join(difflib.unified_diff(read(initial_test).decode().splitlines(True),read(new[1]).decode().splitlines(True),
    fromfile=initial_test,tofile=new[1])),encoding='utf-8')
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'request040_members_verified':len(rows),'accepted_candidate_files_unchanged':49,
    'source_files_unchanged':182,'B_code_source_copies_verified':231,'r40_evidence_entries_verified':len(entries),
    'pre_A50_live_records':live,'owner_source_joins':joins,'new_files':[{'path':name,'sha256':sha(read(name))} for name in new],
    'actual_command_evidence':provenance,'prior_16_test_methods_unchanged':True,'initial_final_decoder_identical':True,
    'public_scratch_read_comparison':comparison,'original_scratch_files_verified':42,'original_scratch_result_retained':True,
    'broad_original_archive_sweep':'NOT_REPEATED_PRIOR040_PROOF_RETAINED',
    'scope':'Pure supplied bytes; exact accepted producer inputs frozen separately. Read-only original040 comparison only; no writer/new scratch/I/O in decoder/actual qualification.'}
dump('work/transaction041/PRESERVATION.json',receipt)
extra=[report,index,evidence,dispatch,note,'work/persistent-registry/NEXT-START-RECONCILIATION.md',
    'work/transaction040/reconcile_r40.py','work/fixture_physical_review_reconciliation.md','evidence/e0/resumed/r40-acceptance-reconciliation.json',
    'work/transaction041/prepare_transaction041.py','work/transaction041/PRESERVATION.json',initial_code,initial_test,
    'work/transaction041/compare_retained_scratch.py',comparison,diff,'work/run_e0.py']
files=sorted(set(list(joined)+new+logs+scratch_files+extra))
dump('work/transaction041/selection041.json',{'base_request':'S1A-REQ-040 accepted r40;49 prior candidate/182 source unchanged','files':files})
print(json.dumps({'status':'PASS','request040':len(rows),'prior_code':49,'source':182,'B_copies':231,'r40_evidence':len(entries),
    'live':len(live),'source_joins':len(joins),'original_scratch_files':42,'selected':len(files),'broad_sweep':'NOT_REPEATED'}))
