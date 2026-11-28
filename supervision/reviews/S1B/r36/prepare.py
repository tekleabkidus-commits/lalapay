from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-036';B=P/'supervision/requests/S1A/S1A-REQ-035'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='a9ed1f4a964834c16f4455979b915f108acde3833b2848ee011d9b4822658bb1';assert sha(B/'files-manifest.json')=='ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d'
m=json.loads((S/'files-manifest.json').read_text());bm=json.loads((B/'files-manifest.json').read_text());assert len(m['files'])==46 and len({f['path'] for f in m['files']})==46 and len(bm['files'])==267
for root,manifest in [(S,m),(B,bm)]:
 for f in manifest['files']:
  p=(root/f['path']).resolve();assert p.is_relative_to(root.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'base_manifest_sha256':sha(B/'files-manifest.json'),'base_members':267,'overlay':m});shutil.copy2(S.parent/'S1A-REQ-036.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(B/n,R/n)
old=tree(R/'candidate-fixture');diff=[]
for p in sorted((S/'candidate-fixture').iterdir()):
 target=R/'candidate-fixture'/p.name;diff.extend(difflib.unified_diff(target.read_text().splitlines(True),p.read_text().splitlines(True),fromfile='REQ035/'+p.name,tofile='REQ036/'+p.name));shutil.copy2(p,target)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');changed=sorted(n for n in old if code[n]!=old[n]);assert changed==['RESOURCE-REGISTRY.md','registry_filesystem.py','registry_records.py','test_registry_filesystem.py','test_resource_registry.py'] and old.keys()==code.keys() and len(candidate)==182
assert candidate==json.loads((R.parent/'r35/copied-inputs.json').read_text())['candidate'];dump('copied-inputs.json',{'code':code,'candidate':candidate,'changed':changed,'other35_code_182source_unchanged':True});(R/'diff.patch').write_text(''.join(diff),encoding='utf-8')
proof=json.loads((S/'work/persistent-registry/REPAIR036-PRESERVATION.json').read_text());continuity=[]
for row in proof['pre_A40_live_records']:
 p=S/row['path'];raw=p.read_bytes();assert raw.startswith((B/row['path']).read_bytes())
 assert hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256'] and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert b'## E0-CHG-A39' in raw and b'## E0-CHG-A40' in raw[row['after_bytes']:];continuity.append({'path':row['path'],'REQ035_prefix_preserved':True,'A39_prefix_sha256':row['after_sha256'],'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 r=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==r['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':r['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-230:]})
assert len(actual)==6 and [a['exit_code'] for a in actual]==[1,1,1,0,0,0];dump('author-tests.json',actual)
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'));commands=[]
for test in ['test_resource_registry.py','test_registry_filesystem.py']:
 argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture'/test)];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs'/('original-'+test+'.log');log.write_bytes(p.stdout);commands.append({'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)});dump('commands.json',commands);print(p.stdout.decode('utf-8',errors='replace')[-330:]);assert p.returncode==0
for name in ['counterexamples.py','additional_controls.py']:shutil.copy2(R.parent/'r35'/name,R/('original_'+name))
shutil.copy2(R.parent/'r35/capture.py',R/'capture.py')
