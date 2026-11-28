from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64,difflib
own=Path(__file__).resolve().parent;out=own/'review-014';snap=out/'snapshot';prior=own/'review-013';folder=snap/'delivery/ui/U00/preparation-014';sha=lambda b:hashlib.sha256(b).hexdigest()
closure=json.loads((folder/'B012-CLOSURE.json').read_bytes());assert closure['reportSha256']==sha((own/'retest-012/S2B-UI-012.md').read_bytes()) and closure['manifestSha256']==sha((own/'retest-012/REPORT-MANIFEST.json').read_bytes()) and closure['verifiedFiles']==762 and not closure['newFindings']
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block)
  for required in [closure['reportSha256'].encode(),closure['manifestSha256'].encode(),b'individual legacy entries are not runtime-frozen',b'B013 final disposition remains pending',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ013_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());assert contract['sourceRelease']=='2.1.0' and contract['planningRelease']=='1.0.1'
for row in contract['registerInputs']:assert sha((snap/row['path']).read_bytes())==row['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for ref in contract['unitAspects']:
 data=(snap/ref['path']).read_bytes();assert sha(data)==ref['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[ref['startLine']-1:ref['endLine']]).strip();unit=units[ref['unitId']]
 assert text==ref['text']==unit['text'] and sha(text.encode())==ref['textSha256']==unit['text_sha256'];assert int(unit['start_line'])==ref['startLine'] and int(unit['end_line'])==ref['endLine'] and unit['doc_id']==ref['docId'];assert ref['wholeUnitAcceptance']=='NOT_CLAIMED' and ref['semanticQueueMutation']=='NONE'
 refs.append({'unit':ref['unitId'],'lines':[ref['startLine'],ref['endLine']],'source_register_join':True,'interpretation':'CONSISTENT_BOUNDED_ASPECT_ONLY','remaining_gap':ref['remainingOwnedGap']})
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==95;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==8
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
old_inputs={r['path'][len('frontend/'):]:r['sha256'] for r in json.loads((prior/'CAPTURE-RESULT.json').read_bytes())['frontend_delta']};runs=[];input_sets={};failure_messages=[]
for name,count,expected,unexpected in [('baseline-20260909T045537Z',95,0,1),('prototype-20260909T045620Z',96,8,0),('20260909T045804Z',95,88,0)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count;input_sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 for i,row in enumerate(result['commands'],1):assert sha((run/row.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==row['stdoutSha256'] and sha((run/row.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==row['stderrSha256']
 assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 browser=json.loads((run/('artifacts/browser-results.json' if name=='20260909T045804Z' else 'artifacts/prototype-browser-results.json')).read_bytes());stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,unexpected,0,0)
 assert [r['exitCode'] for r in result['commands']]==([0]*6+[1] if unexpected else [0]*len(result['commands']))
 if name.startswith('baseline'):
  differing=[rel for rel,digest in old_inputs.items() if inputs[rel]!=digest];assert differing==['tools/serve-dialog-harness.mjs'],differing
  old_server=(prior/'snapshot/frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8');baseline_server=(run/'inputs/frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8');assert old_server.replace('port:4320','port:4984')==baseline_server
  (out/'BASELINE-SERVER-PORT.diff').write_text(''.join(difflib.unified_diff(old_server.splitlines(True),baseline_server.splitlines(True),fromfile='013-test-server',tofile='baseline-test-server')),encoding='utf-8')
  def failures(s):
   for spec in s.get('specs',[]):
    for test in spec.get('tests',[]):
     for res in test.get('results',[]):
      if res['status']=='failed':failure_messages.append({'test':spec['title'],'errors':[r.get('message','') for r in res.get('errors',[])]})
   for child in s.get('suites',[]):failures(child)
  for s in browser['suites']:failures(s)
 if name=='20260909T045804Z':
  assert inputs=={r['path'][len('frontend/'):]:r['sha256'] for r in delta};source=json.loads((run/'SOURCE-INPUT.json').read_bytes());assert sha((snap/source['path']).read_bytes())==source['sha256'];built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats})
assert len(failure_messages)==1 and 'Opened local details for EX-00001' in failure_messages[0]['errors'][0]
integration=json.loads((folder/'INTEGRATION.json').read_bytes());proto=folder/'prototype-20260909T045620Z';assert integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes()) and integration['prototypeInputManifestSha256']==sha((proto/'INPUT-MANIFEST.json').read_bytes());identical=[]
for r in integration['files']:
 rel=r['path'];before=prior/'snapshot/frontend'/rel;assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None);assert sha((snap/'frontend'/rel).read_bytes())==r['afterSha256'];assert sha((proto/'inputs/frontend'/rel).read_bytes())==r['prototypeSha256']
 if r['afterSha256']==r['prototypeSha256']:identical.append(rel)
assert len(identical)==7
test_rel=Path('tests/browser/child-copy.spec.ts');canonical=(snap/'frontend'/test_rel).read_text(encoding='utf-8');prototype=(proto/'inputs/frontend'/test_rel).read_text(encoding='utf-8');baseline=(folder/'baseline-20260909T045537Z/inputs/frontend'/test_rel).read_text(encoding='utf-8');assert baseline==prototype and canonical.replace('127.0.0.1:4320','127.0.0.1:4984')==prototype
(out/'PROTOTYPE-TEST-DELTA.diff').write_text(''.join(difflib.unified_diff(prototype.splitlines(True),canonical.splitlines(True),fromfile='prototype-child-copy',tofile='canonical-child-copy')),encoding='utf-8')
for rel in ['apps/agent-portal/src/foundation-copy.ts','apps/agent-portal/src/collection-copy.ts','apps/backoffice/src/confirmation-copy.ts','package-lock.json','packages/design-system/src/VirtualizedTable.tsx','packages/design-system/src/TypedConfirmationDialog.tsx','packages/api-client/src/errors.ts','packages/api-client/src/fixtures.ts','packages/shared-utils/src/index.ts']:assert (snap/'frontend'/rel).read_bytes()==(prior/'snapshot/frontend'/rel).read_bytes()
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(88,0,0,0)
raw=json.loads((out/'independent-probes/results.json').read_bytes());assert (raw['stats']['expected'],raw['stats']['unexpected'],raw['stats']['skipped'],raw['stats']['flaky'])==(7,0,0,0);tests=[]
def collect(s):
 for spec in s.get('specs',[]):
  for test in spec.get('tests',[]):
   for res in test.get('results',[]):
    assert res['status']=='passed';attachments=[]
    for a in res.get('attachments',[]):
     if a.get('contentType')=='application/json' and 'body' in a:
      b=base64.b64decode(a['body']);v=json.loads(b)
      if a['name']=='console-errors':assert v==[]
      if a['name']=='individual-copy-resets':assert len(v['resets'])==8
      attachments.append({'name':a['name'],'sha256':sha(b),'value':v})
    tests.append({'test':spec['title'],'status':res['status'],'attachments':attachments})
 for child in s.get('suites',[]):collect(child)
for s in raw['suites']:collect(s)
command=json.loads((out/'independent-probes/COMMAND.json').read_bytes());assert command['exit_code']==0 and sha((out/'independent-probes/stdout.log').read_bytes())==command['stdout_sha256'] and sha((out/'independent-probes/stderr.log').read_bytes())==command['stderr_sha256']
for row in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert row['exit_code']==0 and sha((out/'independent-commands'/row['stdout']).read_bytes())==row['stdout_sha256'] and sha((out/'independent-commands'/row['stderr']).read_bytes())==row['stderr_sha256']
cua=json.loads((out/'cua/observations.json').read_bytes());assert cua['before']['focused']=='Block example' and cua['after']['result']=='Completed Current block example' and cua['restored']['result']==cua['before']['result'];assert all(cua[k]['density']=='compact' and cua[k]['dialogs']==0 for k in ['before','after','restored'])
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'B012_closure':closure,'B013_pending_at_capture_preserved':True,'B013_immutability_qualification_present':True,'source_aspects':refs,'frontend_inputs':95,'frontend_deltas':list(actual.values()),'producer_runs':runs,'baseline_failure':failure_messages,'baseline_previous_inputs':{'unchanged':92,'only_change':'Test-only server port4320 to4984; application bytes unchanged'},'seven_identical_prototype_files':identical,'baseline_and_prototype_browser_test_identical':True,'canonical_browser_difference':'Port only after universal newline reading','catalogs_helpers_dependencies_and_shared_components_unchanged':True,'independent_browser':default,'independent_probes':{'stats':raw['stats'],'tests':tests},'CUA':cua,'result':'PASS_SCOPED','open_findings':[],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'source_aspects':len(refs),'producer_browser':[r['browser_stats'] for r in runs],'independent_browser':default,'independent_probes':raw['stats'],'prototype_identical_files':len(identical),'result':'PASS_SCOPED'},indent=2))
