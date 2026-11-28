from pathlib import Path
from datetime import datetime,timezone
import base64,csv,hashlib,json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-035';snap=out/'snapshot';prior=own/'review-034/snapshot';prep=snap/'delivery/ui/U00/preparation-035';front=out/'frontend'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(read(p))
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def win(s):return s.replace('\n','\r\n').encode('utf-8')
def cases(j):
 rows=[]
 def walk(s):
  for sp in s.get('specs',[]):
   for t in sp['tests']:
    for r in t['results']:rows.append({'title':sp['title'],'file':sp['file'],'status':r['status'],'result':r})
  for child in s.get('suites',[]):walk(child)
 for s in j['suites']:walk(s)
 return rows
assert digest(out/'SNAPSHOT-MANIFEST.json')=='b9fd559fe1c9593b054ab5f11b2e9fd17cf2eed57c2ac7d2852ff3de0a60125a'
m=js(out/'SNAPSHOT-MANIFEST.json');assert len(m['files'])==1112;paths=set();software=[];unchanged=[]
for r in m['files']:
 p=r['path'];rel=Path(p);assert not rel.is_absolute() and '..' not in rel.parts and p not in paths;paths.add(p);assert digest(snap/p)==r['sha256'] and (snap/p).stat().st_size==r['bytes']
 if p.startswith('frontend/'):assert digest(out/p)==r['sha256'];software.append(r)
 elif (prior/p).is_file() and not p.endswith(('EXECUTION.md','SESSION-HANDOFF.md')):assert (snap/p).read_bytes()==(prior/p).read_bytes(),p;unchanged.append(p)
assert len(software)==156 and sum('dist' not in Path(r['path']).parts for r in software)==140
delta=js(out/'CAPTURE-RESULT.json')['frontend_delta'];assert len(delta)==140 and [sum(r['state']==s for r in delta) for s in ['UNCHANGED','CHANGED','ADDED']]==[132,2,6]
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert len(identity['builtArtifacts'])==16 and sum(r['sameAs034'] for r in identity['builtArtifacts'])==12
for r in identity['builtArtifacts']:
 assert digest(snap/r['path'])==r['sha256'];assert r['sameAs034']==((prior/r['path']).is_file() and digest(prior/r['path'])==r['sha256'])
 assert digest(prep/'20260909T193621Z/built'/r['path'].removeprefix('frontend/apps/'))==r['sha256']
