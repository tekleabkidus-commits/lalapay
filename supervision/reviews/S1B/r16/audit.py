from pathlib import Path
import os,sys,json,hashlib,shutil,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-016'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in sorted(p.rglob('*')) if f.is_file()}
assert sha(S/'files-manifest.json')=='6f72e58db56132f2f2da33b0ade4b2958faa7c6ee1d4a884be9a6704fcc3b480'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==978 and len({f['path'] for f in m['files']})==978
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256'],f['path']
dump('input-audit.json',m);shutil.copy2(S.parent/'S1A-REQ-016.md',R/'request.md')
C=R/'application';assert not C.exists();shutil.copytree(S/'application',C);before=tree(C)
prior=json.loads((R.parent/'r13/reconstructed-app-sha256.json').read_text());assert len(prior)==755 and len(before)==759
assert all(before[n]==h for n,h in prior.items());new=sorted(before.keys()-prior.keys())
assert new==['tooling/ci/README.md','tooling/ci/run_foundation.py','tooling/ci/source-pins.json','tooling/ci/test_run_foundation.py']
dump('application-audit.json',{'755_prior_exact':True,'four_additions':new,'files':before})
pins=json.loads((C/'tooling/ci/source-pins.json').read_text());pinrows=[]
for row in pins['sources']:
 p=P/row['path'];assert sha(p)==row['sha256'];target=R/'source-reference'/row['path'];target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target);pinrows.append(row)
dump('source-pin-audit.json',{'scope':'Read-only original pinned source references; actual snapshot application never replaced with live bytes','sources':pinrows})
sys.path.insert(0,str(C/'tooling/ci'));import run_foundation as v
evidence=[]
for runroot in sorted((S/'evidence/e0/E0.06').iterdir()):
 report=json.loads((runroot/'run.json').read_text());b=json.loads((runroot/'application-before.json').read_text());a=json.loads((runroot/'application-after.json').read_text())
 changes=sorted(n for n in b.keys()|a.keys() if b.get(n)!=a.get(n));assert report['changed_application_inputs']==changes and report['status']==v.aggregate(report['results'],changes)=='FAIL'
 for row in report['results']:
  if row['argv'] is None:assert row['status']=='BLOCKED' and row['exit_code'] is None and 'log' not in row
  else:assert sha(runroot/row['log'])==row['log_sha256'] and (runroot/row['log']).stat().st_size==row['log_bytes']
 assert [row['status'] for row in report['results']]==['COMMAND_PASSED']*4+['FAIL']+['BLOCKED']*5
 assert 'database\\migrations' in ' '.join(report['results'][4]['argv']) and 'fixture' not in ' '.join(report['results'][4]['argv'])
 junit=ET.parse(runroot/'unit-feature.xml').getroot();suite=junit.find('testsuite');assert suite.attrib['tests']=='311' and suite.attrib['assertions']=='2744' and suite.attrib['failures']=='0' and suite.attrib['errors']=='0'
 nested=list((runroot/'documentation').glob('*/run.json'));assert len(nested)==1;doc=json.loads(nested[0].read_text())
 evidence.append({'run':runroot.name,'run_json_sha256':sha(runroot/'run.json'),'changes':changes,'before_file_count':len(b),'after_file_count':len(a),'nested_doc':doc,'unit_feature':suite.attrib,'actual_command_and_blocked_statuses':[{'name':r['name'],'status':r['status'],'exit_code':r['exit_code']} for r in report['results']]})
 if runroot.name=='20260909T030632-e3322050':
  assert not changes;model=v.application_snapshot(C);assert all(b[n]==h for n,h in model.items())
  dump('actual-run-input-coverage.json',{'copied_snapshot_files':len(model),'recorded_before_files':len(b),'recorded_extra_paths':sorted(b.keys()-model.keys()),'candidate_excluded_paths':sorted(before.keys()-model.keys())})
dump('author-evidence-audit.json',evidence)
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);old=P/'supervision/requests/S1A/S1A-REQ-015'/rel;assert p.read_bytes().startswith(old.read_bytes())
  continuity.append({'path':rel.as_posix(),'old_sha256':sha(old),'current_sha256':sha(p),'A15_append':'## E0-CHG-A15' in p.read_text()})
dump('continuity.json',continuity)
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
php='C:/Users/Kidus/AppData/Local/Microsoft/WinGet/Packages/PHP.PHP.8.3_Microsoft.Winget.Source_8wekyb3d8bbwe';env['PATH']=php+os.pathsep+env.get('PATH','')
argv=[sys.executable,'-X','utf8','-B',str(C/'tooling/ci/test_run_foundation.py')];r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/orchestration-tests.log';log.write_bytes(r.stdout)
dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':r.returncode,'raw_log_sha256':sha(log)}]);print(r.stdout.decode('utf-8',errors='replace'),flush=True)
stable=tree(C)==before and all(sha(S/f['path'])==f['sha256'] for f in m['files']);dump('results.json',{'original_12_test_exit':r.returncode,'978_inputs_759_copy_stable':stable,'scope':'No full app, PostgreSQL or real runner invocation; actual A evidence audited separately'})
assert stable and r.returncode==0
