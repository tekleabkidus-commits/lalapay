"""Independent REQ-011 byte audit and isolated documentary execution only."""
from pathlib import Path
import csv, difflib, hashlib, io, json, os, shutil, subprocess, sys, zipfile
from datetime import datetime, timezone
R=Path(__file__).resolve().parent
P=R.parents[3]
S=P/'supervision/requests/S1A/S1A-REQ-011'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
digest=lambda b:hashlib.sha256(b).hexdigest()
def dump(name,obj): (R/name).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
def tree(p): return {q.relative_to(p).as_posix():sha(q) for q in sorted(p.rglob('*')) if q.is_file()}
m=json.loads((S/'files-manifest.json').read_text())
assert sha(S/'files-manifest.json')=='3d9f79ef82c0fc0751cb1591aecd7d7dfc8ec0cf53057f956f8e25c4727e9195'
assert len(m['files'])==775
rows=[]
for f in m['files']:
 p=(S/f['path']).resolve();assert p.is_relative_to(S.resolve())
 assert p.stat().st_size==f['bytes'] and sha(p)==f['sha256'],f['path']
 rows.append(f)
assert len({r['path'] for r in rows})==775
dump('input-audit.json',{'manifest_sha256':sha(S/'files-manifest.json'),'verified_members':len(rows),'files':rows})
shutil.copy2(S.parent/'S1A-REQ-011.md',R/'request.md')
C=R/'candidate';B=R/'baseline'
assert not C.exists() and not B.exists()
for source,dest in [(S/'candidate-documentation-3.0.0',C),(S/'documentation',B)]:shutil.copytree(source,dest)
cb=tree(C);bb=tree(B)
assert len(cb)==180 and len(bb)==172
ziprows=[r for r in rows if r['path'].endswith('.zip')]
zipaudit=[]
for zrow in ziprows:
 with zipfile.ZipFile(S/zrow['path']) as z:
  names=[i.filename for i in z.infolist() if not i.is_dir()]
  prefix=names[0].split('/')[0]+'/'
  ztree={n[len(prefix):]:digest(z.read(n)) for n in names}
  zipaudit.append({'path':zrow['path'],'sha256':sha(S/zrow['path']),'members':len(names),'wrapper':prefix,'matches_candidate':ztree==cb})
assert any(r['sha256']=='d3d08de09f96996dbd72a709dff4afd078774e2e4dbb354b72e85d13b21f568d' and r['matches_candidate'] for r in zipaudit)
dump('zip-audit.json',zipaudit)
old=json.loads((B/'docs-manifest.json').read_text());new=json.loads((C/'docs-manifest.json').read_text())
changed=[];diff=[]
for r in old['documents']:
 if bb[r['path']]!=cb[r['path']]:
  changed.append({'doc_id':r['doc_id'],'path':r['path'],'before_sha256':bb[r['path']],'candidate_sha256':cb[r['path']]})
  diff.extend(difflib.unified_diff((B/r['path']).read_text(encoding='utf-8').splitlines(True),(C/r['path']).read_text(encoding='utf-8').splitlines(True),fromfile='baseline/'+r['path'],tofile='candidate/'+r['path']))
(R/'independent-owner-diff.patch').write_text(''.join(diff),encoding='utf-8')
dump('comparison.json',{'baseline_files':172,'candidate_files':180,'baseline_library':old['library_release'],'candidate_library':new['library_release'],'live_count':old['count'],'changed_live':changed,'unchanged_live_count':old['count']-len(changed),'deleted_package_paths':sorted(bb.keys()-cb.keys()),'new_package_paths':sorted(cb.keys()-bb.keys()),'changed_package_paths':[p for p in bb.keys()&cb.keys() if bb[p]!=cb[p]],'baseline':bb,'candidate':cb})
env=os.environ.copy()
for name in ['temp','work','literal','cache']:(R/name).mkdir()
env.update(TEMP=str(R/'temp'),TMP=str(R/'temp'),TMPDIR=str(R/'temp'),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',LALAPAY_DOCS_ROOT=str(C),LALAPAY_E0_EVIDENCE_DIR=str(R/'literal'),LALAPAY_E0_FIXTURE_DIR=str(R/'literal'),LALAPAY_VERIFY_WORKDIR=str(R/'work'),XDG_CACHE_HOME=str(R/'cache'))
py=P/'work/.venv/Scripts/python.exe'
jobs=[('focused',[str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(B),'--json',str(R/'focused.json')]),('original-regressions',['-m','unittest','discover','-s',str(C/'scripts'),'-p','test_verify_documentation.py','-v']),('adapted-literal',['-m','unittest','discover','-s',str(C/'scripts'),'-p','test_candidate_literal_acceptance.py','-v']),('static-contract',[str(C/'scripts/test_candidate_contract.py')]),('mechanical',[str(C/'scripts/verify_candidate_contract.py'),'--root',str(C),'--baseline',str(B),'--json',str(R/'mechanical.json')])]
commands=[]
for name,args in jobs:
 argv=[str(py),'-X','utf8','-B',*args];started=datetime.now(timezone.utc).isoformat()
 r=subprocess.run(argv,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 log=R/(name+'.log');log.write_bytes(r.stdout)
 commands.append({'name':name,'argv':argv,'cwd':str(R),'started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'raw_log_sha256':sha(log)})
 print(name,r.returncode,r.stdout.decode('utf-8',errors='replace')[-550:],flush=True)
dump('commands.json',commands)
stable=tree(C)==cb and tree(B)==bb and all(sha(S/r['path'])==r['sha256'] for r in rows)
dump('results.json',{'scope':'Documentary execution; no credentials, TLS keys or services','command_results':{r['name']:r['exit_code'] for r in commands},'775_snapshot_members_and_180_candidate_172_baseline_stable':stable})
assert stable
assert all(r['exit_code']==0 for r in commands)
