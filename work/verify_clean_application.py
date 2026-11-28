"""Exercise the documented Composer setup from exact clean source members."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,sys,tempfile,uuid
ROOT=Path(__file__).resolve().parents[1];app=ROOT/'application'
out=ROOT/'evidence/e0/resumed'/('clean-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:6])
out.mkdir(exist_ok=False)
clean=Path(tempfile.mkdtemp(prefix='e0-clean-'))/'application';clean.mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for path in sorted(app.rglob('*')):
    if not path.is_file():continue
    parts=path.relative_to(app).parts
    if set(parts)&{'vendor','node_modules','.git','storage','__pycache__','.phpunit.cache','.phpstan-cache'}:continue
    if parts[:2]==('bootstrap','cache') and path.suffix=='.php':continue
    if path.name.startswith('.env') and path.name!='.env.example':continue
    if path.suffix=='.pyc':continue
    dest=clean/path.relative_to(app);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dest)
    rows.append({'path':path.relative_to(app).as_posix(),'sha256':sha(path),'bytes':path.stat().st_size})
assert (clean/'bootstrap/cache/.gitkeep').is_file() and (clean/'tests/Unit/.gitkeep').is_file()
env=os.environ.copy();env['COMPOSER_DISABLE_NETWORK']='1'
commands=[
['pwsh','-NoProfile','-Command','composer install --no-scripts --no-plugins --no-interaction --prefer-dist --no-progress'],
['pwsh','-NoProfile','-Command','composer dump-autoload --no-scripts --no-plugins --strict-psr --optimize'],
['php','artisan','route:list','--json'],
['php','vendor/phpunit/phpunit/phpunit','--do-not-cache-result','--log-junit',str(out/'phpunit.xml')],
['php','vendor/phpstan/phpstan/phpstan','analyse','--memory-limit=1G','--no-progress'],
['php','tools/architecture/check.php','.'],['php','tools/standards/check.php','.']]
results=[]
for i,cmd in enumerate(commands,1):
    started=datetime.now(timezone.utc).isoformat()
    process=subprocess.run(cmd,cwd=clean,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=out/f'{i:02d}.log';log.write_bytes(process.stdout)
    record={'argv':cmd,'cwd':str(clean),'started_at':started,'finished_at':datetime.now(timezone.utc).isoformat(),
        'exit_code':process.returncode,'log':log.relative_to(ROOT).as_posix(),'raw_sha256':sha(log)}
    results.append(record)
    (out/'commands.json').write_bytes((json.dumps(results,indent=2)+'\n').encode())
    print(i,'exit',process.returncode,flush=True)
    if process.returncode:break
changed=[r['path'] for r in rows if sha(app/r['path'])!=r['sha256'] or sha(clean/r['path'])!=r['sha256']]
report={'at_utc':datetime.now(timezone.utc).isoformat(),'clean_root':str(clean),'source_files':rows,
    'commands':results,'source_changed':changed,'setup':'Only manifest member copies; no vendor/empty-directory repair before documented Composer install.',
    'result':'PASS' if len(results)==len(commands) and not changed and all(r['exit_code']==0 for r in results) else 'FAIL'}
(out/'report.json').write_bytes((json.dumps(report,indent=2)+'\n').encode())
print(out.relative_to(ROOT),report['result'],flush=True)
sys.exit(0 if report['result']=='PASS' else 1)
