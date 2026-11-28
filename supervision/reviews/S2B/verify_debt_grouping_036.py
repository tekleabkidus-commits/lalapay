from pathlib import Path
from datetime import datetime,timezone
import ast,base64,csv,hashlib,json,re,sys,zipfile
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-036';snap=out/'snapshot';prior=own/'review-035/snapshot';prep=snap/'delivery/ui/U00/preparation-036';front=out/'frontend'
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
assert digest(out/'SNAPSHOT-MANIFEST.json')=='b57088cf32db767a5380beb46f406500a4b2354f4d5e6fd8bfde6f4ebef914c6'
m=js(out/'SNAPSHOT-MANIFEST.json');assert len(m['files'])==1292;paths=set();software=[];unchanged=[]
for r in m['files']:
 p=r['path'];rel=Path(p);assert not rel.is_absolute() and '..' not in rel.parts and p not in paths;paths.add(p);assert digest(snap/p)==r['sha256'] and (snap/p).stat().st_size==r['bytes']
 if p.startswith('frontend/'):assert digest(out/p)==r['sha256'];software.append(r)
 elif (prior/p).is_file() and not p.endswith(('EXECUTION.md','SESSION-HANDOFF.md')):assert (snap/p).read_bytes()==(prior/p).read_bytes(),p;unchanged.append(p)
assert len(software)==156 and sum('dist' not in Path(r['path']).parts for r in software)==140
delta=js(out/'CAPTURE-RESULT.json')['frontend_delta'];assert len(delta)==140 and [sum(r['state']==s for r in delta) for s in ['UNCHANGED','CHANGED','ADDED']]==[136,4,0]
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert len(identity['builtArtifacts'])==16 and sum(r['sameAs035'] for r in identity['builtArtifacts'])==13
for r in identity['builtArtifacts']:
 assert digest(snap/r['path'])==r['sha256'];assert r['sameAs035']==((prior/r['path']).is_file() and digest(prior/r['path'])==r['sha256'])
 assert digest(prep/'20260909T200220Z/built'/r['path'].removeprefix('frontend/apps/'))==r['sha256']
