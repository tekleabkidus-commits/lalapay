from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,shutil,zipfile
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-046';O=Q.parent/'S1A-REQ-045';W=Q/'work/application-errors-repair'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
pre=read(W/'PRE-FREEZE-RECONCILIATION.json');m=read(Q/'files-manifest.json');cases=[];final={x['path']:x['sha256'] for x in pre['application_files']}
diffdir=R/'reviewed-diffs';diffdir.mkdir();deltas=[]
for row in pre['commands']:
 meta=Q/row['metadata']['path'];d=meta.parent;record=read(meta);raw=ex(d/'command.log').read_bytes()
 assert sha(meta)==row['metadata']['sha256'] and sha(d/'command.log')==row['raw_log']['sha256']==record['log_sha256']
 assert record['exit_code']==row['exit_code'] and record['input_changes']==[] and len(record['files'])==776
 for x in record['files']:
  p=d/'inputs'/x['path'];assert sha(p)==x['sha256'] and ex(p).stat().st_size==x['bytes']
 assert [x for x in record['files'] if Path(x['path']).name.startswith('.env')]==[x for x in record['files'] if x['path']=='application/.env.example']
 assert next(x['sha256'] for x in record['files'] if x['path']=='application/.env.example')=='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433'
 assert sha(Q/row['helper']['path'])==record['helper_sha256']==row['helper']['sha256']
 for x in record.get('extra_inputs',[]):assert sha(d/'extra-inputs'/x['path'])==x['sha256']==sha(R/'probes/BoundaryIndependentTest.php')
 changed=[x['path'] for x in record['files'] if x['sha256']!=final[x['path']]]
 for name in changed:
  delta=''.join(difflib.unified_diff(ex(d/'inputs'/name).read_text().splitlines(True),(Q/name).read_text().splitlines(True),fromfile=d.name+'/'+name,tofile='frozen046/'+name));target=diffdir/(d.name+'__'+Path(name).name+'.diff');target.write_text(delta,encoding='utf-8');deltas.append({'run':d.name,'path':name,'diff_sha256':sha(target)})
 cases.append({'run':d.name,'exit_code':record['exit_code'],'argv':record['argv'],'log_sha256':sha(d/'command.log'),'log_tail':raw.decode('utf-8',errors='replace')[-850:],'input_count':776,'different_from_final':changed,'extra_inputs':record.get('extra_inputs',[]),'helper_sha256':record['helper_sha256']})
assert len(cases)==10 and sum(x['exit_code']!=0 for x in cases)==1
assert any('OK (352 tests, 4031 assertions)' in x['log_tail'] and not x['different_from_final'] for x in cases)
control=read(W/'public-example-control/RESULT.json');assert [x['exit_code'] for x in control['commands']]==[1,0]
for c in control['commands']:assert sha(W/'public-example-control'/(c['label']+'.log'))==c['log_sha256']
for n in ('APP045-F01','APP045-F02'):assert pre['findings'][n]=='OPEN_REPAIR_PROPOSED'
for name,pin in pre['pins'].items():assert sha(Q/name)==pin
old=read(O/'files-manifest.json');assert len(old['files'])==2373
for row in old['files']:assert sha(O/row['path'])==row['sha256']
for folder,seal,count in [('r45','REVIEW-EVIDENCE-SHA256.json',51),('fex03','REVIEW-SHA256.json',28)]:
 base=R.parent/folder;rows=read(base/seal)['files'];assert len(rows)==count
 for row in rows:assert sha(base/row['path'])==row['sha256'] and ex(base/row['path']).stat().st_size==row['bytes']
assert sha(P/'outputs/LalaPay-E0-Application-Errors-Correlation-Redaction-Checkpoint-045.zip')=='62fb87feb97136f74523ed308e47f100d14947da3b3ef69746eed932afc809c1'
lock=read(R/'application/composer.lock');installed=read(R/'application/vendor/composer/installed.json')['packages'];lp={x['name']:x for x in lock['packages']+lock['packages-dev']};assert set(lp)=={x['name'] for x in installed}
for x in installed:
 y=lp[x['name']];assert x['version']==y['version'] and x.get('source',{}).get('reference')==y.get('source',{}).get('reference') and x.get('dist',{}).get('reference')==y.get('dist',{}).get('reference')
