"""Five repair retest from manifest files; clean private offline install, no manual app dirs."""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,xml.etree.ElementTree as ET
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];SNAP=ROOT/'supervision/requests/S1A/S1A-REQ-008';APP=OUT/'application'
HASH='8a6e760c070b29f80b07f48f7c26897dbcd99526d9075eac7febdbe6a4fa6092'
PHP=Path(r'C:\Users\Kidus\AppData\Local\Microsoft\WinGet\Packages\PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe\php.exe');COMPOSER=PHP.parent/'composer'
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(name,obj): (OUT/name).write_text(json.dumps(obj,indent=2),encoding='utf-8')
assert not APP.exists()
assert sha((SNAP/'files-manifest.json').read_bytes())==HASH
m=json.loads((SNAP/'files-manifest.json').read_text(encoding='utf-8'));seen=set();copied=[]
for row in m['files']:
    rel=row['path'];pure=PurePosixPath(rel);p=(SNAP/rel).resolve()
    assert not pure.is_absolute() and '..' not in pure.parts and ':' not in rel and '\\' not in rel
    assert rel not in seen and p.is_relative_to(SNAP.resolve());seen.add(rel)
    b=p.read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256'],rel
    if rel.startswith('application/'):
        dest=OUT/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b);copied.append(row)
assert len(seen)==846
old=json.loads((ROOT/'supervision/requests/S1A/S1A-REQ-006/files-manifest.json').read_text(encoding='utf-8'));old={r['path']:r['sha256'] for r in old['files']}
write('input-audit.json',{'manifest_sha256':HASH,'verified_files':846,'copied_files':copied,'application_delta_from006':[r['path'] for r in copied if old.get(r['path'])!=r['sha256']],'initial_required_dirs':{p:(APP/p).is_dir() for p in ['bootstrap/cache','tests/Unit']}})
assert (APP/'bootstrap/cache/.gitkeep').is_file() and (APP/'tests/Unit/.gitkeep').is_file()
for name in ['temp','composer-home','composer-cache','xdg-cache','xdg-config','logs']:(OUT/name).mkdir()
cache_source=OUT.parent/'req-003/e002-runtime/composer-cache/files';cache_rows=[]
for p in cache_source.rglob('*.zip'):
    assert not p.is_symlink();dest=OUT/'composer-cache/files'/p.relative_to(cache_source);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
    cache_rows.append({'source':str(p),'sha256':sha(p.read_bytes()),'copy_matches':p.read_bytes()==dest.read_bytes()})
assert all(r['copy_matches'] for r in cache_rows);write('dependency-cache-inputs.json',cache_rows)
env={k:v for k,v in os.environ.items() if not k.startswith(('APP_','DB_','REDIS_','AWS_','MAIL_','LOG_','CACHE_','SESSION_','QUEUE_'))}
env.update({'TEMP':str(OUT/'temp'),'TMP':str(OUT/'temp'),'TMPDIR':str(OUT/'temp'),'COMPOSER_HOME':str(OUT/'composer-home'),'COMPOSER_CACHE_DIR':str(OUT/'composer-cache'),'COMPOSER_DISABLE_NETWORK':'1','XDG_CACHE_HOME':str(OUT/'xdg-cache'),'XDG_CONFIG_HOME':str(OUT/'xdg-config'),'APP_ENV':'ci','APP_DEBUG':'false'})
commands=[]
def run(name,args,more=None):
    argv=[str(PHP),'-d','sys_temp_dir='+str(OUT/'temp'),*map(str,args)];start=datetime.now(timezone.utc).isoformat()
    p=subprocess.run(argv,cwd=APP,env={**env,**(more or {})},capture_output=True,timeout=120)
    for suffix,b in [('stdout',p.stdout),('stderr',p.stderr)]: (OUT/'logs'/f'{name}.{suffix}.bin').write_bytes(b)
    commands.append({'name':name,'argv':argv,'cwd':str(APP),'start':start,'end':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr),'synthetic_environment_keys':list(more or {})})
    write('commands.json',commands);print(json.dumps({'name':name,'exit_code':p.returncode,'tail':(p.stdout+p.stderr).decode('utf-8',errors='replace')[-550:]}),flush=True);return p
