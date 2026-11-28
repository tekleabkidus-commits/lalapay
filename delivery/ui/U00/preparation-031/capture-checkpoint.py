"""Freeze statement display only after exact-source, runtime and path preflight checks."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-031';BASE=REQ.parent/'S2A-REQ-030';BASE_SHA='52cefd97ac8697b6b6e2ee4ae04d38479884e2f39d5f65d381a4eb7edffce6b4';FINAL=OUT/'20260909T120752Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==955 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and result['changedInputs']==[] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '181 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==127 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==8 and sum(r['beforeSha256'] is None for r in delta)==6
work=FRONT/'.verification/preparation-031-20260909T120752Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
history=[]
for name,passed,failed in [('prototype-20260909T115914Z',16,1),('prototype-20260909T120347Z',18,0),('prototype-20260909T120536Z',18,0)]:
 run=OUT/name;r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256'];ri=json.loads((run/'INPUT-MANIFEST.json').read_text());assert all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['unexpected']==failed and stats['expected']==passed and stats['skipped']==0
 assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 resolution=json.loads((run/'PACKAGE-RESOLUTION.json').read_text());assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==inputs['packages/design-system/src/primitives.tsx'] and '/statement-display-031-prototype-' in resolution['resolved']
 sourceInput=json.loads((run/'SOURCE-INPUT.json').read_text());assert sha(run/sourceInput['archivePath'])==sourceInput['sha256']
 history.append({'run':name,'inputCount':len(ri),'exits':[c['exitCode'] for c in r['commands']],'stats':stats,'qualification':'Real800px statementtableoverflow' if failed else 'Localpackagejunctions/types/boundaries/18syntheticbrowsercases'})
integration=json.loads((OUT/'INTEGRATION.json').read_text());assert len(integration['files'])==8 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];basis=json.loads((OUT/'SOURCE-BASIS.json').read_text());assert len(reads)==33 and len(source['unitAspects'])==4
assert all(sha(ROOT/r['path'])==r['sha256'] for r in basis['sourceRegisters']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';sourceInput=json.loads((FINAL/'SOURCE-INPUT.json').read_text())
assert ROOT/sourceInput['path']==catalog and sha(catalog)==sourceInput['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
continuity=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
selected=set(records+[catalog,mp,BASE.parent/'S2A-REQ-030.md',ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md',U0/'U0.02/DESIGN-SYSTEM.md'])
selected.update([U0/'U0.01/source-coverage.csv',U0/'U0.01/inventory-agent-backoffice.json',U0/'U0.01/inventory-admin-checkout.json',ROOT/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md',ROOT/'implementation-playbook-1.0.1/ui/U00/U0.02/PROMPT.md',ROOT/'implementation-playbook-1.0.1/ui/U00/U0.02/README.md'])
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in basis['sourceRegisters']);selected.update(ROOT/r['path'] for r in reads)
selected.update(ROOT/p for p in base if (p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv'))) or (p.startswith('delivery/ui/U00/') and p.endswith(('FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json','REMAINDER-AUDIT.json','REVIEW-LEDGER.md'))))
disposition=json.loads((OUT/'B030-DISPOSITION.json').read_text())
for key in ['report','manifest']:
 p=ROOT/disposition[key+'Path'];assert sha(p)==disposition[key+'Sha256'];selected.add(p)
bfiles=json.loads((ROOT/disposition['manifestPath']).read_text())['files'];assert len(bfiles)==1274 and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles)
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records and not rel.startswith('frontend/') and p!=U0/'U0.02/DESIGN-SYSTEM.md':assert sha(p)==base[rel]
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future=[OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']]
preflight=selected|set(future)|{p for p,_ in builtSources};assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in preflight)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':sourceInput,'selectedAtDeclaredPath':True,'frontendInputs':len(inputs),'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in preflight),'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-031-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs030':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ031 — immutable statement display examples, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nVerified review {disposition['reportPath']} SHA256 {disposition['reportSha256']}; manifest {disposition['manifestSha256']},1274 entries. {disposition['disposition']}. Lead acceptedexactlocalrepair only;031independentreviewpending.\n"
details={'':'Parent:127inputs8deltas16artifacts,66unit181browser/all6PASS/no drift; immutable031 B reviewpending. Childrecords U0.01/02/03/04 carryseparate dispositions.','U0.01':'Four bounded statementdisplay aspects/33exactownercontexts; no newfacts.828facts147/20861structural/source identitiesOPEN. Completefield/action/permission/journeyinventorystillOPEN; FIELD-CONTRACT giveslocalprojection/actiongates only. Lead B028/B029qualifiedinterpretations/classification preserved.','U0.02':'App-specificstatement status/window/basis/totals/revisionnotice/pages/keyedcopy andresponsivecards; same21sharedinteractiveprimitives. U0.02-AC01/03/04/05 partialevidence only;AC02unchangedsharedbehavior. Realdownload/refresh/supportcase/canonicaladmission/AT/runtime remainOPEN.','U0.03':'127inputs8delta(twoexisting/sixnew)16builtartifacts. Reuseapi-client/design/shared-utils; no dependency/rootCI/backend change. Alltargetedlocalresolution/hashasserted; originalpathlegacycatalogselected. Auth/Files/generatedstaffreport joinsOPEN.','U0.04':'Prototype16PASS1real800overflow; repaired18PASS/refined18PASS. Canonical66unit181browserall6PASS. Scope reset andsessionInstance specificallytested, immutablecachedmetadata/rows/notices, unavailable versuszero; screenshotcapturelimitation qualified. Actualscreenreader/device/locale/finance/provider/deployed notrun.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ031 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'intermediateContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Local statement display\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews immutable031 localstatement display, sourcebasis/admission/revision/copy/context/accessibility and precisehistory/gates. A continues remaining source-defined U0.02 component/state/copy and U0.01 completefield/action/permission/journey work outside031frozen packet. ActualE2Auth/Files/report/provider/AT/device/locale/deployed andU0advancement remainOPEN. Keep4870untouched.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);branch=subprocess.run(['git','symbolic-ref','--short','-q','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip(),'branchCommand':['git','symbolic-ref','--short','-q','HEAD'],'branchExitCode':branch.returncode,'branch':branch.stdout.decode('utf-8','replace').strip() or None,'branchStderr':branch.stderr.decode('utf-8','replace')};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-031','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'targetedHistory':history,'B030':'INDEPENDENTLY_CLOSED_LOCAL_REPAIR_LEAD_SCOPED_ACCEPTANCE','B031':'PENDING','contextUnits':33,'boundedAspects':4,'stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-031','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-030','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Local immutable statement display;18newcases66unit181browser;4boundedsourceaspects33contexts;10records andB030scopedclosure','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-031.md',f'''# S2A-REQ-031 — immutable statement display examples

S2A to S2B, {now}; U0/U0.02, associatedU0.01/03/04. REVIEW_REQUEST. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files. Actual sharedrepository C:/Users/Kidus/Documents/ChatGPT/Lapay; git rev-parse --verify HEAD exit{git.returncode},commit{identity['commit']}. BaseREQ030 `{BASE_SHA}`. AdoptedPlaybook/Kit1.0.1/source2.1.0; no branch/commit inferred.

127frontendinputs,eightdeltas(twoexisting/sixnew),16artifacts. Exactchangedfiles in CHECKPOINT-IDENTITY.json andINTEGRATION.json. SuppliedstatementOpen/Closing/Final/unavailable, historicalwindow/finalitybasis, immutablecachedrevision/pages/notice, oldFinalpending, truezero versusincomplete, scopepurge/keyedcopy/tablecards. Fourboundedfrontend aspects/33completeownercontexts; FIELD-CONTRACT mapsfields/actions/permissions/gaps andpartialU0.02-AC01–05. Same21sharedinteractiveprimitives. No inventedroute/permission/canonicaldigest/financialarithmetic orrealAuth/Files/provideroperation.

Targeted115914Ztypes/boundary/16PASS1real800overflow,120347Z18PASS,120536Z18PASS; exactlocalpackage resolution/hash/raw/inputs/traces retained. Firstdiagnostic waitedfornonexistentstdoutURL andtimedout beforebrowser; correctedHTTPreadycaptureidentified818.45px table. Eightfilesintegratedexactexceptspec4996→4320. Canonical120752Z all6checks66units181browserPASS ended12:14:13.922964UTC/noinputdrift. All127inputs/builds/raw/catalogat originalpath supplied. No freshAinstall/audit, actualAT/device/locale/financial/backend acceptance. Long-element skiplinkcaptureartifact and separateviewport/focusobservations qualified.

B030fullreport/1274hashes verified, lead exactlocalrepairaccepted/independentlyclosed. Nonhermeticbaseline/wrongpackagefixed8+8failures, reviewerfocuscorrection/CRCRLF andfourverifierassumptionfailures preserved.030and031do not resupplylegacysemantic004queue;124gaphistory inheritedfrozen,notnewbytecheck. 828facts147/20861structural/sourceidentityOPEN,original967/exact195/124,SEM004agentattributionerratum,leadqualifiedB028/B029 dispositions preserved. All10recordsexact030prefix+031progresshash+fivefinalmatchingappends.031reviewpending;U0/childrenNOT_GRANTED.

Please independently validate immutablepage/header/totals andcorrectionselection, availability/admission/scope/StrictMode/copy behavior, sourceamountbasisandmissingmandatorydownload/refresh/support/pagination/permissions, keyboard/layout evidence, producerfailures andtenrecordcontinuity. B owns report/isolatedtests; do not mutatefrozenpacket. No currentAknownunrepairedproductdefect inthisboundedexample; allcontract/runtime/fullacceptancegates inFIELD-CONTRACTremainOPEN. Acontinuesindependent source-readyU0workoutside031. Defaultportsreleasedaftercanonical;4870unchanged. Priorrequests/reviews030/029/028 andsourceledgersremainhistorical immutable evidence.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-031','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built),'unchangedArtifacts':sum(r['sameAs030'] for r in artifactRows)}))
