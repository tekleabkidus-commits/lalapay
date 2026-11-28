from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,zipfile,base64,sys,socket
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-031';snap=out/'snapshot';p=snap/'delivery/ui/U00/preparation-031';prior=own/'review-030/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda f:json.loads(f.read_bytes())
def rows(f):return list(csv.DictReader(f.open(encoding='utf-8-sig',newline='')))
def specs(report):
 def walk(x):
  yield from x.get('specs',[])
  for s in x.get('suites',[]):yield from walk(s)
 return list(walk(report))
def stats(f,passed,failed):
 d=read(f);assert d['stats']['expected']==passed and d['stats']['unexpected']==failed and d['stats']['skipped']==d['stats']['flaky']==0,(str(f),d['stats']);return d
request=read(out/'SNAPSHOT-MANIFEST.json');assert sha((out/'SNAPSHOT-MANIFEST.json').read_bytes())=='c30e8a1e886b2c0f50f39d3fc072b7a2679acd7932d96b2c7b6ca4584796c27c' and len(request['files'])==1015
for r in request['files']:
 b=(snap/r['path']).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'],r['path']
capture=read(out/'CAPTURE-RESULT.json');delta=capture['frontend_delta'];assert len(delta)==127 and len([r for r in delta if r['state']!='UNCHANGED'])==8 and len([r for r in delta if r['state']=='ADDED'])==6
identity=read(p/'CHECKPOINT-IDENTITY.json');assert identity['baseManifestSha256']==sha((own/'review-030/SNAPSHOT-MANIFEST.json').read_bytes()) and identity['stageAcceptance']=='NOT_GRANTED' and identity['B031']=='PENDING'
for r in identity['frontendDelta']:
 d=next(x for x in delta if x['path']==r['path']);assert d['old_sha256']==r['beforeSha256'] and d['sha256']==r['afterSha256']
artifact_rows=identity['builtArtifacts'];assert len(artifact_rows)==16 and sum(r['sameAs030'] for r in artifact_rows)==12
for r in artifact_rows:
 b=(snap/r['path']).read_bytes();assert sha(b)==r['sha256'];old=prior/r['path'];assert r['sameAs030']==(old.exists() and old.read_bytes()==b)
shared='frontend/packages/design-system/src/primitives.tsx';assert sha((snap/shared).read_bytes())=='51ced73ca17afa21e9d48e000e58c1c7bc845e610d306a7211659741c2662594' and (prior/shared).read_bytes()==(snap/shared).read_bytes()
legacy=[]
for n in ['016','019','022','025','027','028','029']:
 for filename in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=f'delivery/ui/U00/preparation-{n}/{filename}';b=(snap/rel).read_bytes();assert b==(own/f'review-{n}/snapshot'/rel).read_bytes();legacy.append({'path':rel,'sha256':sha(b)})
for rel in ['delivery/ui/U00/preparation-028/REMAINDER-AUDIT.json','delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv']:
 assert (snap/rel).read_bytes()==(prior/rel).read_bytes();legacy.append({'path':rel,'sha256':sha((snap/rel).read_bytes())})
assert not (snap/'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json').exists()
representation=read(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json');assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')}
source=read(p/'SOURCE-READS.json')['records'];assert len(source)==33 and len({r['unitId'] for r in source})==33
for r in source:
 data=(snap/r['path']).read_bytes();u=units[r['unitId']];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==docs[r['docId']]['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'],r['unitId']
contract=read(p/'SOURCE-CONTRACT.json');assert len(contract['unitAspects'])==4
for r in contract['unitAspects']:
 ref=next(s for s in source if s['unitId']==r['unitId']);assert all(r[k]==v for k,v in ref.items()) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE' and r['remainingOwnedGap'] and r['boundedPreparationAspect']