assert digest(front/'packages/design-system/src/primitives.tsx')=='1efe5201959eea7b9d35f5d9511cd6c78615f99f9907b4a50ecfef21f49cf365'
pb=snap/'implementation-playbook-1.0.1';docs={r['doc_id']:r for r in csv.DictReader((pb/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))};units={r['unit_id']:r for r in csv.DictReader((pb/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))}
contexts=js(prep/'SOURCE-READS.json')['records'];contract=js(prep/'SOURCE-CONTRACT.json');aspects=contract['unitAspects'];assert len(contexts)==11 and len(aspects)==4
for c in contexts:
 u=units[c['unitId']];d=docs[c['docId']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['fileSha256']==digest(p)==d['sha256'] and text==c['text']==u['text'] and sha(text.encode())==c['textSha256']==u['text_sha256'];assert (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line']))
for a in aspects:assert a['unitId'] in {c['unitId'] for c in contexts}
assert contract['wholeUnitAcceptance']=='NOT_CLAIMED'
for r in js(prep/'SOURCE-BASIS.json')['sourceRegisters']:assert digest(snap/r['path'])==r['sha256']
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert digest(snap/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
runs=[];maps=[]
for index,(run,passed,failed) in enumerate(zip(sorted(prep.glob('prototype-*')),[0,0,3],[3,3,0])):
 im=js(run/'INPUT-MANIFEST.json');r=js(run/'RESULTS.json');assert len(im)==140 and not r['changedInputs'] and digest(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 for p,h in im.items():assert digest(run/'inputs/frontend'/p)==h
 assert [c['exitCode'] for c in r['commands']]==[0,0,1 if failed else 0]
 for i,c in enumerate(r['commands'],1):assert digest(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and digest(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 resolution=js(run/'PACKAGE-RESOLUTION.json');assert resolution['localSharedSourceSha256']==im['packages/design-system/src/primitives.tsx']==digest(front/'packages/design-system/src/primitives.tsx') and resolution['runnerSha256']==digest(run/'RUNNER.py')==digest(prep/'run-regression.py') and '/debt-grouping-036-prototype-' in resolution['resolved']
 assert read(run/'package-resolution.stdout.log').strip()==resolution['resolved'] and not (run/'package-resolution.stderr.log').read_bytes()
 j=js(run/'repair-results.json');assert [j['stats'][k] for k in ['expected','unexpected','skipped','flaky']]==[passed,failed,0,0];cs=cases(j);assert len(cs)==3
 for c in cs:
  if failed:
   assert c['status']=='failed';message=c['result']['error']['message'];assert ('Written off Written off' in message and 'toHaveCount' in message) if index==0 else ('404 (Not Found)' in message and 'toEqual' in message)
   assert not any(a['name']=='local-observation' for a in c['result']['attachments'])
   for a in c['result']['attachments']:
    if a['name']=='trace':assert (run/'test-results'/Path(a['path']).parent.name/'trace.zip').is_file()
  else:
   observations=[json.loads(base64.b64decode(a['body'])) for a in c['result']['attachments'] if a['name']=='local-observation'];assert len(observations)==1 and observations[0]['errors']==observations[0]['writes']==[]
 runs.append({'run':run.name,'inputs':140,'passed':passed,'failed':failed,'cases':[{'title':c['title'],'status':c['status'],'error':c['result'].get('error',{}).get('message')} for c in cs]});maps.append((run,im))
for p in ['apps/agent-portal/src/App.tsx','apps/agent-portal/src/app-copy.ts']:assert maps[0][1][p]==digest(prior/'frontend'/p)
deltas=[[p for p,h in am.items() if bm[p]!=h] for (_,am),(_,bm) in zip(maps,maps[1:])];assert set(deltas[0])=={'apps/agent-portal/src/App.tsx','apps/agent-portal/src/app-copy.ts'} and deltas[1]==['tests/harness/dialog/index.html']
repair=js(prep/'REPAIR.json');app=read(prior/'frontend/apps/agent-portal/src/App.tsx');assert app.count(repair['appLiteralOld'])==1 and win(app.replace(repair['appLiteralOld'],repair['appLiteralNew']))==(prep/'draft/apps/agent-portal/src/App.tsx').read_bytes()
copy=read(prior/'frontend/apps/agent-portal/src/app-copy.ts');anchor='  "writtenOff": "Written off",';assert copy.count(anchor)==1 and win(copy.replace(anchor,repair['copyInsertion']+anchor))==(prep/'draft/apps/agent-portal/src/app-copy.ts').read_bytes()
for r in repair['files']:assert digest(prior/r['path'])==r['beforeSha256'] and digest(snap/r['path'])==r['afterSha256']
pr=js(prep/'PREPARATION.json');assert digest(prior/pr['runnerSource'])==pr['runnerSourceSha256'];text=read(prior/pr['runnerSource'])
for a,b in pr['literalTransforms']:assert a in text;text=text.replace(a,b)
assert win(text)==(prep/'run-regression.py').read_bytes() and digest(prep/'run-regression.py')==pr['runnerSha256']
tree=ast.parse(read(prep/'prepare-harness.py'));extra=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='extra' for t in n.targets))
oldspec=read(prior/'frontend/tests/browser/agent-copy.spec.ts');assert win(oldspec.replace('4320','4992')+extra)==(prep/'draft/tests/browser/agent-copy.spec.ts').read_bytes();assert digest(prep/'draft/tests/browser/agent-copy.spec.ts')==pr['draftSpecSha256'] and digest(prior/'frontend/tests/browser/agent-copy.spec.ts')==pr['specBeforeSha256']
icon=js(prep/'HARNESS-ICON-REPAIR.json');a=prior/icon['path'];b=prep/'draft'/icon['path'].removeprefix('frontend/');assert digest(a)==icon['beforeSha256'] and digest(b)==icon['afterSha256'] and a.read_bytes().replace(icon['literalOld'].encode(),icon['literalNew'].encode())==b.read_bytes()
diagnostic=[]
for t in (maps[1][0]/'test-results').rglob('trace.zip'):
 with zipfile.ZipFile(t) as z:
  for n in z.namelist():
   if n.endswith('.trace'):
    for line in z.read(n).decode('utf-8').splitlines():
     r=json.loads(line)
     if r.get('type')=='console' and r.get('messageType')=='error':diagnostic.append({'trace':t.relative_to(prep).as_posix(),'traceSha256':digest(t),'entry':n,'record':r})
assert sorted(diagnostic,key=lambda r:r['trace'])==sorted(icon['diagnostic'],key=lambda r:r['trace']) and len(diagnostic)==3 and all(r['record']['location']['url']=='http://127.0.0.1:4992/favicon.ico' for r in diagnostic)
integration=js(prep/'INTEGRATION.json');assert len(integration['files'])==4
for r in integration['files']:
 rel=r['path'].removeprefix('frontend/');draft=prep/'draft'/rel;assert digest(prior/r['path'])==r['beforeSha256'] and digest(draft)==r['draftSha256']==maps[2][1][rel] and digest(snap/r['path'])==r['afterSha256'];expected=draft.read_bytes().replace(b'4992',b'4320') if rel=='tests/browser/agent-copy.spec.ts' else draft.read_bytes();assert expected==(snap/r['path']).read_bytes()
can=prep/'20260909T200220Z';im=js(can/'INPUT-MANIFEST.json');canonical=js(can/'RESULTS.json');assert len(im)==140 and not canonical['changedInputs'] and canonical['status']=='PASS_SCOPED' and digest(can/'INPUT-MANIFEST.json')==canonical['inputManifestSha256']
for p,h in im.items():assert digest(can/'inputs/frontend'/p)==digest(front/p)==h
for c in canonical['commands']:assert c['exitCode']==0 and digest(can/c['stdout'])==c['stdoutSha256'] and digest(can/c['stderr'])==c['stderrSha256']
assert len(canonical['commands'])==6 and '66 passed' in read(can/'03-stdout.log');j=js(can/'artifacts/browser-results.json');assert [j['stats'][k] for k in ['expected','unexpected','skipped','flaky']]==[245,0,0,0]
assert {p for p,h in im.items() if maps[2][1][p]!=h}=={'playwright.repair.config.ts','tools/serve-dialog-harness.mjs','tests/browser/agent-copy.spec.ts'}
prefixes=js(prep/'RECORD-PREFIXES.json');initial=js(prep/'DRAFT-CONTINUITY.json');mid=js(prep/'PRE-CANONICAL-CONTINUITY.json');assert len(prefixes)==len(initial['records'])==len(mid['records'])==10 and digest(prep/'PLAN.md')==initial['planSha256'];appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];c=next(r for r in mid['records'] if r['path']==p);f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes()
 assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256']
 assert sha(data[:c['beforeBytes']])==i['sha256']==c['beforeSha256'] and sha(data[:f['beforeBytes']])==c['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'B035 sealed review pending at036 capture' in append and '245 browser cases' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base035Bytes':len(old),'initialEndBytes':c['beforeBytes'],'actualEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values()) and identity['B035']=='PENDING' and not (prep/'B035-DISPOSITION.json').exists()
qualification=js(prep/'035-SELECTOR-BYTE-QUALIFICATION.json');assert qualification['status']=='PASS_EXACT_RECONSTRUCTION' and (qualification['selectorChanges'],qualification['LFtoCRLF'],qualification['otherByteChanges'])==(11,47,0)
for r in qualification['inputs']:assert digest(snap/r['sourcePath'])==digest(prior/r['sourcePath'])==r['sha256']
a,b=[(snap/r['sourcePath']).read_bytes() for r in qualification['inputs']];assert a.count(b'\n')==47 and a.count(b'\r\n')==0 and a.count(b's.getByText(proofCopy.')==11 and a.replace(b's.getByText(proofCopy.',b"s.locator(':scope > div > .notice').getByText(proofCopy.").replace(b'\n',b'\r\n')==b
assert js(prep/'035-selector-verification.stdout.log')==qualification and not (prep/'035-selector-verification.stderr.log').read_bytes()
role='delivery/ui/U00/preparation-034/role-repair/'
for n in ['author-journeys.py','AUTHORED-JOURNEYS.json','JOURNEYS.json']:assert (snap/(role+n)).read_bytes()==(prior/(role+n)).read_bytes()
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths;representation=js(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json');assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
commands=js(out/'independent-commands/RESULTS.json');assert len(commands)==8 and all(c['exit_code']==0 for c in commands)
for c in commands:assert digest(out/'independent-commands'/c['stdout'])==c['stdout_sha256'] and digest(out/'independent-commands'/c['stderr'])==c['stderr_sha256']
assert '66 passed' in read(out/'independent-commands/units-stdout.log');resolution=js(out/'independent-commands/resolution-stdout.log');assert '/review-036/frontend/' in resolution['resolved'].replace('\\','/') and resolution['primitivesSha256']==digest(front/'packages/design-system/src/primitives.tsx')
browser=js(out/'delivery/ui/U00/browser-results.json');assert [browser['stats'][k] for k in ['expected','unexpected','skipped','flaky']]==[245,0,0,0];cs=cases(browser);assert sum(c['file']=='agent-copy.spec.ts' and c['status']=='passed' for c in cs)==7
observationCount=0
for c in cs:
 if c['title'].startswith('debt labels are separate'):
  for a in c['result']['attachments']:
   if a['name']=='local-observation':j=json.loads(base64.b64decode(a['body']));assert j['errors']==j['writes']==[];observationCount+=1
assert observationCount==3
post=js(out/'POST-RUN-IDENTITY.json');assert len(post['files'])==156 and all(r['matches'] for r in post['files'])
native=js(out/'native-inspection/OBSERVATIONS.json');assert native['nativeLogs']==[] and len(native['images'])==3;no=native['observations'];assert no[0]['focus']=='Status & history' and no[0]['selected']=='true'
funding=next(r for r in no[1]['regions'] if r['name']=='Funding request timeline');debt=next(r for r in no[1]['regions'] if r['name']=='Debt disposition examples');assert 'Written off' not in funding['text'] and 'Recovered' not in funding['text'] and funding['controls']==debt['controls']==0 and len(debt['badges'])==2 and all(b['class']=='badge badge--neutral' for b in debt['badges']) and debt['scrollWidth']<=debt['clientWidth']
assert all(r['documentWidth']<=r['width'] for r in no if 'documentWidth' in r) and all(r['debtScrollWidth']<=r['debtClientWidth'] for r in no if 'debtClientWidth' in r)
for n in ['NATIVE-RESOURCE-CLEANUP.json','RESOURCE-CLEANUP.json']:j=js(out/n);assert all(not p['open'] for p in j['ports']) and j['viewer4870']=='UNTOUCHED_NOT_PROBED'
serialization=[]
for path in ['apps/agent-portal/src/App.tsx','apps/agent-portal/src/app-copy.ts','tests/browser/agent-copy.spec.ts','tests/harness/dialog/index.html']:
 a=(prior/'frontend'/path).read_bytes();b=(front/path).read_bytes();serialization.append({'path':path,'beforeLF':a.count(b'\n'),'beforeCRLF':a.count(b'\r\n'),'afterLF':b.count(b'\n'),'afterCRLF':b.count(b'\r\n')})
save('SOURCE-REVIEW.json',{'contexts':contexts,'aspects':aspects,'scope':contract['scope'],'notClaimed':contract['notClaimed'],'newFacts':0,'stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'targeted':runs,'changes':deltas,'iconConsoleRecords':diagnostic,'literalRepairs':'APP_SUBSTITUTION_FIVE_COPY_KEYS_APPEND_TEST_THREE_CASES_SIX_RUNNER_TRANSFORMS_ICON_BYTES_EXACT','serialization':serialization,'integrations':4,'canonicalEnd':canonical['commands'][-1]['end'],'canonical':{'units':66,'browser':245},'B035ByteReconstruction':qualification})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':1292,'softwareInputs':140,'inputDelta':{'same':136,'modified':4,'new':0},'artifacts':16,'artifactsSame':13,'softwareIdentities':156,'unchangedPriorNonRecordFiles':len(unchanged),'sourceAspects':4,'sourceContexts':11,'producerRuns':[{'pass':0,'fail':3},{'pass':0,'fail':3},{'pass':3,'fail':0}],'producerCanonical':{'unitPass':66,'browserPass':245},'independent':{'unitPass':66,'browserPass':245,'all7AgentCopyTestsPass':True,'emptyNewCaseObservations':3,'postRunIdentities':156,'nativeScope':'Actual built normal-copy app:390 keyboard status selection, distinct regions and neutral badges;390/800/1280 viewport images/DOM/AX; native writes not instrumented, automated observations separate.','newReviewerTests':'NONE_STATIC_SCOPED_REPAIR'},'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B035PendingAtCapture':'Model knowledge historical; seal existed just before036 capture, A received report after capture; full seal verification and final disposition go in037.','semanticLedger':'828/147/208/61 unchanged OPEN;124queue inherited not resupplied;SEM004erratum retained','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
