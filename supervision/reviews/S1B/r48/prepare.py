from pathlib import Path
import hashlib,json,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-048';O=Q.parent/'S1A-REQ-047'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest()
pin='865a5efc209a8c8e6722bd1b59c8ad090b2cc13b1c36cffcf45456d8a6b159e7';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==1245 and len({x['path'] for x in m['files']})==1245
for x in m['files']:
 p=(Q/x['path']).resolve();assert p.is_relative_to(Q.resolve()) and sha(p)==x['sha256'] and ex(p).stat().st_size==x['bytes']
def dump(n,v):
 p=R/n;assert not p.exists();p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
dump('input-audit.json',{'manifest_sha256':pin,'manifest':m});shutil.copy2(Q.parent/'S1A-REQ-048.md',R/'request.md');shutil.copytree(Q/'application',R/'application')
app={x['path']:x['sha256'] for x in m['files'] if x['path'].startswith('application/')};assert len(app)==815 and all(sha(R/n)==h for n,h in app.items());dump('copied-inputs.json',app)
before={x['path']:x['sha256'] for x in json.loads((O/'files-manifest.json').read_text())['files'] if x['path'].startswith('application/')};delta=json.loads((Q/'work/tenant-write-repair/APPLICATION-DELTA.json').read_text())
assert {n for n in app if app[n]!=before.get(n)}=={x['path'] for x in delta['files']} and len(delta['files'])==5
for x in delta['files']:assert (x['before']['sha256'] if x['before'] else None)==before.get(x['path']) and x['after']['sha256']==app[x['path']]
dump('application-delta.json',delta)
v=R.parent/'r47/application/vendor';rows=json.loads((R.parent/'r47/dependency-copy.json').read_text())['files'];assert len(rows)==7804
for x in rows:assert sha(v/x['path'])==x['sha256']
for n in ('composer.json','composer.lock'):assert sha(R/'application'/n)==sha(R.parent/'r47/application'/n)
shutil.copytree(v,R/'application/vendor')
for x in rows:assert sha(R/'application/vendor'/x['path'])==x['sha256']
dump('dependency-copy.json',{'origin':str(v),'files':rows})
for n in ('bootstrap/cache','storage/framework/cache/data','storage/framework/sessions','storage/framework/views','storage/framework/testing','storage/logs'):(R/'application'/n).mkdir(parents=True,exist_ok=True)
for n in ('logs','probes','temp','cache','reviewed-diffs'):(R/n).mkdir()
dump('commands.json',[]);shutil.copy2(R.parent/'r47/capture.py',R/'capture.py')
for folder,name in [('r45','BoundaryIndependentTest.php'),('r47','TenantWriteIndependentTest.php')]:shutil.copy2(R.parent/folder/'probes'/name,R/'probes'/name)
c=json.loads((Q/'work/tenant-write-repair/CONTINUITY.json').read_text());suffix=[]
for x in c['live']:
 b=(O/x['path']).read_bytes();a=(Q/x['path']).read_bytes();assert len(b)==x['before_bytes'] and sha(O/x['path'])==x['before_sha256'] and sha(Q/x['path'])==x['after_sha256'] and a.startswith(b);suffix.append(a[len(b):])
assert len(suffix)==15 and len(set(suffix))==1 and suffix[0].count(b'## E0-CHG-A60')==1
(R/'all15-appended-handoffs.md').write_bytes(suffix[0]);dump('continuity.json',c)
print(json.dumps({'status':'PASS_PREPARATION','immutable':1245,'app':815,'delta':5,'dependencies':7804,'all15_prefixes':15}))
