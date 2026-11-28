from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,base64
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'retest-018';snap=out/'snapshot';prior=own/'review-017';folder=snap/'delivery/ui/U00/preparation-018';sha=lambda b:hashlib.sha256(b).hexdigest()
disposition=json.loads((folder/'B017-DISPOSITION.json').read_bytes());assert disposition['verifiedFiles']==809
for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/disposition[p]).read_bytes())==disposition[h] and (snap/disposition[p]).read_bytes()==(root/disposition[p]).read_bytes()
oldmanifest=json.loads((prior/'REPORT-MANIFEST.json').read_bytes());assert len(oldmanifest['files'])==809
for r in oldmanifest['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
prefixes=json.loads((folder/'RECORD-PREFIXES.json').read_bytes());records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block);prefix=prefixes[rel.as_posix()];assert len(before)==prefix['beforeBytes'] and sha(before)==prefix['beforeSha256']
  for required in [disposition['reportSha256'],disposition['manifestSha256'],'289','151','OPEN','B018 retest pending','7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417','NOT_GRANTED','ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT','ACCOUNT_NOT_FOUND']:assert required.encode() in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ017_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==105;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==2
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
component='apps/agent-portal/src/WithdrawalExamples.tsx';testfile='tests/browser/withdrawal-dialogs.spec.ts'
old=(prior/'snapshot/frontend'/component).read_text(encoding='utf-8');new=(snap/'frontend'/component).read_text(encoding='utf-8');assert old.replace("[record,kind,t('cancelConsequence')","[record,kind,t('bank'),t('cancelConsequence')")==new
oldtest=(prior/'snapshot/frontend'/testfile).read_text(encoding='utf-8');newtest=(snap/'frontend'/testfile).read_text(encoding='utf-8');assert newtest.startswith(oldtest) and newtest[len(oldtest):].count("method copy change")==1
(out/'NORMALIZED-SOURCE-DELTA.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='REQ017/'+component,tofile='REQ018/'+component))+'\n'+''.join(difflib.unified_diff(oldtest.splitlines(True),newtest.splitlines(True),fromfile='REQ017/'+testfile,tofile='REQ018/'+testfile)),encoding='utf-8')
integration=json.loads((folder/'INTEGRATION.json').read_bytes());draft=json.loads((folder/'DRAFT-IDENTITY.json').read_bytes());assert integration['files']==draft['files'] and integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes())
for r in draft['files']:
 assert sha((prior/'snapshot/frontend'/r['path']).read_bytes())==r['beforeSha256'];assert sha((folder/'draft'/r['path']).read_bytes())==r['draftSha256']==sha((snap/'frontend'/r['path']).read_bytes())
