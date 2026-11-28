from pathlib import Path
import hashlib,json,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-047';O=Q.parent/'S1A-REQ-046'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest()
pin='2fdfa12b0a02c81b0c530ca49d070e95b569821a1ba5d7c29a64a1ce8bce1eae';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==1274 and len({x['path'] for x in m['files']})==1274
for row in m['files']:
 p=(Q/row['path']).resolve();assert p.is_relative_to(Q.resolve()) and sha(p)==row['sha256'] and ex(p).stat().st_size==row['bytes']
def dump(n,v):
 p=R/n;assert not p.exists();p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
dump('input-audit.json',{'manifest_sha256':pin,'manifest':m});shutil.copy2(Q.parent/'S1A-REQ-047.md',R/'request.md')
shutil.copytree(Q/'application',R/'application');app={x['path']:x['sha256'] for x in m['files'] if x['path'].startswith('application/')};assert len(app)==812 and all(sha(R/n)==h for n,h in app.items());dump('copied-inputs.json',app)
delta=json.loads((Q/'work/dbp/APPLICATION-DELTA.json').read_text());before={x['path']:x['sha256'] for x in json.loads((O/'files-manifest.json').read_text())['files'] if x['path'].startswith('application/')}
actual=[n for n in app if n not in before or before[n]!=app[n]];assert set(actual)=={x['path'] for x in delta['files']} and len(actual)==45
for x in delta['files']:assert x['before_sha256']==before.get(x['path']) and x['after_sha256']==app[x['path']]
dump('application-delta.json',delta)
v=R.parent/'r46/application/vendor';rows=json.loads((R.parent/'r46/dependency-copy.json').read_text())['files'];assert len(rows)==7804
for row in rows:assert sha(v/row['path'])==row['sha256']
for n in ('composer.json','composer.lock'):assert sha(R/'application'/n)==sha(R.parent/'r46/application'/n)
shutil.copytree(v,R/'application/vendor')
for row in rows:assert sha(R/'application/vendor'/row['path'])==row['sha256']
dump('dependency-copy.json',{'origin':str(v),'files':rows})
for n in ('bootstrap/cache','storage/framework/cache/data','storage/framework/sessions','storage/framework/views','storage/framework/testing','storage/logs'):(R/'application'/n).mkdir(parents=True,exist_ok=True)
for n in ('logs','probes','temp','cache','reviewed-diffs'):(R/n).mkdir()
dump('commands.json',[]);shutil.copy2(R.parent/'r46/capture.py',R/'capture.py');shutil.copy2(R.parent/'r45/probes/BoundaryIndependentTest.php',R/'probes/BoundaryIndependentTest.php')
continuity=json.loads((Q/'work/dbp/CONTINUITY.json').read_text());suffix=[]
for row in continuity['live']:
 b=(O/row['path']).read_bytes();a=(Q/row['path']).read_bytes();assert len(b)==row['before_bytes'] and sha(O/row['path'])==row['before_sha256'] and sha(Q/row['path'])==row['after_sha256'] and a.startswith(b);suffix.append(a[len(b):])
assert len(suffix)==15 and len(set(suffix))==1 and suffix[0].count(b'## E0-CHG-A59')==1
(R/'all15-appended-handoffs.md').write_bytes(suffix[0]);dump('continuity.json',continuity)
print(json.dumps({'status':'PASS_PREPARATION','immutable':1274,'app':812,'delta':45,'dependencies':7804,'all15_prefixes':15}))
