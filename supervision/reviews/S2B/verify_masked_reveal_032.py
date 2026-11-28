from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,zipfile,base64,sys,socket
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-032';snap=out/'snapshot';p=snap/'delivery/ui/U00/preparation-032';prior=own/'review-031/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda f:json.loads(f.read_bytes())
def rows(f):return list(csv.DictReader(f.open(encoding='utf-8-sig',newline='')))
def specs(report):
 def walk(x):
  yield from x.get('specs',[])
  for s in x.get('suites',[]):yield from walk(s)
 return list(walk(report))
def stats(f,passed,failed):
 d=read(f);assert d['stats']['expected']==passed and d['stats']['unexpected']==failed and d['stats']['skipped']==d['stats']['flaky']==0,(str(f),d['stats']);return d
request=read(out/'SNAPSHOT-MANIFEST.json');assert sha((out/'SNAPSHOT-MANIFEST.json').read_bytes())=='2dba6b8a08de97093718aba3d92824be932c1bc7cbc5f191bfee9eeb7446a2e7' and len(request['files'])==1178
for r in request['files']:
 b=(snap/r['path']).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'],r['path']
capture=read(out/'CAPTURE-RESULT.json');delta=capture['frontend_delta'];assert len(delta)==132 and len([r for r in delta if r['state']!='UNCHANGED'])==9 and len([r for r in delta if r['state']=='ADDED'])==5
identity=read(p/'CHECKPOINT-IDENTITY.json');assert identity['baseManifestSha256']==sha((own/'review-031/SNAPSHOT-MANIFEST.json').read_bytes()) and identity['stageAcceptance']=='NOT_GRANTED' and identity['B032']=='PENDING' and identity['B031']=='PENDING_AT_CAPTURE'
for r in identity['frontendDelta']:
 d=next(x for x in delta if x['path']==r['path']);assert d['old_sha256']==r['beforeSha256'] and d['sha256']==r['afterSha256']
artifact_rows=identity['builtArtifacts'];assert len(artifact_rows)==16 and sum(r['sameAs031'] for r in artifact_rows)==0
for r in artifact_rows:
 b=(snap/r['path']).read_bytes();assert sha(b)==r['sha256'];old=prior/r['path'];assert r['sameAs031']==(old.exists() and old.read_bytes()==b)
shared='frontend/packages/design-system/src/primitives.tsx';assert sha((snap/shared).read_bytes())=='b0202fb79bc8621bb10cf3bc21a7015882e01a338ce74c9f0af9beea620f9c49' and sha((prior/shared).read_bytes())=='51ced73ca17afa21e9d48e000e58c1c7bc845e610d306a7211659741c2662594'
legacy=[]
for n in ['016','019','022','025','027','028','029']:
 for filename in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=f'delivery/ui/U00/preparation-{n}/{filename}';b=(snap/rel).read_bytes();assert b==(own/f'review-{n}/snapshot'/rel).read_bytes();legacy.append({'path':rel,'sha256':sha(b)})
for rel in ['delivery/ui/U00/preparation-028/REMAINDER-AUDIT.json','delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv']:
 assert (snap/rel).read_bytes()==(prior/rel).read_bytes();legacy.append({'path':rel,'sha256':sha((snap/rel).read_bytes())})
assert not (snap/'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json').exists()
representation=read(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json');assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')}
source=read(p/'SOURCE-READS.json')['records'];assert len(source)==14 and len({r['unitId'] for r in source})==14
for r in source:
 data=(snap/r['path']).read_bytes();u=units[r['unitId']];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==docs[r['docId']]['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'],r['unitId']
contract=read(p/'SOURCE-CONTRACT.json');assert len(contract['unitAspects'])==5
for r in contract['unitAspects']:
 ref=next(s for s in source if s['unitId']==r['unitId']);assert all(r[k]==v for k,v in ref.items()) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE' and r['remainingOwnedGap'] and r['boundedPreparationAspect']
