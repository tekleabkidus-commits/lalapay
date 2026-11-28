from pathlib import Path
import sys,ast,difflib,hashlib,json,re,shutil
from unittest.mock import patch
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-041'
sys.path.insert(0,str(R/'candidate-fixture'))
import retained_transaction as d
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/transaction041/PRESERVATION.json').read_text());cases=[]
for row in proof['actual_command_evidence']:
 receipt=json.loads((Q/row['receipt']).read_text());log=(Q/row['log']).read_text()
 assert sha(Q/row['test_input'])==row['test_sha256'] and sha(Q/row['code_input'])==row['code_sha256'] and sha(Q/row['log'])==receipt['log_sha256'] and receipt['exit_code']==row['exit_code']==0
 count=row['methods_or_comparison_cases']
 if count==7:
  logged=json.loads(log);assert logged['cases']==7 and logged['original_files_preserved']==42 and logged['decoder_open_calls']==0
 else:assert re.search(r'Ran '+str(count)+r' tests in ',log) and '\nOK\n' in log
 cases.append({**row,'argv':receipt['argv'],'cwd':receipt['cwd'],'platform':receipt['platform'],'raw_log_sha256':receipt['log_sha256']})
old=Q/'work/transaction041/test_retained_transaction_initial.py';new=R/'candidate-fixture/test_retained_transaction.py'
delta=''.join(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),fromfile='work/transaction041/test_retained_transaction_initial.py',tofile='candidate-fixture/test_retained_transaction.py'))
assert delta==(Q/'work/transaction041/test-expansion.diff').read_text();(R/'independent-test-expansion.diff').write_text(delta,encoding='utf-8')
def methods(path):
 cls=next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.ClassDef) and n.name=='RetainedTests')
 return {n.name:ast.dump(n,include_attributes=False) for n in cls.body if isinstance(n,ast.FunctionDef) and n.name.startswith('test_')}
first,last=methods(old),methods(new);assert len(first)==16 and len(last)==20 and all(last[k]==v for k,v in first.items())
assert (Q/'work/transaction041/retained_transaction_initial.py').read_bytes()==(R/'candidate-fixture/retained_transaction.py').read_bytes()
comp=json.loads((Q/proof['public_scratch_read_comparison']).read_text());assert len(comp['original_files'])==42 and len(comp['cases'])==7
scratch_path='work/transaction040/public-scratch-20260909T093244264014Z/RESULTS.json'
assert sha(P/scratch_path)==sha(Q/scratch_path)==comp['original_result_sha256'];scratch=json.loads((Q/scratch_path).read_text())
observations=[];reports=[]
for case in scratch['cases']:
 files={};before=[]
 for row in case['files']:
  name=row['name'];p=P/case['directory']/name;q=Q/case['directory']/name;raw=p.read_bytes();st=p.stat()
  assert len(raw)==row['bytes'] and sha(p)==sha(q)==row['sha256']
  author=next(x for x in comp['original_files'] if x['path']==p.relative_to(P).as_posix())
  assert (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)==(author['device'],author['inode'],author['bytes'],author['mtime_ns'])
  files[name]=raw;before.append((p,st,raw,author))
 value={'version':1,'files':files,'observations':{k:[] for k in ('producer_acknowledgments','coordinator_acknowledgments','caller_returns','file_observations')},'expectations':[],'clock':{'status':'UNAVAILABLE','clock_epoch_id':None,'monotonic_ns':None}}
 with patch('builtins.open',side_effect=AssertionError('DECODER_FILE_OPEN')),patch.object(Path,'open',side_effect=AssertionError('DECODER_FILE_OPEN')):a=d.assess_retained(value)
 meta=json.loads(a.metadata_json);reference=next(x for x in comp['cases'] if x['case']==case['name'])
 assert reference['assessment_sha256']==a.metadata_sha256 and reference['byte_structure']==meta['byte_structure']
 if case['name']=='partial':
  member=next(x for x in meta['files'] if x['file']=='membership.jsonl');assert member['unconsumed_bytes']==7 and member['unconsumed_sha256']==hashlib.sha256(files['membership.jsonl']).hexdigest()
 else:assert meta['byte_structure']=='STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES'
 assert all(not x['producer_acknowledgment_report_indices'] and not x['coordinator_acknowledgment_report_indices'] and not x['caller_return_report_indices'] for x in meta['fact_rows'])
 assert all(x['delivery']=='NEVER_INFERRED' for x in meta['fact_rows'])
 for p,st,raw,author in before:
  after=p.stat();assert p.read_bytes()==raw and (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns);observations.append(author)
 reports.append({'case':case['name'],'assessment_sha256':a.metadata_sha256,'byte_structure':meta['byte_structure'],'file_count':6,'open_calls':0,'caller_delivery':'NEVER_INFERRED'})
