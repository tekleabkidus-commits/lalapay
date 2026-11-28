from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,shutil,zipfile
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-048';O=Q.parent/'S1A-REQ-047';W=Q/'work/tenant-write-repair'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
rows=read(W/'COMMANDS.json')['commands'];final=read(R/'copied-inputs.json');cases=[];blobs={p.name:p for p in (W/'blobs').iterdir() if p.is_file()};assert len(blobs)==256
for pin,p in blobs.items():assert sha(p)==pin
helpers={};total=0;used=set()
for row in rows:
 d=Q/row['path'];m=read(d/'command.json');inputs=read(d/'inputs.json');raw=(d/'command.log').read_bytes()
 assert sha(d/'inputs.json')==m['inputs_sha256'] and len(inputs)==m['input_count']==row['input_count'] and m['inputs_unchanged']
 assert sha(d/'command.log')==m['log_sha256']==row['log_sha256'] and m['exit_code']==row['exit_code'] and m['argv']==row['argv'] and m['hash_basis']=='raw subprocess bytes'
 for x in inputs+m.get('extra_inputs',[]):assert sha(blobs[x['sha256']])==x['sha256'] and blobs[x['sha256']].stat().st_size==x['bytes']
 used.update(x['sha256'] for x in inputs+m.get('extra_inputs',[]))
 actual={x['path']:x['sha256'] for x in inputs};assert (actual==final)==row['matches_final']
 assert [n for n in actual if Path(n).name.startswith('.env')]==['application/.env.example'] and actual['application/.env.example']=='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
 changes=[n for n in actual.keys()|final.keys() if actual.get(n)!=final.get(n)]
 h=sha(d/'capture.py');helpers[h]=(d/'capture.py').read_text()
 cases.append({'run':d.name,'exit_code':m['exit_code'],'input_count':len(inputs),'different_from_final':sorted(changes),'final_input_identity':actual==final,'helper_sha256':h,'extra_inputs':m.get('extra_inputs',[]),'raw_log_sha256':sha(d/'command.log'),'log_tail':raw.decode('utf-8',errors='replace')[-5000:]});total+=len(inputs)
assert len(cases)==10 and sum(x['exit_code']!=0 for x in cases)==3
assert any(x['final_input_identity'] and 'OK (380 tests, 4594 assertions)' in x['log_tail'] for x in cases)
for h,content in helpers.items():(R/'reviewed-diffs'/('capture-'+h+'.py')).write_text(content,encoding='utf-8')
delta=read(R/'application-delta.json');diffs=[]
for x in delta['files']:
 name=x['path'];before=(O/name).read_text() if x['before'] else '';after=(Q/name).read_text();diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='047/'+name,tofile='048/'+name));target=R/'reviewed-diffs'/(name.replace('/','__')+'.diff');target.write_text(diff,encoding='utf-8');diffs.append({'path':name,'sha256':sha(target)})
