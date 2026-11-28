from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,re,difflib,shutil,zipfile
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-047';O=Q.parent/'S1A-REQ-046';W=Q/'work/dbp'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
rows=read(W/'COMMANDS.json')['commands'];final=read(R/'copied-inputs.json');cases=[];blobs={p.name:p for p in (W/'blobs').iterdir() if p.is_file()};assert len(blobs)==245
for pin,p in blobs.items():assert sha(p)==pin
helpers={};total=0
for row in rows:
 d=Q/row['path'];m=read(d/'command.json');inputs=read(d/'inputs.json');raw=(d/'command.log').read_bytes()
 assert sha(d/'inputs.json')==m['inputs_sha256'] and len(inputs)==m['input_count']==row['input_count'] and m['inputs_unchanged']
 assert sha(d/'command.log')==m['log_sha256']==row['raw_log_sha256'] and m['exit_code']==row['exit_code'] and m['argv']==row['argv']
 for x in inputs+m.get('extra_inputs',[]):assert sha(blobs[x['sha256']])==x['sha256'] and blobs[x['sha256']].stat().st_size==x['bytes']
 actual={x['path']:x['sha256'] for x in inputs};assert (actual==final)==row['application_matches_final']
 assert [n for n in actual if Path(n).name.startswith('.env')]==['application/.env.example'] and actual['application/.env.example']=='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
 changes=[n for n in actual.keys()|final.keys() if actual.get(n)!=final.get(n)]
 h=sha(d/'capture.py');helpers[h]=(d/'capture.py').read_text()
 cases.append({'run':d.name,'exit_code':m['exit_code'],'input_count':len(inputs),'different_from_final':sorted(changes),'final_input_identity':actual==final,'helper_sha256':h,'extra_inputs':m.get('extra_inputs',[]),'raw_log_sha256':sha(d/'command.log'),'log_tail':raw.decode('utf-8',errors='replace')[-1500:]});total+=len(inputs)
assert len(cases)==16 and sum(x['exit_code']!=0 for x in cases)==7
assert any(x['final_input_identity'] and 'OK (372 tests, 4332 assertions)' in x['log_tail'] for x in cases)
assert any(x['exit_code']==0 and 'Deprecations' in x['log_tail'] for x in cases)
for h,text in helpers.items():(R/'reviewed-diffs'/('capture-'+h+'.py')).write_text(text,encoding='utf-8')
delta=read(W/'APPLICATION-DELTA.json');diffs=[]
for x in delta['files']:
 name=x['path'];before=(O/name).read_text() if x['before_sha256'] else '';after=(Q/name).read_text();diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='046/'+name,tofile='047/'+name));target=R/'reviewed-diffs'/(name.replace('/','__')+'.diff');target.write_text(diff,encoding='utf-8');diffs.append({'path':name,'sha256':sha(target)})