runs=[];input_sets={}
for name,count,expected,unexpected,exits,artifact in [('baseline-20260909T061028Z',106,0,2,[0,1],'baseline-browser-results.json'),('20260909T061144Z',105,109,0,[0]*6,'browser-results.json')]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count;input_sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 assert [r['exitCode'] for r in result['commands']]==exits and not result['changedInputs']
 for i,r in enumerate(result['commands'],1):assert sha((run/r.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==r['stdoutSha256'] and sha((run/r.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==r['stderrSha256']
 browser=json.loads((run/'artifacts'/artifact).read_bytes());stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,unexpected,0,0)
 if not name.startswith('baseline'):
  assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes())==identity['finalInputManifestSha256'];assert inputs=={r['path'][9:]:r['sha256'] for r in delta};built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':exits,'browser_stats':stats})
baseline=folder/'baseline-20260909T061028Z';baseinputs=input_sets[baseline.name];finalinputs=input_sets['20260909T061144Z'];assert set(baseinputs)-set(finalinputs)=={'playwright.baseline.config.ts'}
assert {k for k in finalinputs if finalinputs[k]!=baseinputs[k]}=={component,testfile,'tools/serve-dialog-harness.mjs'}
assert (baseline/'inputs/frontend'/component).read_bytes()==(prior/'snapshot/frontend'/component).read_bytes()
for rel in [testfile,'tools/serve-dialog-harness.mjs']:assert (baseline/'inputs/frontend'/rel).read_text(encoding='utf-8').replace('4990','4320')==(snap/'frontend'/rel).read_text(encoding='utf-8')
assert sha((baseline/'RESULTS.json').read_bytes())==integration['baselineResultsSha256']
erratum=json.loads((folder/'SOURCE-IDENTITY-ERRATUM.json').read_bytes());assert erratum['frozen017ManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes())
for pathkey,hashkey in [('prosePath','proseSha256'),('correctImplementationPath','correctImplementationSha256')]:assert sha((snap/erratum[pathkey]).read_bytes())==erratum[hashkey]
assert (snap/erratum['correctImplementationPath']).read_bytes()==(snap/'frontend/apps/agent-portal/src/withdrawal-fixtures.ts').read_bytes()
units={r['unit_id']:r for r in csv.DictReader((prior/'snapshot/implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
for r in erratum['exactSourceRows']:
 data=(snap/r['path']).read_bytes();assert data==(prior/'snapshot'/r['path']).read_bytes() and sha(data)==r['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip();assert text==r['text']==units[r['unitId']]['text'] and sha(text.encode())==r['textSha256']==units[r['unitId']]['text_sha256']
assert erratum['correctCodes']==['ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT','INVALID_ACCOUNT_NUMBER','ACCOUNT_NOT_FOUND'];prose=(folder/'PROTECTED-REASON-ERRATUM.md').read_text(encoding='utf-8');assert all(f'`{c}`' in prose for c in erratum['correctCodes']) and 'not aliases or accepted catalog values' in prose
for r in json.loads((out/'ORIGINAL-PROBES-IDENTITY.json').read_bytes()):assert r['equal_B017'] and sha((out/'frontend'/r['path']).read_bytes())==r['sha256'] and (out/'frontend'/r['path']).read_bytes()==(prior/'frontend'/r['path']).read_bytes()
def tests(raw):
 result=[]
 def collect(s):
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
  for child in s.get('suites',[]):collect(child)
 for s in raw['suites']:collect(s)
 return result
probes=[]
for name,expected,unexpected,exitcode in [('independent-probes',8,0,0),('independent-fallback-probes',0,2,1),('independent-fallback-probes-02',2,0,0)]:
 log=out/name;raw=json.loads((log/'results.json').read_bytes());stats=raw['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,unexpected,0,0);command=json.loads((log/'COMMAND.json').read_bytes());assert command['exit_code']==exitcode and sha((log/'stdout.log').read_bytes())==command['stdout_sha256'] and sha((log/'stderr.log').read_bytes())==command['stderr_sha256'];rows=tests(raw);assert len(rows)==expected+unexpected
 if name=='independent-probes':
  for row in rows[:2]:
   value=next(x['value'] for x in row['attachments'] if x['name']=='payment-method-copy-reproduction');assert not value['state']['checked'] and value['state']['disabled'] and value['state']['focused']=='Cancel' and value['completion']==''
 if name=='independent-fallback-probes-02':
  for row in rows:
   value=next(x['value'] for x in row['attachments'] if x['name']=='fallback-observations');assert len(value)==9 and sum(bool(x.get('reset')) for x in value)==6 and sum(bool(x.get('preserved')) for x in value)==3
 probes.append({'run':name,'stats':stats,'command':command,'tests':rows})
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(109,0,0,0)
for r in json.loads((out/'independent-commands/RESULTS.json').read_bytes()):assert r['exit_code']==0 and sha((out/'independent-commands'/r['stdout']).read_bytes())==r['stdout_sha256'] and sha((out/'independent-commands'/r['stderr']).read_bytes())==r['stderr_sha256']
cua=json.loads((out/'cua/observations.json').read_bytes())
for kind,draft in [('issue','B018 retained issue draft'),('claim','B018 / ባንክ-001')]:
 for phase,copy in [('Changed','Current payment method'),('Restored','Bank transfer')]:
  r=cua[kind+phase];assert not r['checked'] and r['disabled'] and r['focused']=='Cancel' and r['drafts']==[draft] and '•••• 1234 · '+copy in r['context']
 assert cua[kind+'Result']['dialogs']==0 and cua[kind+'Result']['focused']==('Review report issue' if kind=='issue' else 'Review payout reference') and 'was reviewed locally' in cua[kind+'Result']['result']
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'B017_evidence_files':809,'frontend_inputs':105,'frontend_deltas':list(actual.values()),'normalized_code_change':"only t('bank') added to ownerContext; old test text remains a prefix with two new parameterized cases; both changed files also LF-to-CRLF",'producer_runs':runs,'source_erratum':erratum,'erratum_metadata_qualification':'B017Disposition PENDING_INDEPENDENT_REVIEW is retained historical pre-final metadata; the current B017 disposition and hashes appear separately.','independent_browser':default,'independent_probes':probes,'CUA':cua,'submitted_test_qualification':'copy:undefined event is ignored by truthy harness guard; real {} fallback independently verified. Explicit empty string is a blank label under nullish translator, not default fallback. First B extra run had wrong equal-blank expectation; exact first source/logs/traces remain; separate corrected two-case run passes.','result':'PASS_SCOPED','closed_findings':['S2B-UI-017-F01','S2B-UI-017-F02'],'open_findings':[],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN','source_019':'Relocation note only in018; substantive facts excluded and queued separately'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':10,'paired_appends':5,'frontend_inputs':105,'producer_runs':runs,'independent_browser':default,'independent_probe_stats':[x['stats'] for x in probes],'source_erratum_units':3,'result':'PASS_SCOPED'},indent=2))
