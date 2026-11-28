from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64
own=Path(__file__).resolve().parent;out=own/'review-007';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-007';sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(own/'retest-006/snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before),rel;block=data[len(before):];pair.append(block)
  for required in [b'e0b14e06617f05ac52e76b530693e332fbe197c371397cb72179a01bf9166c23',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ006_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());refs=[]
for register in contract['registerInputs']:assert sha((snap/register['path']).read_bytes())==register['sha256']
units={row['unit_id']:row for row in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
for ref in contract['unitAspects']:
 data=(snap/ref['path']).read_bytes();assert sha(data)==ref['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[ref['startLine']-1:ref['endLine']]).strip();unit=units[ref['unitId']]
 assert text==ref['text']==unit['text'] and sha(text.encode())==ref['textSha256']==unit['text_sha256']
 assert int(unit['start_line'])==ref['startLine'] and int(unit['end_line'])==ref['endLine'] and unit['doc_id']==ref['docId']
 assert ref['wholeUnitAcceptance']=='NOT_CLAIMED' and ref['semanticQueueMutation']=='NONE' and ref['remainingOwnedGap']
 refs.append({'unit':ref['unitId'],'doc':ref['docId'],'lines':[ref['startLine'],ref['endLine']],'bounded_aspect':ref['boundedPreparationAspect'],'gap':ref['remainingOwnedGap'],'source_text_interpretation':'CONSISTENT_BOUNDED_ASPECT_ONLY'})
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];actual={r['path']:r for r in delta if r['state']!='UNCHANGED'}
assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for row in identity['frontendDelta']:assert actual[row['path']]['sha256']==row['afterSha256'] and actual[row['path']]['old_sha256']==row['beforeSha256']
current_lock=json.loads((snap/'frontend/package-lock.json').read_bytes())['packages'];old_lock=json.loads((own/'retest-006/snapshot/frontend/package-lock.json').read_bytes())['packages']
dependency_delta={key:('ADDED' if key not in old_lock else 'CHANGED') for key in current_lock if current_lock[key]!=old_lock.get(key)}
assert set(dependency_delta)=={'node_modules/@tanstack/react-virtual','node_modules/@tanstack/virtual-core','packages/design-system'}
assert current_lock['node_modules/@tanstack/react-virtual']['version']=='3.14.11' and current_lock['node_modules/@tanstack/virtual-core']['version']=='3.17.9'
assert not (set(old_lock)-set(current_lock))
runs=[]
for name in ['prototype-20260909T024839Z','prototype-20260909T025101Z','prototype-20260909T025253Z','20260909T025501Z','20260909T025758Z']:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes())
 for rel,digest in inputs.items():
  target=run/'inputs/frontend'/rel if name!='20260909T025758Z' else snap/'frontend'/rel
  assert sha(target.read_bytes())==digest,(name,rel)
 for index,command in enumerate(result['commands'],1):
  stdout=command.get('stdout',f'{index:02d}-stdout.log');stderr=command.get('stderr',f'{index:02d}-stderr.log')
  assert sha((run/stdout).read_bytes())==command['stdoutSha256'] and sha((run/stderr).read_bytes())==command['stderrSha256'],(name,index)
 if 'changedInputs' in result:assert not result['changedInputs']
 browser=run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json');stats=json.loads(browser.read_bytes())['stats']
 runs.append({'run':name,'inputs':len(inputs),'command_exits':[row['exitCode'] for row in result['commands']],'browser_stats':stats})
assert [(r['browser_stats']['expected'],r['browser_stats']['unexpected']) for r in runs]==[(3,3),(6,0),(7,0),(42,3),(45,0)]
integration=json.loads((folder/'INTEGRATION-COMMANDS.json').read_bytes())
for index,command in enumerate(integration,1):assert sha((folder/f'integration-{index:02d}-stdout.log').read_bytes())==command['stdoutSha256'] and sha((folder/f'integration-{index:02d}-stderr.log').read_bytes())==command['stderrSha256']
audit=json.loads((out/'independent-commands/audit-stdout.log').read_bytes());assert audit['metadata']['vulnerabilities']['total']==0
browser=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert browser['expected']==45 and browser['unexpected']==browser['skipped']==browser['flaky']==0
probe_results=[]
def collect(suite,result_rows):
 for spec in suite.get('specs',[]):
  for test in spec.get('tests',[]):
   for result in test.get('results',[]):
    row={'test':spec['title'],'status':result['status'],'observations':[]}
    for attachment in result.get('attachments',[]):
     if attachment.get('contentType')=='application/json' and 'body' in attachment:row['observations'].append({'name':attachment['name'],'data':json.loads(base64.b64decode(attachment['body']))})
    result_rows.append(row)
 for child in suite.get('suites',[]):collect(child,result_rows)
for name in ['independent-probes','jump-diagnostic','jump-diagnostic-02']:
 data=json.loads((out/name/'results.json').read_bytes());rows=[]
 for suite in data['suites']:collect(suite,rows)
 probe_results.append({'run':name,'stats':data['stats'],'tests':rows})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'source_aspect_checks':refs,'frontend_input_count':70,'frontend_delta_count':len(actual),'dependency_delta':dependency_delta,'producer_runs':runs,'integration_commands_verified':len(integration),'independent_audit':audit['metadata'],'independent_default_browser':browser,'independent_probes':probe_results,'stage_acceptance':'NOT_GRANTED','prior_192_fact_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'pairs':5,'source_aspects':len(refs),'dependency_delta':dependency_delta,'producer_runs':runs,'independent_default':browser,'probes':[{'run':p['run'],'stats':p['stats']} for p in probe_results]},indent=2))
