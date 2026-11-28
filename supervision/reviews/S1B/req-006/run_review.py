"""Execute inspected request tests only in the prepared B-owned application."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,os,subprocess,xml.etree.ElementTree as ET

OUT=Path(__file__).resolve().parent; APP=OUT/'project/application'; ROOT=OUT.parents[3]
PHP=Path(r'C:\Users\Kidus\AppData\Local\Microsoft\WinGet\Packages\PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe\php.exe')
COMPOSER=PHP.parent/'composer'
sha=lambda b:hashlib.sha256(b).hexdigest()
env={k:v for k,v in os.environ.items() if not k.startswith(('APP_', 'DB_', 'REDIS_', 'AWS_', 'MAIL_', 'LOG_', 'CACHE_', 'SESSION_', 'QUEUE_'))}
env.update({'TEMP':str(OUT/'temp'),'TMP':str(OUT/'temp'),'TMPDIR':str(OUT/'temp'),'COMPOSER_HOME':str(OUT/'composer-home'),'COMPOSER_CACHE_DIR':str(OUT/'composer-cache'),'COMPOSER_DISABLE_NETWORK':'1','XDG_CACHE_HOME':str(OUT/'xdg-cache'),'XDG_CONFIG_HOME':str(OUT/'xdg-config'),'APP_ENV':'ci','APP_DEBUG':'false'})
commands=[]
def save():
    (OUT/'runtime-results.json').write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'request':'S1A-REQ-006','commands':commands,'isolated_environment_overrides':{k:v for k,v in env.items() if k in ['TEMP','TMP','TMPDIR','COMPOSER_HOME','COMPOSER_CACHE_DIR','COMPOSER_DISABLE_NETWORK','XDG_CACHE_HOME','XDG_CONFIG_HOME','APP_ENV','APP_DEBUG']},'executables':{str(p):sha(p.read_bytes()) for p in [PHP,COMPOSER]}},indent=2),encoding='utf-8')
def run(name,args,more=None):
    argv=[str(PHP),'-d','sys_temp_dir='+str(OUT/'temp'),*map(str,args)]
    start=datetime.now(timezone.utc).isoformat()
    p=subprocess.run(argv,cwd=APP,env={**env,**(more or {})},capture_output=True,timeout=120)
    (OUT/'logs'/f'{name}.stdout.bin').write_bytes(p.stdout);(OUT/'logs'/f'{name}.stderr.bin').write_bytes(p.stderr)
    commands.append({'name':name,'argv':argv,'cwd':str(APP),'start':start,'end':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr),'synthetic_environment_keys':list(more or {})});save()
    print(json.dumps({'name':name,'exit_code':p.returncode,'tail':(p.stdout+p.stderr).decode('utf-8',errors='replace')[-650:]}),flush=True)
    return p

assert not (OUT/'runtime-results.json').exists(), 'Preserve previous runs'
assert run('autoload',[COMPOSER,'dump-autoload','--no-scripts','--no-plugins','--strict-psr','--optimize']).returncode==0
lock=json.loads((APP/'composer.lock').read_text(encoding='utf-8')); installed=json.loads((APP/'vendor/composer/installed.json').read_text(encoding='utf-8'))
identity=lambda ps:{p['name']:[p['version'],p.get('source',{}).get('reference'),p.get('dist',{}).get('reference')] for p in ps}
assert identity(lock['packages']+lock['packages-dev'])==identity(installed['packages'])
for p in (APP/'vendor/composer').glob('autoload*.php'):
    s=p.read_text(encoding='utf-8'); assert str(ROOT/'application').replace('\\','/') not in s and str(ROOT/'application').replace('\\','\\\\') not in s
run('clean-route-list',['artisan','route:list','--json'])
# Carry forward the explicitly reproduced E0.02 setup finding; do not hide this addition.
(APP/'bootstrap/cache').mkdir(exist_ok=True)
run('phpunit-integrated',['vendor/phpunit/phpunit/phpunit','--do-not-cache-result','--log-junit',OUT/'phpunit-integrated.xml'])
run('phpstan',['vendor/phpstan/phpstan/phpstan','analyse','--memory-limit=1G','--no-progress'])
run('architecture',['tools/architecture/check.php','.'])
run('standards',['tools/standards/check.php','.'])
# Canonical reference input fault: use synthetic material only, distinct from A's valid-cache test.
scratch=APP/'storage/framework/testing/b-review-malformed-reference';scratch.mkdir(parents=True)
sentinel='synthetic-B-malformed-ref-material-71a940'
result=run('malformed-reference-config-cache',['artisan','config:cache','--no-ansi'],{'APP_KEY_REFERENCE':sentinel,'APP_CONFIG_CACHE':'storage/framework/testing/b-review-malformed-reference/config.php'})
cache=scratch/'config.php'
probe={'exit_code':result.returncode,'cache_exists':cache.exists(),'synthetic_material_in_cache':cache.exists() and sentinel.encode() in cache.read_bytes(),'synthetic_material_in_command_output':sentinel.encode() in result.stdout+result.stderr,'cache_sha256':sha(cache.read_bytes()) if cache.exists() else None,'canonical_reference_used':False}
(OUT/'malformed-reference-probe.json').write_text(json.dumps(probe,indent=2),encoding='utf-8')
print(json.dumps(probe),flush=True)
copy=json.loads((OUT/'copy-audit.json').read_text(encoding='utf-8'))
changed=[x['path'] for x in copy['originals'] if sha((OUT/'project'/x['path']).read_bytes())!=x['sha256']]
source=ROOT/'supervision/requests/S1A/S1A-REQ-006';manifest=json.loads((source/'files-manifest.json').read_text(encoding='utf-8'))
snapshot_changed=[x['path'] for x in manifest['files'] if sha((source/x['path']).read_bytes())!=x['sha256']]
junit=ET.parse(OUT/'phpunit-integrated.xml').getroot().find('testsuite').attrib
(OUT/'final-audit.json').write_text(json.dumps({'original_application_files_changed':changed,'snapshot_files_changed':snapshot_changed,'installed_package_count':len(installed['packages']),'junit':junit,'explicit_setup_additions':['bootstrap/cache']},indent=2),encoding='utf-8')
assert not changed and not snapshot_changed
print(json.dumps(junit),flush=True)
