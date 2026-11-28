from pathlib import Path
import sys,json,hashlib,ast,re,difflib,shutil,os
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-040';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/transaction040/PRESERVATION.json').read_text());sys.path.insert(0,str(R/'candidate-fixture'))
import transaction_coordinator as t
import transaction_filesystem as f
from test_transaction_coordinator import run,intent
cases=[]
for row in proof['actual_command_evidence']:
 receipt=json.loads((Q/row['receipt']).read_text());log=(Q/row['log']).read_text();assert sha(Q/row['test_input'])==row['test_sha256'] and sha(Q/row['code_input'])==row['code_sha256'] and sha(Q/row['log'])==receipt['log_sha256'] and receipt['exit_code']==row['exit_code']==0
 if row['methods_or_scratch_cases']==7:assert json.loads(log)['cases']==7 and json.loads(log)['public_files']==42 and json.loads(log)['directory_sync']=='SIMULATED_NOT_EXECUTED'
 else:assert re.search(r'Ran '+str(row['methods_or_scratch_cases'])+r' tests in ',log) and '\nOK\n' in log
 cases.append({'test_input':row['test_input'],'code_input':row['code_input'],'test_sha256':row['test_sha256'],'code_sha256':row['code_sha256'],'argv':receipt['argv'],'cwd':receipt['cwd'],'platform':receipt['platform'],'exit_code':receipt['exit_code'],'methods_or_scratch_cases':row['methods_or_scratch_cases'],'raw_log_sha256':receipt['log_sha256']})
old=Q/'work/transaction040/test_transaction_filesystem_initial.py';new=R/'candidate-fixture/test_transaction_filesystem.py'
delta=''.join(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),fromfile='work/transaction040/test_transaction_filesystem_initial.py',tofile='candidate-fixture/test_transaction_filesystem.py'));assert delta==(Q/'work/transaction040/test-expansion.diff').read_text();(R/'independent-test-expansion.diff').write_text(delta,encoding='utf-8')
def tests(path):
 cls=next(x for x in ast.parse(path.read_text()).body if isinstance(x,ast.ClassDef) and x.name=='PhysicalTests');return {x.name:ast.dump(x,include_attributes=False) for x in cls.body if isinstance(x,ast.FunctionDef) and x.name.startswith('test_')}
first=tests(old);last=tests(new);assert len(first)==16 and len(last)==19 and all(last[k]==v for k,v in first.items())
assert (Q/'work/transaction040/transaction_filesystem_initial.py').read_bytes()==(R/'candidate-fixture/transaction_filesystem.py').read_bytes()
result_path=proof['public_scratch_result'];scratch=json.loads((Q/result_path).read_text());assert scratch['status']=='PASS' and len(scratch['cases'])==7
assert (P/result_path).read_bytes()==(Q/result_path).read_bytes();scratch_rows=[];files=[]
public_identity=lambda node:{'device':node.st_dev,'inode':node.st_ino,'uid':node.st_uid,'mode':node.st_mode,'links':node.st_nlink}
for case in scratch['cases']:
 base=(P/case['directory']).resolve();frozen=(Q/case['directory']).resolve();assert base.is_relative_to((P/'work/transaction040').resolve()) and frozen.is_relative_to(Q.resolve())
 assert case['backend']=='WINDOWS_PUBLIC_SCRATCH_TEST_ONLY' and case['directory_sync']=='SIMULATED_NOT_EXECUTED' and case['locking']=='PROCESS_LOCAL_TEST_ONLY'
 assert case['pending_ownership'] and case['effect_authority']==case['admission_authority']=='NONE' and len(case['files'])==6
 data={}
 for row in case['files']:
  assert row['name'] in f.LAYOUT;p=base/row['name'];q=frozen/row['name'];assert p.stat().st_size==q.stat().st_size==row['bytes'] and sha(p)==sha(q)==row['sha256'];data[row['name']]=q.read_bytes();files.append({'original_path':p.relative_to(P).as_posix(),'bytes':row['bytes'],'sha256':row['sha256']})
 assert set(data)==set(f.LAYOUT)=={x.name for x in base.iterdir()}
 claim,binding=[json.loads(line) for line in data['pending.jsonl'].splitlines()];seen=json.loads(data['seen-runs.jsonl']);state=case['storage_snapshot'];common={k:claim[k] for k in ('namespace_id','original_run','store_id','owner_token')}
 assert claim['kind']=='pending.claim' and binding['kind']=='pending.bindings' and seen['kind']=='seen.run'
 assert claim['format']==binding['format']==seen['format']=='LPFXPHYSICAL1' and all(binding[k]==seen[k]==v for k,v in common.items())
 assert claim['original_run']==run('local' if case['name']=='positive-local' else 'ci')==state['original_run']
 assert claim['root_identity']==public_identity(base.stat()) and claim['pending_identity']==public_identity((base/'pending.jsonl').stat())
 assert binding['file_identities']=={name:public_identity((base/name).stat()) for name in f.LAYOUT}==state['file_identities']
 claim_bytes=data['pending.jsonl'].splitlines(True)[0]
 assert binding['pending_claim_sha256']==seen['pending_claim_sha256']==hashlib.sha256(claim_bytes).hexdigest() and binding['seen_record_sha256']==hashlib.sha256(data['seen-runs.jsonl']).hexdigest()
 assert common['store_id']==t._sha(t._canonical({'root':claim['root_identity'],'pending':claim['pending_identity'],'namespace':claim['namespace_id']}))[:32]
 assert common['owner_token']==t._sha(t._canonical({'store':common['store_id'],'original_run':common['original_run']}))[:32]
 records={stream:[] for stream in t.STREAMS};previous={stream:t.ZERO for stream in t.STREAMS};count=2 if case['name'].startswith('positive-') else 1
 for number in range(1,count+1):
  value=intent(number);current={}
  for stream in t.STREAMS:
   if stream=='membership':payload={'retained_run_id':common['original_run']['run_id'],'seen_run_reservation':'PENDING','family':value['family'],'public_intent_sha256':value['public_intent_sha256'],'journal_sequence':number}
   elif stream=='journal':payload={'membership_record_sha256':current['membership'],'family':value['family'],'public_intent_sha256':value['public_intent_sha256']}
   elif stream=='expected_tip':payload={'membership_record_sha256':current['membership'],'journal_record_sha256':current['journal'],'journal_sequence':number,'tip_independence':'NOT_PROVEN'}
   else:
    receipt={'namespace_id':common['namespace_id'],'run_id':common['original_run']['run_id'],'operation_id':value['operation_id'],'resource_id':value['resource_id'],'sequence':number,'membership_record_sha256':current['membership'],'journal_record_sha256':current['journal'],'tip_record_sha256':current['expected_tip'],'scope':t.SCOPE,'state':'AWAITING_CALLER_METADATA_CONFIRMATION','effect_authority':'NONE','admission_authority':'NONE','tip_independence':'NOT_PROVEN','pending_ownership':True}
    payload={'receipt_sha256':t._sha(t._canonical(receipt)),'caller_confirmation':'SUPPLIED_METADATA_ONLY','journal_record_sha256':current['journal'],'tip_record_sha256':current['expected_tip']}
   record=t._canonical({'format':'LPFXTXN1','namespace_id':common['namespace_id'],'original_run':common['original_run'],'owner_token':common['owner_token'],'declared_store_id':common['store_id'],'stream':stream,'sequence':number,'previous_record_sha256':previous[stream],'operation_id':value['operation_id'],'resource_id':value['resource_id'],'payload':payload})+b'\n'
   records[stream].append(record);current[stream]=previous[stream]=t._sha(record)
 for stream in t.STREAMS:
  expected=b''.join(records[stream])
  if not case['name'].startswith('positive-'):
   if case['name']=='lost-tip-ack':expected=b'' if stream=='receipt_ack' else expected
   elif stream!='membership':expected=b''
   elif case['name']=='partial':expected=expected[:7]
  assert data[stream+'.jsonl']==expected,(case['name'],stream)
 for event in state['events']:
  if event['kind']=='ack.produced':
   ack=event['value'];stream=ack['stream'];record=records[stream][ack['sequence']-1];assert ack['record_sha256']==t._sha(record) and ack['bytes_appended']==len(record)
 counts={key:sum(e[0]==key for e in case['events']) for key in ('exclusive_create','actual_file_fsync_returned','DIRECTORY_SYNC_SIMULATED_NOT_EXECUTED','actual_handles_close_attempted')}
 assert counts['exclusive_create']==6 and counts['actual_handles_close_attempted']==1 and state['pending_ownership'] and state['tip_independence']=='NOT_PROVEN' and state['closed'] and len(state['missing_integrations'])==8
 scratch_rows.append({'name':case['name'],'file_count':6,'coordinator_state':case['coordinator_state'],'original_live_file_identities_match_bindings':True,'exact_expected_public_records_or_partial_prefix':True,'events':counts})