basis=read(p/'SOURCE-BASIS.json');assert basis['boundedAspects']==5 and basis['contextUnits']==14 and basis['semanticMutation']=='NONE'
for r in basis['sourceRegisters']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run_names=['prototype-20260909T175706Z','prototype-20260909T175823Z','prototype-20260909T180010Z','prototype-20260909T180229Z','20260909T180555Z'];maps=[];run_checks=[]
for idx,name in enumerate(run_names):
 q=p/name;m=read(q/'INPUT-MANIFEST.json');assert len(m)==132;maps.append(m)
 for rel,h in m.items():assert sha((q/'inputs/frontend'/rel).read_bytes())==h,(name,rel)
 r=read(q/'RESULTS.json');assert r['inputManifestSha256']==sha((q/'INPUT-MANIFEST.json').read_bytes()) and r['changedInputs']==[];commands=r['commands'];assert [x['exitCode'] for x in commands]==([0,0,1] if idx==1 else [0,0,0] if idx<4 else [0]*6)
 for i,c in enumerate(commands,1):
  for stream in ['stdout','stderr']:assert sha((q/c.get(stream,f'{i:02d}-{stream}.log')).read_bytes())==c[stream+'Sha256']
 catalog=read(q/'SOURCE-INPUT.json');assert catalog['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and sha((snap/catalog['path']).read_bytes())==catalog['sha256']
 if idx<4:
  assert sha((q/catalog['archivePath']).read_bytes())==catalog['sha256'];br=stats(q/'repair-results.json',32 if idx<2 else 35,3 if idx==1 else 0)
  resolution=read(q/'PACKAGE-RESOLUTION.json');assert resolution['exitCode']==0 and resolution['localSharedSourceSha256']==sha((snap/shared).read_bytes()) and resolution['runnerSha256']==sha((q/'RUNNER.py').read_bytes()) and f'/destination-reveal-032-{name}/frontend/packages/design-system/src/index.ts' in resolution['resolved']
 else:
  br=stats(q/'artifacts/browser-results.json',216,0);assert re.search(r'Tests\s+66 passed',re.sub(r'\x1b\[[0-9;]*m','',(q/'03-stdout.log').read_text(encoding='utf-8')))
 if idx==1:
  failed=[s for s in specs(br) if not s['ok']];assert len(failed)==3 and len(list(q.rglob('trace.zip')))==3
  assert {s['title'] for s in failed}=={'truthyAudit response keeps destination absent and allows a fresh local read','truthyAvailable response keeps destination absent and allows a fresh local read','malformed truthy conditions and unknown scope cannot enable a reveal'}
 run_checks.append({'run':name,'inputs':len(m),'commands':commands,'browser_stats':br['stats'],'input_drift':[]})
changes=[sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k)) for a,b in zip(maps,maps[1:])]
assert changes==[['tests/browser/destination-reveal.spec.ts'],['apps/agent-portal/src/RevealExample.tsx'],['packages/design-system/src/styles.css'],sorted(['tests/browser/destination-reveal.spec.ts','tools/serve-dialog-harness.mjs','playwright.repair.config.ts'])]
for rel,h in maps[4].items():assert sha((snap/'frontend'/rel).read_bytes())==h
integration=read(p/'INTEGRATION.json');assert len(integration['files'])==9 and integration['changesBeyondNineFiles']==[]
for r in integration['files']:
 rel=r['path'];before=prior/rel;draft=p/run_names[3]/'inputs'/Path(rel);data=(snap/rel).read_bytes();assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None) and sha(draft.read_bytes())==r['draftSha256'] and sha(data)==r['afterSha256']
 if rel.endswith('destination-reveal.spec.ts'):assert draft.read_bytes().replace(b'4995',b'4320')==data
 else:assert draft.read_bytes()==data
