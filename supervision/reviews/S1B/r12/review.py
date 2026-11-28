from pathlib import Path
import hashlib,json,os,shutil,subprocess,sys,importlib.util
from datetime import datetime,timezone
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-012'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
m=json.loads((S/'files-manifest.json').read_text());assert sha(S/'files-manifest.json')=='5e7d35127e5eb520edc4f99b0a5476941634577b9bf9c4f939c1d046aa63b055';assert len(m['files'])==898
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256'],f
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'files':m['files']})
shutil.copy2(S.parent/'S1A-REQ-012.md',R/'request.md')
A=R/'application';assert not A.exists();shutil.copytree(S/'application',A)
app={p.relative_to(A).as_posix():sha(p) for p in A.rglob('*') if p.is_file()}
oldroot=P/'supervision/requests/S1A/S1A-REQ-009/application';overlay=P/'supervision/requests/S1A/S1A-REQ-010/application'
old={p.relative_to(oldroot).as_posix():sha(p) for p in oldroot.rglob('*') if p.is_file()}
old.update({p.relative_to(overlay).as_posix():sha(p) for p in overlay.rglob('*') if p.is_file()})
dump('app-diff.json',{'before_files':len(old),'after_files':len(app),'changed':[n for n in old.keys()&app.keys() if old[n]!=app[n]],'added':sorted(app.keys()-old.keys()),'removed':sorted(old.keys()-app.keys()),'copied_app_sha256':app})
pins=json.loads((A/'tooling/migrations/source-pins.json').read_text())
for n,h in pins['files'].items():assert sha(P/'supervision/requests/S1A/S1A-REQ-011'/n)==h
dump('source-pin-audit.json',{'verified_against':'REQ011 frozen actual predecessor documentation; candidate not used','pins':pins})
for n in ['temp','logs','probes']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
py='C:/Python314/python.exe';L=A/'tooling/migrations';commands=[]
def run(name,args,expected=0):
 r=subprocess.run(args,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 p=R/'logs'/(name+'.log');p.write_bytes(r.stdout)
 commands.append({'name':name,'argv':args,'cwd':str(R),'exit_code':r.returncode,'expected_exit_code':expected,'raw_log_sha256':sha(p)})
 dump('commands.json',commands);print(name,r.returncode,r.stdout.decode('utf-8',errors='replace')[-400:],flush=True)
 assert r.returncode==expected
run('unit',[py,'-X','utf8','-B','-m','unittest','discover','-s',str(L),'-p','test_migration_lint.py','-v'])
run('fixture-cli',[py,'-X','utf8','-B',str(L/'migration_lint.py'),str(L/'fixtures'),'--json',str(R/'fixture-cli.json')])
run('empty-live-migrations',[py,'-X','utf8','-B',str(L/'migration_lint.py'),str(A/'database/migrations'),'--json',str(R/'empty-live-migrations.json')],1)
php='C:/Users/Kidus/AppData/Local/Microsoft/WinGet/Packages/PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe/php.exe'
fixture=next((L/'fixtures').glob('*.php'))
run('php-syntax',[php,'-d','sys_temp_dir='+str(R/'temp'),'-l',str(fixture)])
sys.path.insert(0,str(L));import migration_lint as ml
import test_migration_lint as tm
cases=[
 ('identity_history','ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS review_id BIGINT GENERATED ALWAYS AS IDENTITY;',False,'MIG003/MIG006'),
 ('identity_large','ALTER TABLE agents ADD COLUMN IF NOT EXISTS review_id BIGINT GENERATED ALWAYS AS IDENTITY;',False,'MIG006/MIG008'),
 ('serial_history','ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS review_id BIGSERIAL;',False,'MIG003/MIG006'),
 ('primary_key_large','ALTER TABLE agents ADD COLUMN IF NOT EXISTS review_id BIGINT PRIMARY KEY;',False,'MIG004/MIG006/MIG008'),
 ('inline_history_constraint',"ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS note TEXT CHECK (note IS NULL);",False,'MIG003'),
 ('new_named_check_equality',"ALTER TABLE agents ADD CONSTRAINT ck_agents_status CHECK (status = 'ACTIVE');",False,'MIG005'),
 ('new_named_check_or',"ALTER TABLE agents ADD CONSTRAINT ck_agents_status CHECK (status = 'ACTIVE' OR status = 'PAUSED');",False,'MIG005'),
 ('new_named_check_in',"ALTER TABLE agents ADD CONSTRAINT ck_agents_status CHECK (status IN ('ACTIVE'));",False,'MIG005'),
 ('plain_nullable_history','ALTER TABLE audit_events ADD COLUMN IF NOT EXISTS safe_note TEXT;',True,''),
 ('plain_nullable_large','ALTER TABLE agents ADD COLUMN IF NOT EXISTS safe_note TEXT;',True,''),
 ('literal_harmless','ALTER TABLE agents ADD COLUMN IF NOT EXISTS safe_note TEXT DEFAULT \'PRIMARY KEY IDENTITY BIGSERIAL\';',True,''),
 ('named_nonstatus_check','ALTER TABLE agents ADD CONSTRAINT ck_agents_nonnegative CHECK (counter >= 0) NOT VALID;',True,'')]
results=[]
for name,sql,expected_pass,rule in cases:
 d=R/'probes'/name;d.mkdir();(d/'sql').mkdir();(d/'metadata').mkdir()
 md=tm.meta(sql);md['tables']['audit_events']['size']='small';md['tables']['agents']['size']='large'
 if 'new_named_check' in name:md['tables']['agents']['size']='small'
 md['constraint_guards']={'agents.ck_agents_status':'fixture:preflight','agents.ck_agents_nonnegative':'fixture:preflight'}
 stem=md['migration_id'];(d/(stem+'.php')).write_text(ml.php_wrapper(stem),encoding='utf-8');(d/'sql'/(stem+'.sql')).write_bytes(sql.encode());(d/'metadata'/(stem+'.json')).write_text(json.dumps(md),encoding='utf-8')
 errors=ml.lint(sql,md,ml.php_wrapper(stem))
 # Actual CLI output is retained as evidence even when it demonstrates a missed rejection.
 run('probe-'+name,[py,'-X','utf8','-B',str(L/'migration_lint.py'),str(d),'--json',str(R/(name+'.json'))],int(bool(errors)))
 results.append({'name':name,'sql':sql,'expected_pass':expected_pass,'actual_pass':not errors,'expected_rule':rule,'errors':errors})
run('missing-directory',[py,'-X','utf8','-B',str(L/'migration_lint.py'),str(R/'does-not-exist'),'--json',str(R/'missing-directory.json')],1)
dump('probe-results.json',{'cases':results,'missing_directory_structured_report_created':(R/'missing-directory.json').exists(),'scope':'Static linter plus official documented SQL semantics; PostgreSQL not executed'})
stable=all(sha(S/f['path'])==f['sha256'] for f in m['files']) and {p.relative_to(A).as_posix():sha(p) for p in A.rglob('*') if p.is_file()}==app
assert stable;dump('results.json',{'898_inputs_and_copied_app_stable':stable,'copied_app_files':len(app),'baseline_unit_tests':27,'missed_rejection_cases':[r['name'] for r in results if not r['expected_pass'] and r['actual_pass']],'positive_controls_pass':all(r['actual_pass'] for r in results if r['expected_pass']),'missing_directory_json_present':(R/'missing-directory.json').exists(),'scope':'No DB/credentials/TLS keys/services; no app encryption rerun'})
