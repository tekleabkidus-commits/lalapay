"""Preserve accepted baselines; freeze only explicit catalog/source/evidence selection."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
def read(name):return (ROOT/name).read_bytes()
def sha(data):return hashlib.sha256(data).hexdigest()
def check(name,expected):assert sha(read(name))==expected,name
def dump(name,value):
    out=ROOT/name;assert not out.exists(),name;out.write_bytes((json.dumps(value,indent=2)+'\n').encode())
joined={};counts={}
for number,expected in [('035','ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d'),
                        ('036','a9ed1f4a964834c16f4455979b915f108acde3833b2848ee011d9b4822658bb1')]:
    base='supervision/requests/S1A/S1A-REQ-'+number
    check(base+'/files-manifest.json',expected)
    rows=json.loads(read(base+'/files-manifest.json'))['files'];counts[number]=len(rows)
    for row in rows:
        name=row['path'];check(base+'/'+name,row['sha256'])
        if name.startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/')):joined[name]=row['sha256']
for name,expected in joined.items():check(name,expected);check('supervision/reviews/S1B/r36/'+name,expected)
assert len(joined)==222
original=json.loads(read('evidence/documentation-1.0.1/before-sha256.json'));original_count=0
for root,items in original['roots'].items():
    for name,expected in items.items():check(root+'/'+name,expected);original_count+=1
held=json.loads(read('work/persistent-registry/PRESERVATION.json'))['held_archives']
for name,expected in held.items():check(name,expected)
report='supervision/reviews/S1B/r36/S1B-REV-036.md';index='supervision/reviews/S1B/REVIEW-INDEX-20260909T0738.json'
evidence='supervision/reviews/S1B/r36/REVIEW-EVIDENCE-SHA256.json'
check(report,'0b7d50864a4fb98c29f8d62b4184d58af711695a7734583234dd89337eeb659d')
check(index,'bc099ac44ee076e71f7a0974727191365973e119c77cb9f5a466a547610c8ce9')
check(evidence,'31542709fcde34a59e308f0ce5ec0e9ebace49fb7499b273b4a549272b63d6ff')
entries=json.loads(read(evidence))['files']
for row in entries:check('supervision/reviews/S1B/r36/'+row['path'],row['sha256'])
live=json.loads(read('evidence/e0/resumed/r36-acceptance-reconciliation.json'))['live']
for row in live:check(row['path'],row['after_sha256'])
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode('utf-8');sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','11','12'):continue
    content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(content),'body_sha256':sha(content)})
assert len(joins)==4
new=['candidate-fixture/'+name for name in ('catalog_reconciliation.py','test_catalog_reconciliation.py','CATALOG-RECONCILIATION.md')]
logs=[]
for stem in ('20260909T080256-fixture-catalog-reconciliation-tests-563a09','20260909T080413-fixture-catalog-reconciliation-final-6496a0'):
    logs+=['evidence/e0/resumed/commands/'+stem+ext for ext in ('.json','.log')]
    assert json.loads(read(logs[-2]))['exit_code']==0
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'frozen_base_overlay_members':counts,'accepted_candidate_files_unchanged':40,
    'source_files_unchanged':182,'B_code_source_copies_verified':222,'protected_original_files_verified':original_count,
    'held_archives':held,'r36_evidence_entries_verified':len(entries),'pre_A42_live_records':live,'owner_source_joins':joins,
    'new_files':[{'path':name,'sha256':sha(read(name))} for name in new],'actual_command_evidence':logs,
    'scope':'Pure supplied metadata contract; no actual catalog/registry/writer/watchdog/identity/absence/trusted tip or source/run authority.'}
dump('work/persistent-registry/CATALOG037-PRESERVATION.json',receipt)
extra=[report,index,evidence,'work/persistent-registry/prepare_catalog037.py','work/persistent-registry/CATALOG037-PRESERVATION.json',
    'work/persistent-registry/NEXT-START-RECONCILIATION.md','work/persistent-registry/reconcile_r36.py',
    'work/fixture_registry_review_reconciliation.md','evidence/e0/resumed/r36-acceptance-reconciliation.json','work/run_e0.py']
files=sorted(set(list(joined)+new+logs+extra))
dump('work/persistent-registry/selection037.json',{'base_request':'S1A-REQ-035+036 accepted r36; all40 prior candidate files and182 source unchanged','files':files})
print(json.dumps({'status':'PASS','base_overlay':counts,'prior_code':40,'source':182,'B_copies':222,'r36_evidence':len(entries),
    'originals':original_count,'live':len(live),'source_joins':len(joins),'selected':len(files)}))
