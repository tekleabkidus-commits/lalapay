from pathlib import Path
import os,sys,json,hashlib,shutil,subprocess,difflib
from unittest.mock import patch
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-018';B=P/'supervision/requests/S1A/S1A-REQ-016'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='a6f6e6fa5771eda039b0be46322b855e5fee2c8e11b99f57a1bc85050f5e14cb'
m=json.loads((S/'files-manifest.json').read_text());bm=json.loads((B/'files-manifest.json').read_text());assert len(m['files'])==151 and len({f['path'] for f in m['files']})==151
for source,manifest in [(S,m),(B,bm)]:
 for f in manifest['files']:
  p=(source/f['path']).resolve();assert p.is_relative_to(source.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
assert sha(B/'files-manifest.json')=='6f72e58db56132f2f2da33b0ade4b2958faa7c6ee1d4a884be9a6704fcc3b480'
dump('input-audit.json',{'base_manifest_sha256':sha(B/'files-manifest.json'),'base_members':978,'overlay':m});shutil.copy2(S.parent/'S1A-REQ-018.md',R/'request.md')
C=R/'application';assert not C.exists();shutil.copytree(B/'application',C);original=tree(C);diff=[]
for p in sorted((S/'application').rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(S/'application');diff.extend(difflib.unified_diff((C/rel).read_text().splitlines(True),p.read_text().splitlines(True),fromfile='REQ016/'+rel.as_posix(),tofile='REQ018/'+rel.as_posix()));shutil.copy2(p,C/rel)
after=tree(C);assert len(after)==759 and after.keys()==original.keys();changed=sorted(n for n in original if original[n]!=after[n]);assert changed==['tooling/ci/README.md','tooling/ci/run_foundation.py','tooling/ci/test_run_foundation.py']
dump('application-audit.json',{'changed':changed,'756_other_files_unchanged':True,'files':after});(R/'diff.patch').write_text(''.join(diff),encoding='utf-8')
sys.path.insert(0,str(C/'tooling/ci'));import run_foundation as v
author=[]
resultfiles=list((S/'evidence/e0/E0.06').glob('cache-repair-*/results.json'));assert len(resultfiles)==1;summary=json.loads(resultfiles[0].read_text());assert summary['identities']['runner']==sha(C/'tooling/ci/run_foundation.py') and summary['identities']['source_config']==sha(C/'phpstan.neon')
for control in summary['results']:
 d=(S/control['report']).parent;report=json.loads((d/'run.json').read_text());b=json.loads((d/'application-before.json').read_text());a=json.loads((d/'application-after.json').read_text());changes=sorted(n for n in a.keys()|b.keys() if a.get(n)!=b.get(n));assert changes==report['changed_application_inputs']==control['changes']
 assert report['status']==control['status']==v.aggregate(report['results'],changes) and all(row['status']=='COMMAND_PASSED' for row in report['results']) and report['results'][3]['exit_code']==0 and report['acceptance']=='NOT_GRANTED'
 for row in report['results']:assert sha(d/row['log'])==row['log_sha256'] and (d/row['log']).stat().st_size==row['log_bytes']
 author.append({'case':control['case'],'run_sha256':sha(d/'run.json'),'status':report['status'],'changes':changes,'all_command_log_hashes_verified':True,'scope':'Actual A single-class PHPStan; other9 lanes synthetic'})
dump('author-evidence-audit.json',author)
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);old=P/'supervision/requests/S1A/S1A-REQ-017'/rel;assert p.read_bytes().startswith(old.read_bytes()) and '## E0-CHG-A17' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_sha256':sha(old),'current_sha256':sha(p)})
assert len(continuity)==5;dump('continuity.json',continuity)
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
php=Path('C:/Users/Kidus/AppData/Local/Microsoft/WinGet/Packages/PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe/php.exe');env['PATH']=str(php.parent)+os.pathsep+env.get('PATH','')
argv=[sys.executable,'-X','utf8','-B',str(C/'tooling/ci/test_run_foundation.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout);dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);assert p.returncode==0;print('13 original tests pass',flush=True)
# Reconstruct the exact original three-file counterexample, leaving its old cache/evidence untouched.
F=R/'independent/fixture';app=F/'application';(app/'app').mkdir(parents=True)
oldapp=R.parent/'r16/independent/cold_phpstan/application';fixture=['composer.lock','phpstan.neon','app/Example.php']
for name in fixture:shutil.copy2(oldapp/name,app/name)
assert sha(app/'phpstan.neon')==sha(C/'phpstan.neon');fixture_before={n:sha(app/n) for n in fixture};assert not (app/'.phpstan-cache').exists()
runner=R.parent/'r9/application/vendor/phpstan/phpstan/phpstan';phar=runner.parent/'phpstan.phar';os.environ.update({k:env[k] for k in ['TEMP','TMP','TMPDIR','PYTHONDONTWRITEBYTECODE']})
def fake(name,code='pass'):return v.Lane(name,(sys.executable,'-B','-c',code),app,'Independent synthetic control; no actual '+name+' qualification.')
cases=[];preserved=[]
for case in ['original_cold','warm','config_mutation','source_mutation','nested_cache_source']:
 lanes=[fake(n) for n in v.REQUIRED];lanes[3]=v.Lane('static_analysis',(str(php),str(runner),'analyse','--memory-limit=1G','--no-progress'),app,'Actual PHPStan2.2.13 on original B harmless-class fixture, other9 lanes synthetic.')
 target=None
 if case in ['config_mutation','source_mutation']:
  target='phpstan.neon' if case=='config_mutation' else 'app/Example.php';comment=b'# B actual config mutation\n' if case=='config_mutation' else b'// B actual source mutation\n'
  lanes[0]=fake(v.REQUIRED[0],f'from pathlib import Path;p=Path({target!r});p.write_bytes(p.read_bytes()+{comment!r})')
 elif case=='nested_cache_source':
  target='app/.phpstan-cache/source.php';lanes[0]=fake(v.REQUIRED[0],'from pathlib import Path;p=Path("app/.phpstan-cache/source.php");p.parent.mkdir(parents=True);p.write_text("<?php // tracked nested source\\n")')
 with patch('run_foundation.plan',return_value=lanes):exitcode,d=v.run(F,R/'independent/evidence')
 report=json.loads((d/'run.json').read_text());assert all(row['status']=='COMMAND_PASSED' for row in report['results']) and report['results'][3]['exit_code']==0 and report['acceptance']=='NOT_GRANTED'
 assert (exitcode,report['changed_application_inputs'])==((1,[target]) if target else (0,[]))
 assert (app/'.phpstan-cache/resultCache.php').is_file()
 if not target:assert {n:sha(app/n) for n in fixture}==fixture_before
 for prior,h in preserved:assert sha(prior)==h
 preserved.append((d/'run.json',sha(d/'run.json')))
 cases.append({'case':case,'exit_code':exitcode,'status':report['status'],'changes':report['changed_application_inputs'],'static_exit':0,'report':(d/'run.json').relative_to(R).as_posix()});print(case,exitcode,report['changed_application_inputs'],flush=True)
dump('independent-results.json',{'original_three_fixture_file_hashes':fixture_before,'runtime_identities':{'php':sha(php),'phpstan_launcher':sha(runner),'phpstan_phar':sha(phar)},'cases':cases,'scope':'Actual isolated single-class PHPStan only;9 synthetic lanes per run; no full app/DB/crypto/Docker','S1B-E006-016-F01':'CLOSED'})
stable=tree(C)==after and all(sha(S/f['path'])==f['sha256'] for f in m['files']) and all(sha(B/f['path'])==f['sha256'] for f in bm['files']);dump('results.json',{'978base_151overlay_759app_stable':stable,'13_tests_pass':True,'original_cold_and_warm_pass':True,'config_source_nested_mutations_fail':True});assert stable
