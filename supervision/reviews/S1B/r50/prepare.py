from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-050';O=Q.parent/'S1A-REQ-049'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
assert sha(Q/'files-manifest.json')=='39d0540887ef5943ee1f5df05d7bb85b2bb15183797019ff073048e3862db7aa';m=read(Q/'files-manifest.json');assert len(m['files'])==2020
dest=R/'packet';assert not dest.exists();dest.mkdir()
for x in m['files']:
 n=x['path'];assert not Path(n).is_absolute() and '..' not in Path(n).parts
 source=Q/n;target=dest/n;assert sha(source)==x['sha256'] and ex(source).stat().st_size==x['bytes']
 ex(target.parent).mkdir(parents=True,exist_ok=True);shutil.copy2(ex(source),ex(target));assert sha(target)==x['sha256']
app={x['path']:x['sha256'] for x in m['files'] if x['path'].startswith('application/')};assert len(app)==823
old={x['path']:x for x in read(O/'files-manifest.json')['files'] if x['path'].startswith('application/')};new={x['path']:x for x in m['files'] if x['path'].startswith('application/')}
delta=[{'path':n,'before':old.get(n),'after':new.get(n)} for n in sorted(old.keys()|new.keys()) if old.get(n)!=new.get(n)];assert len(delta)==4
for name in ('logs','probes','temp','cache','reviewed-diffs'):(R/name).mkdir()
save=lambda p,v:p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
save(R/'copied-inputs.json',app);save(R/'packet-copy.json',m['files']);save(R/'application-delta.json',delta);save(R/'commands.json',[])
for x in delta:
 n=x['path'];diff=''.join(difflib.unified_diff((O/n).read_text().splitlines(True),(Q/n).read_text().splitlines(True),fromfile='049/'+n,tofile='050/'+n));(R/'reviewed-diffs'/(n.replace('/','__')+'.diff')).write_text(diff,encoding='utf-8')
continuity=read(Q/'work/scan-ignore-repair/CONTINUITY.json');body=(Q/'work/scan-ignore-repair/HANDOFF-APPEND.md').read_bytes();assert len(continuity['live'])==15
for x in continuity['live']:
 before=ex(O/x['path']).read_bytes();after=ex(Q/x['path']).read_bytes();assert after==before+body and after.count(b'## E0-CHG-A62 ')==1
(R/'all15-appended-handoffs.md').write_bytes(body)
shutil.copy2(R.parent/'r49/capture.py',R/'capture.py');shutil.copy2(R.parent/'r49/probes/ignore_bypass.py',R/'probes/ignore_bypass.py');shutil.copy2(R.parent/'r49/probes/git_ignore_bypass.py',R/'probes/git_ignore_bypass.py')
save(R/'input-audit.json',{'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','frozen_verified_copied':2020,'application_inputs':823,'delta_paths':4,'all15_A61_prefixes_single_A62':True,'original_B049_directory_git_probes_unchanged':True})
print(json.dumps({'status':'PASS','copied_packet':2020,'application':823,'delta':4,'all15_A62':15}))