assert len(files)==42
prefixes=[]
for row in proof['pre_A48_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256'];prefixes.append({'path':row['path'],'A47_prefix_bytes':row['after_bytes'],'A47_prefix_sha256':row['after_sha256']})
assert len(prefixes)==15
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','11','12'):
  content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(content),'body_sha256':hashlib.sha256(content).hexdigest()})
assert joins==proof['owner_source_joins']==json.loads((R.parent/'r39/evidence-audit.json').read_text())['four_actual_owner_body_joins']
assert t.OWNER_SHA256==sha(owner) and t.CONTRACT_SHA256==sha(R/'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json')
previous=R.parent/'r39';idx=R.parent/'REVIEW-INDEX-20260909T0916.json';assert sha(idx)=='77d3831abfffd3057537281197546af6ef9475bd0dd3033bf70b7925926ecedb'
for row in json.loads(idx.read_text())['reports_and_evidence']:assert sha(R.parent/row['path'])==row['sha256']
old=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==30 and all(sha(previous/f['path'])==f['sha256'] for f in old['files'])
copies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==copies[key]
external=[]
for name in ['work/transaction040/verify_frozen040.py','evidence/e0/resumed/transaction040-freeze-verification.json']:
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);external.append({'original_path':name,'copied_file':target.name,'sha256':sha(target)})
result={'three_command_input_log_joins':cases,'production_initial_final_identical':True,'initial16_methods_unchanged_in_final19':True,'test_expansion_diff_verified':True,'actual_A_scratch_result_sha256':sha(Q/result_path),'original_and_frozen_A_scratch_files':files,'scratch_content_and_identity_checks':scratch_rows,'all15_A47_prefixes':prefixes,'four_actual_source_body_joins':joins,'r39_evidence_preserved':30,'r39_B_copies_preserved':228,'supplemental_postfreeze_inputs':external,'scope':'Read-only validation of A existing actual Windows public files; no new B scratch or actual Linux I/O. Directory sync remains simulated and locks process-local. No broad protected-original/archive sweep; prior independent r35 proof retained.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'author_runs':[x['methods_or_scratch_cases'] for x in cases],'scratch_cases':scratch_rows,'actual_and_frozen_public_files':42,'handoffs':15,'source_joins':4,'r39_evidence':30,'r39_B_copies':228},indent=2))
