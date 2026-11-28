from pathlib import Path
from datetime import datetime,timezone
import csv,difflib,hashlib,json,re,shutil,zipfile
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-045';B=Q.parent/'S1A-REQ-044';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/application-errors/INPUT-RECONCILIATION.json').read_text());base=Q/'work/application-errors'
snapshots={p.name:json.loads((p/'MANIFEST.json').read_text()) for p in base.iterdir() if p.is_dir() and (p/'MANIFEST.json').exists()};assert len(snapshots)==7
for label,rows in snapshots.items():
 assert len(rows)==len({x['path'] for x in rows})
 for row in rows:assert sha(base/label/row['path'])==row['sha256'] and (base/label/row['path']).stat().st_size==row['bytes']
supp=proof['historical_tree_supplement'];assert len(supp)==651
for name,pin in supp.items():assert sha(base/'historical-tree-supplement'/name)==pin
cases=[]
for row in proof['commands']:
 meta=Q/row['metadata']['path'];log=Q/row['raw_log']['path'];record=json.loads(meta.read_text())
 assert sha(meta)==row['metadata']['sha256'] and sha(log)==row['raw_log']['sha256']==record['log_sha256'] and record['exit_code']==row['exit_code'] and record['argv']==row['argv']
 known={x['path'].removeprefix('application/'):x['sha256'] for x in snapshots[row['snapshot']]}
 assert all(record['application_sha256'][n]==h for n,h in known.items())
 joined=0;unreconstructed=[]
 for name,pin in record['application_sha256'].items():
  if name in known:continue
  if 'application/'+name in supp:assert supp['application/'+name]==pin;joined+=1
  else:unreconstructed.append(name)
 cases.append({'metadata':row['metadata']['path'],'raw_log_sha256':sha(log),'snapshot':row['snapshot'],'snapshot_members':len(known),'supplement_joins':joined,'unreconstructed_recorded_inputs':unreconstructed,'exit_code':row['exit_code'],'log_tail':log.read_text()[-700:]})
assert len(cases)==15 and sum(x['exit_code']!=0 for x in cases)==3
final_log=Q/'evidence/e0/resumed/commands/20260909T193404-application-errors-repaired-regression-0bc096.log';assert 'OK (341 tests, 3283 assertions)' in final_log.read_text()
target_log=Q/'evidence/e0/resumed/commands/20260909T193336-application-errors-secret-regression-fix-0f3835.log';assert 'OK (40 tests, 608 assertions)' in target_log.read_text()
first={x['path']:x for x in snapshots['before']};last={x['path']:x for x in snapshots['secret-diagnostics-fix']}
changes=[n for n,v in last.items() if n not in first or first[n]['sha256']!=v['sha256']];assert sorted(changes)==sorted(x['path'] for x in proof['changes']) and len(changes)==24
unchanged_test='application/tests/Feature/ConfigCacheSafetyTest.php';assert len({x['sha256'] for rows in snapshots.values() for x in rows if x['path']==unchanged_test})==1
diffdir=R/'reviewed-diffs';diffdir.mkdir();diffrows=[]
for name in changes:
 before=(base/'before'/name).read_text() if name in first else '';after=(R/name).read_text()
 delta=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='before/'+name,tofile='frozen045/'+name))
 target=diffdir/(name.replace('/','__')+'.diff');target.write_text(delta,encoding='utf-8');diffrows.append({'path':name,'diff_sha256':sha(target)})
