"""Narrow REQ-010 overlay retest; reconstruct only in B-owned paths."""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone
import hashlib,json,shutil,os,subprocess,difflib,xml.etree.ElementTree as ET
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];BASE=ROOT/'supervision/requests/S1A/S1A-REQ-009';FIX=ROOT/'supervision/requests/S1A/S1A-REQ-010';APP=OUT/'application'
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(n,obj):(OUT/n).write_text(json.dumps(obj,indent=2),encoding='utf-8')
assert not APP.exists();raw=(FIX/'files-manifest.json').read_bytes();assert sha(raw)=='58aef833c9740bc7ffebb71e52dd3b6fad642c5109a049c512ef98bdf736fd96'
fix=json.loads(raw);assert len(fix['files'])==11
base_raw=(BASE/'files-manifest.json').read_bytes();assert sha(base_raw)==fix['baseline_manifest_sha256']=='d37b50773cfd5777e8947bcb558a7fe8e18fa01de53f21cc431f72d5d32f69e1'
base=json.loads(base_raw);expected={};seen=set();diffs=[]
for row in base['files']:
    if row['path'].startswith('application/'):
        b=(BASE/row['path']).read_bytes();assert sha(b)==row['sha256'] and len(b)==row['bytes'];d=OUT/row['path'];d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(b);expected[row['path']]=row['sha256']
for row in fix['files']:
    rel=row['path'];pure=PurePosixPath(rel);p=(FIX/rel).resolve();assert rel not in seen and not pure.is_absolute() and '..' not in pure.parts and ':' not in rel and '\\' not in rel and p.is_relative_to(FIX.resolve());seen.add(rel)
    b=p.read_bytes();assert sha(b)==row['sha256'] and len(b)==row['bytes']
    if rel.startswith('application/'):
        prior=(BASE/rel).read_bytes()
        if rel.removeprefix('application/') in fix['application_changed_files']:
            diffs.append(''.join(difflib.unified_diff(prior.decode('utf-8').splitlines(True),b.decode('utf-8').splitlines(True),fromfile='REQ009/'+rel,tofile='REQ010/'+rel)))
        else:assert prior==b
        (OUT/rel).write_bytes(b);expected[rel]=row['sha256']
assert len(diffs)==2
(OUT/'diff.txt').write_text('\n'.join(diffs),encoding='utf-8')
write('input-audit.json',{'manifest_sha256':sha(raw),'base_manifest_sha256':sha(base_raw),'verified_overlay_files':fix['files'],'reconstructed_app_files':len(expected),'expected_originals':expected})
vendor=OUT.parent/'r9/application/vendor';assert (APP/'composer.lock').read_bytes()==(vendor.parent/'composer.lock').read_bytes();shutil.copytree(vendor,APP/'vendor')
vendor_rows=[]
for p in vendor.rglob('*'):
    if p.is_file():
        h=sha(p.read_bytes());assert h==sha((APP/'vendor'/p.relative_to(vendor)).read_bytes());vendor_rows.append({'path':p.relative_to(vendor).as_posix(),'sha256':h})
write('vendor-copy-hashes.json',vendor_rows)
for name in ['temp','logs','composer-home','composer-cache']:(OUT/name).mkdir()
shutil.copyfile(OUT.parent/'r9/probe_case.php',OUT/'probe_case.php')
PHP=Path(r'C:\Users\Kidus\AppData\Local\Microsoft\WinGet\Packages\PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe\php.exe');COMPOSER=PHP.parent/'composer'
env={k:v for k,v in os.environ.items() if not k.startswith(('APP_','DB_','REDIS_','AWS_','MAIL_','LOG_','CACHE_','SESSION_','QUEUE_'))};env.update({'TEMP':str(OUT/'temp'),'TMP':str(OUT/'temp'),'TMPDIR':str(OUT/'temp'),'COMPOSER_HOME':str(OUT/'composer-home'),'COMPOSER_CACHE_DIR':str(OUT/'composer-cache'),'COMPOSER_DISABLE_NETWORK':'1','APP_ENV':'ci','APP_DEBUG':'false'})
commands=[]
def run(name,args):
    argv=[str(PHP),'-d','sys_temp_dir='+str(OUT/'temp'),*map(str,args)];start=datetime.now(timezone.utc).isoformat();p=subprocess.run(argv,cwd=APP,env=env,capture_output=True,timeout=120)
    for suffix,b in [('stdout',p.stdout),('stderr',p.stderr)]:(OUT/'logs'/f'{name}.{suffix}.bin').write_bytes(b)
    commands.append({'name':name,'argv':argv,'cwd':str(APP),'start':start,'end':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)});write('commands.json',commands)
    print(json.dumps({'name':name,'exit_code':p.returncode,'tail':(p.stdout+p.stderr).decode('utf-8',errors='replace')[-450:]}),flush=True);return p
assert run('autoload',[COMPOSER,'dump-autoload','--no-scripts','--no-plugins','--strict-psr','--optimize']).returncode==0
run('architecture-suite',['vendor/phpunit/phpunit/phpunit','tests/Architecture','--do-not-cache-result','--log-junit',OUT/'phpunit.xml'])
probe=run('exact-casing-repros',[OUT/'probe_case.php']);write('exact-casing-results.json',json.loads(probe.stdout))
run('architecture-production',['tools/architecture/check.php','.'])
stability={'reconstructed_app_originals_unchanged':all(sha((OUT/p).read_bytes())==h for p,h in expected.items()),'overlay_snapshot_unchanged':all(sha((FIX/r['path']).read_bytes())==r['sha256'] for r in fix['files']),'base_snapshot_unchanged':all(sha((BASE/r['path']).read_bytes())==r['sha256'] for r in base['files'])}
junit=ET.parse(OUT/'phpunit.xml').getroot().find('testsuite').attrib
write('results.json',{'junit':junit,'stability':stability,'commands_pass':all(c['exit_code']==0 for c in commands),'original_probe_matches':(OUT/'probe_case.php').read_bytes()==(OUT.parent/'r9/probe_case.php').read_bytes(),'encryption_and_full_suite':'NOT_RERUN_UNCHANGED_SCOPE'})
print(json.dumps({'junit':junit,'stability':stability}),flush=True)