assert (p/run_names[3]/'inputs/frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8').replace('4995','4320')==(snap/'frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8')
for r in artifact_rows:assert sha((p/run_names[4]/'built'/Path(r['path']).relative_to('frontend/apps')).read_bytes())==r['sha256']
preparations=[]
for r in read(p/'DRAFT-PREPARATION.json')['files']:
 before=prior/'frontend'/r['path'];assert sha(before.read_bytes())==r['sourceSha256'];text=before.read_text(encoding='utf-8')
 for change in r['literalReplacements']:assert text.count(change['old'])==1;text=text.replace(change['old'],change['new'])
 text+=r['append'];b=text.replace('\n','\r\n').encode('utf-8');assert sha(b)==r['draftSha256']==maps[0][r['path']];preparations.append({'path':r['path'],'literalReplacements':len(r['literalReplacements']),'initialDraftSha256':sha(b)})
for filename,target in [('RUNNER-PREPARATION.json','run-regression.py'),('INTEGRATOR-PREPARATION.json','integrate-draft.py')]:
 r=read(p/filename);source=prior/'delivery/ui/U00/preparation-031'/target;assert sha(source.read_bytes())==r['sha256'];text=source.read_text(encoding='utf-8')
 for change in r['literalTransformations']:assert text.count(change['old'])==change['count'];text=text.replace(change['old'],change['new'])
 assert text==(p/target).read_text(encoding='utf-8');preparations.append({'path':target,'literalTransformations':len(r['literalTransformations']),'sha256':sha((p/target).read_bytes())})
