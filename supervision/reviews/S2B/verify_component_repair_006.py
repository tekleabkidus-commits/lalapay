from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,base64
own=Path(__file__).resolve().parent;out=own/'retest-006';snap=out/'snapshot';sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(own/'review-005/addendum'/rel).read_bytes();current=(snap/rel).read_bytes();assert current.startswith(before),rel
  block=current[len(before):];pair.append(block)
  for required in [b'377b00e975a8f4d66a6720efab68c6c36e56ac04de0f711482eb42d0e462592b',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED',b'F01 remains OPEN']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ005_addendum_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(current)})
 assert pair[0]==pair[1],stage
identity=json.loads((snap/'delivery/ui/U00/preparation-006/CHECKPOINT-IDENTITY.json').read_bytes())
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];actual={r['path']:r for r in delta if r['state']!='UNCHANGED'}
assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for row in identity['frontendDelta']:assert actual[row['path']]['sha256']==row['afterSha256'] and actual[row['path']]['old_sha256']==row['beforeSha256']
run_checks=[];previous=None
for stamp in ['20260909T024213Z','20260909T024421Z']:
 folder=snap/'delivery/ui/U00/preparation-006'/stamp;inputs=json.loads((folder/'INPUT-MANIFEST.json').read_bytes());result=json.loads((folder/'RESULTS.json').read_bytes())
 assert result['inputManifestSha256']==sha((folder/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 for rel,digest in inputs.items():
  target=folder/'inputs/frontend'/rel if stamp=='20260909T024213Z' else snap/'frontend'/rel
  assert sha(target.read_bytes())==digest,(stamp,rel)
 for command in result['commands']:
  assert sha((folder/command['stdout']).read_bytes())==command['stdoutSha256']
  assert sha((folder/command['stderr']).read_bytes())==command['stderrSha256']
 stats=json.loads((folder/'artifacts/browser-results.json').read_bytes())['stats']
 run_checks.append({'run':stamp,'input_count':len(inputs),'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats,'changed_from_before':[] if previous is None else [key for key in set(inputs)|set(previous) if inputs.get(key)!=previous.get(key)]})
 if previous is None:
  assert inputs['packages/design-system/src/SearchableCombobox.tsx']=='9dc8aef94c01c872ce55653b48fc637c537fe3bc4a47e6208bed1c94f7a33f03'
 else:assert run_checks[-1]['changed_from_before']==['packages/design-system/src/SearchableCombobox.tsx']
 previous=inputs
assert run_checks[0]['browser_stats']['expected']==33 and run_checks[0]['browser_stats']['unexpected']==5
assert run_checks[1]['browser_stats']['expected']==38 and run_checks[1]['browser_stats']['unexpected']==0
browser=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats']
probes=json.loads((out/'independent-probes/results.json').read_bytes());observations=[]
def collect(suite):
 for spec in suite.get('specs',[]):
  for test in spec.get('tests',[]):
   for result in test.get('results',[]):
    row={'test':spec['title'],'status':result['status'],'observations':[]}
    for attachment in result.get('attachments',[]):
     if attachment.get('name')=='observed-state' and 'body' in attachment:row['observations'].append(json.loads(base64.b64decode(attachment['body'])))
    observations.append(row)
 for child in suite.get('suites',[]):collect(child)
for suite in probes['suites']:collect(suite)
assert browser['expected']==38 and browser['unexpected']==browser['flaky']==browser['skipped']==0
assert probes['stats']['expected']==7 and probes['stats']['unexpected']==probes['stats']['flaky']==probes['stats']['skipped']==0
for row in json.loads((out/'CAPTURE-RESULT.json').read_bytes())['original_B_regression_inputs']:
 assert sha((out/'frontend'/row['path']).read_bytes())==row['sha256']==sha((own/'review-005/frontend'/row['path']).read_bytes())
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends_verified':5,'frontend_inputs':65,'frontend_deltas':2,'producer_runs':run_checks,'independent_browser_stats':browser,'original_B_probe_stats':probes['stats'],'B_probe_inputs_unchanged':True,'probe_observations':observations,'stage_acceptance':'NOT_GRANTED'}
(out/'RECORD-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'records':len(records),'pairs':5,'producer_runs':run_checks,'B_default':browser,'B_original':probes['stats']},indent=2))
