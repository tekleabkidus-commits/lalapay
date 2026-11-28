"""Verify immutable base, r35 evidence and current deltas; prepare narrow repair overlay."""
from pathlib import Path
from datetime import datetime,timezone
import difflib,hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(data):return hashlib.sha256(data).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    out=ROOT/name; assert not out.exists(),name; out.write_bytes((json.dumps(value,indent=2)+'\n').encode())
base='supervision/requests/S1A/S1A-REQ-035'
check(base+'/files-manifest.json','ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d')
manifest=json.loads(read(base+'/files-manifest.json'))
changed=['candidate-fixture/'+name for name in ('registry_records.py','registry_filesystem.py','test_resource_registry.py','test_registry_filesystem.py','RESOURCE-REGISTRY.md')]
unchanged=[]; source=[]; deltas=[]
for row in manifest['files']:
    name=row['path']; check(base+'/'+name,row['sha256'])
    if name in changed:
        assert sha(read(name))!=row['sha256']; deltas.append({'path':name,'before_sha256':row['sha256'],'after_sha256':sha(read(name))})
    elif name.startswith('candidate-fixture/'):check(name,row['sha256']); unchanged.append(name)
    elif name.startswith('candidate-documentation-3.0.0-r3/'):check(name,row['sha256']); source.append(name)
assert len(unchanged)==35 and len(source)==182 and len(deltas)==5
original=json.loads(read('evidence/documentation-1.0.1/before-sha256.json')); count=0
for root,items in original['roots'].items():
    for name,expected in items.items():check(root+'/'+name,expected); count+=1
held=json.loads(read('work/persistent-registry/PRESERVATION.json'))['held_archives']
for name,expected in held.items():check(name,expected)
report='supervision/reviews/S1B/r35/S1B-REV-035.md'
index='supervision/reviews/S1B/REVIEW-INDEX-20260909T0724.json'
evidence='supervision/reviews/S1B/r35/REVIEW-EVIDENCE-SHA256.json'
check(report,'a5638fd1ca497435680bbe4ebd0779386e5b7cc6f669dacd0d7a7fe27e17d10a')
check(index,'4c54b94bc9e84f931fc7a012c7756e2c638fafc6cdd91ae3648e6553262c20ea')
check(evidence,'16418c97024564016adda0e7e1136099e6fa0740acf5cf89305f84dd28b32cfd')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r35/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/registry-followon-preparation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
patch=''.join(''.join(difflib.unified_diff(read(base+'/'+name).decode().splitlines(True),read(name).decode().splitlines(True),fromfile='REQ035/'+name,tofile='REQ036/'+name)) for name in changed)
out=ROOT/'work/persistent-registry/repair036.diff'; assert not out.exists(); out.write_bytes(patch.encode())
logs=[]
for stem in ('20260909T072130-fixture-registry-key-repair-before-62575d','20260909T072133-fixture-registry-storage-repair-before-c99784',
             '20260909T072156-fixture-registry-fifo-repair-before-901587','20260909T072254-fixture-registry-key-repair-final-403406',
             '20260909T072254-fixture-registry-storage-repair-final-d35031','20260909T072514-fixture-registry-storage-repair-controls-e80664'):
    logs += ['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')]
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'base267_verified':len(manifest['files']),'changed':deltas,
    'unchanged_candidate_files':len(unchanged),'unchanged_source_files':len(source),'protected_originals_verified':count,
    'held_archive_hashes':held,'r35_report_sha256':sha(read(report)),'r35_index_sha256':sha(read(index)),
    'r35_evidence_entries_verified':len(entries),'pre_A40_live_records':live,'failed_and_final_command_evidence':logs,
    'findings':'S1B-REG-035-F01/F02/F03 REPAIRED_PENDING_INDEPENDENT_RETEST','actual_linux_or_operational_activity':'NOT_RUN'}
dump('work/persistent-registry/REPAIR036-PRESERVATION.json',receipt)
extra=[report,index,evidence,'work/persistent-registry/prepare_repair036.py','work/persistent-registry/repair036.diff',
    'work/persistent-registry/REPAIR036-PRESERVATION.json','work/persistent-registry/NEXT-START-RECONCILIATION.md',
    'evidence/e0/resumed/registry-followon-preparation.json','work/fixture_registry_followon_preparation.md']
dump('work/persistent-registry/selection036.json',{'base_request':'S1A-REQ-035 immutable267-file base; apply only this5-file candidate repair overlay; retain all history',
    'files':changed+logs+extra})
print(json.dumps({'status':'PASS','base':len(manifest['files']),'changed':len(deltas),'unchanged_code':len(unchanged),'source':len(source),
    'originals':count,'r35_evidence':len(entries),'live':len(live)}))
