from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,base64
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-017';snap=out/'snapshot';prior=own/'review-016';folder=snap/'delivery/ui/U00/preparation-017';sha=lambda b:hashlib.sha256(b).hexdigest()
dispositions=[]
for n,count in [('015',1003),('016',174)]:
 c=json.loads((folder/f'B{n}-DISPOSITION.json').read_bytes());assert c['verifiedFiles']==count
 for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/c[p]).read_bytes())==c[h]
 m=json.loads((root/c['manifestPath']).read_bytes());assert len(m['files'])==count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 dispositions.append(c)
assert dispositions[1]['factReviewSha256']==sha((own/'review-016/FACT-REVIEW.csv').read_bytes())
records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block)
  for required in [*(c[k].encode() for c in dispositions for k in ['reportSha256','manifestSha256']),b'97',b'151',b'OPEN',b'B017 pending',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ016_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());reads=json.loads((folder/'SOURCE-READS.json').read_bytes());assert contract['sourceRelease']==reads['sourceRelease']=='2.1.0' and contract['planningRelease']==reads['planningRelease']=='1.0.1'
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for r in reads['records']:
 data=(snap/r['path']).read_bytes();assert sha(data)==r['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip();u=units[r['unitId']];assert text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];refs.append({'unit':r['unitId'],'lines':[r['startLine'],r['endLine']],'source_register_join':True})
assert len(refs)==len({r['unit'] for r in refs})==80 and len(contract['unitAspects'])==12
for r in contract['unitAspects']:
 matching=next(x for x in reads['records'] if x['unitId']==r['unitId']);assert all(matching[k]==r[k] for k in ['docId','path','startLine','endLine','text','fileSha256','textSha256']) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE'
supplement=json.loads((out/'SUPPLEMENTAL-CONSENT-SOURCE.json').read_bytes())
for r in supplement:
 data=(out/'governing-source'/r['path']).read_bytes();assert sha(data)==r['sha256'];text='\n'.join(data.decode('utf-8').splitlines()[int(r['start_line'])-1:int(r['end_line'])]);assert text==r['text']==units[r['unit']]['text']
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==105;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==7
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
runs=[];input_sets={}
for name,count,expected in [('prototype-20260909T054507Z',106,10),('20260909T055549Z',105,107)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count;input_sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 for i,r in enumerate(result['commands'],1):assert r['exitCode']==0 and sha((run/r.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==r['stdoutSha256'] and sha((run/r.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==r['stderrSha256']
 assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 browser=json.loads((run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json')).read_bytes());stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,0,0,0)
 if not name.startswith('prototype'):
  assert inputs=={r['path'][len('frontend/'):]:r['sha256'] for r in delta};source=json.loads((run/'SOURCE-INPUT.json').read_bytes());assert sha((snap/source['path']).read_bytes())==source['sha256'];built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats})
integration=json.loads((folder/'INTEGRATION.json').read_bytes());proto=folder/'prototype-20260909T054507Z';assert integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes()) and integration['prototypeInputManifestSha256']==sha((proto/'INPUT-MANIFEST.json').read_bytes());identical=[]
for r in integration['files']:
 rel=r['path'];before=prior/'snapshot/frontend'/rel;assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None);assert sha((snap/'frontend'/rel).read_bytes())==r['afterSha256'];assert sha((proto/'inputs/frontend'/rel).read_bytes())==r['prototypeSha256']
 if r['afterSha256']==r['prototypeSha256']:identical.append(rel)
assert len(identical)==5
for rel,label in [('tests/browser/withdrawal-dialogs.spec.ts','PROTOTYPE-TEST-DELTA.diff'),('apps/agent-portal/src/withdrawal-copy.ts','PROTOTYPE-COPY-DELTA.diff')]:
 before=(proto/'inputs/frontend'/rel).read_text(encoding='utf-8');after=(snap/'frontend'/rel).read_text(encoding='utf-8');(out/label).write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='prototype/'+rel,tofile='canonical/'+rel)),encoding='utf-8')
 if label.startswith('PROTOTYPE-TEST'):assert before.replace('127.0.0.1:4988','127.0.0.1:4320')==after
 else:
  for old,new in integration['postPrototypeCopyDelta']:assert before.count(old)==1;before=before.replace(old,new)
  assert before==after
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(107,0,0,0)
raw=json.loads((out/'independent-probes/results.json').read_bytes());assert (raw['stats']['expected'],raw['stats']['unexpected'],raw['stats']['skipped'],raw['stats']['flaky'])==(6,2,0,0);tests=[];repro=[]
def collect(s):
 for spec in s.get('specs',[]):
  for test in spec.get('tests',[]):
   for res in test.get('results',[]):
    attachments=[]
    for a in res.get('attachments',[]):
     if a.get('contentType')=='application/json' and 'body' in a:
      b=base64.b64decode(a['body']);v=json.loads(b)
      if a['name']=='console-and-mutations':assert v=={'errors':[],'requests':[]}
      if a['name']=='material-resets':assert len(v)==10
      if a['name']=='payment-method-copy-reproduction':assert v['state']['checked'] and not v['state']['disabled'] and v['state']['focused']=='Complete local withdrawal review' and 'Current payment method' in v['state']['after'] and 'was reviewed locally' in v['completion'];repro.append(v)
      attachments.append({'name':a['name'],'sha256':sha(b),'value':v})
    tests.append({'test':spec['title'],'status':res['status'],'errors':[r['message'] for r in res.get('errors',[])],'attachments':attachments})
 for child in s.get('suites',[]):collect(child)
for s in raw['suites']:collect(s)
assert len(repro)==2 and {r['kind'] for r in repro}=={'issue','claim'}
command=json.loads((out/'independent-probes/COMMAND.json').read_bytes());assert command['exit_code']==1 and sha((out/'independent-probes/stdout.log').read_bytes())==command['stdout_sha256'] and sha((out/'independent-probes/stderr.log').read_bytes())==command['stderr_sha256']
for r in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert r['exit_code']==0 and sha((out/'independent-commands'/r['stdout']).read_bytes())==r['stdout_sha256'] and sha((out/'independent-commands'/r['stderr']).read_bytes())==r['stderr_sha256']
matrix=json.loads((out/'REASON-MATRIX.json').read_bytes());assert len(matrix['cases'])==40 and all(r['actual']==r['expected'] for r in matrix['cases']);line=(folder/'FIELD-CONTRACT.md').read_text(encoding='utf-8').splitlines()[19];assert 'NAME_MISMATCH' in line and 'WRONG_PAYMENT_METHOD' in line and 'ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT' not in line and 'ACCOUNT_NOT_FOUND' not in line
assert all(f'`{code}`' in units[uid]['text'] for code,uid in zip(matrix['sourceProtectedCodes'],['SRC049-U0033','SRC049-U0034','SRC049-U0035']))
cua=json.loads((out/'cua/observations.json').read_bytes());assert all(cua[k]['checked'] and not cua[k]['disabled'] for k in ['issueChanged','issueRestored','claimChanged']);assert 'Current payment method' in cua['issueChanged']['context'] and 'Bank transfer' in cua['issueRestored']['context'] and cua['issueResult']['focused']=='Review report issue' and cua['claimResult']['focused']=='Review payout reference' and cua['claimResult']['dialogs']==0
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'verified_prior_dispositions':dispositions,'source_context_units':refs,'supplemental_consent_source':supplement,'bounded_aspects':12,'frontend_inputs':105,'frontend_deltas':list(actual.values()),'producer_runs':runs,'five_identical_prototype_files':identical,'prototype_test_difference':'port only after universal newline reading','prototype_copy_difference':'exact two declared strings only','independent_browser':default,'independent_probes':{'stats':raw['stats'],'tests':tests},'reason_matrix':matrix,'CUA':cua,'result':'CHANGES_REQUESTED','findings':[{'id':'S2B-UI-017-F01','priority':'P2','status':'OPEN','code':'WithdrawalExamples.tsx:24','summary':'Rendered method copy omitted from reviewed identity; checked/enabled consent persists in issue and claim.'},{'id':'S2B-UI-017-F02','priority':'P3','status':'OPEN','document':'FIELD-CONTRACT.md:20','summary':'Two protected reason codes incorrectly named; normative source and implementation use correct codes.'}],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':len(records),'source_context_units':len(refs),'supplemental_source_units':len(supplement),'bounded_aspects':12,'independent_browser':default,'independent_probes':raw['stats'],'reason_cases':40,'result':'CHANGES_REQUESTED'},indent=2))