assert digest(front/'packages/design-system/src/primitives.tsx')=='1efe5201959eea7b9d35f5d9511cd6c78615f99f9907b4a50ecfef21f49cf365'
pb=snap/'implementation-playbook-1.0.1';docs={r['doc_id']:r for r in csv.DictReader((pb/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))};units={r['unit_id']:r for r in csv.DictReader((pb/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))}
contexts=js(prep/'SOURCE-READS.json')['records'];contract=js(prep/'SOURCE-CONTRACT.json');aspects=contract['unitAspects'];assert len(contexts)==20 and len(aspects)==5
for c in contexts:
 u=units[c['unitId']];d=docs[c['docId']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['fileSha256']==digest(p)==d['sha256'] and text==c['text']==u['text'] and sha(text.encode())==c['textSha256']==u['text_sha256'];assert (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line']))
for a in aspects:
 c=next(c for c in contexts if c['unitId']==a['unitId']);assert all(a[k]==v for k,v in c.items()) and a['wholeUnitAcceptance']=='NOT_CLAIMED' and a['semanticQueueMutation']=='NONE'
for r in js(prep/'SOURCE-BASIS.json')['sourceRegisters']:assert digest(snap/r['path'])==r['sha256']
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert digest(snap/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
runs=[];maps=[]
for run,passes,fails in zip(sorted(prep.glob('prototype-*')),[10,14],[4,0]):
 im=js(run/'INPUT-MANIFEST.json');r=js(run/'RESULTS.json');assert len(im)==140 and r['changedInputs']==[] and digest(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 for p,h in im.items():assert digest(run/'inputs/frontend'/p)==h
 assert len(r['commands'])==3 and [c['exitCode'] for c in r['commands']]==[0,0,1 if fails else 0]
 for i,c in enumerate(r['commands'],1):assert digest(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and digest(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 resolution=js(run/'PACKAGE-RESOLUTION.json');assert resolution['localSharedSourceSha256']==im['packages/design-system/src/primitives.tsx']==digest(front/'packages/design-system/src/primitives.tsx') and resolution['runnerSha256']==digest(run/'RUNNER.py')==digest(prep/'run-regression.py') and '/funding-proof-035-prototype-' in resolution['resolved']
 assert read(run/'package-resolution.stdout.log').strip()==resolution['resolved'] and not (run/'package-resolution.stderr.log').read_bytes()
 result=js(run/'repair-results.json');stats=result['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(passes,fails,0,0)
 cs=cases(result);assert len(cs)==14
 for c in cs:
  if c['status']!='passed':
   assert c['status']=='failed' and 'strict mode violation' in c['result']['error']['message']
   for a in c['result']['attachments']:
    if a['name']=='trace':assert (run/'test-results'/Path(a['path']).parent.name/'trace.zip').is_file()
 runs.append({'run':run.name,'inputs':140,'passes':passes,'failures':fails,'cases':[{'title':c['title'],'status':c['status'],'firstError':c['result'].get('error',{}).get('message')} for c in cs]});maps.append((run,im))
changed=[p for p,h in maps[0][1].items() if maps[1][1][p]!=h];assert changed==['tests/browser/funding-proof.spec.ts']
old=(maps[0][0]/'inputs/frontend'/changed[0]).read_bytes();new=(maps[1][0]/'inputs/frontend'/changed[0]).read_bytes();needle=b's.getByText(proofCopy.';replacement=b"s.locator(':scope > div > .notice').getByText(proofCopy."
assert old.count(needle)==11 and old.count(b'\r\n')==0 and old.count(b'\n')==47 and new.count(b'\r\n')==47 and old.replace(needle,replacement).replace(b'\n',b'\r\n')==new
sr=js(prep/'SELECTOR-REPAIR.json');assert sr['selectorChanges']==11 and sr['beforeSha256']==sha(old) and sr['afterSha256']==sha(new)
pr=js(prep/'PREPARATION.json');text=read(prior/pr['runnerSource']);assert digest(prior/pr['runnerSource'])==pr['runnerSourceSha256']
for c in pr['runnerLiteralTransformations']:assert text.count(c['old'])==c['count'];text=text.replace(c['old'],c['new'])
assert win(text)==(prep/'run-regression.py').read_bytes() and digest(prep/'run-regression.py')==pr['runnerSha256']
text="import {ProofExample} from './ProofExample';\nimport {proofCopy} from './proof-copy';\nimport type {ProofFixture} from './proof-fixtures';\n"+read(prior/'frontend/apps/agent-portal/src/App.tsx')
for c in pr['appLiteralTransformations']:assert text.count(c['old'])==c['count'];text=text.replace(c['old'],c['new'])
assert win(text)==(prep/'draft/apps/agent-portal/src/App.tsx').read_bytes()
text=read(prior/'frontend/tests/harness/dialog/main.tsx');needle="createRoot(document.getElementById('root')!).render(";text="import {ProofHarness} from './ProofHarness';\n"+text.replace(needle,needle+"new URLSearchParams(location.search).has('proof')?<React.StrictMode><ProofHarness/></React.StrictMode>:");assert win(text)==(prep/'draft/tests/harness/dialog/main.tsx').read_bytes()
for r in pr['existingFiles']:assert digest(prior/r['base'])==r['beforeSha256'] and digest(snap/r['base'])==r['afterSha256']
integration=js(prep/'INTEGRATION.json');assert len(integration['files'])==8
for r in integration['files']:
 rel=r['path'].removeprefix('frontend/');draft=prep/'draft'/rel;assert digest(draft)==r['draftSha256']==maps[1][1][rel] and digest(snap/r['path'])==r['afterSha256'];expected=draft.read_bytes().replace(b':4993',b':4320') if rel=='tests/browser/funding-proof.spec.ts' else draft.read_bytes();assert expected==(snap/r['path']).read_bytes()
can=prep/'20260909T193621Z';im=js(can/'INPUT-MANIFEST.json');canonical=js(can/'RESULTS.json');assert len(im)==140 and not canonical['changedInputs'] and canonical['status']=='PASS_SCOPED' and digest(can/'INPUT-MANIFEST.json')==canonical['inputManifestSha256']
for p,h in im.items():assert digest(can/'inputs/frontend'/p)==digest(front/p)==h
for c in canonical['commands']:assert c['exitCode']==0 and digest(can/c['stdout'])==c['stdoutSha256'] and digest(can/c['stderr'])==c['stderrSha256']
assert len(canonical['commands'])==6 and '66 passed' in read(can/'03-stdout.log');stats=js(can/'artifacts/browser-results.json')['stats'];assert [stats[k] for k in ['expected','unexpected','skipped','flaky']]==[242,0,0,0]
assert {p for p,h in im.items() if maps[1][1][p]!=h}=={'playwright.repair.config.ts','tools/serve-dialog-harness.mjs','tests/browser/funding-proof.spec.ts'}
prefixes=js(prep/'RECORD-PREFIXES.json');initial=js(prep/'DRAFT-CONTINUITY.json');mid=js(prep/'PRE-CANONICAL-CONTINUITY.json');assert len(prefixes)==len(initial['records'])==len(mid['records'])==10 and digest(prep/'PLAN.md')==initial['planSha256'] and digest(prep/'B033-DISPOSITION.json')==initial['B033DispositionSha256'] and digest(prep/'INTEGRATION.json')==mid['integrationSha256']
appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];c=next(r for r in mid['records'] if r['path']==p);f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes()
 assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256']
 assert sha(data[:c['beforeBytes']])==i['sha256']==c['beforeSha256'] and sha(data[:f['beforeBytes']])==c['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'S2B-SRC-033-F01 CLOSED_SCOPED' in append and '242browser' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base034Bytes':len(old),'initialEndBytes':c['beforeBytes'],'actualEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values()) and identity['B034']=='SEALED_DISPOSITION_INCLUDED'
for n,count in [('033',431),('034',1572)]:
 d=js(prep/f'B{n}-DISPOSITION.json');assert d['verifiedFiles']==count
 for key in ['report','manifest']:assert digest(snap/d[key+'Path'])==d[key+'Sha256']
 manifest=js(snap/d['manifestPath']);assert len(manifest['files'])==count
 for row in manifest['files']:assert digest(own/row['path'])==row['sha256']
assert js(prep/'B034-DISPOSITION.json')['independentFindingClosure']=='CLOSED_SCOPED'
repair='delivery/ui/U00/preparation-034/role-repair/'
for n,h in [('author-journeys.py','87d6a2011c884e99c15d20d3395df2e57711169ae7d29a78fead71afab3a01a8'),('AUTHORED-JOURNEYS.json','a663c084f69530c6291ac889e2a52a79dceeb0619c7c2b9a1dd658c6f7376068'),('JOURNEYS.json','012e504d09653d106c07aafe5bf4521951fad420501df5c90515622c081ac50d')]:
 assert digest(snap/(repair+n))==digest(prior/(repair+n))==h
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths
representation=js(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json');assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
qa=js(prep/'visual-qa/OBSERVATIONS.json');assert len(qa['observations'])==2 and qa['errors']==qa['writes']==[]
for r in qa['observations']:assert r['skipTop']==-100 and r['skipBottom']==-52 and r['skipFocused'] is False and r['activeTag']=='BUTTON' and r['documentWidth']==r['width']==390
commands=js(out/'independent-commands/RESULTS.json');assert len(commands)==8 and all(c['exit_code']==0 for c in commands)
for c in commands:assert digest(out/'independent-commands'/c['stdout'])==c['stdout_sha256'] and digest(out/'independent-commands'/c['stderr'])==c['stderr_sha256']
assert '66 passed' in read(out/'independent-commands/units-stdout.log')
resolution=js(out/'independent-commands/resolution-stdout.log');assert '/review-035/frontend/' in resolution['resolved'].replace('\\','/') and resolution['primitivesSha256']==digest(front/'packages/design-system/src/primitives.tsx')
browser=js(out/'delivery/ui/U00/browser-results.json');stats=browser['stats'];assert [stats[k] for k in ['expected','unexpected','skipped','flaky']]==[242,0,0,0] and sum(c['file']=='funding-proof.spec.ts' and c['status']=='passed' for c in cases(browser))==14
post=js(out/'POST-RUN-IDENTITY.json');assert len(post['files'])==156 and all(r['matches'] for r in post['files'])
probes=[];observations=0
for name,passcount,failcount in [('independent-probes',4,1),('independent-name-repair',1,0)]:
 q=out/name;j=js(q/'browser-results.json');assert (j['stats']['expected'],j['stats']['unexpected'],j['stats']['flaky'],j['stats']['skipped'])==(passcount,failcount,0,0);command=js(q/'COMMAND.json');assert command['exit_code']==(1 if failcount else 0) and digest(q/'stdout.log')==command['stdout_sha256'] and digest(q/'stderr.log')==command['stderr_sha256']
 for c in cases(j):
  for a in c['result']['attachments']:
   if a['name']=='observations':assert json.loads(base64.b64decode(a['body']))=={'errors':[],'writes':[]};observations+=1
 probes.append({'run':name,'passed':passcount,'failed':failcount})
assert observations==6
old=read(front/'reviewer-tests/attachment-extra.spec.ts');new=read(front/'reviewer-tests/attachment-name-repair.spec.ts');a="await expect(dialog).toHaveAttribute('aria-label',proofCopy.reviewTitle);";b="await expect(dialog).toHaveAccessibleName(proofCopy.reviewTitle);";assert old.count(a)==1 and old.replace(a,b)==new
native=js(out/'native-inspection/OBSERVATIONS.json');assert native['nativeLogs']==[] and len(native['images'])==4
no=native['observations'];assert no[0]['focus']=='Inspect this local attachment condition' and not no[0]['dialog'] and no[1]['focus']=='Close local review' and all(b['disabled'] for b in no[2]['buttons'][:3]) and no[3]['oldFilenamePresent'] is False and no[3]['buttons']==0 and no[3]['focus']=='Funding attachment readiness'
assert all(r['scrollWidth']<=r['width'] for r in no if 'width' in r)
for n in ['DEFAULT-PORT-RELEASE.json','RESOURCE-CLEANUP.json']:cleanup=js(out/n);assert all(not p['open'] for p in cleanup['ports']) and cleanup['viewer4870']=='UNTOUCHED_NOT_PROBED'
save('SOURCE-REVIEW.json',{'contexts':contexts,'aspects':aspects,'qualifications':contract.get('qualifications'),'newFacts':0,'findingClosureInherited':'S2B-SRC-033-F01 CLOSED_SCOPED from verified034 seal','stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'targeted':runs,'inputChanges':changed,'literalSelectorEdits':11,'selectorSerialization':'All47 line endings also LF-to-CRLF; normalized source otherwise exact. Verifier01 incorrectly assumed no line-ending conversion; original raw/script retained, exact conversion asserted in02. No product code changed.','literalAppHarnessRunnerChanges':'PASS','integrations':8,'canonicalEnd':canonical['commands'][-1]['end'],'canonicalPasses':{'units':66,'browser':242},'freshProducerInstallOrAudit':'NOT_CLAIMED','visualQA':'2 unmodified390 viewport frames qualify tall element skip overlay; no physical-device/AT claim'})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':1112,'softwareInputs':140,'inputDelta':{'same':132,'modified':2,'new':6},'artifacts':16,'artifactsSame':12,'softwareIdentities':156,'unchangedPriorNonRecordFiles':len(unchanged),'sourceAspects':5,'sourceContexts':20,'producerRuns':[{'pass':10,'fail':4},{'pass':14,'fail':0}],'producerCanonical':{'unitPass':66,'browserPass':242},'independent':{'unitPass':66,'browserPass':242,'extraProbes':probes,'emptyObservationAttachments':6,'reviewerOnlyCorrection':'aria-label attribute expectation replaced by accessible-name assertion; later focus/Escape reached only in affected-case pass','postRunIdentities':156,'nativeScope':'Built app390 pending/optional drawer keyboard;800 quarantine;1280 removed. Four viewport images and DOM/AX, no native write instrumentation; automated observations separate.'},'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B033B034':'431 and1572 seals verified; corrected034 role inputs unchanged; historical pending knowledge preserved and final scopedF01closure carried','semanticLedger':'828/147/208/61 unchanged OPEN;124queue inherited not resupplied;SEM004erratum retained','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
