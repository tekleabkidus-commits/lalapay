from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,os
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-045';old=Q.parent/'S1A-REQ-044';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278';assert sha(Q/'files-manifest.json')==pin
m=json.loads((Q/'files-manifest.json').read_text());assert len(m['files'])==2373 and len({x['path'] for x in m['files']})==2373
for row in m['files']:
 p=(Q/row['path']).resolve();assert p.is_relative_to(Q.resolve()) and p.stat().st_size==row['bytes'] and sha(p)==row['sha256']
def dump(name,value):
 p=R/name;assert not p.exists();p.write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
dump('input-audit.json',{'manifest_sha256':pin,'manifest':m});shutil.copy2(Q.parent/'S1A-REQ-045.md',R/'request.md')
for folder in ('application','implementation-playbook-1.0.1'):
 assert not (R/folder).exists();shutil.copytree(Q/folder,R/folder)
app={row['path']:row['sha256'] for row in m['files'] if row['path'].startswith('application/')};assert len(app)==773 and all(sha(R/name)==h for name,h in app.items());dump('copied-inputs.json',app)
recon=json.loads((Q/'work/application-errors/INPUT-RECONCILIATION.json').read_text());assert len(recon['changes'])==24 and len(recon['actual_installed_framework_sources'])==9
for row in recon['actual_installed_framework_sources']:assert sha(P/row['path'])==row['sha256'] and (P/row['path']).stat().st_size==row['bytes']
for name in ('composer.json','composer.lock'):assert sha(P/'application'/name)==sha(R/'application'/name)
vendor=P/'application/vendor';target=R/'application/vendor';assert not target.exists();count=0;size=0
for p in vendor.rglob('*'):
 if p.is_file():count+=1;size+=p.stat().st_size
assert count<30000 and size<500000000;print(json.dumps({'immutable_verified':2373,'application_copied':773,'vendor_copy_files':count,'vendor_copy_bytes':size}),flush=True)
shutil.copytree(vendor,target)
vrows=[]
for p in sorted(target.rglob('*')):
 if p.is_file():
  rel=p.relative_to(target);assert sha(p)==sha(vendor/rel);vrows.append({'path':rel.as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
dump('dependency-copy.json',{'at_utc':datetime.now(timezone.utc).isoformat(),'origin':str(vendor),'files':vrows,'scope':'Copied installed dependency bytes into B for isolated execution; no install/update or original vendor mutation.'})
suffixes=[];rows=[]
pre=json.loads((Q/'work/application-errors/R44-PREAPPEND-RECONCILIATION.json').read_text())
for row in pre['live_before']:
 p=Q/row['path'];before=(old/row['path']).read_bytes();raw=p.read_bytes();assert len(before)==row['bytes'] and sha(old/row['path'])==row['sha256'] and raw.startswith(before)
 suffixes.append(raw[len(before):]);rows.append({'path':row['path'],'A56_prefix_bytes':len(before),'A56_prefix_sha256':row['sha256'],'A57_frozen_sha256':sha(p)})
assert len(rows)==15 and len(set(suffixes))==1 and b'## E0-CHG-A57' in suffixes[0];dump('continuity.json',rows);(R/'all15-appended-handoffs.md').write_bytes(suffixes[0])
for folder in ('temp','cache','logs','probes'):(R/folder).mkdir()
dump('commands.json',[])
print(json.dumps({'status':'PASS_PREPARATION','manifest':pin,'new_changed':24,'vendor_files':len(vrows),'all15_prefixes':15,'framework_joins':9}))
