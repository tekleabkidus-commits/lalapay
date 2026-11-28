from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-046';old=Q.parent/'S1A-REQ-045'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
extended=lambda p:Path('\\\\?\\'+str(p.resolve()))
pin='90b69617071b9ca841fd32a612e60b1987a0f413a81441c7e6aee1ce303c16b9';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==8865 and len({r['path'] for r in m['files']})==8865
for row in m['files']:
 p=(Q/row['path']).resolve();assert p.is_relative_to(Q.resolve());p=extended(p);assert p.stat().st_size==row['bytes'] and sha(p)==row['sha256']
def dump(n,v):
 p=R/n;assert not p.exists();p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
dump('input-audit.json',{'manifest_sha256':pin,'manifest':m});shutil.copy2(Q.parent/'S1A-REQ-046.md',R/'request.md')
for name in ('application','implementation-playbook-1.0.1'):
 assert not (R/name).exists();shutil.copytree(Q/name,R/name)
app={r['path']:r['sha256'] for r in m['files'] if r['path'].startswith('application/')};assert len(app)==776 and all(sha(R/n)==s for n,s in app.items());dump('copied-inputs.json',app)
before={r['path']:r['sha256'] for r in json.loads((old/'files-manifest.json').read_text())['files'] if r['path'].startswith('application/')}
dump('application-delta.json',{'changed':[n for n in before if before[n]!=app[n]],'added':[n for n in app if n not in before],'unchanged':sum(before[n]==app[n] for n in before)})
vendor=R.parent/'r45/application/vendor';target=R/'application/vendor';v=json.loads((R.parent/'r45/dependency-copy.json').read_text())['files']
assert len(v)==7804
for row in v:assert sha(vendor/row['path'])==row['sha256']
for name in ('composer.json','composer.lock'):assert sha(R/'application'/name)==sha(R.parent/'r45/application'/name)
shutil.copytree(vendor,target)
for row in v:assert sha(target/row['path'])==row['sha256']
dump('dependency-copy.json',{'origin':str(vendor),'files':v,'scope':'Reuse of verified B045 dependency bytes; no install/update.'})
for name in ('bootstrap/cache','storage/framework/cache/data','storage/framework/sessions','storage/framework/views','storage/framework/testing','storage/logs'):(R/'application'/name).mkdir(parents=True,exist_ok=True)
for name in ('logs','probes','temp','cache'):(R/name).mkdir()
dump('commands.json',[]);shutil.copy2(R.parent/'r45/capture.py',R/'capture.py');shutil.copy2(R.parent/'r45/probes/BoundaryIndependentTest.php',R/'probes/BoundaryIndependentTest.php')
pre=json.loads((Q/'work/application-errors-repair/PRE-FREEZE-RECONCILIATION.json').read_text());suffix=[];continuity=[]
for row in pre['live_before']:
 b=(old/row['path']).read_bytes();a=(Q/row['path']).read_bytes();assert len(b)==row['bytes'] and sha(old/row['path'])==row['sha256'] and a.startswith(b);suffix.append(a[len(b):]);continuity.append(row)
assert len(suffix)==15 and len(set(suffix))==1 and suffix[0].count(b'## E0-CHG-A58')==1
(R/'all15-appended-handoffs.md').write_bytes(suffix[0]);dump('continuity.json',continuity)
print(json.dumps({'status':'PASS_PREPARATION','immutable_files':8865,'copied_application':776,'copied_dependencies':7804,'all15_prefixes':15,'probe_sha256':sha(R/'probes/BoundaryIndependentTest.php'),'delta':json.loads((R/'application-delta.json').read_text())}))
