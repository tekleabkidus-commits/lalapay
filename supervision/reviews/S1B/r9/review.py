"""Independent immutable REQ-009 review execution; B copy and B caches only."""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,xml.etree.ElementTree as ET
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];SRC=ROOT/'supervision/requests/S1A/S1A-REQ-009';APP=OUT/'application'
MANIFEST='d37b50773cfd5777e8947bcb558a7fe8e18fa01de53f21cc431f72d5d32f69e1'
PHP=Path(r'C:\Users\Kidus\AppData\Local\Microsoft\WinGet\Packages\PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe\php.exe');COMPOSER=PHP.parent/'composer'
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(name,obj): (OUT/name).write_text(json.dumps(obj,indent=2),encoding='utf-8')
assert not APP.exists();raw=(SRC/'files-manifest.json').read_bytes();assert sha(raw)==MANIFEST
m=json.loads(raw);seen=set();copied=[]
for row in m['files']:
    rel=row['path'];p=(SRC/rel).resolve();pure=PurePosixPath(rel)
    assert not pure.is_absolute() and '..' not in pure.parts and ':' not in rel and '\\' not in rel and rel not in seen and p.is_relative_to(SRC.resolve())
    b=p.read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256'];seen.add(rel)
    if rel.startswith('application/'):
        d=OUT/rel;d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(b);copied.append(row)
assert len(seen)==877
old={r['path']:r['sha256'] for r in json.loads((ROOT/'supervision/requests/S1A/S1A-REQ-008/files-manifest.json').read_text(encoding='utf-8'))['files']}
write('input-audit.json',{'manifest_sha256':MANIFEST,'verified_files':877,'copied_files':copied,'application_delta':[r['path'] for r in copied if old.get(r['path'])!=r['sha256']]})
VENDOR=OUT.parent/'r8/application/vendor';assert sha((APP/'composer.lock').read_bytes())==sha((VENDOR.parent/'composer.lock').read_bytes())
shutil.copytree(VENDOR,APP/'vendor');vendor=[]
for p in VENDOR.rglob('*'):
    if p.is_file():
        d=APP/'vendor'/p.relative_to(VENDOR);assert sha(p.read_bytes())==sha(d.read_bytes());vendor.append({'path':p.relative_to(VENDOR).as_posix(),'sha256':sha(p.read_bytes())})
write('vendor-copy-hashes.json',vendor)
for d in ['temp','composer-home','composer-cache','xdg-cache','xdg-config','logs']:(OUT/d).mkdir()
env={k:v for k,v in os.environ.items() if not k.startswith(('APP_','DB_','REDIS_','AWS_','MAIL_','LOG_','CACHE_','SESSION_','QUEUE_'))}
env.update({'TEMP':str(OUT/'temp'),'TMP':str(OUT/'temp'),'TMPDIR':str(OUT/'temp'),'COMPOSER_HOME':str(OUT/'composer-home'),'COMPOSER_CACHE_DIR':str(OUT/'composer-cache'),'COMPOSER_DISABLE_NETWORK':'1','XDG_CACHE_HOME':str(OUT/'xdg-cache'),'XDG_CONFIG_HOME':str(OUT/'xdg-config'),'APP_ENV':'ci','APP_DEBUG':'false'})
commands=[]
def run(name,args):
    argv=[str(PHP),'-d','sys_temp_dir='+str(OUT/'temp'),*map(str,args)];start=datetime.now(timezone.utc).isoformat()
    p=subprocess.run(argv,cwd=APP,env=env,capture_output=True,timeout=120)
    for suffix,b in [('stdout',p.stdout),('stderr',p.stderr)]:(OUT/'logs'/f'{name}.{suffix}.bin').write_bytes(b)
    commands.append({'name':name,'argv':argv,'cwd':str(APP),'start':start,'end':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)})
    write('commands.json',commands);print(json.dumps({'name':name,'exit_code':p.returncode,'tail':(p.stdout+p.stderr).decode('utf-8',errors='replace')[-650:]}),flush=True);return p
assert run('autoload',[COMPOSER,'dump-autoload','--no-scripts','--no-plugins','--strict-psr','--optimize']).returncode==0
lock=json.loads((APP/'composer.lock').read_text(encoding='utf-8'));installed=json.loads((APP/'vendor/composer/installed.json').read_text(encoding='utf-8'))
ident=lambda ps:{p['name']:[p['version'],p.get('source',{}).get('reference'),p.get('dist',{}).get('reference')] for p in ps}
assert ident(lock['packages']+lock['packages-dev'])==ident(installed['packages'])
write('dependencies.json',{'packages':ident(installed['packages']),'vendor_files_copied':len(vendor),'tools':{str(p):sha(p.read_bytes()) for p in [PHP,COMPOSER]},'lock_sha256':sha((APP/'composer.lock').read_bytes())})
run('final-full-suite',['vendor/phpunit/phpunit/phpunit','--do-not-cache-result','--log-junit',OUT/'phpunit.xml'])
run('final-phpstan',['vendor/phpstan/phpstan/phpstan','analyse','--memory-limit=1G','--no-progress'])
run('final-architecture',['tools/architecture/check.php','.']);run('final-standards',['tools/standards/check.php','.'])
for label,script in [('secret-class-casing','probe_case.php'),('encrypter-independent','probe_encrypter.php')]:
    p=run(label,[OUT/script]);write(label+'.json',json.loads(p.stdout))
pins=json.loads((APP/'docs/governance/secret-contract-source-pins.json').read_text(encoding='utf-8'));sources=[]
for rel,h in pins['sources'].items():
    p=ROOT/'documentation/docs-engineering'/rel;q=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering'/rel
    assert sha(p.read_bytes())==sha(q.read_bytes())==h;sources.append({'source':rel,'sha256':h,'frozen_live_match':True})
write('source-audit.json',sources)
junit=ET.parse(OUT/'phpunit.xml').getroot().find('testsuite').attrib
stability={'copied_originals_unchanged':all(sha((OUT/r['path']).read_bytes())==r['sha256'] for r in copied),'snapshot_unchanged':all(sha((SRC/r['path']).read_bytes())==r['sha256'] for r in m['files'])}
write('results.json',{'junit':junit,'stability':stability,'all_app_checks_pass':all(c['exit_code']==0 for c in commands if c['name']!='secret-class-casing'),'secret_class_casing_exit':next(c['exit_code'] for c in commands if c['name']=='secret-class-casing')})
print(json.dumps({'junit':junit,'stability':stability}),flush=True)
