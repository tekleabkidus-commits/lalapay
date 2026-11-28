from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-025';B=P/'supervision/requests/S1A/S1A-REQ-024'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='ba278daf9f456170226a0e2e566c0a90ddc050c33721683e39e7ebc474a0f113'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==222 and len({f['path'] for f in m['files']})==222
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'manifest':m});shutil.copy2(S.parent/'S1A-REQ-025.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(S/n,R/n)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');old=json.loads((R.parent/'r24/copied-inputs.json').read_text())
assert len(code)==18 and len(candidate)==182 and candidate==old['candidate'] and all(code[k]==v for k,v in old['code'].items())
assert set(code)-set(old['code'])=={'native_metadata.py','test_native_metadata.py','NATIVE-METADATA.md'};dump('copied-inputs.json',{'code':code,'candidate':candidate,'prior15_code_182source_unchanged':True})
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);prior=B/rel;assert p.read_bytes().startswith(prior.read_bytes()) and '## E0-CHG-A25' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 record=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==record['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':record['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-180:]})
assert len(actual)==2 and all(a['exit_code']==0 for a in actual);dump('author-tests.json',actual)
for n in ['temp','cache','logs']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_native_metadata.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout)
dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace')[-350:]);assert p.returncode==0
dump('results.json',{'28_original_methods_exit':p.returncode,'222_inputs_18code_182source_stable':all(sha(S/f['path'])==f['sha256'] for f in m['files']) and tree(R/'candidate-fixture')==code and tree(R/'candidate-documentation-3.0.0-r3')==candidate,'scope':'Inert native metadata only'})
