from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];sha=lambda b:hashlib.sha256(b).hexdigest()
for number,directory,expected,count,runnable in [('042','review-042','2760144ae317d616bd0b93fb24e115a0b71ce7cdb2dc2cd7ffc2eeca92e2f63b',2255,False)]:
 request=root/('supervision/requests/S2A/S2A-REQ-'+number);out=own/directory;data=(request/'SNAPSHOT-MANIFEST.json').read_bytes();assert sha(data)==expected;manifest=json.loads(data);assert len(manifest['files'])==count and not out.exists();out.mkdir();seen=set();delta=[];diffs=[]
 for row in manifest['files']:
  rel=Path(row['path']);assert not rel.is_absolute() and '..' not in rel.parts and row['path'] not in seen;seen.add(row['path']);b=(request/'snapshot'/rel).read_bytes();assert sha(b)==row['sha256'] and len(b)==row['bytes'];p=out/'snapshot'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);assert sha(p.read_bytes())==row['sha256']
  if rel.parts[0]=='frontend' and 'dist' not in rel.parts:
   if runnable:p=out/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
   prior=own/'review-041/snapshot'/rel;old=prior.read_bytes() if prior.exists() else None;state='UNCHANGED' if old==b else 'ADDED' if old is None else 'CHANGED';delta.append({'path':rel.as_posix(),'state':state,'old_sha256':sha(old) if old is not None else None,'sha256':sha(b)})
   if state!='UNCHANGED':diffs.append(''.join(difflib.unified_diff((old or b'').decode('utf-8').splitlines(True),b.decode('utf-8').splitlines(True),fromfile='REQ041/'+rel.as_posix(),tofile='REQ'+number+'/'+rel.as_posix())))
 if runnable:
  catalog=Path('implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md');assert catalog.as_posix() in seen;b=(out/'snapshot'/catalog).read_bytes();assert sha(b)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557';p=out/catalog;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 assert len(delta)==142 and sum(r['state']!='UNCHANGED' for r in delta)==0
 (out/'SNAPSHOT-MANIFEST.json').write_bytes(data);(out/('S2A-REQ-'+number+'.md')).write_bytes((request.parent/('S2A-REQ-'+number+'.md')).read_bytes());(out/'SOURCE-DELTA.diff').write_text('\n'.join(diffs),encoding='utf-8')
 result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':expected,'verified_files':len(seen),'frontend_inputs':len(delta),'frontend_delta':delta,'qualification':'Source042 captured only; checkout session/support/embedding meanings pending. Same142frontend inputs as041; no runtime copy, checks or resources.'};(out/'CAPTURE-RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'request':number,'files':len(seen),'frontend_inputs':len(delta),'changes':[r for r in delta if r['state']!='UNCHANGED']},indent=2))