basis=read(p/'SOURCE-BASIS.json');assert basis['boundedAspects']==4 and basis['contextUnits']==33 and basis['semanticMutation']=='NONE'
for r in basis['sourceRegisters']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run_names=['prototype-20260909T115914Z','prototype-20260909T120347Z','prototype-20260909T120536Z','20260909T120752Z'];maps=[];run_checks=[]
for idx,name in enumerate(run_names):
 q=p/name;m=read(q/'INPUT-MANIFEST.json');assert len(m)==(126 if idx==0 else 127);maps.append(m)
 for rel,h in m.items():assert sha((q/'inputs/frontend'/rel).read_bytes())==h,(name,rel)
 r=read(q/'RESULTS.json');assert r['inputManifestSha256']==sha((q/'INPUT-MANIFEST.json').read_bytes()) and r['changedInputs']==[];commands=r['commands'];assert [x['exitCode'] for x in commands]==([0,0,1] if idx==0 else [0,0,0] if idx<3 else [0]*6)
 for i,c in enumerate(commands,1):
  for stream in ['stdout','stderr']:assert sha((q/c.get(stream,f'{i:02d}-{stream}.log')).read_bytes())==c[stream+'Sha256']
 catalog=read(q/'SOURCE-INPUT.json');assert catalog['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and sha((snap/catalog['path']).read_bytes())==catalog['sha256']
 if idx<3:
  assert sha((q/catalog['archivePath']).read_bytes())==catalog['sha256'];br=stats(q/'repair-results.json',16 if idx==0 else 18,1 if idx==0 else 0)
  resolution=read(q/'PACKAGE-RESOLUTION.json');assert resolution['exitCode']==0 and resolution['localSharedSourceSha256']==sha((snap/shared).read_bytes()) and resolution['runnerSha256']==sha((q/'RUNNER.py').read_bytes()) and f'/statement-display-031-{name}/frontend/packages/design-system/src/index.ts' in resolution['resolved']
 else:
  br=stats(q/'artifacts/browser-results.json',181,0);assert re.search(r'Tests\s+66 passed',re.sub(r'\x1b\[[0-9;]*m','',(q/'03-stdout.log').read_text(encoding='utf-8')))
 if idx==0:
  failed=[s for s in specs(br) if not s['ok']];assert len(failed)==1 and '800' in failed[0]['title'];assert len(list(q.rglob('trace.zip')))==1
 run_checks.append({'run':name,'inputs':len(m),'commands':commands,'browser_stats':br['stats'],'input_drift':[]})
changes=[sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k)) for a,b in zip(maps,maps[1:])]
assert changes[0]==sorted(['apps/backoffice/src/statement-styles.css','tests/browser/statement-display.spec.ts','apps/backoffice/src/statement-copy.ts','apps/backoffice/src/StatementExamples.tsx'])
assert changes[1]==sorted(['tests/browser/statement-display.spec.ts','apps/backoffice/src/statement-copy.ts','apps/backoffice/src/StatementExamples.tsx'])
assert changes[2]==sorted(['tests/browser/statement-display.spec.ts','tools/serve-dialog-harness.mjs','playwright.repair.config.ts'])
for rel,h in maps[3].items():assert sha((snap/'frontend'/rel).read_bytes())==h
integration=read(p/'INTEGRATION.json');assert len(integration['files'])==8 and integration['changesBeyondEightFiles']==[]
for r in integration['files']:
 rel=r['path'];before=prior/rel;draft=p/run_names[2]/'inputs'/Path(rel);data=(snap/rel).read_bytes();assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None) and sha(draft.read_bytes())==r['draftSha256'] and sha(data)==r['afterSha256']
 if rel.endswith('statement-display.spec.ts'):assert draft.read_bytes().replace(b'4996',b'4320')==data
 else:assert draft.read_bytes()==data
assert (p/run_names[2]/'inputs/frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8').replace('4996','4320')==(snap/'frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8')
for r in artifact_rows:assert sha((p/run_names[3]/'built'/Path(r['path']).relative_to('frontend/apps')).read_bytes())==r['sha256']
overflow=read(p/'OVERFLOW-DIAGNOSTIC.json');assert overflow['width']==800 and overflow['documentWidth']==818 and overflow['elements'][0]['right']==818.453125
assert (p/'overflow-first.stderr.log').stat().st_size>0 and (p/'inspect-overflow-first-attempt.mjs').exists()
visual=read(p/'visual-qa/OBSERVATIONS.json');assert len(visual)==6
for r in visual:assert r['errors']==[] and r['state']['skipFocused']==False and r['state']['skipTop']==-100 and r['state']['documentWidth']==r['width'] and (p/'visual-qa'/r['file']).exists()
viewport=read(p/'viewport-qa/OBSERVATIONS.json');assert len(viewport)==4
for r in viewport:assert r['observation']=={'activeTag':'BUTTON','skipFocused':False,'skipTop':-100,'skipBottom':-52,'width':390,'documentWidth':390} and (p/'viewport-qa'/r['file']).exists()
draft=read(p/'DRAFT-CONTINUITY.json');dr={r['path']:r for r in draft['records']};prefix=read(p/'RECORD-PREFIXES.json');record_checks=[]
for stage in ['','U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  key=rel.as_posix();before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();d=dr[key];pr=prefix[key];assert data.startswith(before) and len(before)==d['beforeBytes'] and sha(before)==d['beforeSha256'] and sha(data[:pr['beforeBytes']])==d['sha256']==pr['beforeSha256'];block=data[pr['beforeBytes']:];pair.append(block)
  for text in ['031','181','66','828','147','61','967','195','124','115914Z','120347Z','120536Z','120752Z','B030','all good','4870','OPEN']:assert text.encode() in block,(key,text)
  record_checks.append({'path':key,'REQ030_prefix_preserved':True,'progress_prefix_verified':True,'sha256':sha(data)})
 assert pair[0]==pair[1],stage
d=read(p/'B030-DISPOSITION.json');assert d['verifiedFiles']==1274
for pathkey,hashkey in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/d[pathkey]).read_bytes())==d[hashkey]
m=read(root/d['manifestPath']);assert len(m['files'])==1274
for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
checks=read(out/'independent-commands/RESULTS.json');assert [r['name'] for r in checks]==['install','resolution','types','boundaries','units','build','artifacts','browser'] and [r['exit_code'] for r in checks]==[0]*7+[1]
for r in checks:
 for name in ['stdout','stderr']:assert sha((out/'independent-commands'/r[name]).read_bytes())==r[name+'_sha256']
