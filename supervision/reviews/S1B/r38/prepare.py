from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-038';B=S.parent/'S1A-REQ-037'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
audits=[]
for folder,pin,count in [(B,'c59dd8f7855ef45ad981425e471e58c073a41a14e9c93114f0e78b51f142f342',257),(S,'492f512726cedf9585b1b52a8ac0fa65b4264199aa248f2ca6ba26bb78f40798',37)]:
 assert sha(folder/'files-manifest.json')==pin
 m=json.loads((folder/'files-manifest.json').read_text());assert len(m['files'])==count and len({f['path'] for f in m['files']})==count
 for f in m['files']:
  p=(folder/f['path']).resolve();assert p.is_relative_to(folder.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
 audits.append({'root':str(folder),'manifest_sha256':pin,'manifest':m})
dump('input-audit.json',audits);shutil.copy2(S.parent/'S1A-REQ-038.md',R/'request.md')
for name in ['candidate-fixture','candidate-documentation-3.0.0-r3']:
 assert not (R/name).exists();shutil.copytree(B/name,R/name)
for p in (S/'candidate-fixture').iterdir():assert p.is_file();shutil.copy2(p,R/'candidate-fixture'/p.name)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');old=json.loads((R.parent/'r37/copied-inputs.json').read_text())
changed={k for k,v in code.items() if old['code'].get(k)!=v}
assert changed=={'catalog_reconciliation.py','test_catalog_reconciliation.py','CATALOG-RECONCILIATION.md'} and set(code)==set(old['code']) and candidate==old['candidate'] and len(code)==43 and len(candidate)==182
dump('copied-inputs.json',{'code':code,'candidate':candidate,'changed':sorted(changed),'unchanged_code':40,'unchanged_source':182})
diff=''.join(''.join(difflib.unified_diff((B/'candidate-fixture'/n).read_text().splitlines(True),(R/'candidate-fixture'/n).read_text().splitlines(True),fromfile='REQ037/'+n,tofile='REQ038/'+n)) for n in sorted(changed));(R/'independent-change.diff').write_text(diff,encoding='utf-8')
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);prior=B/rel;raw=p.read_bytes();assert raw.startswith(prior.read_bytes()) and b'## E0-CHG-A43' in raw and b'## E0-CHG-A44' in raw
  (R/('handoff-'+str(len(continuity))+'.md')).write_bytes(raw[len(prior.read_bytes()):])
  continuity.append({'path':rel.as_posix(),'REQ037_prefix_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 record=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==record['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':record['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-800:]})
assert len(actual)==3 and [a['exit_code'] for a in actual]==[1,1,0];dump('author-tests.json',actual)
for n in ['temp','cache','logs']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_catalog_reconciliation.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout)
dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace')[-350:]);assert p.returncode==0
shutil.copy2(R.parent/'r37/capture.py',R/'capture.py');shutil.copy2(R.parent/'r37/dictionary_copy_probe.py',R/'dictionary_copy_probe.py');shutil.copy2(R.parent/'r37/copy_callback_counterexample.py',R/'original_copy_callback_counterexample.py')
print(json.dumps({'verified_inputs':[257,37],'code':43,'changed':sorted(changed),'source':182,'handoffs':15,'author_exit_codes':[a['exit_code'] for a in actual]},indent=2))
