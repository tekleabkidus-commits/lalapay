from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-026';B=P/'supervision/requests/S1A/S1A-REQ-024';H=P/'supervision/requests/S1A/S1A-REQ-025'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='3aa4271ef9904612dafc18ae9467dd2ce72a9681402c98a6a762b27518c8ebdd';assert sha(B/'files-manifest.json')=='da51f383ce8c87ad525354893e89743e7291a7c857155c39a77354b3df6b1956'
m=json.loads((S/'files-manifest.json').read_text());bm=json.loads((B/'files-manifest.json').read_text());assert len(m['files'])==24 and len({f['path'] for f in m['files']})==24
for root,manifest in [(S,m),(B,bm)]:
 for f in manifest['files']:
  p=(root/f['path']).resolve();assert p.is_relative_to(root.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'base_manifest_sha256':sha(B/'files-manifest.json'),'base_members':224,'overlay':m});shutil.copy2(S.parent/'S1A-REQ-026.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(B/n,R/n)
old=tree(R/'candidate-fixture');diff=[]
for p in sorted((S/'candidate-fixture').iterdir()):
 target=R/'candidate-fixture'/p.name;diff.extend(difflib.unified_diff(target.read_text().splitlines(True),p.read_text().splitlines(True),fromfile='REQ024/'+p.name,tofile='REQ026/'+p.name));shutil.copy2(p,target)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');changed=sorted(n for n in old if code[n]!=old[n]);assert changed==['RUN-LIFECYCLE.md','run_lifecycle.py','test_run_lifecycle.py'] and old.keys()==code.keys() and len(candidate)==182
assert candidate==json.loads((R.parent/'r24/copied-inputs.json').read_text())['candidate'];dump('copied-inputs.json',{'code':code,'candidate':candidate,'changed':changed,'other12_code_182source_unchanged':True});(R/'diff.patch').write_text(''.join(diff),encoding='utf-8')
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);prior=H/rel;assert p.read_bytes().startswith(prior.read_bytes()) and '## E0-CHG-A26' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_request':'REQ025','prior_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in (S/'evidence/e0/resumed/commands').glob('*.json'):
 r=json.loads(meta.read_text());log=meta.with_suffix('.log');assert r['exit_code']==0 and sha(log)==r['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':0,'raw_log_sha256':sha(log),'tail':log.read_text()[-160:]})
dump('author-tests.json',actual)
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_run_lifecycle.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout);dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace')[-330:]);assert p.returncode==0
original=R.parent/'r24/independent.py';prefix=original.read_text().split("if __name__=='__main__':",1)[0];(R/'counterexample_helpers.py').write_text(prefix,encoding='utf-8');dump('helper-origin.json',{'original_script':'r24/independent.py','original_sha256':sha(original),'exact_prefix_before':"if __name__=='__main__':",'helper_sha256':sha(R/'counterexample_helpers.py')})
