from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,sys,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-013';B=P/'supervision/requests/S1A/S1A-REQ-012'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
m=json.loads((S/'files-manifest.json').read_text());bm=json.loads((B/'files-manifest.json').read_text())
assert sha(S/'files-manifest.json')=='a8a8c53ad970a300fd0e3e3f01e30fbf5a7206cb40b6709d06df0fdb23cb5b0b' and len(m['files'])==12
assert sha(B/'files-manifest.json')=='5e7d35127e5eb520edc4f99b0a5476941634577b9bf9c4f939c1d046aa63b055'
for root,manifest in [(S,m),(B,bm)]:
 for f in manifest['files']:
  p=(root/f['path']).resolve();assert p.is_relative_to(root.resolve()) and sha(p)==f['sha256'] and p.stat().st_size==f['bytes']
dump('input-audit.json',{'base_manifest_sha256':sha(B/'files-manifest.json'),'overlay_manifest_sha256':sha(S/'files-manifest.json'),'base_members':898,'overlay_members':m['files']})
shutil.copy2(S.parent/'S1A-REQ-013.md',R/'request.md');A=R/'application';assert not A.exists();shutil.copytree(B/'application',A)
appchanges=[];diff=[]
for f in m['files']:
 if f['path'].startswith('application/'):
  rel=f['path'].removeprefix('application/');before=A/rel;after=S/f['path'];assert before.exists()
  appchanges.append({'path':rel,'before_sha256':sha(before),'after_sha256':sha(after)})
  diff.extend(difflib.unified_diff(before.read_text(encoding='utf-8').splitlines(True),after.read_text(encoding='utf-8').splitlines(True),fromfile='REQ012/'+rel,tofile='REQ013/'+rel))
  shutil.copyfile(after,before)
assert {r['path'] for r in appchanges}=={'tooling/migrations/migration_lint.py','tooling/migrations/test_migration_lint.py','tooling/migrations/README.md'}
(R/'diff.patch').write_text(''.join(diff),encoding='utf-8');dump('application-overlay.json',appchanges)
app={p.relative_to(A).as_posix():sha(p) for p in A.rglob('*') if p.is_file()};assert len(app)==755
dump('reconstructed-app-sha256.json',app)
for n in ['temp','logs']:(R/n).mkdir()
shutil.copytree(R.parent/'r12/probes',R/'probes')
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1')
py=sys.executable;L=A/'tooling/migrations';commands=[]
def run(name,args,expected):
 argv=[py,'-X','utf8','-B',*args];r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);p=R/'logs'/(name+'.log');p.write_bytes(r.stdout)
 commands.append({'name':name,'argv':argv,'cwd':str(R),'exit_code':r.returncode,'expected_exit_code':expected,'raw_log_sha256':sha(p)})
 dump('commands.json',commands);assert r.returncode==expected,(name,r.stdout.decode(errors='replace'))
 return r
run('unit',['-m','unittest','discover','-s',str(L),'-p','test_migration_lint.py','-v'],0)
run('fixture-cli',[str(L/'migration_lint.py'),str(L/'fixtures'),'--json',str(R/'fixture-cli.json')],0)
oldcases=json.loads((R.parent/'r12/probe-results.json').read_text())['cases']
cases=[]
for row in oldcases:
 name=row['name'];expected=0 if row['expected_pass'] and name!='named_nonstatus_check' else 1
 run(name,[str(L/'migration_lint.py'),str(R/'probes'/name),'--json',str(R/(name+'.json'))],expected)
 cases.append({'name':name,'expected_exit_code':expected,'actual_result':json.loads((R/(name+'.json')).read_text())['result'],'original_package_preserved':True,'intentional_supported_scope_change':name=='named_nonstatus_check'})
run('inline-history-existing-column',[str(L/'migration_lint.py'),str(R/'probes/inline_history_existing_column'),'--json',str(R/'inline-history-existing-column.json')],1)
file=R/'not-a-directory';file.write_text('B fixture, not a migration root',encoding='utf-8')
for name,path in [('missing-root',R/'does-not-exist'),('file-root',file),('empty-root',A/'database/migrations')]:
 r=run(name,[str(L/'migration_lint.py'),str(path),'--json',str(R/(name+'.json'))],1)
 saved=json.loads((R/(name+'.json')).read_text());assert saved==json.loads(r.stdout) and saved['result']=='FAIL'
sys.path.insert(0,str(L));import migration_lint as ml;import test_migration_lint as tm
controls=[]
for name,sql in [('staged-not-null-check','ALTER TABLE agents ADD CONSTRAINT ck_note CHECK (note IS NOT NULL) NOT VALID;'),('nullable-numeric','ALTER TABLE agents ADD COLUMN IF NOT EXISTS safe_amount NUMERIC(18,2) NULL;'),('negative-constant','ALTER TABLE agents ADD COLUMN IF NOT EXISTS safe_count BIGINT DEFAULT -1;')]:
 md=tm.meta(sql);md['tables']['agents']['size']='large';md['constraint_guards']={'agents.ck_note':'B synthetic catalog guard reference'}
 errors=ml.lint(sql,md,ml.php_wrapper(md['migration_id']));assert errors==[],errors;controls.append({'name':name,'sql':sql,'errors':errors})
dump('exact-retest.json',{'original_cases':cases,'extra_actual_actor_type_restriction':'REJECTED','new_supported_controls':controls,'missing_file_empty_root_json':'FAIL with matching stdout and nonzero status','inaccessible_path':'NOT_RUN; no host ACL mutation for this static review','scope':'All13 original SQL packages byte-preserved; original numeric CHECK control is deliberately unsupported,3 other old positives still pass; no PostgreSQL run'})
stable=all(sha(root/f['path'])==f['sha256'] for root,manifest in [(S,m),(B,bm)] for f in manifest['files']) and app=={p.relative_to(A).as_posix():sha(p) for p in A.rglob('*') if p.is_file()}
assert stable
dump('results.json',{'result':'PASS','base898_overlay12_and_reconstructed755_stable':stable,'unit_methods':30,'original_SQL_cases':13,'all_original_misses_rejected':True,'counter_check_reclassified_unsupported_explicitly':True,'supported_old_positive_controls':3,'additional_positive_controls':3,'missing_file_empty_roots':'structured FAIL','findings_closed':['S1B-E004-012-F01','S1B-E004-012-F02','S1B-E004-012-F03'],'runtime_or_stage_acceptance':'NOT_GRANTED'})
print(json.dumps(json.loads((R/'results.json').read_text()),indent=2))