identities=read(W/'SOURCE-IDENTITIES.json');sources=identities['sources'];assert len(sources)==3;catalog={x['path']:x for x in csv.DictReader((P/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
for x in sources:
 b=(Q/x['copy']).read_bytes();assert hashlib.sha256(b).hexdigest()==x['sha256']==sha(P/x['path'])==catalog[x['path'].split('/',1)[1]]['sha256'] and len(b)==x['bytes']
for x in identities['actual_framework_inputs']:
 assert sha(Q/x['copy'])==x['sha256']==sha(R/x['path']) and (Q/x['copy']).stat().st_size==x['bytes']
old=read(O/'files-manifest.json');assert len(old['files'])==1274
for x in old['files']:assert sha(O/x['path'])==x['sha256'] and ex(O/x['path']).stat().st_size==x['bytes']
base=R.parent/'r47';seal=base/'REVIEW-EVIDENCE-SHA256.json';assert sha(seal)=='ed565714f09dcfba83eb585f906a4e5ac1453bc874be8e9c32be545becd9f9d2';s=read(seal)['files'];assert len(s)==85
for x in s:assert sha(base/x['path'])==x['sha256'] and ex(base/x['path']).stat().st_size==x['bytes']
assert sha(P/'outputs/LalaPay-E0-Tenant-Context-Database-Proof-Checkpoint-047.zip')=='eaaaa26973b72cc5885416da2e0f69a9161e23018449eb09a7beffa7eeaad4a8'
continuity=read(W/'CONTINUITY.json');body=(W/'HANDOFF-APPEND.md').read_bytes();assert sha(W/'HANDOFF-APPEND.md')==continuity['append_sha256']
for x in continuity['live']:
 b=(O/x['path']).read_bytes();a=(Q/x['path']).read_bytes();assert a==b+body and len(b)==x['before_bytes'] and sha(O/x['path'])==x['before_sha256'] and a.count(b'## E0-CHG-A60 ')==1
 assert len(a)==x['after_bytes'] and sha(Q/x['path'])==x['after_sha256']
assert len(continuity['live'])==15 and len(used)==241 and set(blobs)-used=={x['before_sha256'] for x in continuity['live']}
lock=read(R/'application/composer.lock');lp={x['name']:x for x in lock['packages']+lock['packages-dev']};installed=read(R/'application/vendor/composer/installed.json')['packages'];assert set(lp)=={x['name'] for x in installed}
for x in installed:
 y=lp[x['name']];assert x['version']==y['version'] and x.get('source',{}).get('reference')==y.get('source',{}).get('reference') and x.get('dist',{}).get('reference')==y.get('dist',{}).get('reference')
assert sha(W/'probes/TenantWriteIndependentTest.php')==sha(R/'probes/TenantWriteIndependentTest.php')==sha(base/'probes/TenantWriteIndependentTest.php')
assert sha(R/'probes/BoundaryIndependentTest.php')==sha(R.parent/'r45/probes/BoundaryIndependentTest.php')
before=read(W/'tenant-write-results-before.json');after=read(W/'tenant-write-results.json');independent=read(R/'tenant-write-results.json')
assert before['pdo_calls']==after['pdo_calls']==independent['pdo_calls']==0 and len(before['cases'])==len(after['cases'])==len(independent['cases'])==5
assert all(not x['rejected'] and len(x['pretend_queries'])==1 for x in before['cases'].values())
assert all(x['rejected'] and not x['pretend_queries'] for x in after['cases'].values()) and after==independent
receipt=P/'evidence/e0/resumed/tenant-mutation-repair048-freeze-verification.json';assert sha(receipt)=='77186bdbc0d06fa389b839ef3b10f8b08325cc46fe7d4a6c6480a47915dbb840';shutil.copy2(receipt,R/receipt.name)
z=P/'outputs/LalaPay-E0-Tenant-Mutation-Repair-Checkpoint-048.zip';assert z.stat().st_size==4307821 and sha(z)=='f8ec0a86439c20615d183368384d73a4aebad3cc6cfead739feefbc09862ff8e'
manifest=read(Q/'files-manifest.json');assert len(manifest['files'])==1245 and sha(Q/'files-manifest.json')=='865a5efc209a8c8e6722bd1b59c8ad090b2cc13b1c36cffcf45456d8a6b159e7'
with zipfile.ZipFile(z) as archive:
 names=archive.namelist();expected={x['path'] for x in manifest['files']}|{'files-manifest.json','S1A-REQ-048.md'};assert len(names)==len(set(names))==1247 and set(names)==expected
 for n in names:assert archive.read(n)==ex(Q.parent/n if n=='S1A-REQ-048.md' else Q/n).read_bytes()
out=R/'evidence-audit.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS_EVIDENCE_AUDIT','author_commands':cases,'verified_input_joins':total,'unique_verified_blobs':256,'run_input_blobs':241,'prior_handoff_blobs':15,'helper_versions':list(helpers),'application_diffs':diffs,'approved_source_joins':sources,'old047_frozen_preserved':1274,'r47_evidence_preserved':85,'all15_A59_prefixes_single_A60':True,'locked_packages':len(installed),'inspected_framework_identities':identities['actual_framework_inputs'],'new_zip_byte_comparisons':1247,'new_zip_sha256':sha(z),'original_probe_before_after_verified':True,'scope':'Provenance and preservation; no DB/source/qualified/stage acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_EVIDENCE_AUDIT','author_runs':10,'author_nonzero':3,'blobs':256,'input_joins':total,'source_joins':3,'old047_frozen':1274,'r47_seal':85,'all15_A60':15,'zip_members':1247,'helper_versions':len(helpers)}))
