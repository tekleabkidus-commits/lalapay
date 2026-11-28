from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,base64
own=Path(__file__).resolve().parent;out=own/'retest-008';snap=out/'snapshot';prep=snap/'delivery/ui/U00/preparation-008';sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(own/'review-007/snapshot'/rel).read_bytes();current=(snap/rel).read_bytes();assert current.startswith(before),rel
  block=current[len(before):];pair.append(block)
  for required in [b'cb842b64c57101f78ef0a70bb534d8237e2ea891e336e2e8bd150f7629d6e73f',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED',b'both007findings remain OPEN',b'no human or qualified-owner review']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ007_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(current)})
 assert pair[0]==pair[1],stage
identity=json.loads((prep/'CHECKPOINT-IDENTITY.json').read_bytes())
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];actual={r['path']:r for r in delta if r['state']!='UNCHANGED'}
assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for row in identity['frontendDelta']:assert actual[row['path']]['sha256']==row['afterSha256'] and actual[row['path']]['old_sha256']==row['beforeSha256']
run_checks=[];previous=None
for stamp,passed,failed in [('20260909T031522Z',50,2),('20260909T031816Z',52,0),('20260909T032042Z',53,0),('20260909T032520Z',53,0)]:
 folder=prep/stamp;inputs=json.loads((folder/'INPUT-MANIFEST.json').read_bytes());result=json.loads((folder/'RESULTS.json').read_bytes())
 assert result['inputManifestSha256']==sha((folder/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 for rel,digest in inputs.items():
  target=folder/'inputs/frontend'/rel if stamp!='20260909T032520Z' else snap/'frontend'/rel
  assert sha(target.read_bytes())==digest,(stamp,rel)
 for command in result['commands']:
  assert sha((folder/command['stdout']).read_bytes())==command['stdoutSha256']
  assert sha((folder/command['stderr']).read_bytes())==command['stderrSha256']
 stats=json.loads((folder/'artifacts/browser-results.json').read_bytes())['stats']
 assert stats['expected']==passed and stats['unexpected']==failed and stats['flaky']==stats['skipped']==0
 run_checks.append({'run':stamp,'input_count':len(inputs),'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats,'changed_from_previous':[] if previous is None else [key for key in set(inputs)|set(previous) if inputs.get(key)!=previous.get(key)]})
 if previous is None:assert inputs['packages/design-system/src/VirtualizedTable.tsx']==sha((own/'review-007/snapshot/frontend/packages/design-system/src/VirtualizedTable.tsx').read_bytes())
 previous=inputs
geometry=[]
for name in ['geometry-20260909T032042Z','geometry-20260909T032520Z','geometry-20260909T032520Z-02','geometry-20260909T032520Z-03']:
 folder=prep/name;result=json.loads((folder/'RESULTS.json').read_bytes());observations=json.loads((folder/'OBSERVATIONS.json').read_bytes());stamp='20260909T032042Z' if '032042Z' in name else '20260909T032520Z'
 assert result['finalInputManifestSha256']==sha((prep/stamp/'INPUT-MANIFEST.json').read_bytes())
 assert result['observations']==len(observations)==28
 assert all(r['focused'] and r['intersectsViewport'] and r['mountedRows']<40 for r in observations)
 command_file=prep/(name+'-COMMAND.json');command=None
 if command_file.exists():
  command=json.loads(command_file.read_bytes());assert command['runnerSha256']==sha((folder/'RUNNER.mjs').read_bytes())
  for stream in ['stdout','stderr']:assert sha((prep/command[stream]).read_bytes())==command[stream+'Sha256']
 geometry.append({'name':name,'result':result,'observations_verified':len(observations),'raw_command_streams_verified':command is not None,'exit_code':None if command is None else command['exitCode']})
assert sha((prep/'geometry-20260909T032520Z-03/RESULTS.json').read_bytes())==identity['geometryResultsSha256']
assert geometry[-1]['result']['consoleErrors']==[] and geometry[-1]['result']['status']=='PASS_SCOPED'
originals=json.loads((out/'ORIGINAL-B-INPUTS.json').read_bytes())
for row in originals:assert sha((out/'frontend'/row['path']).read_bytes())==row['sha256']==sha((own/'review-007/frontend'/row['path']).read_bytes())
def read_browser(path):
 data=json.loads(path.read_bytes());observations=[]
 def collect(suite):
  for spec in suite.get('specs',[]):
   for test in spec.get('tests',[]):
    for result in test.get('results',[]):
     row={'test':spec['title'],'status':result['status'],'observations':[]}
     for attachment in result.get('attachments',[]):
      if attachment.get('contentType')=='application/json' and 'body' in attachment:row['observations'].append({'name':attachment['name'],'value':json.loads(base64.b64decode(attachment['body']))})
     observations.append(row)
  for child in suite.get('suites',[]):collect(child)
 for suite in data['suites']:collect(suite)
 return {'stats':data['stats'],'observations':observations}
browser=read_browser(out/'delivery/ui/U00/browser-results.json');probes=read_browser(out/'independent-probes/results.json');supplement=read_browser(out/'independent-cancellation/results.json');cancellation_before_restore=read_browser(out/'independent-cancellation-03/results.json');cancellation=read_browser(out/'independent-cancellation-04/results.json')
for value,count in [(browser,53),(probes,7),(cancellation,5)]:
 stats=value['stats'];assert stats['expected']==count and stats['unexpected']==stats['flaky']==stats['skipped']==0,stats
assert supplement['stats']['expected']==3 and supplement['stats']['unexpected']==6
assert cancellation_before_restore['stats']['expected']==1 and cancellation_before_restore['stats']['unexpected']==5
for suite in [supplement,cancellation_before_restore,cancellation]:
 for test in suite['observations']:
  for item in test['observations']:
   if item['name']=='console-errors':assert item['value']==[]
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends_verified':5,'frontend_inputs':72,'frontend_deltas':6,'producer_runs':run_checks,'producer_geometry':geometry,'independent_browser':browser,'original_B_probes':probes,'B_original_inputs_unchanged':originals,'supplement_attempt_1':supplement,'cancellation_before_restore_fix':cancellation_before_restore,'cancellation_retest':cancellation,'stage_acceptance':'NOT_GRANTED'}
(out/'RECORD-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'records':len(records),'pairs':5,'producer_runs':run_checks,'B_default':browser['stats'],'B_original':probes['stats'],'B_supplement_first':supplement['stats'],'B_cancellation_final':cancellation['stats']},indent=2))