catalog={x['path']:x for x in csv.DictReader((Q/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
for row in proof['sources_match_approved_package_inventory']:
 name=row['path'];assert sha(Q/name)==sha(R/name)==row['sha256']==catalog[name.removeprefix('implementation-playbook-1.0.1/')]['sha256']
for row in proof['actual_installed_framework_sources']:
 name=row['path'];assert sha(R/name)==row['sha256']==sha(base/'framework-source'/name.removeprefix('application/vendor/'))
lock=json.loads((R/'application/composer.lock').read_text());installed=json.loads((R/'application/vendor/composer/installed.json').read_text())['packages'];lp={x['name']:x for x in lock['packages']+lock['packages-dev']}
assert set(lp)=={x['name'] for x in installed}
for row in installed:
 expect=lp[row['name']];assert row['version']==expect['version'] and row.get('source',{}).get('reference')==expect.get('source',{}).get('reference') and row.get('dist',{}).get('reference')==expect.get('dist',{}).get('reference')
pre=json.loads((base/'R44-PREAPPEND-RECONCILIATION.json').read_text());entry=(Q/'work/application_errors_checkpoint.md').read_bytes();prefixes=[]
for row in pre['live_before']:
 prior=(B/row['path']).read_bytes();raw=(Q/row['path']).read_bytes();assert len(prior)==row['bytes'] and sha(B/row['path'])==row['sha256'] and raw.startswith(prior)
 assert raw[len(prior):].replace(b'\r\n',b'\n').strip()==entry.replace(b'\r\n',b'\n').strip();prefixes.append(row)
assert len(prefixes)==15
oldmanifest=json.loads((B/'files-manifest.json').read_text());assert len(oldmanifest['files'])==280 and all(sha(B/x['path'])==x['sha256'] for x in oldmanifest['files'])
old=R.parent/'r44';e=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==27 and all(sha(old/x['path'])==x['sha256'] and (old/x['path']).stat().st_size==x['bytes'] for x in e['files'])
copies=json.loads((old/'copied-inputs.json').read_text());count=0
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in copies[key].items():assert sha(old/folder/rel)==sha(P/folder/rel)==pin;count+=1
assert count==240
for path,pin in pre['checks'].items():assert sha(P/path)==pin
supplement=[]
for name in ('evidence/e0/resumed/application-errors045-freeze-verification.json','work/application-errors/verify_package.py'):
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);supplement.append({'path':name,'copied':target.name,'sha256':sha(target)})
receipt=json.loads((R/'application-errors045-freeze-verification.json').read_text());assert receipt['manifest_sha256']=='61846f42b9b4bc55dd112e41edd3dffc6db35f780829c6f7ddc583283330b278' and receipt['frozen_and_current_members_verified']==2373
z=P/'outputs/LalaPay-E0-Application-Errors-Correlation-Redaction-Checkpoint-045.zip';assert sha(z)=='62fb87feb97136f74523ed308e47f100d14947da3b3ef69746eed932afc809c1'
with zipfile.ZipFile(z) as archive:
 names=archive.namelist();assert len(names)==len(set(names))==2377
 for name in names:
  path=(P/name).resolve();assert path.is_relative_to(P.resolve()) and archive.read(name)==path.read_bytes()
result={'at_utc':datetime.now(timezone.utc).isoformat(),'author_commands':cases,'seven_snapshots_verified':{n:len(v) for n,v in snapshots.items()},'reconstructed651_supplement_joins_verified':True,'qualification':'Author command stdout was decoded/re-encoded as UTF8 with replacement/newline handling; hashes verify exact saved logs, not untouched subprocess bytes. .env-prefixed files were excluded from all contemporaneous maps. Any unlisted cache artifacts remain explicit above.','current24_changes':diffrows,'old_config_cache_test_unchanged':True,'nine_approved_source_joins':proof['sources_match_approved_package_inventory'],'nine_actual_framework_joins':proof['actual_installed_framework_sources'],'installed_packages_match_lock_versions_and_refs':len(installed),'all15_A56_prefixes_and_identical_A57':prefixes,'r44_scoped_acceptance_verified_once':True,'frozen044_preserved':280,'r44_sealed_evidence_preserved':27,'r44_current_and_B_code_source_preserved':240,'supplemental_postfreeze_inputs':supplement,'new045_zip_all_members_byte_compared':2377,'new045_zip_sha256':sha(z),'scope':'Source/provenance/preservation only; does not change observed log-event defect, omitted public example or open operational/source/stage gates.'}
out=R/'evidence-audit.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_PROVENANCE_AUDIT','author_commands':15,'author_failed_retained':3,'snapshots':7,'changes':24,'source_joins':9,'framework_joins':9,'lock_packages':len(installed),'unreconstructed_inputs_by_command':{x['snapshot']:x['unreconstructed_recorded_inputs'] for x in cases if x['unreconstructed_recorded_inputs']},'A57_handoffs':15,'r44_evidence':27,'zip_member_comparisons':2377}))
