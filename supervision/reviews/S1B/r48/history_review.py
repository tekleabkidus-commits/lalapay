from pathlib import Path
import hashlib,json,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-048';O=Q.parent/'S1A-REQ-047';W=Q/'work/tenant-write-repair'
read=lambda p:json.loads(p.read_bytes())
old={x['path']:x['sha256'] for x in read(O/'files-manifest.json')['files'] if x['path'].startswith('application/')}
commands=read(W/'COMMANDS.json')['commands'];first={x['path']:x['sha256'] for x in read(Q/commands[0]['path']/'inputs.json')}
assert first==old and len(first)==812
allowed={x['path'] for x in read(R/'application-delta.json')['files']};final=read(R/'copied-inputs.json')
for row in commands:
 actual={x['path']:x['sha256'] for x in read(Q/row['path']/'inputs.json')}
 assert {n for n in actual.keys()|final.keys() if actual.get(n)!=final.get(n)} <= allowed
for index,name in [(2,'application/app/Kernel/Tenancy/TenantQueryBuilder.php'),(3,'application/tests/Feature/TenantMutationBoundaryTest.php')]:
 row=commands[index];inputs={x['path']:x['sha256'] for x in read(Q/row['path']/'inputs.json')};before=(W/'blobs'/inputs[name]).read_text();after=(Q/name).read_text()
 diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=row['path']+'/'+name,tofile='048-final/'+name));(R/'reviewed-diffs'/('author-repair-'+Path(name).name+'.diff')).write_text(diff,encoding='utf-8')
 print(diff)
print('PASS: original 812 inputs exactly match frozen047; every interim difference stays within the five reviewed048 paths.')