b_resolution=read(out/'independent-commands/resolution-stdout.log');assert '/review-031/frontend/' in b_resolution['resolved'].replace('\\','/') and b_resolution['primitivesSha256']==sha((snap/shared).read_bytes())
assert re.search(r'Tests\s+66 passed',re.sub(r'\x1b\[[0-9;]*m','',(out/'independent-commands/units-stdout.log').read_text(encoding='utf-8')))
original=stats(out/'delivery/ui/U00/browser-results.json',180,1);failed=[s for s in specs(original) if not s['ok']];assert len(failed)==1 and failed[0]['title']=='withdrawal dialogs 390px preserve expanded consequences, keyboard targets and focus'
statement_specs=[s for s in specs(original) if s['file'].replace('\\','/').endswith('statement-display.spec.ts')];assert len(statement_specs)==18 and all(s['ok'] for s in statement_specs)
for folder,filename,passed,failed_count,exit_code in [('independent-timeout-retry','RESULTS.json',1,0,0),('independent-probes','COMMAND.json',5,1,1),('independent-notice-selector','COMMAND.json',1,0,0)]:
 q=out/folder;r=read(q/filename);assert r['exit_code']==exit_code
 for stream in ['stdout','stderr']:assert sha((q/(stream+'.log')).read_bytes())==r[stream+'_sha256']
 stats(q/'browser-results.json',passed,failed_count)
for filename in ['PRE-RETRY-IDENTITY.json','POST-RETRY-IDENTITY.json']:
 i=read(out/'independent-timeout-retry'/filename);assert len(i['files'])==143 and i['mismatches']==0
test_before=(out/'frontend/reviewer-tests/statements.spec.ts').read_text(encoding='utf-8');test_after=(out/'frontend/reviewer-tests/statements-notice-selector.spec.ts').read_text(encoding='utf-8')
assert test_before.replace("getByText('Correction details need a fresh authorized read.',{exact:true})","getByText('Correction reason: Correction details need a fresh authorized read.',{exact:true})").replace("getByText('Current safe unavailable reason',{exact:true})","getByText('Correction reason: Current safe unavailable reason',{exact:true})")==test_after
observations=[]
for folder in ['independent-probes','independent-notice-selector']:
 for s in specs(read(out/folder/'browser-results.json')):
  for t in s['tests']:
   for result in t['results']:
    for a in result.get('attachments',[]):
     if a['name']=='observation':
      o=json.loads(base64.b64decode(a['body']));assert o=={'errors':[],'writes':[]};observations.append({'test':s['title'],'folder':folder,'observation':o})
assert len(observations)==7
native=read(out/'native/OBSERVATIONS.json');assert len(native['states'])==3 and native['logs']==[]
for s in native['states']:assert s['documentWidth']<=s['width'] and s['skipTop']==-100 and not s['skipFocused']
assert 'Finalized Finalized' in native['states'][1]['text'] and 'Not finalized Not finalized' in native['states'][2]['text']
post=[]
for r in request['files']:
 if r['path'].startswith('frontend/'):
  h=sha((out/r['path']).read_bytes());assert h==r['sha256'];post.append({'path':r['path'],'sha256':h,'matches':True})
assert len(post)==143
(out/'POST-REVIEW-IDENTITY.json').write_text(json.dumps({'files':post,'mismatches':0},indent=2)+'\n',encoding='utf-8')
ports={}
for port in [4310,4311,4312,4313,4320,4720,4721,4996]:
 with socket.socket() as s:s.settimeout(.3);ports[str(port)]=s.connect_ex(('127.0.0.1',port))==0
assert not any(ports.values()),ports
summary={'status':'PASS_SCOPED','verifiedAt':datetime.now(timezone.utc).isoformat(),'requestFiles':1015,'inputs':127,'changedInputs':8,'artifacts':16,'submittedIdentities':143,'sourceContexts':33,'boundedAspects':4,'legacy':legacy,'combined':representation['combined'],'producerRuns':run_checks,'producerInputChanges':changes,'recordContinuity':record_checks,'priorB030VerifiedFiles':1274,'independentCommands':checks,'originalBrowserStats':original['stats'],'originalTimeout':'Screenshot stall after successful checks; root cause unproven. Unchanged isolated retry passes. Original full run remains exit1.','statementTestsPassed':18,'supplementalObservations':observations,'nativeTabClosed':native['tabId'],'portsOpen':ports,'lead4870':'UNTOUCHED','qualification':'Agent-only bounded fixture evidence. No authenticated report/canonical capture/digest/export/financial/AT/device/whole-unit/stage acceptance. Legacy 124-gap queue inherited, not resupplied.'}
(out/'VERIFICATION.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:summary[k] for k in ['status','requestFiles','inputs','changedInputs','artifacts','submittedIdentities','sourceContexts','boundedAspects','priorB030VerifiedFiles','statementTestsPassed','portsOpen']}),flush=True)
