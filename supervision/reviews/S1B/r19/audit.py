from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-019'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='f9d80723980b1d5e444b80af3e0182ae54547e45041f92ffad9b7f9763ee7170'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==212 and len({f['path'] for f in m['files']})==212
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',m);shutil.copy2(S.parent/'S1A-REQ-019.md',R/'request.md')
for name in ['candidate-fixture','candidate-documentation-3.0.0-r3']:
 assert not (R/name).exists();shutil.copytree(S/name,R/name)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');old=json.loads((R.parent/'r17/copied-inputs.json').read_text());assert len(code)==6 and candidate==old['candidate'] and all(code[n]==h for n,h in old['code'].items())
assert set(code)-set(old['code'])=={'protocol.py','test_protocol.py','PROTOCOL.md'};dump('copied-inputs.json',{'code':code,'candidate':candidate,'3_precheck_182source_unchanged':True})
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 r=json.loads(meta.read_text());log=meta.with_suffix('.log');assert r['exit_code']==0 and sha(log)==r['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':0,'raw_log_sha256':sha(log),'log_tail':log.read_text(encoding='utf-8')[-180:]})
dump('author-tests.json',actual)
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);a=P/'supervision/requests/S1A/S1A-REQ-018'/rel;b=P/'supervision/requests/S1A/S1A-REQ-017'/rel;old=a if a.exists() else b
  assert p.read_bytes().startswith(old.read_bytes()) and '## E0-CHG-A18' in p.read_text();continuity.append({'path':rel.as_posix(),'prior':'REQ018' if a.exists() else 'REQ017','prior_sha256':sha(old),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
for name,h in [('r17/S1B-REV-017.md','4073d4439c43bf173c49f3e1b0a3656bed2eb46a231ad85331b98350b0b2c893'),('r18/S1B-REV-018.md','e9a54bccd7c06a5a1ed6fa9258a287a24a0c9b8313f5a5b7ad5f67e37a820ca6')]:assert sha(S/'supervision/reviews/S1B'/name)==h
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_protocol.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout);dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace'),flush=True)
stable=tree(R/'candidate-fixture')==code and tree(R/'candidate-documentation-3.0.0-r3')==candidate and all(sha(S/f['path'])==f['sha256'] for f in m['files']);dump('results.json',{'19_original_tests_exit':p.returncode,'212inputs_6code_182source_stable':stable,'scope':'Inert protocol-unit execution; no socket, kernel, durable audit, store, crypto, material or DB operation'});assert stable and p.returncode==0
