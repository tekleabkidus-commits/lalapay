from pathlib import Path
import sys,os,json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-017'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def tree(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
assert sha(S/'files-manifest.json')=='e05e789f5ba6996afb51e4cd59da08e461494eeeadf9f8dd5c68b9d47aded0b0'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==217 and len({f['path'] for f in m['files']})==217
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
dump('input-audit.json',m);shutil.copy2(S.parent/'S1A-REQ-017.md',R/'request.md')
for name in ['candidate-fixture','candidate-documentation-3.0.0-r3']:
 assert not (R/name).exists();shutil.copytree(S/name,R/name)
code=tree(R/'candidate-fixture');candidate=tree(R/'candidate-documentation-3.0.0-r3');assert len(code)==3 and len(candidate)==182 and candidate==json.loads((R.parent/'r15/package-audit.json').read_text())['candidate']
dump('copied-inputs.json',{'code':code,'candidate':candidate,'182_candidate_files_equal_r15':True})
sys.path.insert(0,str(R/'candidate-fixture'));import precheck as v
identity=v.verify_candidate(R/'candidate-documentation-3.0.0-r3');dump('pinned-identity.json',identity)
actual=[]
for d in sorted((S/'evidence/fixture-preparation').iterdir()):
 r=json.loads((d/'precheck.json').read_text());assert r['candidate_identity']==identity and r['status']=='NOT_READY_ISSUANCE_DISABLED' and r['exit_code']==2
 assert len(r['required_controls'])==12 and all(x['status']=='NOT_VERIFIED' for x in r['required_controls'].values()) and r['qualified_approval']=='NOT_GRANTED' and r['G004_A_B_C']=='OPEN'
 for row in r['runtime_discovery']['observations']:
  raw=(d/row['log']).read_bytes();assert sha(d/row['log'])==row['log_sha256'] and row['metadata']==json.loads(raw)
  assert row['exit_code']==0 and row['status']=='OBSERVED_METADATA'
 commands=[x['argv'][1:] for x in r['runtime_discovery']['observations']];assert commands==[['info','--format',v.INFO_FORMAT],['image','inspect',v.IMAGE_ID,'--format',v.IMAGE_FORMAT]]
 exact=r['precheck_code_sha256']==code['precheck.py']
 if d.name=='20260909T031931-38659fa7':assert exact and r['fixture_process_or_service_started']==False and r['read_only_cli_invocations_attempted']==r['read_only_cli_processes_completed']==2
 actual.append({'capture':d.name,'precheck_json_sha256':sha(d/'precheck.json'),'precheck_code_sha256':r['precheck_code_sha256'],'matches_current_code':exact,'status':r['status'],'exit_code':r['exit_code'],'controls_unverified':12,'two_exact_read_only_commands_and_raw_metadata_hashes':True,'material_claim':r['operational_material_generated']})
dump('author-evidence-audit.json',actual)
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);a=P/'supervision/requests/S1A/S1A-REQ-016'/rel;b=P/'supervision/requests/S1A/S1A-REQ-015'/rel;old=a if a.exists() else b
  assert p.read_bytes().startswith(old.read_bytes()) and '## E0-CHG-A16' in p.read_text()
  continuity.append({'path':rel.as_posix(),'prior_request':'REQ016' if a.exists() else 'REQ015','prior_sha256':sha(old),'current_sha256':sha(p)})
assert len(continuity)==15;dump('continuity.json',continuity)
review=S/'supervision/reviews/S1B/r15/S1B-REV-015.md';assert sha(review)=='84e60b5add56244f6d05bc861ce3f62a060cc03cdc8a78dac943e966342352c7'
for n in ['temp','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',XDG_CACHE_HOME=str(R/'cache'))
argv=[sys.executable,'-X','utf8','-B',str(R/'candidate-fixture/test_precheck.py')];r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs/original-tests.log';log.write_bytes(r.stdout)
dump('commands.json',[{'argv':argv,'cwd':str(R),'exit_code':r.returncode,'raw_log_sha256':sha(log)}]);print(r.stdout.decode('utf-8',errors='replace'),flush=True)
stable=tree(R/'candidate-fixture')==code and tree(R/'candidate-documentation-3.0.0-r3')==candidate and all(sha(S/f['path'])==f['sha256'] for f in m['files']);dump('results.json',{'9_original_tests_exit_code':r.returncode,'217_inputs_3code_182candidate_stable':stable,'scope':'B original tests use mocked Docker only; author actual metadata captures audited separately'})
assert stable and r.returncode==0