priorproof=read(O/'work/application-errors/INPUT-RECONCILIATION.json');framework=[]
for row in priorproof['actual_installed_framework_sources']:
 assert sha(R/row['path'])==row['sha256'];framework.append(row)
source=read(Q/'work/foundation-db-proof/SOURCE-IDENTITIES.json');catalog={x['path']:x for x in csv.DictReader((P/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))};joins=[]
for row in source['selected_inputs']:
 if row['path'].startswith('implementation-playbook-1.0.1/'):
  assert sha(Q/row['path'])==row['sha256']==catalog[row['path'].split('/',1)[1]]['sha256'];joins.append(row)
assert len(joins)==17
entry=(Q/'work/application_errors_repair_checkpoint.md').read_bytes().replace(b'\r\n',b'\n').strip()
for row in pre['live_before']:
 b=(O/row['path']).read_bytes();a=(Q/row['path']).read_bytes();assert a.startswith(b) and a[len(b):].replace(b'\r\n',b'\n').strip()==entry and a.count(b'## E0-CHG-A58 ')==1
assert len(pre['live_before'])==15
receipt=P/'evidence/e0/resumed/application-errors046-freeze-verification.json';assert sha(receipt)=='12a3824fe727e7ba182fce854dbade574e134285515304ac3bb1f22fbbf9e25b'
supp=[]
for name in ('evidence/e0/resumed/application-errors046-freeze-verification.json','work/application-errors-repair/verify_repair.py'):
 target=R/Path(name).name;shutil.copy2(P/name,target);supp.append({'path':name,'copy':target.name,'sha256':sha(target)})
z=P/'outputs/LalaPay-E0-Application-Logging-Repair-Checkpoint-046.zip';assert sha(z)=='c1bbe8fae4e9c84992fa2675858fa6a827ab9d2682c54a4685cc03f44ee24b69' and z.stat().st_size==8296805
with zipfile.ZipFile(z) as archive:
 names=archive.namelist();assert len(names)==len(set(names))==8869
 for name in names:
  p=(P/name).resolve();assert p.is_relative_to(P.resolve()) and archive.read(name)==ex(p).read_bytes()
assert m['recovery']['prior_exact_copies_preserved']+m['recovery']['missing_copies_completed']==8865
assert sum(len(str((Q/x['path']).resolve()))>=260 for x in m['files'])==41
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS_EVIDENCE_AUDIT','author_commands':cases,'reviewed_input_deltas':deltas,'author_public_example_controls_verified':[1,0],'locked_package_version_source_dist_joins':len(installed),'prior_framework_joins':framework,'approved_source_joins':joins,'original045_frozen_preserved':2373,'original045_sealed_evidence_preserved':51,'original045_zip_hash_preserved':True,'fex03_sealed_evidence_preserved':28,'all15_A57_prefixes_single_identical_A58':True,'new046_zip_members_byte_compared':8869,'new046_zip_sha256':sha(z),'supplemental_inputs':supp,'freeze_recovery_record':m['recovery'],'freeze_recovery_qualification':'Final bytes and single append independently verified; partial-copy counts and original interruption are retained author provenance, not a B-observed interrupted run.','scope':'Isolated application repair review only; no DB/environment/source/stage authority; no current application equality asserted while A authors next work.'}
out=R/'evidence-audit.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_EVIDENCE_AUDIT','author_runs':10,'failed_static_retained':1,'snapshot_inputs_verified':7760,'source_joins':17,'framework_joins':9,'locked_packages':len(installed),'all15_prefixes_single_append':15,'zip_byte_comparisons':8869,'old045_inputs':2373,'old045_evidence':51,'fex03_evidence':28}))
