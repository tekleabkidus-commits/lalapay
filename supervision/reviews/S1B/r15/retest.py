"""Exact r3 documentary/static repair review; no operational material."""
from pathlib import Path
import hashlib,json,shutil,subprocess,os,sys,zipfile,difflib,re
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-015';PREV=P/'supervision/requests/S1A/S1A-REQ-014/candidate-documentation-3.0.0-r2'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
def tree(root):return {p.relative_to(root).as_posix():sha(p) for p in sorted(root.rglob('*')) if p.is_file()}
assert sha(S/'files-manifest.json')=='58b324c530fc7605ee9ce6ae25b7f1b6e9c0c6607bc1c66b4e83d484fa70728d'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==610 and len({f['path'] for f in m['files']})==610
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and sha(p)==f['sha256'] and p.stat().st_size==f['bytes'],f
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'files':m['files']});shutil.copy2(S.parent/'S1A-REQ-015.md',R/'request.md')
C=R/'candidate';B=R/'baseline';assert not C.exists() and not B.exists()
shutil.copytree(S/'candidate-documentation-3.0.0-r3',C);shutil.copytree(S/'documentation',B)
cb=tree(C);bb=tree(B);prev=tree(PREV);assert (len(cb),len(bb),len(prev))==(182,172,181)
assert bb==json.loads((R.parent/'r14/package-audit.json').read_text())['baseline']
assert json.loads((C/'PREDECESSOR-SHA256.json').read_text())['files']==bb
zp=S/'outputs/LalaPay-3.0.0-Candidate-r3-Documentation.zip';assert sha(zp)=='796fbc4107d51d48add2505294234b494e97bad93b5ef215293ecea931dddc75'
with zipfile.ZipFile(zp) as z:
 ns=[i.filename for i in z.infolist() if not i.is_dir()];prefix=ns[0].split('/')[0]+'/'
 assert len(ns)==len(set(ns))==182 and {n.removeprefix(prefix):hashlib.sha256(z.read(n)).hexdigest() for n in ns}==cb
dump('package-audit.json',{'ZIP_sha256':sha(zp),'wrapper':prefix,'182_ZIP_tree_equal':True,'candidate':cb,'baseline':bb,'r2':prev})
changed=[r['path'] for r in json.loads((B/'docs-manifest.json').read_text())['documents'] if bb[r['path']]!=cb[r['path']]];assert len(changed)==6
for label,root in [('baseline',B),('r2',PREV)]:
 diff=[]
 for rel in sorted(changed):diff.extend(difflib.unified_diff((root/rel).read_text(encoding='utf-8').splitlines(True),(C/rel).read_text(encoding='utf-8').splitlines(True),fromfile=label+'/'+rel,tofile='r3/'+rel))
 (R/(label+'-live-diff.patch')).write_text(''.join(diff),encoding='utf-8')
oldc=json.loads((PREV/'FIXTURE-CONTRACT.json').read_text());newc=json.loads((C/'FIXTURE-CONTRACT.json').read_text())
assert oldc['encryption']==newc['encryption']
sect=lambda text,name,next_name:text.split(name,1)[1].split(next_name,1)[0]
oldsec=(PREV/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8');newsec=(C/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8')
for name,next_name in [('### 9.1','### 9.2'),('### 9.2','### 9.3')]:
 if name=='### 9.1':assert sect(oldsec,name,next_name)==sect(newsec,name,next_name)
 else:assert sect(oldsec,name,'## 10.').strip()==sect(newsec,name,next_name).strip()
maps=json.loads((C/'SECTION-MAP-REVIEW.json').read_text())['mappings'];assert len(maps)==25
for row in maps:
 text=(C/row['path']).read_text(encoding='utf-8');assert sha(C/row['path'])==row['sha256'] and re.search(r'^doc_id:\s*(.+)$',text,re.M)[1]==row['doc_id'] and text.splitlines()[row['line']-1]==row['actual_heading']
continuity=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);old=P/'supervision/requests/S1A/S1A-REQ-014'/rel
  assert p.read_bytes().startswith(old.read_bytes()) and '## E0-CHG-A14' in p.read_text(encoding='utf-8')
  continuity.append({'path':rel.as_posix(),'prior_sha256':sha(old),'current_sha256':sha(p)})
assert len(continuity)==15
dump('scope-and-continuity.json',{'changed_live':changed,'unchanged_live':154,'new_companions':sorted(cb.keys()-prev.keys()),'deleted_paths':sorted(prev.keys()-cb.keys()),'modified_paths':[n for n in prev.keys()&cb.keys() if prev[n]!=cb[n]],'25_exact_doc_id_heading_hash_mappings':True,'encryption_projection_and_sections_9_1_9_2_unchanged':True,'15_A14_exact_prefixes':continuity})
for n in ['temp','work','literal','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',LALAPAY_DOCS_ROOT=str(C),LALAPAY_E0_EVIDENCE_DIR=str(R/'literal'),LALAPAY_E0_FIXTURE_DIR=str(R/'literal'),LALAPAY_VERIFY_WORKDIR=str(R/'work'),XDG_CACHE_HOME=str(R/'cache'))
py=P/'work/.venv/Scripts/python.exe';commands=[]
jobs=[('focused',[str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(B),'--json',str(R/'focused.json')]),('original',['-m','unittest','discover','-s',str(C/'scripts'),'-p','test_verify_documentation.py','-v']),('literal',['-m','unittest','discover','-s',str(C/'scripts'),'-p','test_candidate_literal_acceptance.py','-v']),('contract',[str(C/'scripts/test_candidate_contract.py')]),('mechanical',[str(C/'scripts/verify_candidate_contract.py'),'--root',str(C),'--baseline',str(B),'--json',str(R/'mechanical.json')])]
for name,args in jobs:
 argv=[str(py),'-X','utf8','-B',*args];r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=R/'logs'/(name+'.log');log.write_bytes(r.stdout)
 commands.append({'name':name,'argv':argv,'cwd':str(R),'exit_code':r.returncode,'raw_log_sha256':sha(log)});dump('commands.json',commands);print(name,r.returncode,r.stdout.decode('utf-8',errors='replace')[-350:],flush=True)
stable=tree(C)==cb and tree(B)==bb and tree(PREV)==prev and all(sha(S/f['path'])==f['sha256'] for f in m['files'])
dump('results.json',{'all_documentary_commands_pass':all(c['exit_code']==0 for c in commands),'610_inputs_182_candidate_172_baseline_181_r2_stable':stable,'scope':'Documentary/static models only; no passwords,keys,crypto outputs,leases,sockets or processes issued','semantic_disposition':'Pending independent trace review'})
assert stable and all(c['exit_code']==0 for c in commands)
