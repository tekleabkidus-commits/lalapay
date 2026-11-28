"""REQ014 isolated documentary review: no material or crypto operations."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,subprocess,os,sys,zipfile,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-014';R1=P/'supervision/requests/S1A/S1A-REQ-011/candidate-documentation-3.0.0'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
def tree(p):return {q.relative_to(p).as_posix():sha(q) for q in sorted(p.rglob('*')) if q.is_file()}
mh=sha(S/'files-manifest.json');assert mh=='2d113a81084362319b17e9f5583a59d34b84ba59ee0c7e6cf581f1b9450cc540'
m=json.loads((S/'files-manifest.json').read_text());assert len(m['files'])==602 and len({r['path'] for r in m['files']})==602
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve()) and sha(p)==f['sha256'] and p.stat().st_size==f['bytes'],f
dump('input-audit.json',{'manifest_sha256':mh,'files':m['files']});shutil.copy2(S.parent/'S1A-REQ-014.md',R/'request.md')
C=R/'candidate';B=R/'baseline';assert not C.exists() and not B.exists()
shutil.copytree(S/'candidate-documentation-3.0.0-r2',C);shutil.copytree(S/'documentation',B)
cb=tree(C);bb=tree(B);r1=tree(R1);assert len(cb)==181 and len(bb)==172 and len(r1)==180
assert bb==json.loads((R.parent/'r11/comparison.json').read_text())['baseline']
zpath=S/'outputs/LalaPay-3.0.0-Candidate-r2-Documentation.zip';assert sha(zpath)=='cdd8a11dfed7e5100de8f087b65f559a4b4898a6ad55dcb38261d7d8db04d629'
with zipfile.ZipFile(zpath) as z:
 names=[i.filename for i in z.infolist() if not i.is_dir()];assert len(names)==181 and len(set(names))==181
 prefix=names[0].split('/')[0]+'/'
 ztree={n.removeprefix(prefix):hashlib.sha256(z.read(n)).hexdigest() for n in names};assert ztree==cb
dump('package-audit.json',{'zip_sha256':sha(zpath),'wrapper':prefix,'zip_tree_equal':True,'candidate':cb,'baseline':bb,'r1_candidate':r1,'baseline_unchanged_from_REQ011':True})
live=json.loads((B/'docs-manifest.json').read_text())['documents']
changed=[f['path'] for f in live if bb[f['path']]!=cb[f['path']]];assert len(changed)==6
for name,oldroot in [('baseline',B),('r1',R1)]:
 diff=[]
 for rel in sorted(changed):diff.extend(difflib.unified_diff((oldroot/rel).read_text(encoding='utf-8').splitlines(True),(C/rel).read_text(encoding='utf-8').splitlines(True),fromfile=name+'/'+rel,tofile='r2/'+rel))
 (R/(name+'-live-diff.patch')).write_text(''.join(diff),encoding='utf-8')
dump('changes.json',{'changed_live_paths':changed,'unchanged_live':154,'new_vs_r1':sorted(cb.keys()-r1.keys()),'removed_vs_r1':sorted(r1.keys()-cb.keys()),'modified_vs_r1':[p for p in r1.keys()&cb.keys() if r1[p]!=cb[p]]})
for n in ['temp','work','literal','logs','cache']:(R/n).mkdir()
env=os.environ.copy();env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',LALAPAY_DOCS_ROOT=str(C),LALAPAY_E0_EVIDENCE_DIR=str(R/'literal'),LALAPAY_E0_FIXTURE_DIR=str(R/'literal'),LALAPAY_VERIFY_WORKDIR=str(R/'work'),XDG_CACHE_HOME=str(R/'cache'))
py=P/'work/.venv/Scripts/python.exe'
jobs=[('focused',[str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(B),'--json',str(R/'focused.json')]),('original',['-m','unittest','discover','-s',str(C/'scripts'),'-p','test_verify_documentation.py','-v']),('literal',['-m','unittest','discover','-s',str(C/'scripts'),'-p','test_candidate_literal_acceptance.py','-v']),('contract',[str(C/'scripts/test_candidate_contract.py')]),('mechanical',[str(C/'scripts/verify_candidate_contract.py'),'--root',str(C),'--baseline',str(B),'--json',str(R/'mechanical.json')])]
commands=[]
for name,args in jobs:
 argv=[str(py),'-X','utf8','-B',*args];r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);p=R/'logs'/(name+'.log');p.write_bytes(r.stdout)
 commands.append({'name':name,'argv':argv,'cwd':str(R),'exit_code':r.returncode,'raw_log_sha256':sha(p)});dump('commands.json',commands)
 print(name,r.returncode,r.stdout.decode('utf-8',errors='replace')[-400:],flush=True)
stable=tree(C)==cb and tree(B)==bb and tree(R1)==r1 and all(sha(S/f['path'])==f['sha256'] for f in m['files'])
dump('results.json',{'documentary_commands':{c['name']:c['exit_code'] for c in commands},'602_inputs_181_candidate_172_baseline_180_r1_stable':stable,'scope':'Documentary and static metadata models only; no key, password, TLS, crypto output or service','review_disposition':'Pending semantic review; test PASS is not qualified approval'})
assert stable and all(c['exit_code']==0 for c in commands)