assert sha(P/scratch_path)==comp['original_result_sha256']
prefixes=[]
for row in proof['pre_A50_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
 prefixes.append({'path':row['path'],'A49_prefix_bytes':row['after_bytes'],'A49_prefix_sha256':row['after_sha256']})
assert len(prefixes)==15
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','11','12'):
  raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':hashlib.sha256(raw).hexdigest()})
assert joins==proof['owner_source_joins']==json.loads((R.parent/'r40/evidence-audit.json').read_text())['four_actual_source_body_joins']
assert d.OWNER_SHA256==sha(owner) and d.CONTRACT_SHA256==sha(R/'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json')
registry=ast.parse((R/'candidate-fixture/registry_records.py').read_text());required={n.name:[a.target.id for a in n.body if isinstance(a,ast.AnnAssign)] for n in registry.body if isinstance(n,ast.ClassDef) and n.name in ('RunRegistration','AcquisitionIntent','IdentityObservation','PendingObservation')}
assert 'approved_root' in required['RunRegistration'] and {'expected_owner_uid','declared_path','phase'}<=set(required['AcquisitionIntent'])
catalog=ast.parse((R/'candidate-fixture/catalog_reconciliation.py').read_text());schemas={}
for fn in catalog.body:
 if isinstance(fn,ast.FunctionDef) and fn.name in ('_member','_journal','_tip','_normalize'):
  schemas[fn.name]=[ast.literal_eval(n.args[1]) for n in ast.walk(fn) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='_obj' and isinstance(n.args[1],ast.Tuple)]
assert any({'catalog_id','recovery','steps'}<=set(s) for s in schemas['_normalize'])
sourcegap={'registry_dataclass_fields':required,'catalog_closed_object_fields':schemas,'registry_source_sha256':sha(R/'candidate-fixture/registry_records.py'),'catalog_source_sha256':sha(R/'candidate-fixture/catalog_reconciliation.py'),'disposition':'No complete bridge: required registry ID/root/resource fields and catalog IDs/recovery/authority inputs absent. Original 040 values retained; no identifier invention.'}
previous=R.parent/'r40';idx=R.parent/'REVIEW-INDEX-20260909T1133.json';assert sha(idx)=='6420db3e63fc78f75d3f665380ced323cf45142b060fff07da3cc32fbba091b4'
for row in json.loads(idx.read_text())['reports_and_evidence']:assert sha(R.parent/row['path'])==row['sha256']
prior=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(prior['files'])==28 and all(sha(previous/f['path'])==f['sha256'] for f in prior['files'])
copies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==copies[key]
supplement=[]
for name in ('work/transaction041/verify_frozen041.py','evidence/e0/resumed/transaction041-freeze-verification.json'):
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);supplement.append({'original_path':name,'copied_file':target.name,'sha256':sha(target)})
extra=json.loads((R/'transaction041-freeze-verification.json').read_text());assert extra['manifest_sha256']=='546fd4126caff7c2fb0b8211e82d3aace68ca24f86c1973a59e6467a0a80acad' and extra['frozen_and_current_members_verified']==318
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
result={'three_command_input_log_joins':cases,'production_initial_final_identical':True,'initial16_methods_unchanged_in_final20':True,'test_expansion_diff_verified':True,'original_scratch_files_preserved':observations,'seven_read_only_assessments':reports,'scratch_results_sha256':comp['original_result_sha256'],'all15_A49_prefixes':prefixes,'four_actual_source_body_joins':joins,'actual_035_037_gap_map':sourcegap,'r40_evidence_preserved':28,'r40_B_copies_preserved':231,'supplemental_postfreeze_inputs':supplement,'read_navigation_note':'One preliminary shell Get-Content named nonexistent catalog_preflight.py; rg located catalog_reconciliation.py and the exact source was then read. No test or evidence helper failed; no file changed in that navigation.','scope':'Pure supplied byte review and read-only original A Windows public artifacts. No new scratch/writer/Linux or broad protected-original/archive sweep; earlier B r35 proof retained.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'author_runs':[x['methods_or_comparison_cases'] for x in cases],'original_public_files':len(observations),'scratch_cases':reports,'source_joins':len(joins),'handoffs':len(prefixes),'prior_evidence':28,'prior_B_copies':231,'source_gap_verified':True},indent=2))
