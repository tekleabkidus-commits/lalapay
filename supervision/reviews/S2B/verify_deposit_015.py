from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,csv,difflib,base64
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-015';snap=out/'snapshot';prior=own/'review-014';folder=snap/'delivery/ui/U00/preparation-015';sha=lambda b:hashlib.sha256(b).hexdigest()
closures=[]
for name,count in [('013',697),('014',831)]:
 c=json.loads((folder/f'B{name}-DISPOSITION.json').read_bytes());assert c['verifiedFiles']==count
 for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/c[p]).read_bytes())==c[h]
 m=json.loads((root/c['manifestPath']).read_bytes());assert len(m['files'])==count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 closures.append(c)
records=[];prefix=json.loads((folder/'RECORD-PREFIXES.json').read_bytes())
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();r=prefix[rel.as_posix()];assert len(before)==r['beforeBytes'] and sha(before)==r['beforeSha256'] and data.startswith(before);block=data[len(before):];pair.append(block)
  for required in [*(c[k].encode() for c in closures for k in ['reportSha256','manifestSha256']),b'not runtime-frozen',b'B015 pending',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'192',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ014_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());reads=json.loads((folder/'SOURCE-READS.json').read_bytes());assert contract['sourceRelease']==reads['sourceRelease']=='2.1.0' and contract['planningRelease']==reads['planningRelease']=='1.0.1'
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for ref in reads['records']:
 data=(snap/ref['path']).read_bytes();assert sha(data)==ref['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[ref['startLine']-1:ref['endLine']]).strip();unit=units[ref['unitId']]
 assert text==ref['text']==unit['text'] and sha(text.encode())==ref['textSha256']==unit['text_sha256'];assert int(unit['start_line'])==ref['startLine'] and int(unit['end_line'])==ref['endLine'] and unit['doc_id']==ref['docId'] and ref['acceptance']=='NOT_CLAIMED'
 refs.append({'unit':ref['unitId'],'lines':[ref['startLine'],ref['endLine']],'source_register_join':True,'interpretation':'CONSISTENT_BOUNDED_ASPECT_OR_CONTEXT_ONLY'})
assert len(refs)==30 and len({r['unit'] for r in refs})==30 and len(contract['unitAspects'])==12
for r in contract['unitAspects']:
 matching=next(x for x in reads['records'] if x['unitId']==r['unitId']);assert all(matching[k]==r[k] for k in ['docId','path','startLine','endLine','text','fileSha256','textSha256']) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE'
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==100;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==9
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
runs=[];input_sets={}
for name,count,expected in [('prototype-20260909T051250Z',101,8),('20260909T051543Z',100,97),('20260909T052150Z',100,97)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count;input_sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 for i,r in enumerate(result['commands'],1):assert r['exitCode']==0 and sha((run/r.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==r['stdoutSha256'] and sha((run/r.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==r['stderrSha256']
 assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 browser=json.loads((run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json')).read_bytes());stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,0,0,0)
 if not name.startswith('prototype'):
  source=json.loads((run/'SOURCE-INPUT.json').read_bytes());assert sha((snap/source['path']).read_bytes())==source['sha256'];built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  if name=='20260909T052150Z':
   assert inputs=={r['path'][len('frontend/'):]:r['sha256'] for r in delta}
   for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats})
map_record=json.loads((folder/'FINAL-ACTION-MAP.json').read_bytes());early=input_sets['20260909T051543Z'];final=input_sets['20260909T052150Z'];changed=[rel for rel in early if early[rel]!=final[rel]];assert set(changed)=={r['path'] for r in map_record['changes']};diffs=[]
for r in map_record['changes']:
 assert early[r['path']]==r['beforeSha256'] and final[r['path']]==r['afterSha256'];before=(folder/'20260909T051543Z/inputs/frontend'/r['path']).read_text(encoding='utf-8');after=(snap/'frontend'/r['path']).read_text(encoding='utf-8');diffs.append(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='first97/'+r['path'],tofile='final97/'+r['path'])))
(out/'FINAL-ACTION-MAP.diff').write_text('\n'.join(diffs),encoding='utf-8')
integration=json.loads((folder/'INTEGRATION.json').read_bytes());proto=folder/'prototype-20260909T051250Z';assert integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes()) and integration['prototypeInputManifestSha256']==sha((proto/'INPUT-MANIFEST.json').read_bytes());identical=[]
for r in integration['files']:
 rel=r['path'];before=prior/'snapshot/frontend'/rel;assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None);assert early[rel]==r['afterSha256'];assert sha((proto/'inputs/frontend'/rel).read_bytes())==r['prototypeSha256']
 if r['afterSha256']==r['prototypeSha256']:identical.append(rel)
assert len(identical)==8
test_rel=Path('tests/browser/deposit-dialogs.spec.ts');canonical=(snap/'frontend'/test_rel).read_text(encoding='utf-8');prototype=(proto/'inputs/frontend'/test_rel).read_text(encoding='utf-8');(out/'PROTOTYPE-TEST-DELTA.diff').write_text(''.join(difflib.unified_diff(prototype.splitlines(True),canonical.splitlines(True),fromfile='prototype-deposit-test',tofile='canonical-deposit-test')),encoding='utf-8')
for rel in ['package-lock.json','packages/design-system/src/styles.css','packages/design-system/src/VirtualizedTable.tsx','packages/api-client/src/errors.ts','packages/api-client/src/fixtures.ts','packages/shared-utils/src/index.ts','apps/agent-portal/src/CollectionExample.tsx','apps/agent-portal/src/FoundationInputs.tsx']:assert (snap/'frontend'/rel).read_bytes()==(prior/'snapshot/frontend'/rel).read_bytes()
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(97,0,0,0)
probes=[]
for name,passes,fails in [('independent-probes',6,1),('independent-probes-02',1,0)]:
 directory=out/name;raw=json.loads((directory/'results.json').read_bytes());assert (raw['stats']['expected'],raw['stats']['unexpected'],raw['stats']['skipped'],raw['stats']['flaky'])==(passes,fails,0,0);tests=[]
 def collect(s):
  for spec in s.get('specs',[]):
   for test in spec.get('tests',[]):
    for res in test.get('results',[]):
     attachments=[]
     for a in res.get('attachments',[]):
      if a.get('contentType')=='application/json' and 'body' in a:
       b=base64.b64decode(a['body']);v=json.loads(b)
       if a['name']=='console-and-mutations':assert v=={'errors':[],'requests':[]}
       if a['name']=='material-resets':assert len(v)==8
       attachments.append({'name':a['name'],'sha256':sha(b),'value':v})
     tests.append({'test':spec['title'],'status':res['status'],'errors':[r['message'] for r in res.get('errors',[])],'attachments':attachments})
  for child in s.get('suites',[]):collect(child)
 for s in raw['suites']:collect(s)
 command=json.loads((directory/'COMMAND.json').read_bytes());assert command['exit_code']==fails and sha((directory/'stdout.log').read_bytes())==command['stdout_sha256'] and sha((directory/'stderr.log').read_bytes())==command['stderr_sha256'];probes.append({'run':name,'stats':raw['stats'],'tests':tests})
for r in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert r['exit_code']==0 and sha((out/'independent-commands'/r['stdout']).read_bytes())==r['stdout_sha256'] and sha((out/'independent-commands'/r['stderr']).read_bytes())==r['stderr_sha256']
cua=json.loads((out/'cua/observations.json').read_bytes());assert cua['edited']['value']=='900.00' and cua['reverted']['value']=='800.00';assert all(not cua[k]['checked'] and cua[k]['confirmDisabled'] for k in ['edited','reverted','noteEdited']);assert cua['completed']['dialogs']==0 and cua['completed']['focused']=='Review different amount' and cua['reopened']=={'checked':False,'focused':'Cancel'}
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'verified_prior_dispositions':closures,'source_context_units':refs,'bounded_aspects':12,'frontend_inputs':100,'frontend_deltas':list(actual.values()),'producer_runs':runs,'eight_identical_prototype_files_at_first_canonical':identical,'final_two_file_map_delta':map_record,'helpers_styles_dependencies_and_prior_child_implementations_unchanged':True,'independent_browser':default,'independent_probes':probes,'CUA':cua,'result':'PASS_SCOPED','open_findings':[],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'source_context_units':len(refs),'bounded_aspects':12,'producer_browser':[r['browser_stats'] for r in runs],'independent_browser':default,'independent_probes':[r['stats'] for r in probes],'result':'PASS_SCOPED'},indent=2))
