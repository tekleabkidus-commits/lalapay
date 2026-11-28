from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,base64
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-020';snap=out/'snapshot';prior=own/'review-019';folder=snap/'delivery/ui/U00/preparation-020';sha=lambda b:hashlib.sha256(b).hexdigest()
disposition=json.loads((folder/'B018-DISPOSITION.json').read_bytes());assert disposition['verifiedFiles']==791
for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/disposition[p]).read_bytes())==disposition[h]
m=json.loads((root/disposition['manifestPath']).read_bytes());assert len(m['files'])==791
for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
prefix=json.loads((folder/'RECORD-PREFIXES.json').read_bytes());records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block);p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256']
  for required in [disposition['reportSha256'],disposition['manifestSha256'],'439','127','all open implementation gaps','B019','061547','7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417','NOT_GRANTED','copy:undefined','copy:{}','PROVIDER_HOLD_REVOKED']:assert required.encode() in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ019_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());reads=json.loads((folder/'SOURCE-READS.json').read_bytes());assert contract['sourceRelease']==reads['sourceRelease']=='2.1.0' and contract['planningRelease']==reads['planningRelease']=='1.0.1'
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for r in reads['records']:
 data=(snap/r['path']).read_bytes();assert sha(data)==r['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip();u=units[r['unitId']];assert text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];refs.append({'unit':r['unitId'],'lines':[r['startLine'],r['endLine']],'source_register_join':True})
assert len(refs)==len({r['unit'] for r in refs})==76 and len(contract['unitAspects'])==12
for r in contract['unitAspects']:
 matching=next(x for x in reads['records'] if x['unitId']==r['unitId']);assert all(matching[k]==r[k] for k in ['docId','path','startLine','endLine','text','fileSha256','textSha256']) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE'
(out/'READ-SOURCE-CONTEXT.txt').write_text('\n\n'.join(r['unitId']+' '+r['docId']+' '+str(r['startLine'])+'-'+str(r['endLine'])+'\n'+r['text'] for r in reads['records'])+'\n',encoding='utf-8')
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==110;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==8 and sum(r['state']=='CHANGED' for r in actual.values())==3 and sum(r['state']=='ADDED' for r in actual.values())==5
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
testfile=Path('frontend/tests/browser/withdrawal-dialogs.spec.ts');before=(prior/'snapshot'/testfile).read_text(encoding='utf-8');after=(snap/testfile).read_text(encoding='utf-8');assert before.count('copy:undefined')==1 and before.replace('copy:undefined','copy:{}')==after
(out/'WITHDRAWAL-TEST-CORRECTION.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='REQ019/'+testfile.as_posix(),tofile='REQ020/'+testfile.as_posix())),encoding='utf-8')
draft=json.loads((folder/'DRAFT-IDENTITY.json').read_bytes())
for r in draft['files']:assert sha((prior/'snapshot'/r['source']).read_bytes())==r['beforeSha256'] and sha((folder/r['draft']).read_bytes())==r['draftSha256']==sha((snap/r['source']).read_bytes())
runs=[];input_sets={};browsers={}
for name,count,expected in [('prototype-20260909T063258Z',111,16),('20260909T063544Z',110,122)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count;input_sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 for i,r in enumerate(result['commands'],1):assert r['exitCode']==0 and sha((run/r.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==r['stdoutSha256'] and sha((run/r.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==r['stderrSha256']
 assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 browser=json.loads((run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json')).read_bytes());browsers[name]=browser;stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,0,0,0)
 if not name.startswith('prototype'):
  assert inputs=={r['path'][9:]:r['sha256'] for r in delta} and result['inputManifestSha256']==identity['finalInputManifestSha256'];built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats})
integration=json.loads((folder/'INTEGRATION.json').read_bytes());proto=folder/'prototype-20260909T063258Z';assert integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes());identical=[]
for r in integration['files']:
 rel=r['path'];before=prior/'snapshot/frontend'/rel;assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None);assert sha((snap/'frontend'/rel).read_bytes())==r['afterSha256'];assert sha((proto/'inputs/frontend'/rel).read_bytes())==r['prototypeSha256']
 if r['afterSha256']==r['prototypeSha256']:identical.append(rel)
assert len(identical)==6
protoinputs=input_sets[proto.name];finalinputs=input_sets['20260909T063544Z'];assert set(protoinputs)-set(finalinputs)=={'playwright.prototype.config.ts'}
assert {k for k in finalinputs if finalinputs[k]!=protoinputs[k]}=={'tests/browser/frozen-dialogs.spec.ts','tests/browser/withdrawal-dialogs.spec.ts','tools/serve-dialog-harness.mjs'}
for rel in ['tests/browser/frozen-dialogs.spec.ts','tests/browser/withdrawal-dialogs.spec.ts','tools/serve-dialog-harness.mjs']:
 before=(proto/'inputs/frontend'/rel).read_text(encoding='utf-8');after=(snap/'frontend'/rel).read_text(encoding='utf-8');assert before.replace('4991','4320')==after
def collect(raw):
 result=[]
 def walk(s):
  for spec in s.get('specs',[]):
   for test in spec.get('tests',[]):
    for res in test.get('results',[]):
     attachments=[]
     for a in res.get('attachments',[]):
      if a.get('contentType')=='application/json' and 'body' in a:
       b=base64.b64decode(a['body']);v=json.loads(b)
       if a['name']=='console-and-mutations':assert v=={'errors':[],'requests':[]}
       attachments.append({'name':a['name'],'sha256':sha(b),'value':v})
     result.append({'title':spec['title'],'status':res['status'],'errors':[x['message'] for x in res.get('errors',[])],'attachments':attachments})
  for child in s.get('suites',[]):walk(child)
 for s in raw['suites']:walk(s)
 return result
proto_tests=collect(browsers[proto.name]);assert len(proto_tests)==16 and sum(x['title'].startswith('frozen ') for x in proto_tests)==13 and sum('method copy change' in x['title'] for x in proto_tests)==2 and sum(x['title'].startswith('claimed and frozen agent') for x in proto_tests)==1
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(122,0,0,0)
raw=json.loads((out/'independent-probes/results.json').read_bytes());assert (raw['stats']['expected'],raw['stats']['unexpected'],raw['stats']['skipped'],raw['stats']['flaky'])==(8,0,0,0);tests=collect(raw);assert len(tests)==8;counts={}
for row in tests:
 for a in row['attachments']:
  if a['name']=='material-edits':assert len(a['value'])==18;counts['material_and_edit_resets']=counts.get('material_and_edit_resets',0)+18
  if a['name']=='checker-guards':assert len(a['value'])==40 and all(x['blocked'] for x in a['value']);counts['checker_guard_cases']=40
  if a['name']=='permission-combinations':assert len(a['value'])==8;counts['permission_combinations']=8
assert counts=={'material_and_edit_resets':90,'checker_guard_cases':40,'permission_combinations':8}
command=json.loads((out/'independent-probes/COMMAND.json').read_bytes());assert command['exit_code']==0 and sha((out/'independent-probes/stdout.log').read_bytes())==command['stdout_sha256'] and sha((out/'independent-probes/stderr.log').read_bytes())==command['stderr_sha256']
for r in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert r['exit_code']==0 and sha((out/'independent-commands'/r['stdout']).read_bytes())==r['stdout_sha256'] and sha((out/'independent-commands'/r['stderr']).read_bytes())==r['stderr_sha256']
cua=json.loads((out/'cua/observations.json').read_bytes())
for kind,drafts in [('paid',['B020 native evidence','B020 native reason','B020 / ባንክ-001']),('checker',['B020 native independent decision'])]:
 for phase in ['Changed','Restored']:
  r=cua[kind+phase];assert not r['checked'] and r['disabled'] and r['focused']=='Cancel' and r['drafts']==drafts
 assert cua[kind+'Result']['dialogs']==0 and cua[kind+'Result']['focused']==('Verified PAID' if kind=='paid' else 'Review approval') and 'No approval or financial action was submitted.' in cua[kind+'Result']['result']
assert not cua['paidEdited']['checked'] and cua['paidEdited']['disabled'] and cua['paidEditFocus']['tag']=='INPUT' and cua['paidEditFocus']['value']=='B020 revised reason'
assert not cua['checkerVersion']['checked'] and cua['checkerVersion']['disabled'] and cua['checkerVersion']['focused']=='Cancel' and cua['checkerVersionReaffirmed']['checked'] and cua['checkerVersionReaffirmed']['disabled'] and 'B-private-current-version' not in cua['checkerVersionReaffirmed']['context']
assert not cua['reopenedDecision']['checked'] and cua['reopenedDecision']['drafts']==['B020 native independent decision']
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'B018_disposition':disposition,'source_context_units':refs,'bounded_aspects':12,'frontend_inputs':110,'frontend_deltas':list(actual.values()),'producer_runs':runs,'six_identical_prototype_files':identical,'prototype_only_deltas':'Two integrated browser files and verification-only server port4991-to4320, plus extra prototype config','prototype_selected_tests':proto_tests,'independent_browser':default,'independent_probes':{'stats':raw['stats'],'tests':tests,'counts':counts},'CUA':cua,'draft_qualification':'Per-case drafts, including checker decision, can persist across close/reopen; fresh affirmation is required. Reference replacement or scope removal clears them. No automatic per-open decision clearing is claimed.','scope_limits':contract['qualifications'],'result':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED','B019_pending_at_capture':'TRUTHFUL; independent SEM019 finalized after capture','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':10,'source_context_units':76,'bounded_aspects':12,'frontend_inputs':110,'producer_runs':runs,'independent_browser':default,'independent_probes':raw['stats'],'independent_counts':counts,'result':'PASS_SCOPED'},indent=2))
