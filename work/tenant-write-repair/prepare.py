"""Scoped repair source/evidence preservation audit, before the new live append."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,os
from capture import ROOT, BASE, snapshot
def read(p): return (Path('\\\\?\\'+str(p.resolve())) if os.name=='nt' else p).read_bytes()
def sha(b): return hashlib.sha256(b).hexdigest()
def output(name,value):
    p=BASE/name; assert not p.exists();p.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
old=ROOT/'supervision/requests/S1A/S1A-REQ-047'
manifest_bytes=read(old/'files-manifest.json')
assert sha(manifest_bytes)=='2fdfa12b0a02c81b0c530ca49d070e95b569821a1ba5d7c29a64a1ce8bce1eae'
manifest=json.loads(manifest_bytes)
for row in manifest['files']:
    content=read(old/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
review=ROOT/'supervision/reviews/S1B/r47'
seal=read(review/'REVIEW-EVIDENCE-SHA256.json')
assert sha(seal)=='ed565714f09dcfba83eb585f906a4e5ac1453bc874be8e9c32be545becd9f9d2'
assert sha(read(review/'S1B-REV-047.md'))=='b75edb65e8dc1c6be2907268ab7524cdbb2a6100099833fbf17711f9ffcfd472'
sealed=json.loads(seal)['files'];assert len(sealed)==85
for row in sealed:
    content=read(review/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
assert read(review/'probes/TenantWriteIndependentTest.php')==read(BASE/'probes/TenantWriteIndependentTest.php')
before=json.loads(read(BASE/'tenant-write-results-before.json'));after=json.loads(read(BASE/'tenant-write-results.json'))
assert before['pdo_calls']==after['pdo_calls']==0 and len(before['cases'])==len(after['cases'])==5
assert all(not r['rejected'] and r['pretend_queries'] for r in before['cases'].values())
assert all(r['rejected'] and not r['pretend_queries'] for r in after['cases'].values())
current=snapshot();old_app={r['path']:r for r in manifest['files'] if r['path'].startswith('application/')}
new_app={r['path']:r for r in current}
delta=[{'path':p,'before':old_app.get(p),'after':new_app.get(p)} for p in sorted(old_app.keys()|new_app.keys()) if old_app.get(p)!=new_app.get(p)]
expected={'application/app/Kernel/Tenancy/BelongsToTenant.php','application/app/Kernel/Tenancy/TenantQueryBuilder.php',
 'application/app/Kernel/Tenancy/UnsupportedTenantMutationException.php','application/tests/Feature/TenantMutationBoundaryTest.php',
 'application/tests/Support/Foundation/README.md'}
assert {r['path'] for r in delta}==expected and len(current)==815
blobs={p.name:sha(read(p)) for p in (BASE/'blobs').iterdir()};assert all(k==v for k,v in blobs.items())
runs=[]
for directory in sorted((BASE/'runs').iterdir()):
    report=json.loads(read(directory/'command.json'));content=read(directory/'inputs.json')
    assert sha(content)==report['inputs_sha256'];inputs=json.loads(content)
    assert len(inputs)==report['input_count'] and report['inputs_unchanged']
    for row in inputs+report.get('extra_inputs',[]):
        assert row['sha256'] in blobs and (BASE/'blobs'/row['sha256']).stat().st_size==row['bytes']
    assert sha(read(directory/'command.log'))==report['log_sha256']
    runs.append({'path':directory.relative_to(ROOT).as_posix(),'exit_code':report['exit_code'],
        'log_sha256':report['log_sha256'],'input_count':len(inputs),'matches_final':inputs==current,'argv':report['argv']})
assert len(runs)==10 and sum(r['exit_code']!=0 for r in runs)==3
assert all(r['exit_code']==0 and r['matches_final'] for r in runs if '/20260909T2120' in r['path'])
live=json.loads(read(old/'work/dbp/CONTINUITY.json'))['live']
for row in live:
    content=read(ROOT/row['path']);assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256']
catalog={r['path']:r for r in csv.DictReader((ROOT/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
sources=[]
for tail in ['backend/07-TENANT-CONTEXT.md','backend/02-LARAVEL-MODULE-STRUCTURE.md','api/09-ERROR-CATALOG.md']:
    relative='reference/baseline-2.1.0/docs-engineering/'+tail
    path=ROOT/'implementation-playbook-1.0.1'/relative;content=read(path);assert sha(content)==catalog[relative]['sha256']
    copy=BASE/'sources'/Path(tail).name;copy.parent.mkdir(exist_ok=True);assert not copy.exists();copy.write_bytes(content)
    sources.append({'path':path.relative_to(ROOT).as_posix(),'bytes':len(content),'sha256':sha(content),'copy':copy.relative_to(ROOT).as_posix(),'approved_inventory_join':True})
framework=[]
for tail in ['Eloquent/Model.php','Eloquent/Builder.php','Query/Builder.php']:
    path=ROOT/'application/vendor/laravel/framework/src/Illuminate/Database'/tail;content=read(path)
    copy=BASE/'framework'/tail;copy.parent.mkdir(parents=True,exist_ok=True);assert not copy.exists();copy.write_bytes(content)
    framework.append({'path':path.relative_to(ROOT).as_posix(),'bytes':len(content),'sha256':sha(content),'copy':copy.relative_to(ROOT).as_posix()})
output('APPLICATION-DELTA.json',{'before':812,'after':815,'files':delta})
output('COMMANDS.json',{'commands':runs,'failed_commands_retained':3})
output('SOURCE-IDENTITIES.json',{'sources':sources,'actual_framework_inputs':framework,'scope':'Actual governing clauses and Laravel ordinary mutation entry points reviewed; no source mutation or full dependency/runtime certification'})
output('AUDIT.json',{'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','scope':'Author preappend preservation audit; DBP047-F01 independent closure pending',
 'frozen047_verified':len(manifest['files']),'sealed_b47_entries':len(sealed),'a59_live_preconditions':len(live),
 'application_inputs':len(current),'delta_paths':len(delta),'commands':len(runs),'run_input_blobs_before_freeze':len(blobs),
 'freeze_will_add_15_predecessor_handoff_blobs':True,'source_joins':len(sources),'framework_inputs':len(framework)})
print(json.dumps({'status':'PASS','frozen047':len(manifest['files']),'b47':len(sealed),'live':len(live),'app':len(current),'delta':len(delta),'runs':len(runs),'run_blobs':len(blobs)}))
