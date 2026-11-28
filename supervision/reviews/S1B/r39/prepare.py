from pathlib import Path
import sys,os,json,hashlib,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-039';B=Q.parent/'S1A-REQ-038';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
pin='b67503cbb43b09fe316b9e40a726e2413515f225644ad8010c626e12a0c7c7f1';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==274 and len({f['path'] for f in m['files']})==274
for f in m['files']:
 p=(Q/f['path']).resolve();assert p.is_relative_to(Q.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'manifest_sha256':pin,'manifest':m});shutil.copy2(Q.parent/'S1A-REQ-039.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(Q/n,R/n)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');old=json.loads((R.parent/'r38/copied-inputs.json').read_text())
assert len(code)==46 and len(candidate)==182 and candidate==old['candidate'] and all(code[k]==v for k,v in old['code'].items())
assert set(code)-set(old['code'])=={'transaction_coordinator.py','test_transaction_coordinator.py','TRANSACTION-COORDINATOR.md'}
dump('copied-inputs.json',{'code':code,'candidate':candidate,'prior43_code_182source_unchanged':True})
continuity=[];suffixes=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((Q/base).rglob('*.md')):
  rel=p.relative_to(Q);prior=B/rel;raw=p.read_bytes();assert raw.startswith(prior.read_bytes()) and b'## E0-CHG-A45' in raw and b'## E0-CHG-A46' in raw
  suffixes.append(raw[len(prior.read_bytes()):]);continuity.append({'path':rel.as_posix(),'REQ038_prefix_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15 and len(set(suffixes))==1;dump('continuity.json',continuity);(R/'all15-appended-handoffs.md').write_bytes(suffixes[0])
logs=[]
for meta in sorted((Q/'evidence/e0/resumed/commands').glob('*.json')):
 record=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==record['log_sha256'];logs.append({'receipt':meta.relative_to(Q).as_posix(),'exit_code':record['exit_code'],'log_sha256':sha(log),'tail':log.read_text()[-450:]})
assert len(logs)==5 and [a['exit_code'] for a in logs]==[1,0,0,1,0];dump('author-tests.json',logs)
for n in ['temp','cache','logs']:(R/n).mkdir()
dump('commands.json',[]);shutil.copy2(R.parent/'r38/capture.py',R/'capture.py')
print(json.dumps({'inputs':274,'code':46,'source':182,'previous_code_unchanged':43,'handoff_prefixes':15,'author_logs':logs,'extra_files':[f['path'] for f in m['files'] if not f['path'].startswith(('candidate-fixture/','candidate-documentation-3.0.0-r3/','delivery/','claude-codex-stage-kit-1.0.1/'))]},indent=2))