initial=read(p/'DRAFT-CONTINUITY.json');dr={r['path']:r for r in initial['records']};progress=read(p/'PRE-CANONICAL-CONTINUITY.json');pc={r['path']:r for r in progress['records']};prefix=read(p/'RECORD-PREFIXES.json');record_checks=[]
assert progress['previousContinuitySha256']==sha((p/'DRAFT-CONTINUITY.json').read_bytes()) and progress['integrationSha256']==sha((p/'INTEGRATION.json').read_bytes())
for stage in ['','U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  key=rel.as_posix();before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();d=dr[key];c=pc[key];pr=prefix[key];assert data.startswith(before) and len(before)==d['beforeBytes'] and sha(before)==d['beforeSha256'] and sha(data[:c['beforeBytes']])==d['sha256']==c['beforeSha256'] and sha(data[:pr['beforeBytes']])==c['sha256']==pr['beforeSha256'];block=data[pr['beforeBytes']:];pair.append(block)
  for text in ['032','216','66','828','147','61','967','195','124','175706Z','175823Z','180010Z','180229Z','180555Z','B031','B030','4870','OPEN']:assert text.encode() in block,(key,text)
  record_checks.append({'path':key,'REQ031_prefix_preserved':True,'initial_and_actual_progress_verified':True,'sha256':sha(data)})
 assert pair[0]==pair[1],stage
checks=read(out/'independent-commands/RESULTS.json');assert [r['name'] for r in checks]==['install','resolution','types','boundaries','units','build','artifacts','browser'] and all(r['exit_code']==0 for r in checks)
for r in checks:
 for name in ['stdout','stderr']:assert sha((out/'independent-commands'/r[name]).read_bytes())==r[name+'_sha256']
b_resolution=read(out/'independent-commands/resolution-stdout.log');assert '/review-032/frontend/' in b_resolution['resolved'].replace('\\','/') and b_resolution['primitivesSha256']==sha((snap/shared).read_bytes())
assert re.search(r'Tests\s+66 passed',re.sub(r'\x1b\[[0-9;]*m','',(out/'independent-commands/units-stdout.log').read_text(encoding='utf-8')))
browser=stats(out/'delivery/ui/U00/browser-results.json',216,0);reveal_specs=[s for s in specs(browser) if s['file'].replace('\\','/').endswith('destination-reveal.spec.ts')];assert len(reveal_specs)==35 and all(s['ok'] for s in reveal_specs)
for folder,passed,failed_count,exit_code in [('independent-probes',5,2,1),('independent-heading-selector',2,0,0)]:
 q=out/folder;r=read(q/'COMMAND.json');assert r['exit_code']==exit_code
 for stream in ['stdout','stderr']:assert sha((q/(stream+'.log')).read_bytes())==r[stream+'_sha256']
 d=stats(q/'browser-results.json',passed,failed_count)
 if failed_count:
  failed=[s for s in specs(d) if not s['ok']];assert len(failed)==2
  for s in failed:
   assert 'read-condition switch' in s['title'];errors=[e for t in s['tests'] for result in t['results'] for e in result.get('errors',[])];assert len(errors)==1 and 'strict mode violation' in errors[0]['message'] and 'resolved to 2 elements' in errors[0]['message']
original=(out/'frontend/reviewer-tests/reveal.spec.ts').read_text(encoding='utf-8');corrected=(out/'frontend/reviewer-tests/reveal-heading-selector.spec.ts').read_text(encoding='utf-8');assert original.count("getByRole('heading')")==2 and original.replace("getByRole('heading')","getByRole('heading',{name:'Masked destination examples',exact:true})")==corrected
observations=[]
for folder in ['independent-probes','independent-heading-selector']:
 for s in specs(read(out/folder/'browser-results.json')):
  for t in s['tests']:
   for result in t['results']:
    for a in result.get('attachments',[]):
     if a['name']=='observation':
      o=json.loads(base64.b64decode(a['body']));assert o=={'errors':[],'writes':[]};observations.append({'test':s['title'],'folder':folder,'observation':o})
assert len(observations)==9
native=read(out/'native/OBSERVATIONS.json');assert len(native['states'])==4 and native['logs']==[]
assert [s['fullValueInDOM'] for s in native['states']]==[False,True,False,False]
assert native['states'][1]['activeText']=='Hide supplied destination Hide supplied destination' and native['states'][2]['activeText']=='Reveal supplied destination Reveal supplied destination'
for s in native['states']:assert s['documentWidth']<=s['width'] and s['printStyle']
assert all(b['disabled'] for b in native['states'][3]['buttons'])
i=read(out/'POST-RUN-IDENTITY.json');assert len(i['files'])==148 and i['mismatches']==0
post=[]
for r in request['files']:
 if r['path'].startswith('frontend/'):
  h=sha((out/r['path']).read_bytes());assert h==r['sha256'];post.append({'path':r['path'],'sha256':h,'matches':True})
assert len(post)==148
(out/'POST-REVIEW-IDENTITY.json').write_text(json.dumps({'files':post,'mismatches':0},indent=2)+'\n',encoding='utf-8')
ports={}
for port in [4310,4311,4312,4313,4320,4720,4721,4722,4995]:
 with socket.socket() as s:s.settimeout(.3);ports[str(port)]=s.connect_ex(('127.0.0.1',port))==0
assert not any(ports.values()),ports
summary={'status':'PASS_SCOPED','verifiedAt':datetime.now(timezone.utc).isoformat(),'requestFiles':1178,'inputs':132,'changedInputs':9,'artifacts':16,'submittedIdentities':148,'sourceContexts':14,'boundedAspects':5,'legacy':legacy,'combined':representation['combined'],'producerRuns':run_checks,'producerInputChanges':changes,'producerPreparations':preparations,'recordContinuity':record_checks,'B031AtCapture':'PENDING; later independent disposition is separate immutable history','independentCommands':checks,'browserStats':browser['stats'],'revealTestsPassed':35,'supplementalObservations':observations,'nativeTabClosed':native['tabId'],'portsOpen':ports,'lead4870':'UNTOUCHED','qualification':'Agent-only bounded fixture evidence. No authenticated/audited reveal, sanctioned clipboard, privacy/AT/device/financial/runtime/whole-unit/stage acceptance. Legacy 124-gap queue inherited, not resupplied.'}
(out/'VERIFICATION.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:summary[k] for k in ['status','requestFiles','inputs','changedInputs','artifacts','submittedIdentities','sourceContexts','boundedAspects','revealTestsPassed','portsOpen']}),flush=True)
