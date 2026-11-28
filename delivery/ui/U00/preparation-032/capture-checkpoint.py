"""Capture controlled destination reveal after canonical checks and bounded path preflight."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-032';BASE=REQ.parent/'S2A-REQ-031';BASE_SHA='c30e8a1e886b2c0f50f39d3fc072b7a2679acd7932d96b2c7b6ca4584796c27c';FINAL=OUT/'20260909T180555Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==1015 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and not result['changedInputs'] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '216 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==132 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==9 and sum(r['beforeSha256'] is None for r in delta)==5
work=FRONT/'.verification/preparation-032-20260909T180555Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
history=[]
for name,passed,failed in [('prototype-20260909T175706Z',32,0),('prototype-20260909T175823Z',32,3),('prototype-20260909T180010Z',35,0),('prototype-20260909T180229Z',35,0)]:
 run=OUT/name;r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256'];ri=json.loads((run/'INPUT-MANIFEST.json').read_text());assert len(ri)==132 and all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['unexpected']==failed and stats['expected']==passed and stats['skipped']==0
 assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 resolution=json.loads((run/'PACKAGE-RESOLUTION.json').read_text());assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==inputs['packages/design-system/src/primitives.tsx'] and '/destination-reveal-032-prototype-' in resolution['resolved']
 sourceInput=json.loads((run/'SOURCE-INPUT.json').read_text());assert sha(run/sourceInput['archivePath'])==sourceInput['sha256']
 history.append({'run':name,'inputCount':len(ri),'exits':[c['exitCode'] for c in r['commands']],'stats':stats,'qualification':'Truthyaudit/available andfirstassignee guardfailure; latermalformedloopcasesnotreached' if failed else 'Assertedlocalpackagejunction/types/boundaries/syntheticbrowsercases'})
integration=json.loads((OUT/'INTEGRATION.json').read_text());assert len(integration['files'])==9 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];basis=json.loads((OUT/'SOURCE-BASIS.json').read_text());assert len(reads)==14 and len(source['unitAspects'])==5
assert all(sha(ROOT/r['path'])==r['sha256'] for r in basis['sourceRegisters']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';sourceInput=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/sourceInput['path']==catalog and sha(catalog)==sourceInput['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
initial=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());continuity=json.loads((OUT/'PRE-CANONICAL-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
for r in continuity['records']:
 assert next(i['sha256'] for i in initial['records'] if i['path']==r['path'])==r['beforeSha256'];assert hashlib.sha256((ROOT/r['path']).read_bytes()[:r['beforeBytes']]).hexdigest()==r['beforeSha256']
selected=set(records+[catalog,mp,BASE.parent/'S2A-REQ-031.md',ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md',U0/'U0.02/DESIGN-SYSTEM.md',U0/'preparation-031/B030-DISPOSITION.json'])
selected.update([U0/'U0.01/source-coverage.csv',U0/'U0.01/inventory-agent-backoffice.json',U0/'U0.01/inventory-admin-checkout.json',ROOT/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md',ROOT/'implementation-playbook-1.0.1/ui/U00/U0.02/PROMPT.md',ROOT/'implementation-playbook-1.0.1/ui/U00/U0.02/README.md'])
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in basis['sourceRegisters']);selected.update(ROOT/r['path'] for r in reads)
selected.update(ROOT/p for p in base if (p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv'))) or (p.startswith('delivery/ui/U00/') and p.endswith(('FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json','REMAINDER-AUDIT.json','REVIEW-LEDGER.md'))))
dispositions=[]
if (OUT/'B031-DISPOSITION.json').exists():
 d=json.loads((OUT/'B031-DISPOSITION.json').read_text())
 for key in ['report','manifest']:
  p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
 bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==d['verifiedFiles'] and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles);dispositions.append(d)
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records and not rel.startswith('frontend/') and p!=U0/'U0.02/DESIGN-SYSTEM.md':assert sha(p)==base[rel]
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future=[OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']]
preflight=selected|set(future)|{p for p,_ in builtSources};assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in preflight)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':sourceInput,'selectedAtDeclaredPath':True,'frontendInputs':len(inputs),'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in preflight),'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-032-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs031':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ032 — controlled destination reveal, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nCanonical{FINAL.name} all6checksPASS:66units216browser/noinputdrift; ended{result['commands'][-1]['end']}.132inputs9deltas4existing5new,16artifacts/148identities. Finalprototype180229Z35PASS includesoutline spacingrefinement. No newinstall/audit.\n"
for d in dispositions:common+=f"\nVerifiedB031 {d['reportPath']} SHA256{d['reportSha256']},manifest{d['manifestSha256']},{d['verifiedFiles']}entries;{d['disposition']}. Earlierpendinglabels remaincapture-timehistory; noU0acceptance.\n"
details={'':'Parent:132inputs9deltas16artifacts,66unit216browser/all6PASS.032independentreviewpending,031outcomeonlyasseparatelyverified. ChildrecordsU0.01/02/03/04 retaintheirgates.','U0.01':'Fiveboundedreveal/lifecycle/print/focusaspects14exactownercontexts; no newfacts.828/147/61remainOPEN; field/action/permission/journeycompletenessstillOPEN. FIELD-CONTRACT localprojection/actionmappingonly.','U0.02':'ExistingMaskedValue controlledrevealed/Hide/printmask +syntheticagentexample/currentcopy; same21primitives. Exactcurrentconditions, late-replydiscard, keyboardfocus and12pxoutlineclearance. Staffsensitivepermissionandactualauditedread/clipboardremainseparateOPENcontracts.','U0.03':'132inputs9deltasfourmodified/fivenew16artifacts. Alltargetedassertedlocalsharedresolution; canonicalnoinputdrift. No dependency/rootCI/backendchange; originalpathlegacycatalogselected. E2authority/audit/Files/realendpointgatesOPEN.','U0.04':'32PASS→strengthened32PASS3realtruthyguardfails→corrected35PASS→spacingrefined35PASS. Canonical66unit216browserall6PASS. Tencontextchanges during/afterreveal; exactresponse/refusal/print/storage/copy/threewidthchecks. No actualAT/device/locale/backend/provider/deployedqualification.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and '## REQ032 — controlled destination reveal'.encode() not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'intermediateContinuity':'PRE-CANONICAL-CONTINUITY.json','initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Local masked destination reveal\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews immutable032controlledMaskedValue andagentexample/refusal/late-response/print/copy/focus/source/history. Preservepending031reviewuntilverified; actualE2Auth/audit/clipboard/Files/runtime/AT/device/locale/deployment andallU0gatesOPEN. Acontinuesremaining source-readyU0components/state/keyedcopy andcompletefield/action/permission/journeyinventory outsidefrozen031/032. Keep4870untouched.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);branch=subprocess.run(['git','symbolic-ref','--short','-q','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip(),'branchCommand':['git','symbolic-ref','--short','-q','HEAD'],'branchExitCode':branch.returncode,'branch':branch.stdout.decode('utf-8','replace').strip() or None,'branchStderr':branch.stderr.decode('utf-8','replace')};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-032','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'targetedHistory':history,'B031':'SEPARATELY_VERIFIED_DISPOSITION' if dispositions else 'PENDING_AT_CAPTURE','B032':'PENDING','contextUnits':14,'boundedAspects':5,'stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-032','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-031','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'ControlledMaskedValue/localagentdestination reveal;35newcases66unit216browser;5boundedsourceaspects14contexts;10records andprecisereviewhistory','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-032.md',f'''# S2A-REQ-032 — controlled masked destination reveal

S2A to S2B,{now};U0/U0.02 withU0.01/03/04 records. REVIEW_REQUEST. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files;132inputs9deltas(fourmodified/fivenew),16artifacts/148identities. Base031 `{BASE_SHA}`. Actualworkspace C:/Users/Kidus/Documents/ChatGPT/Lapay; gitrev-parse--verifyHEAD exit{git.returncode},commit{identity['commit']}, branch{identity['branch']}. Source2.1.0/adoptedPlaybookKit1.0.1.

ReviewexistingMaskedValue controlledreveal/Hide/defaultprintmask, syntheticagentcurrent-assignee/context binding, exactbooleanread/audit guards, stale/out-of-order/hide/removedresponses, keyboardfocus/currentcopy/escapedtext/datahygiene. Same21primitives. FIELD-CONTRACT hasfull localfields/actions/gates andU0.02-SC01/partialAC01–05;fiveboundedsourceaspects14fullregisteredunits. No realAPI/audit/clipboard/storage/financialoperation, inventedexpiry orpermission. Staffview_sensitive remainsseparate. Printmask isvisualonly, notDOM/JSsecretzeroization/screenshots prevention.

Prototype175706Z32PASS; strengthened175823Z32PASS3realtruthyconditionfails (malformedloopstoppedfirstassignee); fixed180010Z35PASS; outline-spacingrefined180229Z35PASS. Alltypes/boundaries/localsharedresolution/hash/raw/inputs/traces archived. Ninefilesintegratedexactexceptspec4995→4320. Canonical180555Z all6checks66unit216browserPASS/no drift; exact132inputs/builds/raw andoriginalpathlegacycatalog included. No freshinstall/audit orrealAT/device/locale/backend/provider/deployment acceptance. Originalgap/resumptionanddrafttransform/refinementhistory preserved.

All10recordspreserve031prefixplus032initial andactualprogresshashes/fivefinalmatchingappends. B031remainscapture-timependingunlessverifieddispositioninCHECKPOINT-IDENTITY. B0301274/leadlocalclosure andalloriginalproducer/reviewer/legacyqueuequalifications preserved.828facts147/20861structural/sourceidentityOPEN,original967/exact195/124andSEM004agentattributionerratum; nofullfield/action/journey/wholeunit/U0acceptance. Knownconfirmedlocaltruthydefectsrepaired; independent032reviewpending. E2Auth/current-assignee/auditedread/clipboard/staff/runtime gatesOPEN.

Please independently validate privacy/refusal/asynclifecycle/print/focus/keyedcopy andsourceactor/auditboundaries, changedsharedcomponentcompatibility, rawfailed/passinghistory andtenrecordcontinuity. Bownsisolatedreport/tests; frozenpacketmustnotchange. Defaultportsarereleasedaftercanonical;4870untouched. Acontinuesindependent source-readyU0workoutside032/031whileBreviews. Priorrequests/reviews andhandoffs stayimmutablehistory.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-032','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built),'unchangedArtifacts':sum(r['sameAs031'] for r in artifactRows),'B031':bool(dispositions)}))
