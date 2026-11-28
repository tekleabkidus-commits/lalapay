from pathlib import Path
import ast,difflib,hashlib,json,re,shutil
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-043';B=P/'supervision/requests/S1A/S1A-REQ-042';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/watchdog043/PRESERVATION.json').read_text());cases=[]
for row in proof['actual_command_evidence']:
 receipt=json.loads((Q/row['receipt']).read_text());log=(Q/row['log']).read_text()
 assert sha(Q/row['test_input'])==row['test_sha256'] and sha(Q/row['code_input'])==row['code_sha256'] and sha(Q/row['log'])==receipt['log_sha256'] and receipt['exit_code']==row['exit_code']==0
 if row['outcome']=='PASS_37_METHODS':assert re.search(r'Ran 37 tests in ',log) and '\nOK\n' in log
 else:assert json.loads(log)=={'status':'DEFECT_REPRODUCED_NOT_CANDIDATE_PASS','cases':198,'matching':180,'mismatches':18,'permanent_block_cases':4}
 cases.append({**row,'argv':receipt['argv'],'cwd':receipt['cwd'],'platform':receipt['platform'],'raw_log_sha256':receipt['log_sha256']})
diffs=[]
for name in ('watchdog_controller.py','test_watchdog_controller.py','WATCHDOG-CONTROLLER.md'):
 before=B/'candidate-fixture'/name;after=R/'candidate-fixture'/name
 delta=''.join(difflib.unified_diff(before.read_text().splitlines(True),after.read_text().splitlines(True),fromfile='supervision/requests/S1A/S1A-REQ-042/candidate-fixture/'+name,tofile='candidate-fixture/'+name))
 assert delta==(Q/'work/watchdog043'/(name+'.diff')).read_text();diffs.append({'file':name,'before_sha256':sha(before),'after_sha256':sha(after),'author_diff_sha256':sha(Q/'work/watchdog043'/(name+'.diff'))})
def methods(path):
 cls=next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.ClassDef) and n.name=='WatchdogTests')
 return {n.name:ast.dump(n,include_attributes=False) for n in cls.body if isinstance(n,ast.FunctionDef) and n.name.startswith('test_')}
first,last=methods(B/'candidate-fixture/test_watchdog_controller.py'),methods(R/'candidate-fixture/test_watchdog_controller.py');assert len(first)==34 and len(last)==37 and all(last[k]==v for k,v in first.items())
oldcode=(B/'candidate-fixture/watchdog_controller.py').read_bytes();newcode=(R/'candidate-fixture/watchdog_controller.py').read_bytes();assert oldcode.count(b"'TLS_START','PROVISION'")==1 and newcode==oldcode.replace(b"'TLS_START','PROVISION'",b"'TLS_START','TLS_VERIFIED','PROVISION'")
original=json.loads((R.parent/'r42/phase-compatibility-results.json').read_text());repro=json.loads((Q/proof['unchanged042_reproduction']).read_text())
assert repro['status']=='DEFECT_REPRODUCED_NOT_CANDIDATE_PASS' and len(repro['cases'])==198 and sum(not r['matches'] for r in repro['cases'])==18
for old in original['mismatches']:
 row=next(x for x in repro['cases'] if all(x[k]==old[k] for k in ('plane','phase','host_health','deadline_delta_ns')))
 assert not row['matches'] and row['expected_mode']==old['expected_mode'] and row['expected_action']==old['expected_first_action'] and row['actual_mode']==old['actual_mode'] and row['actual_action']==old['actual_first_action'] and row['progress_blocked']==old['progress_blocked']
for old in original['permanent_block_reproductions']:
 row=next(x for x in repro['permanent_block_cases'] if all(x[k]==old[k] for k in ('plane','health_at_TLS_VERIFIED')));assert row['permanent_block'] and row['snapshot_sha256']==old['snapshot_sha256']
