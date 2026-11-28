from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64
own=Path(__file__).resolve().parent;out=own/'review-013';snap=out/'snapshot';prior=own/'retest-012';folder=snap/'delivery/ui/U00/preparation-013';sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block)
  for required in [b'371c32f59d774fa4b5ba1913c83a96aeea9904d2919b08ff62da0dd64f9736cc',b'B012 retest is pending',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ012_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());assert contract['sourceRelease']=='2.1.0' and contract['planningRelease']=='1.0.1'
for row in contract['registerInputs']:assert sha((snap/row['path']).read_bytes())==row['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for ref in contract['unitAspects']:
 data=(snap/ref['path']).read_bytes();assert sha(data)==ref['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[ref['startLine']-1:ref['endLine']]).strip();unit=units[ref['unitId']]
 assert text==ref['text']==unit['text'] and sha(text.encode())==ref['textSha256']==unit['text_sha256']
 assert int(unit['start_line'])==ref['startLine'] and int(unit['end_line'])==ref['endLine'] and unit['doc_id']==ref['docId']
 assert ref['wholeUnitAcceptance']=='NOT_CLAIMED' and ref['semanticQueueMutation']=='NONE' and ref['remainingOwnedGap']
 refs.append({'unit':ref['unitId'],'lines':[ref['startLine'],ref['endLine']],'source_register_join':True,'interpretation':'CONSISTENT_BOUNDED_ASPECT_ONLY','remaining_gap':ref['remainingOwnedGap']})
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==93;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==8
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
runs=[]
for name,count,expected in [('prototype-20260909T043038Z',94,3),('20260909T044131Z',93,80)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 for i,row in enumerate(result['commands'],1):
  assert row['exitCode']==0;assert sha((run/row.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==row['stdoutSha256'];assert sha((run/row.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==row['stderrSha256']
 if 'inputManifestSha256' in result:assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 browser=json.loads((run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json')).read_bytes())['stats'];assert (browser['expected'],browser['unexpected'],browser['skipped'],browser['flaky'])==(expected,0,0,0)
 if not name.startswith('prototype'):
  assert inputs=={r['path'][len('frontend/'):]:r['sha256'] for r in delta}
  source=json.loads((run/'SOURCE-INPUT.json').read_bytes());assert sha((snap/source['path']).read_bytes())==source['sha256']
  artifacts=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(artifacts)==16
  for p in artifacts:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':browser})
integration=json.loads((folder/'INTEGRATION.json').read_bytes());prototype=folder/'prototype-20260909T043038Z';assert integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes());assert integration['prototypeInputsSha256']==sha((prototype/'INPUT-MANIFEST.json').read_bytes())
integrated=[]
for rel,digest in integration['after'].items():
 assert sha((snap/'frontend'/rel).read_bytes())==sha((prototype/'inputs/frontend'/rel).read_bytes())==digest
 before=prior/'snapshot/frontend'/rel;assert integration['before'][rel]==(sha(before.read_bytes()) if before.exists() else None);integrated.append(rel)
assert len(integrated)==7
canonical=snap/'frontend/tests/browser/helper-copy.spec.ts';assert sha(canonical.read_bytes())==integration['canonicalBrowserTestSha256'];canon=canonical.read_text(encoding='utf-8');proto=(prototype/'inputs/frontend/tests/browser/helper-copy.spec.ts').read_text(encoding='utf-8')
additions=["expect(await page.locator('.skip-link').evaluate(el=>el.getBoundingClientRect().bottom)).toBeLessThan(0);","await errors.scrollIntoViewIfNeeded();await page.screenshot({path:testInfo.outputPath(`helper-copy-viewport-${width}.png`)});"]
for addition in additions:assert canon.count(addition)==1;canon=canon.replace(addition,'')
assert canon.replace('127.0.0.1:4320','127.0.0.1:4982')==proto
drafts=[]
for name in ['HELPER-DRAFT-IDENTITY.json','ADAPTER-DRAFT-IDENTITY.json']:
 for row in json.loads((folder/name).read_bytes())['files']:
  assert sha((prior/'snapshot'/row['source']).read_bytes())==row['beforeSha256'];assert sha((folder/row['draft']).read_bytes())==row['draftSha256']==sha((snap/row['source']).read_bytes());drafts.append(row['source'])
old_draft=(folder/'draft-before-notice-repair/apps/agent-portal/src/App.tsx').read_text(encoding='utf-8');current_app=(snap/'frontend/apps/agent-portal/src/App.tsx').read_text(encoding='utf-8');assert "setNotice(t('updated'))" in old_draft and "setNotice('updated')" in current_app and "{notice?t(notice):''}" in current_app
for rel in ['package-lock.json','packages/design-system/src/VirtualizedTable.tsx','packages/api-client/src/intent.ts','packages/api-client/src/authority.ts']:assert (snap/'frontend'/rel).read_bytes()==(prior/'snapshot/frontend'/rel).read_bytes()
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(80,0,0,0)
probes=json.loads((out/'independent-probes/results.json').read_bytes());assert (probes['stats']['expected'],probes['stats']['unexpected'],probes['stats']['skipped'],probes['stats']['flaky'])==(3,0,0,0);tests=[]
def collect(suite):
 for spec in suite.get('specs',[]):
  for test in spec.get('tests',[]):
   for res in test.get('results',[]):
    assert res['status']=='passed';items=[]
    for item in res.get('attachments',[]):
     if item.get('contentType')=='application/json' and 'body' in item:
      raw=base64.b64decode(item['body']);value=json.loads(raw)
      if item['name']=='console-errors':assert value==[]
      if item['name']=='built-default-pairs':assert len(value)==2 and len(value[0])==len(value[1])==42 and value[0]==value[1];value={'equal':True,'catalog_states':34,'fixture_states':8}
      items.append({'name':item['name'],'bytes':len(raw),'sha256':sha(raw),'value':value})
    tests.append({'test':spec['title'],'status':res['status'],'attachments':items})
 for child in suite.get('suites',[]):collect(child)
for suite in probes['suites']:collect(suite)
for row in json.loads((out/'independent-probes/COMMANDS.json').read_bytes()):assert row['exit_code']==0 and sha((out/'independent-probes'/(row['name']+'-stdout.log')).read_bytes())==row['stdout_sha256'] and sha((out/'independent-probes'/(row['name']+'-stderr.log')).read_bytes())==row['stderr_sha256']
for row in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert row['exit_code']==0 and sha((out/'independent-commands'/row['stdout']).read_bytes())==row['stdout_sha256'] and sha((out/'independent-commands'/row['stderr']).read_bytes())==row['stderr_sha256']
helper=json.loads((out/'HELPER-DIFFERENTIAL-VERIFICATION.json').read_bytes());assert helper['result']=='PASS'
for row in helper['identities']:assert sha(((prior/'snapshot/frontend' if row['base']=='REQ012' else out/'frontend')/row['path']).read_bytes())==row['sha256']
immutability=json.loads((out/'IMMUTABILITY-SCOPE-QUALIFICATION.json').read_bytes());assert all(all(not v for v in r['baseEntriesFrozen']) and r['baseArrayFrozen'] for r in immutability['results']);assert immutability['results'][1]['projectionArrayFrozen'] and all(immutability['results'][1]['projectionEntriesFrozen'])
cua=json.loads((out/'cua/observations.json').read_bytes());assert all(cua[k]['phase']=='checking-result' and cua[k]['draft']=='333.44' for k in ['before','after','restored']);assert cua['before']==cua['restored'];assert [r['value'] for r in cua['after']['choices']]==['STALE_RESOURCE_VERSION','U0.04-FX01'] and 'Current caller record heading' in cua['after']['gallery']
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'source_aspects':refs,'frontend_inputs':93,'frontend_deltas':list(actual.values()),'producer_runs':runs,'seven_integrated_files_equal_prototype':integrated,'canonical_browser_delta':'Port/newline plus actual skip-link geometry and viewport captures; all previous assertions retained','six_draft_files_verified':drafts,'B012_notice_repair_retained':True,'B012_pending_at_capture':'Preserved; later actual closure remains valid and is not inferred from this packet','independent_browser':default,'helper_comparisons':helper,'independent_probes':{'stats':probes['stats'],'tests':tests},'immutability_qualification':immutability,'CUA':cua,'result':'PASS_SCOPED','open_findings':[],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'source_aspects':len(refs),'producer_browser':[r['browser_stats'] for r in runs],'independent_default':default,'independent_probes':probes['stats'],'helper_cases':{k:helper[k] for k in ['catalogCodes','httpCodes','defaultProblemCases','overrideCases','stateProjectionCases','moneyCases']},'result':'PASS_SCOPED'},indent=2))
