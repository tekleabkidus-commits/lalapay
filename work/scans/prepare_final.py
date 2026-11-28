"""Read-only predecessor/source checks and selective safe evidence inventory for the scans packet."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,os,subprocess
from capture import ROOT,BASE,snapshot
def read(path):return (Path('\\\\?\\'+str(path.resolve())) if os.name=='nt' else path).read_bytes()
def sha(data):return hashlib.sha256(data).hexdigest()
def put(name,value):
    path=BASE/('FINAL-'+name);assert not path.exists();path.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
old=ROOT/'supervision/requests/S1A/S1A-REQ-048';raw=read(old/'files-manifest.json')
assert sha(raw)=='865a5efc209a8c8e6722bd1b59c8ad090b2cc13b1c36cffcf45456d8a6b159e7'
manifest=json.loads(raw)
for row in manifest['files']:
    content=read(old/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
review=ROOT/'supervision/reviews/S1B/r48';seal=read(review/'REVIEW-EVIDENCE-SHA256.json')
assert sha(seal)=='b63b41871d340a96afcfe79743d8a2c65b220cf1bf7121e650a70d826de071ba'
assert sha(read(review/'S1B-REV-048.md'))=='d55d179ffbffc7dd8f404f31264942802e9f1411d3651472ee3686b59c5f67be'
sealed=json.loads(seal)['files'];assert len(sealed)==39
for row in sealed:
    content=read(review/row['path']);assert len(content)==row['bytes'] and sha(content)==row['sha256'],row['path']
index=ROOT/'supervision/reviews/S1B/REVIEW-INDEX-20260909T2143.json'
assert sha(read(index))=='38f16697c07aa954d97449c5cc4a6e1e4b1882b1d1c542563aa585583a5bfbd7'
live=json.loads(read(old/'work/tenant-write-repair/CONTINUITY.json'))['live'];assert len(live)==15
for row in live:
    content=read(ROOT/row['path']);assert len(content)==row['after_bytes'] and sha(content)==row['after_sha256']
current=snapshot();old_app={r['path']:r for r in manifest['files'] if r['path'].startswith('application/')};new_app={r['path']:r for r in current}
delta=[{'path':p,'before':old_app.get(p),'after':new_app.get(p)} for p in sorted(old_app.keys()|new_app.keys()) if old_app.get(p)!=new_app.get(p)]
assert all(r['path'].startswith(('application/tooling/security/','application/tooling/ci/')) or r['path']=='application/docs/governance/secret-contract-source-pins.json' for r in delta)
blobs={p.name:sha(read(p)) for p in (BASE/'blobs').iterdir()};assert all(k==v for k,v in blobs.items())
runs=[];preparation_failures=[]
for directory in sorted((BASE/'runs').iterdir()):
    if not (directory/'command.json').is_file():
        assert (directory/'PREPARATION-FAILURE.md').is_file()
        preparation_failures.append(directory.relative_to(ROOT).as_posix());continue
    report=json.loads(read(directory/'command.json'));content=read(directory/'inputs.json');inputs=json.loads(content)
    assert sha(content)==report['inputs_sha256'] and len(inputs)==report['input_count'] and report['inputs_unchanged']
    for row in inputs+report.get('extra_inputs',[]):
        assert row['sha256'] in blobs and (BASE/'blobs'/row['sha256']).stat().st_size==row['bytes']
    assert sha(read(directory/'command.log'))==report['log_sha256']
    runs.append({'path':directory.relative_to(ROOT).as_posix(),'exit_code':report['exit_code'],'argv':report['argv'],
                 'log_sha256':report['log_sha256'],'inputs_sha256':report['inputs_sha256'],'input_count':len(inputs),'matches_final':inputs==current})
assert len(preparation_failures)==1
catalog={r['path']:r for r in csv.DictReader((ROOT/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
sources=[]
for tail in ['security/12-SECURE-SDLC.md','security/09-SECRETS-KEY-MANAGEMENT.md','infrastructure/11-DEPLOYMENT-ROLLBACK.md','frontend/09-FRONTEND-SECURITY.md','backend/02-LARAVEL-MODULE-STRUCTURE.md','database/11-MIGRATION-STANDARDS.md']:
    relative='reference/baseline-2.1.0/docs-engineering/'+tail;path=ROOT/'implementation-playbook-1.0.1'/relative;content=read(path)
    assert sha(content)==catalog[relative]['sha256'] and read(ROOT/'documentation/docs-engineering'/tail)==content
    sources.append({'path':path.relative_to(ROOT).as_posix(),'bytes':len(content),'sha256':sha(content),'approved_inventory_and_live_source_join':True})
integrated=ROOT/'evidence/e0/scans-ci/20260910T145624-9d227ab0';report=json.loads(read(integrated/'run.json'))
assert report['status']=='BLOCKED' and not report['changed_application_inputs'] and len(report['results'])==10
for row in report['results']:
    if row.get('log'):assert sha(read(integrated/row['log']))==row['log_sha256']
    if row.get('scan_report'):assert sha(read(integrated/row['scan_report']))==row['scan_report_sha256']
documents=list((integrated/'documentation').glob('*/run.json'));assert len(documents)==1
doc=json.loads(read(documents[0]));assert doc['result']=='PASS_WITH_SKIPS'
secret=BASE/'executions/20260910T150607-secret_scan-4c58da';final_secret=json.loads(read(secret/'run.json'))
assert final_secret['status']=='BLOCKED' and not any(r['status']=='FAIL' for r in final_secret['results'])
assert {r['name'] for r in final_secret['results'] if r['status']=='BLOCKED'}=={'repository-history','diff','current-frontend-build','backend-built-artifact'}
for row in json.loads(read(secret/'secret-inputs.json'))['files']:
    assert sha(read(ROOT/row['path']))==row['sha256'],row['path']
# Preserve every safe command/report and identified install metadata, not payload/cache trees or raw synthetic token inputs.
selected=set();excluded_roots={'tool-home','composer-cache','npm-cache','node_modules','vendor','phpunit-cache','synthetic-secret-control','synthetic-git-fixture','__pycache__'}
for base in [BASE,integrated]:
    for directory,children,files in os.walk(base):
        children[:]=[n for n in children if n not in excluded_roots]
        for name in files:
            path=Path(directory)/name
            if name.endswith(('.pyc','.zip')):continue
            selected.add(path.relative_to(ROOT).as_posix())
installs=[]
for parent in [BASE/'executions/20260909T213604-dependency_audit-94566e',integrated/'scans/20260910T145643-dependency_audit-b273bb']:
    backend=parent/'install/backend';front=parent/'install/frontend'
    installed_path=backend/'vendor/composer/installed.json';installed=json.loads(read(installed_path));lock=json.loads(read(backend/'composer.lock'))
    locks={p['name']:p for p in lock['packages']+lock['packages-dev']};packages=installed['packages'];assert len(packages)==len(locks)==102
    for p in packages:
        other=locks[p['name']]
        assert all(p.get(key)==other.get(key) for key in ('version','source','dist')),p['name']
    npm_path=front/'node_modules/.package-lock.json';npm_installed=json.loads(read(npm_path));npm_lock=json.loads(read(front/'package-lock.json'))
    joined=0
    for name,p in npm_installed['packages'].items():
        if not name.startswith('node_modules/'):continue
        other=npm_lock['packages'][name]
        assert all(p.get(key)==other.get(key) for key in ('version','resolved','integrity','link')),name
        joined+=1
    for path in (installed_path,npm_path):selected.add(path.relative_to(ROOT).as_posix())
    installs.append({'execution':parent.relative_to(ROOT).as_posix(),'composer_packages_joined':len(packages),'npm_installed_lock_entries_joined':joined,
                     'limit':'Installed metadata/version/reference/integrity joins; platform-dependent optional packages may be absent. Not complete payload/file attestation.'})
put('APPLICATION-DELTA.json',{'before':len(old_app),'after':len(current),'files':delta})
put('COMMANDS.json',{'commands':runs,'preparation_failures':preparation_failures,'nonzero_commands_retained':sum(r['exit_code']!=0 for r in runs)})
put('SOURCE-IDENTITIES.json',{'source_release':'2.1.0','sources':sources})
put('INSTALL-METADATA-JOINS.json',{'status':'PASS','executions':installs})
put('EVIDENCE-SELECTION.json',{'files':sorted(selected),'excluded_directory_names':sorted(excluded_roots),'excluded_archives':'Official tool download archive stays preserved in place; executable/checksums/provenance are included.',
                            'privacy':'No actual environment files or raw scanner/diff values; synthetic token input and Git objects stay isolated in place and are reproducible from run_controls.py.'})
put('AUDIT.json',{'status':'PASS','at_utc':datetime.now(timezone.utc).isoformat(),'frozen048_verified':len(manifest['files']),'sealed_b48_entries':len(sealed),'a60_live_preconditions':len(live),
                 'application_inputs':len(current),'delta_paths':len(delta),'commands':len(runs),'run_input_blobs_before_freeze':len(blobs),'source_joins':len(sources),
                 'integrated_status':report['status'],'nested_documentary_result':doc['result'],'final_secret_status':final_secret['status'],
                 'source_partitions_passed':sum(r['name'].startswith('source-') and r['status']=='COMMAND_PASSED' for r in final_secret['results']),
                 'repository':{'branch':'main','HEAD':None,'remotes':[]},'scope':'Local checks and evidence integrity only; independent scans package review/acceptance pending.'})
print(json.dumps({'status':'PASS','app':len(current),'delta':len(delta),'commands':len(runs),'run_blobs':len(blobs),'selected_safe_files':len(selected),'installs':installs}))
