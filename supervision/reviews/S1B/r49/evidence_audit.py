from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,shutil,zipfile,sys
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-049';O=Q.parent/'S1A-REQ-048';W=Q/'work/scans'
ex=lambda p:Path('\\\\?\\'+str(p.resolve()));sha=lambda p:hashlib.sha256(ex(p).read_bytes()).hexdigest();read=lambda p:json.loads(ex(p).read_bytes())
sys.path.insert(0,str(R/'packet/application/tooling/security'))
from scan_policy import composer_result,npm_result
final=read(R/'copied-inputs.json');rows=read(W/'FINAL-COMMANDS.json')['commands'];blobs={p.name:p for p in (W/'blobs').iterdir() if p.is_file()};assert len(blobs)==276
for pin,p in blobs.items():assert sha(p)==pin
cases=[];used=set();total=0;helpers={}
for row in rows:
 d=Q/row['path'];m=read(d/'command.json');inputs=read(d/'inputs.json');raw=(d/'command.log').read_bytes()
 assert sha(d/'inputs.json')==m['inputs_sha256']==row['inputs_sha256'] and len(inputs)==m['input_count']==row['input_count'] and m['inputs_unchanged']
 assert sha(d/'command.log')==m['log_sha256']==row['log_sha256'] and m['exit_code']==row['exit_code'] and m['argv']==row['argv'] and m['hash_basis']=='raw subprocess bytes'
 for x in inputs+m.get('extra_inputs',[]):assert sha(blobs[x['sha256']])==x['sha256'] and blobs[x['sha256']].stat().st_size==x['bytes']
 used.update(x['sha256'] for x in inputs+m.get('extra_inputs',[]));actual={x['path']:x['sha256'] for x in inputs}
 assert (actual==final)==row['matches_final'] and [n for n in actual if Path(n).name.startswith('.env')]==['application/.env.example']
 h=sha(d/'capture.py');helpers[h]=(d/'capture.py').read_text();changes=sorted(n for n in actual.keys()|final.keys() if actual.get(n)!=final.get(n))
 cases.append({'run':d.name,'exit_code':m['exit_code'],'input_count':len(inputs),'different_from_final':changes,'final_input_identity':actual==final,'helper_sha256':h,'extra_inputs':m.get('extra_inputs',[]),'raw_log_sha256':sha(d/'command.log'),'log_tail':raw.decode('utf-8',errors='replace')[-1800:]});total+=len(inputs)
assert len(cases)==13 and sum(x['exit_code']!=0 for x in cases)==4 and len(used)==261
prep=W/'runs/20260909T213602-initial-secret-scan-c82394';assert (prep/'PREPARATION-FAILURE.md').is_file() and (prep/'capture.py').is_file() and not (prep/'command.json').exists() and not (prep/'inputs.json').exists() and not (prep/'command.log').exists()
for h,content in helpers.items():(R/'reviewed-diffs'/('capture-'+h+'.py')).write_text(content,encoding='utf-8')
delta=read(R/'application-delta.json');assert delta==read(W/'FINAL-APPLICATION-DELTA.json')['files'];allowed={x['path'] for x in delta};assert all(set(x['different_from_final'])<=allowed for x in cases)
for x in delta:
 name=x['path'];before=(O/name).read_text() if x['before'] else '';after=(Q/name).read_text();diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='048/'+name,tofile='049/'+name));(R/'reviewed-diffs'/(name.replace('/','__')+'.diff')).write_text(diff,encoding='utf-8')
catalog={x['path']:x for x in csv.DictReader((P/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))};sources=read(W/'FINAL-SOURCE-IDENTITIES.json')['sources'];assert len(sources)==6
for x in sources:
 tail=x['path'].split('docs-engineering/',1)[1]
 assert sha(Q/x['path'])==x['sha256']==sha(P/x['path'])==sha(P/'documentation/docs-engineering'/tail)==catalog[x['path'].split('/',1)[1]]['sha256'] and (Q/x['path']).stat().st_size==x['bytes']
