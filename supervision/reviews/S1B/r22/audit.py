from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-022'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='5109fc3fd7a21f4c87475a0e7f6af4352818aca961c118a44ffd3e93c0541101'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==217 and len({f['path'] for f in m['files']})==217
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',m);shutil.copy2(S.parent/'S1A-REQ-022.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(S/n,R/n)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');old=json.loads((R.parent/'r21/copied-inputs.json').read_text());assert len(code)==12 and candidate==old['candidate'] and all(code[n]==h for n,h in old['code'].items());assert set(code)-set(old['code'])=={'audit_journal.py','test_audit_journal.py','AUDIT-JOURNAL.md'}
dump('copied-inputs.json',{'code':code,'candidate':candidate,'9_prior_code_182source_unchanged':True})
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 r=json.loads(meta.read_text());log=meta.with_suffix('.log');assert r['exit_code']==0 and sha(log)==r['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':0,'raw_log_sha256':sha(log),'tail':log.read_text()[-180:]})
dump('author-tests.json',actual)
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);old=P/'supervision/requests/S1A/S1A-REQ-021'/rel;assert p.read_bytes().startswith(old.read_bytes()) and '## E0-CHG-A21' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_sha256':sha(old),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
assert sha(S/'supervision/reviews/S1B/r20/S1B-REV-020.md')=='1d82890d7f5a969353be49dc53b32c833244f372a3e8c4232a5ad5851c21976f'
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_audit_journal.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout);dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace')[-350:],flush=True)
stable=tree(R/'candidate-fixture')==code and tree(R/'candidate-documentation-3.0.0-r3')==candidate and all(sha(S/f['path'])==f['sha256'] for f in m['files']);dump('results.json',{'13_original_tests_exit':p.returncode,'217inputs_12code_182source_stable':stable,'scope':'Inert memory journal, mock POSIX operations and native Windows early refusal; no activated Linux journal/material'});assert stable and p.returncode==0