sources=read(W/'SOURCE-IDENTITIES.json')['sources'];assert len(sources)==17;catalog={x['path']:x for x in csv.DictReader((P/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
for x in sources:
 b=(Q/x['copy']).read_bytes();assert hashlib.sha256(b).hexdigest()==x['sha256']==sha(P/x['path'])==catalog[x['path'].split('/',1)[1]]['sha256'] and len(b)==x['bytes']
 headings=[{'line':i,'heading':line} for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1) if re.match(r'^#{1,4} ',line)];assert headings==x['actual_headings']
old=read(O/'files-manifest.json');assert len(old['files'])==8865
for x in old['files']:assert sha(O/x['path'])==x['sha256']
for folder,seal,count in [('r46','REVIEW-EVIDENCE-SHA256.json',58),('r45','REVIEW-EVIDENCE-SHA256.json',51),('fex03','REVIEW-SHA256.json',28)]:
 base=R.parent/folder;s=read(base/seal)['files'];assert len(s)==count
 for x in s:assert sha(base/x['path'])==x['sha256'] and ex(base/x['path']).stat().st_size==x['bytes']
assert sha(P/'outputs/LalaPay-E0-Application-Logging-Repair-Checkpoint-046.zip')=='c1bbe8fae4e9c84992fa2675858fa6a827ab9d2682c54a4685cc03f44ee24b69'
continuity=read(W/'CONTINUITY.json');body=(W/'HANDOFF-APPEND.md').read_bytes();assert sha(W/'HANDOFF-APPEND.md')==continuity['append_sha256']
for x in continuity['live']:
 b=(O/x['path']).read_bytes();a=(Q/x['path']).read_bytes();assert a==b+body and len(b)==x['before_bytes'] and sha(O/x['path'])==x['before_sha256'] and a.count(b'## E0-CHG-A59 ')==1
assert len(continuity['live'])==15
lock=read(R/'application/composer.lock');lp={x['name']:x for x in lock['packages']+lock['packages-dev']};installed=read(R/'application/vendor/composer/installed.json')['packages'];assert set(lp)=={x['name'] for x in installed}
for x in installed:
 y=lp[x['name']];assert x['version']==y['version'] and x.get('source',{}).get('reference')==y.get('source',{}).get('reference') and x.get('dist',{}).get('reference')==y.get('dist',{}).get('reference')
framework=[]
for name in ('Illuminate/Database/Eloquent/Builder.php','Illuminate/Database/Eloquent/Model.php','Illuminate/Database/Connection.php','Illuminate/Database/PostgresConnection.php','Illuminate/Database/Concerns/ManagesTransactions.php','Illuminate/Database/Query/Grammars/PostgresGrammar.php'):
 p=R/'application/vendor/laravel/framework/src'/name;framework.append({'path':'application/vendor/laravel/framework/src/'+name,'sha256':sha(p)})
receipt=P/'evidence/e0/resumed/context-db-proof047-freeze-verification.json';assert sha(receipt)=='ae56eb4e8f46ba672baae9ad21bf12a72fd1777e5158cd9199f599a471667478';shutil.copy2(receipt,R/receipt.name)
z=P/'outputs/LalaPay-E0-Tenant-Context-Database-Proof-Checkpoint-047.zip';assert z.stat().st_size==4918587 and sha(z)=='eaaaa26973b72cc5885416da2e0f69a9161e23018449eb09a7beffa7eeaad4a8'
manifest=read(Q/'files-manifest.json')
with zipfile.ZipFile(z) as archive:
 names=archive.namelist();expected={x['path'] for x in manifest['files']}|{'files-manifest.json','S1A-REQ-047.md'};assert len(names)==len(set(names))==1276 and set(names)==expected
 for n in names:assert archive.read(n)==ex(Q.parent/n if n=='S1A-REQ-047.md' else Q/n).read_bytes()
out=R/'evidence-audit.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS_EVIDENCE_AUDIT','author_commands':cases,'verified_input_joins':total,'unique_verified_blobs':245,'helper_versions':list(helpers),'application_diffs':diffs,'approved_source_joins':sources,'old046_frozen_preserved':8865,'r46_evidence_preserved':58,'r45_evidence_preserved':51,'fex03_evidence_preserved':28,'all15_A58_prefixes_single_A59':True,'scoped046_acceptance_reconciled_once':True,'locked_packages':len(installed),'inspected_framework_identities':framework,'new_zip_byte_comparisons':1276,'new_zip_sha256':sha(z),'scope':'Provenance and preservation only. DBP047-F01 remains OPEN; no DB/source/qualified/stage acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_EVIDENCE_AUDIT','author_runs':16,'author_nonzero':7,'blobs':245,'input_joins':total,'source_joins':17,'old046_frozen':8865,'r46_seal':58,'r45_seal':51,'fex03_seal':28,'all15_A59':15,'zip_members':1276,'helper_versions':len(helpers)}))