old_pins=read(O/'application/docs/governance/secret-contract-source-pins.json')['sources'];new_pins=read(Q/'application/docs/governance/secret-contract-source-pins.json')['sources'];assert len(old_pins)==5 and old_pins=={x['path']:x['sha256'] for x in new_pins}
for n,h in old_pins.items():assert sha(P/'documentation/docs-engineering'/n)==h==catalog['reference/baseline-2.1.0/docs-engineering/'+n]['sha256']
old=read(O/'files-manifest.json');assert len(old['files'])==1245
for x in old['files']:assert sha(O/x['path'])==x['sha256'] and ex(O/x['path']).stat().st_size==x['bytes']
base=R.parent/'r48';seal=base/'REVIEW-EVIDENCE-SHA256.json';assert sha(seal)=='b63b41871d340a96afcfe79743d8a2c65b220cf1bf7121e650a70d826de071ba';sealed=read(seal)['files'];assert len(sealed)==39
for x in sealed:assert sha(base/x['path'])==x['sha256'] and ex(base/x['path']).stat().st_size==x['bytes']
assert sha(P/'outputs/LalaPay-E0-Tenant-Mutation-Repair-Checkpoint-048.zip')=='f8ec0a86439c20615d183368384d73a4aebad3cc6cfead739feefbc09862ff8e'
continuity=read(W/'CONTINUITY.json');body=(W/'HANDOFF-APPEND.md').read_bytes();assert sha(W/'HANDOFF-APPEND.md')==continuity['append_sha256'] and len(continuity['live'])==15
for x in continuity['live']:
 b=ex(O/x['path']).read_bytes();a=ex(Q/x['path']).read_bytes();assert a==b+body and len(b)==x['before_bytes'] and sha(O/x['path'])==x['before_sha256'] and a.count(b'## E0-CHG-A61 ')==1
 assert len(a)==x['after_bytes'] and sha(Q/x['path'])==x['after_sha256']
assert set(blobs)-used=={x['before_sha256'] for x in continuity['live']}
integrated=Q/'evidence/e0/scans-ci/20260910T145624-9d227ab0';report=read(integrated/'run.json');assert report['status']=='BLOCKED' and not report['changed_application_inputs'] and len(report['results'])==10
assert read(integrated/'application-before.json')==read(integrated/'application-after.json')
run_inputs={x['path'].removeprefix('application/'):x['sha256'] for x in read(Q/rows[7]['path']/'inputs.json')};assert run_inputs==read(integrated/'application-before.json')
for row in report['results']:
 if row.get('log'):assert sha(integrated/row['log'])==row['log_sha256']
 if row.get('scan_report'):assert sha(integrated/row['scan_report'])==row['scan_report_sha256']
assert '373 tests, 3917 assertions' in (integrated/'unit_feature.log').read_text()
documents=list((integrated/'documentation').glob('*/run.json'));assert len(documents)==1 and read(documents[0])['result']=='PASS_WITH_SKIPS'
changes=[]
for n,h in final.items():
 if run_inputs.get(n.removeprefix('application/'))!=h:
  changes.append(n);before=blobs[run_inputs[n.removeprefix('application/')]].read_text();after=(Q/n).read_text();(R/'reviewed-diffs'/('post-integrated-'+n.replace('/','__')+'.diff')).write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='integrated/'+n,tofile='final/'+n)),encoding='utf-8')
assert len(changes)==5
installs=[]
for parent in [W/'executions/20260909T213604-dependency_audit-94566e',integrated/'scans/20260910T145643-dependency_audit-b273bb']:
 backend=parent/'install/backend';front=parent/'install/frontend';installed=read(backend/'vendor/composer/installed.json')['packages'];lock=read(backend/'composer.lock');lp={x['name']:x for x in lock['packages']+lock['packages-dev']};assert len(installed)==len(lp)==102
 for x in installed:assert all(x.get(k)==lp[x['name']].get(k) for k in ('version','source','dist'))
 npm_inst=read(front/'node_modules/.package-lock.json')['packages'];npm_lock=read(front/'package-lock.json')['packages'];joined=0
 for n,x in npm_inst.items():
  if n.startswith('node_modules/'):
   assert all(x.get(k)==npm_lock[n].get(k) for k in ('version','resolved','integrity','link'));joined+=1
 assert joined==61
 parsed={}
 for label,parser in [('composer-audit',composer_result),('npm-audit',npm_result)]:
  meta=read(parent/(label+'.command.json'));parsed[label]=parser(read(parent/(label+'.stdout')),meta['exit_code']);assert parsed[label]==read(parent/(label+'.result.json')) and parsed[label]['status']=='COMMAND_PASSED'
 installs.append({'execution':parent.relative_to(Q).as_posix(),'composer_packages':102,'npm_installed_metadata':61,'saved_actual_advisories':parsed})
