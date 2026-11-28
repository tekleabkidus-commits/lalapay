"""Verify exact sealed review/base, then prepare a three-file catalog repair overlay."""
from pathlib import Path
from datetime import datetime,timezone
import difflib,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[2]
index,expected_index,expected_report=sys.argv[1:]
def read(name):return (ROOT/name).read_bytes()
def sha(data):return hashlib.sha256(data).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    out=ROOT/name;assert not out.exists(),name;out.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-037'
check(base+'/files-manifest.json','c59dd8f7855ef45ad981425e471e58c073a41a14e9c93114f0e78b51f142f342')
rows=json.loads(read(base+'/files-manifest.json'))['files']
changed=['candidate-fixture/'+x for x in ('catalog_reconciliation.py','test_catalog_reconciliation.py','CATALOG-RECONCILIATION.md')]
unchanged=[];source=[];deltas=[];copied=0
for row in rows:
    name=row['path'];check(base+'/'+name,row['sha256'])
    if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):
        check('supervision/reviews/S1B/r37/'+name,row['sha256']);copied+=1
    if name in changed:
        assert sha(read(name))!=row['sha256'];deltas.append({'path':name,'before_sha256':row['sha256'],'after_sha256':sha(read(name))})
    elif name.startswith('candidate-fixture/'):check(name,row['sha256']);unchanged.append(name)
    elif name.startswith('candidate-documentation-3.0.0-r3/'):check(name,row['sha256']);source.append(name)
assert len(unchanged)==40 and len(source)==182 and copied==225 and len(deltas)==3
original=json.loads(read('evidence/documentation-1.0.1/before-sha256.json'));n=0
for root,items in original['roots'].items():
    for name,value in items.items():check(root+'/'+name,value);n+=1
held=json.loads(read('work/persistent-registry/PRESERVATION.json'))['held_archives']
for name,value in held.items():check(name,value)
report='supervision/reviews/S1B/r37/S1B-REV-037.md';check(report,expected_report);check(index,expected_index)
idx=json.loads(read(index))
for row in idx['reports_and_evidence']:check('supervision/reviews/S1B/'+row['path'],row['sha256'])
evidence='supervision/reviews/S1B/r37/REVIEW-EVIDENCE-SHA256.json'
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r37/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/catalog-followon-preparation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
logs=[]
for stem,expected_exit in [('20260909T081455-fixture-catalog-copy-repair-before-f7cf37',1),
    ('20260909T081530-fixture-catalog-copy-repair-before-controls-557ffd',1),('20260909T081532-fixture-catalog-copy-repair-final-762e3f',0)]:
    logs+=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')]
    assert json.loads(read(logs[-2]))['exit_code']==expected_exit
patch=''.join(''.join(difflib.unified_diff(read(base+'/'+name).decode().splitlines(True),read(name).decode().splitlines(True),fromfile='REQ037/'+name,tofile='REQ038/'+name)) for name in changed)
diff='work/persistent-registry/catalog-repair038.diff';out=ROOT/diff;assert not out.exists();out.write_bytes(patch.encode())
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'base_members_verified':len(rows),'changed':deltas,
    'unchanged_candidate_files':len(unchanged),'unchanged_source_files':len(source),'B_original_code_source_copies_verified':copied,
    'protected_original_files_verified':n,'held_archive_hashes':held,'r37_report_sha256':expected_report,'r37_index':index,
    'r37_index_sha256':expected_index,'r37_evidence_entries_verified':len(entries),'pre_A44_live_records':live,
    'actual_failed_before_final_command_evidence':logs,'initial_test_tally_snapshot':'work/persistent-registry/copy038-initial-before-test.py',
    'scope':'Sparse-copy preflight repair; independent closure pending, no operational/source/qualified change'}
dump('work/persistent-registry/CATALOG038-PRESERVATION.json',receipt)
extra=[report,index,evidence,diff,'work/persistent-registry/prepare_catalog_repair038.py','work/persistent-registry/CATALOG038-PRESERVATION.json',
    'work/persistent-registry/copy038-initial-before-test.py','work/persistent-registry/TRANSACTION-AND-RECOVERY-RESPONSIBILITIES.md',
    'work/fixture_catalog_followon_preparation.md','evidence/e0/resumed/catalog-followon-preparation.json']
dump('work/persistent-registry/selection038.json',{'base_request':'S1A-REQ-037 immutable257-file base; narrow3-file repair overlay only; preserve original findings and history',
    'files':changed+logs+extra})
print(json.dumps({'status':'PASS','base':len(rows),'changed':len(deltas),'unchanged_code':len(unchanged),'source':len(source),
    'B_copies':copied,'originals':n,'r37_evidence':len(entries),'live':len(live)}))
