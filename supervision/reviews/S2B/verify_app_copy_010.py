from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64
own=Path(__file__).resolve().parent;out=own/'review-010';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-010';sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(own/'review-009/snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before),rel;block=data[len(before):];pair.append(block)
  for required in [b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ009_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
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

runs=[]
for name in ['prototype-20260909T035159Z','20260909T035349Z']:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes())
 for rel,digest in inputs.items():
  target=run/'inputs/frontend'/rel if name.startswith('prototype') else snap/'frontend'/rel
  assert sha(target.read_bytes())==digest,(name,rel)
 for index,command in enumerate(result['commands'],1):
  stdout=command.get('stdout',f'{index:02d}-stdout.log');stderr=command.get('stderr',f'{index:02d}-stderr.log')
  assert sha((run/stdout).read_bytes())==command['stdoutSha256'] and sha((run/stderr).read_bytes())==command['stderrSha256'],(name,index)
 if 'inputManifestSha256' in result:assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes())
 if 'changedInputs' in result:assert not result['changedInputs']
 browser=run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json');stats=json.loads(browser.read_bytes())['stats']
 runs.append({'run':name,'inputs':len(inputs),'command_exits':[row['exitCode'] for row in result['commands']],'browser_stats':stats})
assert [(r['browser_stats']['expected'],r['browser_stats']['unexpected']) for r in runs]==[(10,0),(70,0)]
assert all(r['browser_stats']['skipped']==r['browser_stats']['flaky']==0 for r in runs)
integration=json.loads((folder/'INTEGRATION.json').read_bytes());prototype=folder/'prototype-20260909T035159Z';oldroot=own/'review-009/snapshot/frontend';checks=[]
assert integration['baseManifestSha256']==sha((own/'review-009/SNAPSHOT-MANIFEST.json').read_bytes())
assert integration['prototypeInputsSha256']==sha((prototype/'INPUT-MANIFEST.json').read_bytes())
for rel,digest in integration['after'].items():
 assert sha((snap/'frontend'/rel).read_bytes())==sha((prototype/'inputs/frontend'/rel).read_bytes())==digest
 before=oldroot/rel;assert integration['before'][rel]==(sha(before.read_bytes()) if before.exists() else None)
 checks.append(rel)
assert len(checks)==11
canonical=snap/'frontend/tests/browser/app-copy.spec.ts';prototype_test=prototype/'inputs/frontend/tests/browser/app-copy.spec.ts'
assert sha(canonical.read_bytes())==integration['canonicalTestSha256']
import difflib
before_test=prototype_test.read_text().replace('127.0.0.1:4962','127.0.0.1:4320');after_test=canonical.read_text()
assert before_test!=after_test
(out/'PROTOTYPE-TEST-DELTA.diff').write_text(''.join(difflib.unified_diff(before_test.splitlines(True),after_test.splitlines(True),fromfile='prototype after port normalization',tofile='final canonical')),encoding='utf-8')
for name,relative in [('B008-CLOSURE.json','retest-008'),('B009-DISPOSITION.json','review-009')]:
 previous=json.loads((folder/name).read_bytes());assert previous['reportSha256']==sha((own/relative/('S2B-UI-008.md' if relative=='retest-008' else 'S2B-UI-009.md')).read_bytes())
 assert previous['manifestSha256']==sha((own/relative/'REPORT-MANIFEST.json').read_bytes()) and not previous['mismatches']
assert sha((snap/'frontend/package-lock.json').read_bytes())==sha((oldroot/'package-lock.json').read_bytes())
assert sha((snap/'frontend/packages/design-system/src/VirtualizedTable.tsx').read_bytes())==sha((oldroot/'packages/design-system/src/VirtualizedTable.tsx').read_bytes())
browser=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert browser['expected']==70 and browser['unexpected']==browser['skipped']==browser['flaky']==0
probes=json.loads((out/'independent-probes/results.json').read_bytes());assert probes['stats']['expected']==7 and probes['stats']['unexpected']==probes['stats']['skipped']==probes['stats']['flaky']==0
observations=[]
def collect(suite):
 for spec in suite.get('specs',[]):
  for test in spec.get('tests',[]):
   for result in test.get('results',[]):
    row={'test':spec['title'],'status':result['status'],'observations':[]}
    for attachment in result.get('attachments',[]):
     if attachment.get('contentType')=='application/json' and 'body' in attachment:
      value=json.loads(base64.b64decode(attachment['body']));row['observations'].append({'name':attachment['name'],'data':value})
      if attachment['name']=='console-errors':assert value==[]
    observations.append(row)
 for child in suite.get('suites',[]):collect(child)
for suite in probes['suites']:collect(suite)
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'source_aspect_checks':refs,'frontend_input_count':86,'frontend_delta_count':len(actual),'dependencies_and_collection_unchanged':True,'producer_runs':runs,'integration_prototype_inputs_verified':checks,'canonical_test_additions':'Open expanded-dialog axe/overflow/screenshots and revised final case title; exact diff preserved','extraction':json.loads((out/'EXTRACTION-VERIFICATION.json').read_bytes()),'independent_default_browser':browser,'independent_probes':{'stats':probes['stats'],'tests':observations},'prior_B008_and_B009_records':'Verified current closure/pass hashes now included additively in all ten records','stage_acceptance':'NOT_GRANTED','prior_192_fact_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'pairs':5,'source_aspects':len(refs),'producer_runs':runs,'independent_default':browser,'independent_probes':probes['stats']},indent=2))
