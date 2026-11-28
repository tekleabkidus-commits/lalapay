"""Read-only preservation/source joins, then create new REQ035 selection; no archive rebuild."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[2]
def digest(data):return hashlib.sha256(data).hexdigest()
def read(name):return (ROOT/name).read_bytes()
def check(name,expected):
    assert digest(read(name))==expected,name
    return name
def dump(name,value):
    path=ROOT/name
    assert not path.exists(),name
    path.write_bytes((json.dumps(value,indent=2)+'\n').encode())

original=json.loads(read('evidence/documentation-1.0.1/before-sha256.json'))
original_count=0
for root,entries in original['roots'].items():
    for name,sha in entries.items():check(root+'/'+name,sha); original_count+=1
held={
 'outputs/LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b',
 'outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d',
 'outputs/LalaPay-1.0.1-Live-Handoffs-and-Validation-20260909T040010.zip':'c6c0f11d998f3f64fdc1d5cd59cd9d86ff922271823a7aff96b81f53a2a00d0a',
 'outputs/LalaPay-3.0.0-Candidate-r3-Documentation.zip':'796fbc4107d51d48add2505294234b494e97bad93b5ef215293ecea931dddc75'}
for name,sha in held.items():check(name,sha)
requests={}; prior=[]; source=[]
for req in ('033','034'):
    prefix='supervision/requests/S1A/S1A-REQ-'+req
    manifest=json.loads(read(prefix+'/files-manifest.json'))
    for row in manifest['files']:check(prefix+'/'+row['path'],row['sha256'])
    requests[req]={'files':len(manifest['files']),'manifest_sha256':digest(read(prefix+'/files-manifest.json'))}
    if req=='033':
        for row in manifest['files']:
            name=row['path']
            if name.startswith('candidate-fixture/'):check(name,row['sha256']); prior.append(name)
            if name.startswith('candidate-documentation-3.0.0-r3/'):check(name,row['sha256']); source.append(name)
assert len(prior)==34 and len(source)==182
receipt=json.loads(read('evidence/e0/resumed/r34-acceptance-reconciliation.json'))
live=[]
for name,sha in receipt['live_after_sha256'].items():
    # Exact current A37 bytes before our own A38 append.
    check(name,sha); live.append({'path':name,'bytes':len(read(name)),'sha256':sha})
owner='candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
body=read(owner).decode('utf-8'); sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M))
joins=[]
for i,section in enumerate(sections):
    if section[1] not in ('7','9.2','9.3','11','12'):continue
    content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode()
    joins.append({'section':section[1],'actual_heading':section[2],'section_utf8_bytes':len(content),'section_sha256':digest(content)})
assert len(joins)==5
new=['candidate-fixture/'+name for name in ('registry_records.py','resource_registry.py','registry_filesystem.py',
    'test_resource_registry.py','test_registry_filesystem.py','RESOURCE-REGISTRY.md')]
logs=[]
for stem in ('20260909T070149-fixture-registry-portable-tests-06909f','20260909T070918-fixture-registry-filesystem-tests-fbc852',
             '20260909T071031-fixture-registry-filesystem-final-2f7e2d','20260909T071033-fixture-registry-public-filesystem-32bf93'):
    for ext in ('.json','.log'):logs.append('evidence/e0/resumed/commands/'+stem+ext)
    assert json.loads(read(logs[-2]))['exit_code']==0
scratch=[p.relative_to(ROOT).as_posix() for p in sorted((ROOT/'evidence/registry-fs-tests/20260909T071034113248').iterdir()) if p.is_file()]
preservation={'at_utc':datetime.now(timezone.utc).isoformat(),'protected_original_files_verified':original_count,
    'held_archives':held,'frozen_requests':requests,'prior_candidate_files_unchanged':len(prior),'source_files_unchanged':len(source),
    'pre_A38_live_records':live,'owner_source_joins':joins,'new_candidate_files':[{'path':p,'sha256':digest(read(p))} for p in new],
    'actual_command_receipts':logs,'public_scratch_files_retained':scratch,
    'unrun':'Actual Linux adapter/fsync/flock/crash/permissions/ABI, watchdog, trusted-tip/multi-run reconciliation, recovery writer, operational material/process/resource/DB and full-E0 qualification.'}
dump('work/persistent-registry/PRESERVATION.json',preservation)
extra=['work/persistent-registry/PREPARATION.md','work/persistent-registry/PRESERVATION.json',
    'work/persistent-registry/prepare_checkpoint.py','work/persistent-registry/public_filesystem_exercise.py','work/run_e0.py',
    'evidence/e0/resumed/r33-acceptance-reconciliation.json','evidence/e0/resumed/r34-acceptance-reconciliation.json',
    'supervision/reviews/S1B/REVIEW-INDEX-20260909T0639.json','supervision/reviews/S1B/REVIEW-INDEX-20260909T0642.json',
    'supervision/reviews/S1B/r33/S1B-REV-033.md','supervision/reviews/S1B/r34/S1B-REV-034.md']
dump('work/persistent-registry/selection035.json',{'base_request':'S1A-REQ-033 (r33) plus accepted documentary REQ034; all34 prior candidate files unchanged',
    'files':sorted(set(prior+source+new+logs+scratch+extra))})
print(json.dumps({'status':'PASS','originals':original_count,'prior_candidate':len(prior),'source':len(source),'live':len(live),'source_joins':len(joins),'selected':len(set(prior+source+new+logs+scratch+extra))}))
