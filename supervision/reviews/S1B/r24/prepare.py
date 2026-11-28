from pathlib import Path
import sys, os, json, hashlib, shutil, subprocess
R=Path(__file__).resolve().parent; P=R.parents[3]; S=P/'supervision/requests/S1A/S1A-REQ-024'; B=P/'supervision/requests/S1A/S1A-REQ-023'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p): return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v): (R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='da51f383ce8c87ad525354893e89743e7291a7c857155c39a77354b3df6b1956'
m=json.loads((S/'files-manifest.json').read_text()); assert len(m['files'])==224 and len({f['path'] for f in m['files']})==224
for f in m['files']:
 p=(S/f['path']).resolve(); assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'manifest':m})
shutil.copy2(S.parent/'S1A-REQ-024.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']: assert not (R/n).exists(); shutil.copytree(S/n,R/n)
code=tree(R/'candidate-fixture'); candidate=tree(R/'candidate-documentation-3.0.0-r3'); old=json.loads((R.parent/'r23/copied-inputs.json').read_text())
assert len(code)==15 and len(candidate)==182 and candidate==old['candidate'] and all(code[k]==v for k,v in old['code'].items())
assert set(code)-set(old['code'])=={'run_lifecycle.py','test_run_lifecycle.py','RUN-LIFECYCLE.md'}
dump('copied-inputs.json',{'code':code,'candidate':candidate,'prior12_code_182source_unchanged':True})
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S); prior=B/rel; assert p.read_bytes().startswith(prior.read_bytes()) and '## E0-CHG-A24' in p.read_text(); continuity.append({'path':rel.as_posix(),'prior_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15; dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 record=json.loads(meta.read_text()); log=meta.with_suffix('.log'); assert sha(log)==record['log_sha256']; actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':record['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-200:]})
assert len(actual)==4 and [a['exit_code'] for a in actual]==[1,0,0,0]; dump('author-tests.json',actual)
for n in ['temp','cache','logs']: (R/n).mkdir()
env=os.environ.copy(); env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_run_lifecycle.py')]
p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT); log=R/'logs/original-tests.log'; log.write_bytes(p.stdout)
dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]); print(p.stdout.decode('utf-8',errors='replace')[-350:]); assert p.returncode==0
dump('results.json',{'24_original_methods_exit':p.returncode,'224_inputs_15code_182source_stable':all(sha(S/f['path'])==f['sha256'] for f in m['files']) and tree(R/'candidate-fixture')==code and tree(R/'candidate-documentation-3.0.0-r3')==candidate,'scope':'Disabled lifecycle with inert metadata only'})
