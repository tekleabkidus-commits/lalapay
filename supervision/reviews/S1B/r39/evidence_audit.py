from pathlib import Path
import sys,json,hashlib,ast,re,difflib,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-039';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/transaction039/PRESERVATION.json').read_text());cases=[]
def methods(path):
 tree=ast.parse(path.read_text());cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='TransactionTests');return {x.name:ast.dump(x,include_attributes=False) for x in cls.body if isinstance(x,ast.FunctionDef)}
for row in proof['actual_command_evidence']:
 meta=json.loads((Q/row['receipt']).read_text());log=(Q/row['log']).read_text();test=Q/row['test_input'];code=Q/row['code_input']
 assert sha(test)==row['test_sha256'] and sha(code)==row['code_sha256'] and sha(Q/row['log'])==meta['log_sha256'] and meta['exit_code']==row['exit_code']
 assert re.search(r'Ran '+str(row['methods'])+r' tests? in ',log)
 available=sum(name.startswith('test_') for name in methods(test));assert available in (row['methods'],23)
 failures=len(re.findall(r'^FAIL: ',log,re.M));errors=len(re.findall(r'^ERROR: ',log,re.M));cases.append({'test_input':row['test_input'],'code_input':row['code_input'],'input_test_sha256':sha(test),'input_code_sha256':sha(code),'raw_log_sha256':meta['log_sha256'],'argv':meta['argv'],'cwd':meta['cwd'],'platform':meta['platform'],'invoked_methods':row['methods'],'methods_in_full_snapshot':available,'exit_code':meta['exit_code'],'failures':failures,'helper_errors':errors})
assert [(c['failures'],c['helper_errors']) for c in cases]==[(0,27),(0,0),(0,0),(4,0),(0,0)]
initial=Q/'work/transaction039/test_transaction_initial_failed.py';core=Q/'work/transaction039/test_transaction_core_repaired.py';expanded=Q/'work/transaction039/test_transaction_expanded_passed.py';interrupt=Q/'work/transaction039/test_transaction_interrupt_before.py';final=R/'candidate-fixture/test_transaction_coordinator.py'
assert initial.read_text().replace('def owner(','def create_owner(').replace('self.owner(','self.create_owner(')==core.read_text()
for earlier,later in [(core,expanded),(expanded,interrupt),(interrupt,final)]:
 old=methods(earlier);new=methods(later);assert all(new[k]==v for k,v in old.items())
for old,new,name in [(initial,core,'helper-repair.diff'),(Q/'work/transaction039/transaction_coordinator_initial.py',R/'candidate-fixture/transaction_coordinator.py','interrupt-repair.diff')]:
 oldlabel=old.relative_to(Q).as_posix();newlabel=new.relative_to(Q).as_posix() if new.is_relative_to(Q) else 'candidate-fixture/'+new.name
 actual=''.join(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),fromfile=oldlabel,tofile=newlabel))
 assert actual==(Q/'work/transaction039'/name).read_text();(R/('independent-'+name)).write_text(actual,encoding='utf-8')
prefixes=[]
for row in proof['pre_A46_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256'] and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 prefixes.append({'path':row['path'],'A45_prefix_sha256':row['after_sha256'],'A45_prefix_bytes':row['after_bytes'],'A46_suffix_sha256':hashlib.sha256(raw[row['after_bytes']:]).hexdigest()})
assert len(prefixes)==15 and len({x['A46_suffix_sha256'] for x in prefixes})==1
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','11','12'):
  content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(content),'body_sha256':hashlib.sha256(content).hexdigest()})
assert joins==proof['owner_source_joins']==json.loads((R.parent/'r38/evidence-audit.json').read_text())['four_previous_actual_source_joins']
sys.path.insert(0,str(R/'candidate-fixture'));import transaction_coordinator as t;import cleanup_contract as cleanup
assert t.FAMILIES==cleanup.FAMILIES and t.OWNER_SHA256==sha(owner) and t.CONTRACT_SHA256==sha(R/'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json')
previous=R.parent/'r38';idx=R.parent/'REVIEW-INDEX-20260909T0830.json';assert sha(idx)=='bb2fd48f1b3536370c25b0863b5fb4d9654e0def863eef0a542358c4bf3e07dd'
for entry in json.loads(idx.read_text())['reports_and_evidence']:assert sha(R.parent/entry['path'])==entry['sha256']
old=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(old['files'])==52 and all(sha(previous/f['path'])==f['sha256'] for f in old['files'])
copies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==copies[key]
external=[]
for name in ['work/transaction039/verify_frozen039.py','evidence/e0/resumed/transaction039-freeze-verification.json']:
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);external.append({'original_path':name,'copied_file':target.name,'sha256':sha(target)})
freeze=json.loads((R/'transaction039-freeze-verification.json').read_text());assert freeze['manifest_sha256']=='b67503cbb43b09fe316b9e40a726e2413515f225644ad8010c626e12a0c7c7f1' and freeze['command_logs_and_input_identities_verified']==5
for row in freeze['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
result={'five_author_log_and_retained_input_joins':cases,'initial_helper_only_naming_repair':True,'prior_test_methods_unchanged_across_expansion':True,'both_author_diffs_independently_reconstructed':True,'all15_A45_prefixes_and_A46_appends':prefixes,'four_actual_owner_body_joins':joins,'13_families_match_accepted_cleanup_contract':True,'source_owner_contract_pins_match':True,'r38_evidence_entries_preserved':52,'r38_B_candidate_source_copies_preserved':225,'post_freeze_supplemental_receipt_and_script':external,'provenance_limit':'Command wrapper captures an application tree hash map, not candidate-fixture input hashes. Exact retained candidate code/test associations are separately bound by the frozen preservation manifest; no contemporaneous qualified attestation inferred.','scope':'No new broad protected-original/archive sweep; author frozen claim/script inspected, earlier B r35 independent preservation proof retained.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'author_log_counts':[(c['invoked_methods'],c['failures'],c['helper_errors']) for c in cases],'unchanged_existing_tests':True,'exact_diffs':2,'prefixes':15,'source_joins':4,'r38_evidence':52,'r38_B_copies':225,'external_supplemental_receipts':2},indent=2))