for row in repro['input_files']:assert sha(Q/row['path'])==sha(P/row['path'])==row['sha256']
prefixes=[]
for row in proof['pre_A54_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256'];prefixes.append({'path':row['path'],'A53_prefix_bytes':row['after_bytes'],'A53_prefix_sha256':row['after_sha256']})
assert len(prefixes)==15
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','10','11','12'):
  raw=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(raw),'body_sha256':hashlib.sha256(raw).hexdigest()})
assert joins==proof['owner_source_joins'] and [j for j in joins if j['section']!='10']==json.loads((R.parent/'r42/evidence-audit.json').read_text())['four_actual_source_body_joins']
source_line=next(x for x in body.splitlines() if x.startswith('Sequence: '));sequence=source_line.removeprefix('Sequence: ').split('. Any failure transitions',1)[0];source_phases=tuple(re.match(r'[A-Z_]+',part.strip()).group() for part in sequence.split('→'))
def assignment(path,name):
 return next(ast.literal_eval(n.value) for n in ast.parse(path.read_text()).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))
assert source_phases==assignment(R/'candidate-fixture/protocol.py','PHASES');active=tuple(x for x in source_phases if x!='DESTROYED')+('CLEANUP_PENDING',);assert active==assignment(R/'candidate-fixture/registry_records.py','PHASES')
fn=next(n for n in ast.parse(newcode).body if isinstance(n,ast.FunctionDef) and n.name=='_observation');accepted=next(ast.literal_eval(n.value.args[1]) for n in fn.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='phase' for t in n.targets));assert active==accepted
for row in proof['source_phase_files']:assert sha(Q/row['path'])==row['sha256']
previous=R.parent/'r42';idx=R.parent/'REVIEW-INDEX-20260909T1823.json';assert sha(idx)=='22d45f9806d99aaffcff213af20daccf5ae3b98fd62fd610bb099274eedcc737'
for row in json.loads(idx.read_text())['reports_and_evidence']:assert sha(R.parent/row['path'])==row['sha256']
prior=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(prior['files'])==29 and all(sha(previous/f['path'])==f['sha256'] and (previous/f['path']).stat().st_size==f['bytes'] for f in prior['files'])
copies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==copies[key]
oldmanifest=json.loads((B/'files-manifest.json').read_text());assert len(oldmanifest['files'])==274 and all(sha(B/f['path'])==f['sha256'] for f in oldmanifest['files'])
supplement=[]
for name in ('work/watchdog043/verify_frozen043.py','evidence/e0/resumed/watchdog043-freeze-verification.json'):
 target=R/Path(name).name;assert not target.exists();shutil.copy2(P/name,target);supplement.append({'original_path':name,'copied_file':target.name,'sha256':sha(target)})
extra=json.loads((R/'watchdog043-freeze-verification.json').read_text());assert extra['manifest_sha256']=='c8418fed0ad43a18880dfa3750acf24e7fa6bdf52c1390ca530904cd47cc7ca1' and extra['frozen_and_current_members_verified']==284
for row in extra['live']:
 raw=(Q/row['path']).read_bytes();assert len(raw)==row['after_bytes'] and sha(Q/row['path'])==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
result={'two_command_input_log_joins':cases,'exact_single_phase_token_addition':True,'initial34_methods_unchanged_in_final37':True,'three_exact_diffs':diffs,'author_unchanged042_reproduction_matches_B18_failures_and4_snapshots':True,'all15_A53_prefixes':prefixes,'five_actual_source_body_joins':joins,'source_protocol_registry_controller_phases_agree':active,'r42_evidence_preserved':29,'r42_B_copies_preserved':237,'frozen042_members_preserved':274,'supplemental_postfreeze_inputs':supplement,'scope':'Bounded phase repair provenance; original defects retained. No old original scratch read, new scratch/writer, host/Linux/resource/operational qualification or broad original/archive sweep.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'author_outcomes':[x['outcome'] for x in cases],'single_token_change':True,'source_joins':len(joins),'handoffs':len(prefixes),'prior_evidence':29,'prior_B_copies':237,'frozen042':274,'original_reproductions_match':True},indent=2))