deps=read(base/'dependency-copy.json')['files'];assert len(deps)==7804
for x in deps:assert sha(P/'application/vendor'/x['path'])==x['sha256'] and ex(P/'application/vendor'/x['path']).stat().st_size==x['bytes']
assert {p.relative_to(P/'application/vendor').as_posix() for p in (P/'application/vendor').rglob('*') if p.is_file()}=={x['path'] for x in deps}
pin=read(Q/'application/tooling/security/toolchain.json');frontpin=pin['frontend_reference'];assert sha(Q/frontpin['manifest'])==frontpin['sha256'];frontrows=[x for x in read(Q/frontpin['manifest'])['files'] if x['path'].startswith('frontend/')];assert len(frontrows)==156
for x in frontrows:assert sha(Q/frontpin['root']/x['path'].removeprefix('frontend/'))==x['sha256']
toolpin=pin['gitleaks'];assert sha(W/'tools/gitleaks.exe')==toolpin['windows_executable_sha256'] and sha(W/'tools/checksums.txt')==toolpin['checksums_sha256']
checks={line.split()[1].lstrip('*'):line.split()[0] for line in (W/'tools/checksums.txt').read_text().splitlines()};assert checks['gitleaks_8.30.1_windows_x64.zip']==toolpin['windows_archive_sha256']
scanner_records=[]
for p in Q.rglob('*.command.json'):
 meta=read(p)
 if 'raw_output_retained' not in meta:continue
 if meta['raw_output_retained']:
  for suffix in ('stdout','stderr'):assert sha(p.with_name(p.name.removesuffix('.command.json')+'.'+suffix))==meta[suffix+'_sha256']
 else:
  assert not p.with_name(p.name.removesuffix('.command.json')+'.stdout').exists() and not p.with_name(p.name.removesuffix('.command.json')+'.stderr').exists()
 scanner_records.append({'path':p.relative_to(Q).as_posix(),'exit_code':meta['exit_code'],'private':not meta['raw_output_retained']})
selection=read(W/'FINAL-EVIDENCE-SELECTION.json');assert all((Q/n).is_file() for n in selection['files'])
receipt=P/'evidence/e0/resumed/scans-ci049-freeze-verification.json';assert sha(receipt)=='286a40630582a5c62e2769b094464b02461e484c3d92b7f996f6a746f1c84c89';shutil.copy2(receipt,R/receipt.name)
z=P/'outputs/LalaPay-E0-Blocking-Scans-CI-Checkpoint-049.zip';assert z.stat().st_size==14061166 and sha(z)=='6962e1475b3e3c9192b52a695cf972f45217453105fcfa6f1732b1c6d55ee8dd'
m=read(Q/'files-manifest.json');assert len(m['files'])==1920
with zipfile.ZipFile(z) as archive:
 names=archive.namelist();expected={x['path'] for x in m['files']}|{'files-manifest.json','S1A-REQ-049.md'};assert len(names)==len(set(names))==1922 and set(names)==expected
 for n in names:assert archive.read(n)==ex(Q.parent/n if n=='S1A-REQ-049.md' else Q/n).read_bytes()
out=R/'evidence-audit.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS_EVIDENCE_AUDIT','author_commands':cases,'verified_input_joins':total,'blobs':276,'run_input_blobs':261,'prior_handoff_blobs':15,'helper_versions':list(helpers),'pre_scanner_failure_retained':True,'approved_source_joins':sources,'public_checksum_values_preserved':5,'old048_frozen_preserved':1245,'r48_evidence_preserved':39,'all15_A60_prefixes_single_A61':True,'accepted048_reconciled_once':True,'integrated_status':'BLOCKED','integrated_php_tests':373,'integrated_php_assertions':3917,'nested_documentary_result':'PASS_WITH_SKIPS','post_integrated_delta':changes,'install_metadata_and_actual_saved_advisories':installs,'current_vendor_identity_join':7804,'frozen_frontend_files':156,'scanner_subprocess_records':scanner_records,'selected_safe_files':len(selection['files']),'new_zip_byte_comparisons':1922,'new_zip_sha256':sha(z),'scope':'Provenance/preservation only; SCN049-F01 remains OPEN.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_EVIDENCE_AUDIT','author_runs':13,'author_nonzero':4,'blobs':276,'input_joins':total,'source_joins':6,'old048_frozen':1245,'r48_seal':39,'all15_A61':15,'zip_members':1922,'helper_versions':len(helpers),'scanner_subprocess_records':len(scanner_records)}))
