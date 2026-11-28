from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-032';B=P/'supervision/requests/S1A/S1A-REQ-031'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='e7455d7786127f7bc19f75d419985eaaa6d4a8c5e0989bbc0379493383c6d31d';assert sha(B/'files-manifest.json')=='e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7'
m=json.loads((S/'files-manifest.json').read_text());bm=json.loads((B/'files-manifest.json').read_text());assert len(m['files'])==34 and len({f['path'] for f in m['files']})==34
for root,manifest in [(S,m),(B,bm)]:
 for f in manifest['files']:
  p=(root/f['path']).resolve();assert p.is_relative_to(root.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'base_manifest_sha256':sha(B/'files-manifest.json'),'base_members':241,'overlay':m});shutil.copy2(S.parent/'S1A-REQ-032.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(B/n,R/n)
old=tree(R/'candidate-fixture');diff=[]
for p in sorted((S/'candidate-fixture').iterdir()):
 target=R/'candidate-fixture'/p.name;diff.extend(difflib.unified_diff(target.read_text().splitlines(True),p.read_text().splitlines(True),fromfile='REQ031/'+p.name,tofile='REQ032/'+p.name));shutil.copy2(p,target)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');changed=sorted(n for n in old if code[n]!=old[n]);assert changed==['COMPOSITION-OWNER.md','composition_owner.py','test_composition_owner.py'] and old.keys()==code.keys() and len(candidate)==182
assert candidate==json.loads((R.parent/'r31/copied-inputs.json').read_text())['candidate'];dump('copied-inputs.json',{'code':code,'candidate':candidate,'changed':changed,'other28_code_182source_unchanged':True});(R/'diff.patch').write_text(''.join(diff),encoding='utf-8')
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);prior=B/rel;assert p.read_bytes().startswith(prior.read_bytes()) and '## E0-CHG-A33' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 r=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==r['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':r['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-200:]})
assert len(actual)==3 and [a['exit_code'] for a in actual]==[1,0,0];dump('author-tests.json',actual)
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_composition_owner.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout);dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace')[-330:]);assert p.returncode==0
original=R.parent/'r31/construction_race.py';shutil.copy2(original,R/'original_counterexample.py');source=original.read_text()
changes={"assert results=={'create':'returned','teardown_return':None,'teardown':'returned'}":"assert results=={'create':'returned','teardown':'CompositionOwnerFailure:COMPOSITION_FAILED_OR_UNCERTAIN'}", "assert snapshot['construction']=='INERT_GRAPH_CREATED' and snapshot['phase']=='PRECHECK' and not snapshot['failed'] and len(backend.lines)==0":"assert snapshot['construction']=='INERT_GRAPH_CREATED' and snapshot['phase']=='CLEANUP_PENDING' and snapshot['failed'] and len(backend.lines)==0\n assert all(closed and not pending for _,closed,_,pending in snapshot['channels'])\n assert o._registry._active is not None and o._registry._pending", "'construction-race-counterexamples.json'":"'exact-race-retest.json'", "'both_planes_teardown_silently_noops_when_queued_during_create':True":"'both_planes_queued_teardown_now_denied_and_revoked':True"}
for old_text,new_text in changes.items():assert source.count(old_text)==1;source=source.replace(old_text,new_text)
(R/'exact_retest.py').write_text(source,encoding='utf-8');(R/'retest-expectations.patch').write_text(''.join(difflib.unified_diff(original.read_text().splitlines(True),source.splitlines(True),fromfile='r31/construction_race.py',tofile='r32/exact_retest.py')),encoding='utf-8')
dump('helper-origin.json',{'original_script':'r31/construction_race.py','original_sha256':sha(original),'retained_copy_sha256':sha(R/'original_counterexample.py'),'retest_sha256':sha(R/'exact_retest.py'),'scope':'Exact original interleaving and fixtures; expected terminal results/output labels updated in retained patch'})
