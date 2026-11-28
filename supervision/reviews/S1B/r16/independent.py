from pathlib import Path
import sys,os,json,hashlib,shutil
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'application/tooling/ci'));import run_foundation as v
os.environ.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def root(name):
 p=R/'independent'/name;assert not p.exists();(p/'application').mkdir(parents=True);(p/'application/composer.lock').write_text('{}');return p
def lane(p,n,code='pass'):return v.Lane(n,(sys.executable,'-B','-c',code),p/'application','Independent synthetic orchestration control; no actual integration evidence.')
rows=[]
for label,pg in [('failed_postgres',41),('blocked_postgres',None),('all_synthetic_pass',0)]:
 p=root(label);lanes=[lane(p,n) for n in v.REQUIRED];i=v.REQUIRED.index('postgresql_integration')
 lanes[i]=v.Lane('postgresql_integration',None,p/'application','Synthetic no implementation.','Not qualified.') if pg is None else lane(p,'postgresql_integration',f'print("synthetic PostgreSQL lane");raise SystemExit({pg})')
 with patch('run_foundation.plan',return_value=lanes):code,d=v.run(p,p/'evidence')
 report=json.loads((d/'run.json').read_text());assert code==(0 if pg==0 else 1);assert report['acceptance']=='NOT_GRANTED'
 assert report['results'][1]['status']=='COMMAND_PASSED' and report['results'][-1]['status']=='COMMAND_PASSED'
 rows.append({'scenario':label,'exit_code':code,'report':d.relative_to(R).as_posix()+'/run.json','status':report['status']})
 if pg==0:
  old=tree(d)
  with patch('run_foundation.plan',return_value=lanes):_,second=v.run(p,p/'evidence')
  assert d!=second and old==tree(d)
for label,op in [('changed_input','Path("source.php").write_text("changed")'),('deleted_input','Path("source.php").unlink()'),('added_input','Path("added.php").write_text("new")')]:
 p=root(label);(p/'application/source.php').write_text('original');lanes=[lane(p,n) for n in v.REQUIRED];lanes[0]=lane(p,v.REQUIRED[0],'from pathlib import Path;'+op)
 with patch('run_foundation.plan',return_value=lanes):code,d=v.run(p,p/'evidence')
 report=json.loads((d/'run.json').read_text());assert code==1 and report['status']=='FAIL' and len(report['changed_application_inputs'])==1
 rows.append({'scenario':label,'exit_code':code,'changes':report['changed_application_inputs'],'report':d.relative_to(R).as_posix()+'/run.json'})
p=root('invalid_plans');base=[lane(p,n) for n in v.REQUIRED]
for label,lanes in [('missing_postgres',[x for x in base if x.name!='postgresql_integration']),('duplicate_replacing_postgres',base[:5]+[base[0]]+base[6:]),('reordered',list(reversed(base)))]:
 with patch('run_foundation.plan',return_value=lanes),patch('run_foundation.execute_lane') as called:
  try:v.run(p,p/'evidence')
  except ValueError:pass
  else:raise AssertionError(label)
  called.assert_not_called()
 rows.append({'scenario':label,'outcome':'ValueError before any lane execution; no success report'})
# Cold PHPStan cache is a genuine generated output with the unchanged application config.
# Run only a harmless one-class analysis under B, not the full application or any DB.
p=root('cold_phpstan');app=p/'application';(app/'app').mkdir();(app/'app/Example.php').write_text('<?php\nfinal class Example { public function value(): int { return 1; } }\n')
shutil.copy2(R/'application/phpstan.neon',app/'phpstan.neon')
php=Path('C:/Users/Kidus/AppData/Local/Microsoft/WinGet/Packages/PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe/php.exe')
runner=R.parent/'r9/application/vendor/phpstan/phpstan/phpstan';phar=runner.parent/'phpstan.phar';assert runner.is_file() and phar.is_file()
lanes=[lane(p,n) for n in v.REQUIRED];lanes[3]=v.Lane('static_analysis',(str(php),str(runner),'analyse','--memory-limit=1G','--no-progress'),app,'Actual PHPStan2.2.13 on B-owned single-class fixture, unchanged phpstan.neon; no full application run.')
source_before={n:sha(app/n) for n in ['composer.lock','phpstan.neon','app/Example.php']}
with patch('run_foundation.plan',return_value=lanes):code,d=v.run(p,p/'evidence')
report=json.loads((d/'run.json').read_text());assert report['results'][3]['exit_code']==0,report['results'][3]
assert code==1 and report['status']=='FAIL' and report['changed_application_inputs'] and all(n.startswith('.phpstan-cache/') for n in report['changed_application_inputs'])
assert source_before=={n:sha(app/n) for n in source_before}
rows.append({'scenario':'cold_actual_phpstan_generated_cache','actual_static_analysis_exit':0,'all_ten_command_statuses':[r['status'] for r in report['results']],'aggregate_exit':code,'aggregate_status':report['status'],'changed_inputs':report['changed_application_inputs'],'actual_source_unchanged':True,'phpstan_launcher_sha256':sha(runner),'phpstan_phar_sha256':sha(phar),'php_sha256':sha(php),'report':d.relative_to(R).as_posix()+'/run.json','finding':'S1B-E006-016-F01'})
(R/'independent-results.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows[-1],indent=2))
