from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64,difflib
own=Path(__file__).resolve().parent;out=own/'retest-012';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-012';prior=own/'review-011';sha=lambda b:hashlib.sha256(b).hexdigest()
report_sha='86e862931b4db4bfb88d253036f4517ad241d99ca41e507344883ceacac276a8';manifest_sha='d8895d10aad8a2a954edc0883b7d9e02fa24a92fdc1d71e70e5085abc0e714b5'
assert sha((prior/'S2B-UI-011.md').read_bytes())==report_sha and sha((prior/'REPORT-MANIFEST.json').read_bytes())==manifest_sha
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  old=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(old),rel;block=data[len(old):];pair.append(block)
  for required in [report_sha.encode(),manifest_sha.encode(),b'S2B-UI-011 requested one P2 repair, F01:',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ011_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
finding=json.loads((folder/'B011-FINDING.json').read_bytes());assert finding['reportSha256']==report_sha and finding['manifestSha256']==manifest_sha and finding['verifiedFiles']==1016 and not finding['mismatches']
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());assert contract['sourceRelease']=='2.1.0' and contract['planningRelease']=='1.0.1'
for row in contract['registerInputs']:assert sha((snap/row['path']).read_bytes())==row['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for ref in contract['unitAspects']:
 data=(snap/ref['path']).read_bytes();assert sha(data)==ref['fileSha256'] and data==(prior/'snapshot'/ref['path']).read_bytes()
 text='\n'.join(data.decode('utf-8-sig').splitlines()[ref['startLine']-1:ref['endLine']]).strip();unit=units[ref['unitId']]
 assert text==ref['text']==unit['text'] and sha(text.encode())==ref['textSha256']==unit['text_sha256']
 assert int(unit['start_line'])==ref['startLine'] and int(unit['end_line'])==ref['endLine'] and unit['doc_id']==ref['docId']
 assert ref['wholeUnitAcceptance']=='NOT_CLAIMED' and ref['semanticQueueMutation']=='NONE'
 refs.append({'unit':ref['unitId'],'lines':[ref['startLine'],ref['endLine']],'unchanged_source_and_register_join':True,'interpretation':'CONSISTENT_BOUNDED_REPAIR_ONLY','remaining_gap':ref['remainingOwnedGap']})
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==91;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'}
assert set(actual)=={'frontend/apps/agent-portal/src/App.tsx','frontend/tests/browser/notice-copy-repair.spec.ts'}
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for row in identity['frontendDelta']:assert actual[row['path']]['sha256']==row['afterSha256'] and actual[row['path']]['old_sha256']==row['beforeSha256']
repair=json.loads((folder/'REPAIR-IDENTITY.json').read_bytes());assert repair['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes())
assert repair['beforeSha256']==sha((prior/'snapshot'/repair['source']).read_bytes()) and repair['afterSha256']==sha((snap/repair['source']).read_bytes())
runs=[];input_sets=[]
for name,expected,unexpected in [('20260909T042329Z',74,3),('20260909T042727Z',77,0)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==91;input_sets.append(inputs)
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 source=json.loads((run/'SOURCE-INPUT.json').read_bytes());assert sha((snap/source['path']).read_bytes())==source['sha256']
 for row in result['commands']:
  assert sha((run/row['stdout']).read_bytes())==row['stdoutSha256'] and sha((run/row['stderr']).read_bytes())==row['stderrSha256']
 browser=json.loads((run/'artifacts/browser-results.json').read_bytes());stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,unexpected,0,0)
 assert [r['exitCode'] for r in result['commands']]==[0,0,0,0,0,1 if unexpected else 0]
 built=list(p for p in (run/'built').rglob('*') if p.is_file());assert len(built)==16
 for p in built:
  base=prior/'snapshot/frontend/apps' if unexpected else snap/'frontend/apps';assert p.read_bytes()==(base/p.relative_to(run/'built')).read_bytes(),(name,str(p))
 failures=[]
 def read_failed(s):
  for spec in s.get('specs',[]):
   for test in spec.get('tests',[]):
    for res in test.get('results',[]):
     if res['status']=='failed':failures.append({'test':spec['title'],'errors':[e.get('message','') for e in res.get('errors',[])]})
  for child in s.get('suites',[]):read_failed(child)
 for suite in browser['suites']:read_failed(suite)
 assert len(failures)==unexpected
 runs.append({'run':name,'inputs':len(inputs),'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats,'built_artifacts_matching_corresponding_snapshot':16,'failures':failures})
changed=[rel for rel in input_sets[0] if input_sets[0][rel]!=input_sets[1][rel]];assert changed==['apps/agent-portal/src/App.tsx'],changed
assert input_sets[0]['apps/agent-portal/src/App.tsx']==repair['beforeSha256']
assert input_sets[1]=={r['path'][len('frontend/'):]:r['sha256'] for r in delta}
assert identity['finalInputManifestSha256']==sha((folder/'20260909T042727Z/INPUT-MANIFEST.json').read_bytes())
for row in json.loads((out/'ORIGINAL-B-PROBE-IDENTITY.json').read_bytes()):assert sha((out/'frontend'/row['path']).read_bytes())==row['sha256']==sha((prior/'frontend'/row['path']).read_bytes())
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(77,0,0,0)
probe_results=[]
for dirname,total in [('independent-probes',9),('independent-notice-lifecycle-02',5)]:
 raw=json.loads((out/dirname/'results.json').read_bytes());stats=raw['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(total,0,0,0);tests=[]
 def collect(s):
  for spec in s.get('specs',[]):
   for test in spec.get('tests',[]):
    for res in test.get('results',[]):
     assert res['status']=='passed';attachments=[]
     for item in res.get('attachments',[]):
      if item.get('contentType')=='application/json' and 'body' in item:
       data=base64.b64decode(item['body']);value=json.loads(data)
       if item['name'].startswith('console-errors'):assert value==[]
       if item['name']=='old-new-state-snapshots':assert len(value)==2 and len(value[0])==len(value[1])==10 and value[0]==value[1];value={'compared_states':10,'equal':True}
       attachments.append({'name':item['name'],'bytes':len(data),'sha256':sha(data),'value':value})
     tests.append({'test':spec['title'],'status':res['status'],'attachments':attachments})
  for child in s.get('suites',[]):collect(child)
 for s in raw['suites']:collect(s)
 probe_results.append({'directory':dirname,'stats':stats,'tests':tests})
failed=json.loads((out/'independent-notice-lifecycle/results.json').read_bytes());assert failed['errors'] and not failed['suites'] and failed['stats']['expected']==failed['stats']['unexpected']==0
old=(out/'independent-notice-lifecycle/inputs/reviewer-notice-tests/notice-lifecycle.spec.ts').read_text(encoding='utf-8');new=(out/'frontend/reviewer-notice-tests/notice-lifecycle.spec.ts').read_text(encoding='utf-8');assert old.replace('[{},defaults[kind]];','[{},defaults[kind]]];')==new
(out/'REVIEWER-TEST-CORRECTION.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='failed-reviewer-test',tofile='corrected-reviewer-test')),encoding='utf-8')
for dirname in ['independent-probes','independent-notice-lifecycle','independent-notice-lifecycle-02']:
 command=json.loads((out/dirname/'COMMAND.json').read_bytes());assert sha((out/dirname/'stdout.log').read_bytes())==command['stdout_sha256'] and sha((out/dirname/'stderr.log').read_bytes())==command['stderr_sha256']
for row in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert row['exit_code']==0 and sha((out/'independent-commands'/row['stdout']).read_bytes())==row['stdout_sha256'] and sha((out/'independent-commands'/row['stderr']).read_bytes())==row['stderr_sha256']
cua=json.loads((out/'cua/observations.json').read_bytes());assert cua['refreshAfter']['notice']=='Current caller refresh result.' and cua['refreshDefault']['notice']=='Fixture refreshed. No server request was made.' and cua['confirmationAfter']['notice']=='Current caller confirmation result.' and cua['confirmationDefault']['notice']=='Confirmation interaction reviewed. No payment was submitted.'
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'source_aspects':refs,'frontend_inputs':91,'deltas':list(actual.values()),'producer_runs':runs,'only_before_after_input_change':changed,'independent_browser':default,'independent_probes':probe_results,'reviewer_setup_failure':'Missing array bracket; no test executed; exact failed inputs/raw outputs preserved, one-character correction verified','CUA':cua,'prior_B011_report_and_manifest_verified':True,'finding':'S2B-UI-011-F01_CLOSED','stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'source_aspects':len(refs),'producer_browser':[r['browser_stats'] for r in runs],'producer_input_delta':changed,'independent_default':default,'independent_probes':[p['stats'] for p in probe_results],'finding':result['finding']},indent=2))
