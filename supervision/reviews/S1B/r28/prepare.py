from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-028';B=P/'supervision/requests/S1A/S1A-REQ-027'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='472e16c8dab6a8e8f0b7b2682631002ca29a37ea7eb1eaf5b5ee61328d96fcfe'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==226 and len({f['path'] for f in m['files']})==226
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'manifest':m});shutil.copy2(S.parent/'S1A-REQ-028.md',R/'request.md')
for n in ['candidate-fixture','candidate-documentation-3.0.0-r3']:assert not (R/n).exists();shutil.copytree(S/n,R/n)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');c27=json.loads((R.parent/'r27/copied-inputs.json').read_text());c26=json.loads((R.parent/'r26/copied-inputs.json').read_text());old=c27['code']|c26['code']
assert len(code)==21 and len(old)==18 and len(candidate)==182 and candidate==c27['candidate']==c26['candidate'] and all(code[k]==v for k,v in old.items())
assert set(code)-set(old)=={'audit_catalog.py','test_audit_catalog.py','AUDIT-CATALOG.md'};dump('copied-inputs.json',{'code':code,'candidate':candidate,'prior18_code_182source_unchanged':True,'prior_code_basis':'REQ025 + accepted REQ026 and REQ027 overlays'})
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);prior=B/rel;assert p.read_bytes().startswith(prior.read_bytes()) and '## E0-CHG-A28' in p.read_text();continuity.append({'path':rel.as_posix(),'prior_sha256':sha(prior),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
actual=[]
for meta in sorted((S/'evidence/e0/resumed/commands').glob('*.json')):
 record=json.loads(meta.read_text());log=meta.with_suffix('.log');assert sha(log)==record['log_sha256'];actual.append({'path':meta.relative_to(S).as_posix(),'exit_code':record['exit_code'],'raw_log_sha256':sha(log),'tail':log.read_text()[-180:]})
assert len(actual)==2 and all(a['exit_code']==0 for a in actual);dump('author-tests.json',actual)
for n in ['temp','cache','logs']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_audit_catalog.py')];p=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(p.stdout)
dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':p.returncode,'raw_log_sha256':sha(log)}]);print(p.stdout.decode('utf-8',errors='replace')[-350:]);assert p.returncode==0
original=R/'candidate-fixture/test_audit_catalog.py';prefix=original.read_text().split('class AuditCatalogTests',1)[0];(R/'author_fixture_helpers.py').write_text(prefix,encoding='utf-8');dump('helper-origin.json',{'source':'candidate-fixture/test_audit_catalog.py','sha256':sha(original),'exact_prefix_before':'class AuditCatalogTests','helper_sha256':sha(R/'author_fixture_helpers.py'),'scope':'Author sample metadata builders reused; independent expected grants and assertions live in independent.py'})