assert run('clean-composer-install',[COMPOSER,'install','--no-scripts','--no-plugins','--prefer-dist','--no-interaction','--no-progress']).returncode==0
assert run('strict-composer-validate',[COMPOSER,'validate','--strict']).returncode==0
assert run('strict-autoload',[COMPOSER,'dump-autoload','--no-scripts','--no-plugins','--strict-psr','--optimize']).returncode==0
lock=json.loads((APP/'composer.lock').read_text(encoding='utf-8'));installed=json.loads((APP/'vendor/composer/installed.json').read_text(encoding='utf-8'))
ident=lambda ps:{p['name']:[p['version'],p.get('source',{}).get('reference'),p.get('dist',{}).get('reference')] for p in ps}
assert ident(lock['packages']+lock['packages-dev'])==ident(installed['packages'])
write('installed-dependencies.json',{'lock_sha256':sha((APP/'composer.lock').read_bytes()),'packages':ident(installed['packages']),'executables':{str(p):sha(p.read_bytes()) for p in [PHP,COMPOSER]}})
for p in (APP/'vendor/composer').glob('autoload*.php'):
    s=p.read_text(encoding='utf-8');assert str(ROOT/'application').replace('\\','/') not in s and str(ROOT/'application').replace('\\','\\\\') not in s
run('clean-route-list',['artisan','route:list','--json'])
run('phpunit-all',['vendor/phpunit/phpunit/phpunit','--do-not-cache-result','--log-junit',OUT/'phpunit.xml'])
run('phpstan',['vendor/phpstan/phpstan/phpstan','analyse','--memory-limit=1G','--no-progress'])
run('architecture',['tools/architecture/check.php','.']);run('standards',['tools/standards/check.php','.'])
probe=run('original-thirteen-probes',[OUT/'probe_original.php']);write('original-thirteen-results.json',json.loads(probe.stdout))
relative='storage/framework/testing/b-original-malformed';(APP/relative).mkdir(parents=True)
sentinel='synthetic-B-malformed-ref-material-71a940'
failure=run('original-malformed-reference',['artisan','config:cache','--no-ansi'],{'APP_KEY_REFERENCE':sentinel,'APP_CONFIG_CACHE':relative+'/config.php'})
leaks=[p.relative_to(APP).as_posix() for root in [APP/'storage',APP/'bootstrap/cache'] for p in root.rglob('*') if p.is_file() and sentinel.encode() in p.read_bytes()]
cache_check={'exit_code':failure.returncode,'cache_exists':(APP/relative/'config.php').exists(),'synthetic_material_in_output':sentinel.encode() in failure.stdout+failure.stderr,'synthetic_material_in_runtime_files':leaks}
write('original-cache-retest.json',cache_check)
junit=ET.parse(OUT/'phpunit.xml').getroot().find('testsuite').attrib
stability={'copied_originals_unchanged':all(sha((OUT/r['path']).read_bytes())==r['sha256'] for r in copied),'snapshot_unchanged':all(sha((SNAP/r['path']).read_bytes())==r['sha256'] for r in m['files'])}
write('results.json',{'request':'S1A-REQ-008','junit':junit,'original_probes_exit_code':probe.returncode,'original_cache_retest':cache_check,'stability':stability,'manual_app_directory_repairs':[],'installed_packages':len(installed['packages']),'commands_passed_expected':all(c['exit_code']==(1 if c['name']=='original-malformed-reference' else 0) for c in commands)})
print(json.dumps({'junit':junit,'stability':stability,'cache':cache_check}),flush=True)
