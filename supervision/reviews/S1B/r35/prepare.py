from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-035'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==267 and len({f['path'] for f in m['files']})==267
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'manifest':m});shutil.copy2(S.parent/'S1A-REQ-035.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(S/n,R/n)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');old=json.loads((R.parent/'r33/copied-inputs.json').read_text())
assert len(code)==40 and len(candidate)==182 and candidate==old['candidate'] and all(code[k]==v for k,v in old['code'].items())
assert set(code)-set(old['code'])=={'registry_records.py','resource_registry.py','registry_filesystem.py','test_resource_registry.py','test_registry_filesystem.py','RESOURCE-REGISTRY.md'};dump('copied-inputs.json',{'code':code,'candidate':candidate,'prior34_code_182source_unchanged':True})
proof=json.loads((S/'work/persistent-registry/PRESERVATION.json').read_text());prior=json.loads((R.parent/'coordination/r34-acceptance-verified.json').read_text());a37={r['path']:r['sha256'] for r in prior['live_handoffs']}
continuity=[]
for row in proof['pre_A38_live_records']:
 p=S/row['path'];raw=p.read_bytes();assert hashlib.sha256(raw[:row['bytes']]).hexdigest()==row['sha256']==a37[row['path']]
 assert b'## E0-CHG-A38' in raw[row['bytes']:];continuity.append({'path':row['path'],'A37_prefix_bytes':row['bytes'],'A37_prefix_sha256':row['sha256'],'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 r=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==r['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':r['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-260:]})
assert len(actual)==4 and all(a['exit_code']==0 for a in actual);dump('author-tests.json',actual)
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
commands=[]
for test in ['test_resource_registry.py','test_registry_filesystem.py']:
 argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture'/test)];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs'/('original-'+test+'.log');log.write_bytes(p.stdout);commands.append({'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)});dump('commands.json',commands);print(p.stdout.decode('utf-8',errors='replace')[-350:]);assert p.returncode==0
