from pathlib import Path
from datetime import datetime,timezone
import ast,base64,csv,hashlib,json,re,difflib,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-034';snap=out/'snapshot';prior=own/'review-033/snapshot';prep=snap/'delivery/ui/U00/preparation-034';front=out/'frontend';sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(read(p))
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def win(s):return s.replace('\n','\r\n').encode('utf-8')
def results(j):
 rows=[]
 def walk(s):
  for sp in s.get('specs',[]):
   for t in sp['tests']:
    for r in t['results']:rows.append({'title':sp['title'],'file':sp['file'],'status':r['status'],'result':r})
  for x in s.get('suites',[]):walk(x)
 for s in j['suites']:walk(s)
 return rows
assert digest(out/'SNAPSHOT-MANIFEST.json')=='a9bf53d6f412cb29482052ac25d15eb55e2814d629671e37b565516c0c1a3572'
m=js(out/'SNAPSHOT-MANIFEST.json');assert len(m['files'])==1227;paths=set();software=[];unchanged=[]
for r in m['files']:
 p=r['path'];rel=Path(p);assert not rel.is_absolute() and '..' not in rel.parts and p not in paths;paths.add(p);assert digest(snap/p)==r['sha256'] and (snap/p).stat().st_size==r['bytes']
 if p.startswith('frontend/'):
  assert digest(out/p)==r['sha256'];software.append(r)
 elif (prior/p).is_file() and not p.endswith(('EXECUTION.md','SESSION-HANDOFF.md')):assert (snap/p).read_bytes()==(prior/p).read_bytes(),p;unchanged.append(p)
assert len(software)==150 and sum('dist' not in Path(r['path']).parts for r in software)==134
delta=js(out/'CAPTURE-RESULT.json')['frontend_delta'];assert len(delta)==134 and sum(r['state']=='UNCHANGED' for r in delta)==129 and sum(r['state']=='CHANGED' for r in delta)==3 and sum(r['state']=='ADDED' for r in delta)==2
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert len(identity['builtArtifacts'])==16 and sum(r['sameAs033'] for r in identity['builtArtifacts'])==7
for r in identity['builtArtifacts']:
 assert digest(snap/r['path'])==r['sha256'];assert r['sameAs033']==((prior/r['path']).is_file() and digest(prior/r['path'])==r['sha256'])
 assert digest(prep/'20260909T190800Z/built'/r['path'].removeprefix('frontend/apps/'))==r['sha256']
assert digest(front/'packages/design-system/src/primitives.tsx')=='1efe5201959eea7b9d35f5d9511cd6c78615f99f9907b4a50ecfef21f49cf365'
pb=snap/'implementation-playbook-1.0.1';docs={r['doc_id']:r for r in csv.DictReader((pb/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))};units={r['unit_id']:r for r in csv.DictReader((pb/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))}
contexts=js(prep/'SOURCE-READS.json')['records'];aspects=js(prep/'SOURCE-CONTRACT.json')['unitAspects'];assert len(contexts)==7 and len(aspects)==4
for c in contexts:
 u=units[c['unitId']];d=docs[c['docId']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['fileSha256']==digest(p)==d['sha256'] and text==c['text']==u['text'] and sha(text.encode())==c['textSha256']==u['text_sha256'];assert (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line']))
for a in aspects:
 c=next(c for c in contexts if c['unitId']==a['unitId']);assert all(a[k]==v for k,v in c.items()) and a['wholeUnitAcceptance']=='NOT_CLAIMED' and a['semanticQueueMutation']=='NONE'
for r in js(prep/'SOURCE-BASIS.json')['sourceRegisters']:assert digest(snap/r['path'])==r['sha256']
repair=prep/'role-repair';rr=js(repair/'REPAIR-RESULT.json');assert rr['exitCode']==0 and rr['unaffectedJourneys']==11 and rr['allOtherPlayerFieldsUnchanged'] is True
for r in rr['inputs']:assert digest(repair/r['archivePath'])==digest(prior/r['sourcePath'])==r['sha256']
for r in rr['outputs']:assert digest(repair/r['path'])==r['sha256']
assert digest(repair/'author.stdout.log')==rr['authorStdoutSha256'] and digest(repair/'author.stderr.log')==rr['authorStderrSha256'] and not (repair/'author.stderr.log').read_bytes()
old,new=rr['changes'][0]['before'],rr['changes'][0]['after'];assert len(rr['changes'])==3 and all(r['before']==old and r['after']==new for r in rr['changes'])
assert win(read(repair/'baseline/author-journeys.py').replace(old,new))==(repair/'author-journeys.py').read_bytes()
for n in ['AUTHORED-JOURNEYS.json','JOURNEYS.json']:
 baseline=js(repair/'baseline'/n);actual=js(repair/n);assert len(baseline['records'])==12
 for r in baseline['records']:
  if r['actor']=='PLAYER':assert r['steps'][3]==old;r['steps'][3]=new
 assert actual==baseline
tree=ast.parse(read(repair/'author-journeys.py'));calls=[n.value for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='journey'];assert len(calls)==12
keys=['actor','title','inventoryIds','sourceUnitIds','matrixFamilyNeedles','steps','refusal','ambiguousResult','finality','remainingJourneyBranches']
for c,j in zip(calls,js(repair/'AUTHORED-JOURNEYS.json')['records']):assert dict(zip(keys,[ast.literal_eval(v) for v in c.args]))=={k:j[k] for k in keys}
rc=js(repair/'SOURCE-READS.json')['contexts'];priorcontexts={c['unitId']:c for c in js(repair/'baseline/SOURCE-READS.json')['contexts']};assert [c['unitId'] for c in rc]==['SRC074-U0018','SRC074-U0021','SRC056-U0009']
for c in rc:assert c==priorcontexts[c['unitId']] and digest(snap/c['path'])==c['sourceSha256'] and '\n'.join(read(snap/c['path']).splitlines()[c['startLine']-1:c['endLine']])==c['text']
assert 'accepted submission stops payment-window expiry' in new and 'without first asserting Payment Submitted' in new and 'session end-of-life is a separate authority condition' in new
save('PLAYER-F01-RETEST.json',{'finding':'S2B-SRC-033-F01','status':'CLOSED_SCOPED_SOURCE_REPAIR','correctedStep':new,'unchangedJourneys':11,'otherPlayerFields':'EXACT','sourceUnits':[c['unitId'] for c in rc],'correctedAuthorSha256':digest(repair/'author-journeys.py'),'correctedAuthoredSha256':digest(repair/'AUTHORED-JOURNEYS.json'),'correctedGeneratedSha256':digest(repair/'JOURNEYS.json'),'qualification':'Use corrected034 files with unchanged033 matrix/roster/gaps. No software behavior, new semantic facts or role/stage acceptance.'})
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert digest(snap/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
runs=[];maps=[];diffs=[]
for run,passes,fails in zip(sorted(prep.glob('prototype-*')),[1,11,12],[11,1,0]):
 im=js(run/'INPUT-MANIFEST.json');r=js(run/'RESULTS.json');assert len(im)==134 and r['changedInputs']==[] and digest(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 for p,h in im.items():assert digest(run/'inputs/frontend'/p)==h
 assert len(r['commands'])==3 and [c['exitCode'] for c in r['commands']]==[0,0,1 if fails else 0]
 for i,c in enumerate(r['commands'],1):assert digest(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and digest(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 resolution=js(run/'PACKAGE-RESOLUTION.json');assert resolution['localSharedSourceSha256']==im['packages/design-system/src/primitives.tsx'] and resolution['runnerSha256']==digest(run/'RUNNER.py')==digest(prep/'run-regression.py') and '/dynamic-tabs-034-prototype-' in resolution['resolved']
 assert read(run/'package-resolution.stdout.log').strip()==resolution['resolved'] and not (run/'package-resolution.stderr.log').read_bytes()
 result=js(run/'repair-results.json');stats=result['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(passes,fails,0,0)
 cases=results(result);assert len(cases)==12
 for case in cases:
  if case['status']!='passed':
   assert case['status']=='failed'
   for a in case['result']['attachments']:
    if a['name']=='trace':assert (run/'test-results'/Path(a['path']).parent.name/'trace.zip').is_file()
 runs.append({'run':run.name,'inputs':134,'passes':passes,'failures':fails,'primitiveSha256':resolution['localSharedSourceSha256'],'cases':[{'title':c['title'],'status':c['status'],'firstError':c['result'].get('error',{}).get('message')} for c in cases]});maps.append((run,im))
assert maps[0][1]['packages/design-system/src/primitives.tsx']==digest(prior/'frontend/packages/design-system/src/primitives.tsx')
for (ar,am),(br,bm) in zip(maps,maps[1:]):
 changed=[p for p in am if am[p]!=bm[p]];diffs.append({'from':ar.name,'to':br.name,'changedInputs':changed})
assert set(diffs[0]['changedInputs'])=={'packages/design-system/src/component-copy.tsx','packages/design-system/src/primitives.tsx'} and diffs[1]['changedInputs']==['packages/design-system/src/primitives.tsx']
first=(maps[1][0]/'inputs/frontend/packages/design-system/src/primitives.tsx').read_bytes();final=(maps[2][0]/'inputs/frontend/packages/design-system/src/primitives.tsx').read_bytes();assert first.replace(b'tabIndex={items.length?undefined:-1}\r\n',b'tabIndex={-1}\n')==final
tree=ast.parse(read(prep/'repair-tabs.py'));replacement=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='replacement' for t in n.targets));base=read(prior/'frontend/packages/design-system/src/primitives.tsx');a=base.index('export function Tabs(');b=base.index('export function Timeline(',a);expected=(base[:a]+replacement+base[b:]).replace('useEffect, useId','useEffect, useLayoutEffect, useId');assert win(expected)==first
copybase=read(prior/'frontend/packages/design-system/src/component-copy.tsx');assert win(copybase.replace("close:'Close',","tabsEmpty:'No sections available.',close:'Close',"))==(prep/'draft/packages/design-system/src/component-copy.tsx').read_bytes()
pr=js(prep/'PREPARATION.json');runner=own/'review-032/snapshot'/pr['runnerSource'];assert digest(runner)==pr['runnerSourceSha256'];text=read(runner)
for c in pr['literalTransformations']:assert text.count(c['old'])==c['count'];text=text.replace(c['old'],c['new'])
assert win(text)==(prep/'run-regression.py').read_bytes()
main=read(prior/pr['harnessBase']);needle="createRoot(document.getElementById('root')!).render(";expected="import {TabsHarness} from './TabsHarness';\n"+main.replace(needle,needle+"new URLSearchParams(location.search).has('tabs')?<React.StrictMode><TabsHarness/></React.StrictMode>:");assert win(expected)==(prep/'draft/tests/harness/dialog/main.tsx').read_bytes()
integration=js(prep/'INTEGRATION.json');assert len(integration['files'])==5
for r in integration['files']:
 rel=r['path'].removeprefix('frontend/');draft=prep/'draft'/rel;assert digest(draft)==r['draftSha256']==maps[2][1][rel] and digest(snap/r['path'])==r['afterSha256'];expected=draft.read_bytes().replace(b':4994',b':4320') if rel=='tests/browser/dynamic-tabs.spec.ts' else draft.read_bytes();assert expected==(snap/r['path']).read_bytes()
can=prep/'20260909T190800Z';im=js(can/'INPUT-MANIFEST.json');r=js(can/'RESULTS.json');assert len(im)==134 and not r['changedInputs'] and r['status']=='PASS_SCOPED' and digest(can/'INPUT-MANIFEST.json')==r['inputManifestSha256']
for p,h in im.items():assert digest(can/'inputs/frontend'/p)==digest(front/p)==h
for c in r['commands']:assert c['exitCode']==0 and digest(can/c['stdout'])==c['stdoutSha256'] and digest(can/c['stderr'])==c['stderrSha256']
assert len(r['commands'])==6 and '66 passed' in read(can/'03-stdout.log');assert js(can/'artifacts/browser-results.json')['stats']['expected']==228 and js(can/'artifacts/browser-results.json')['stats']['unexpected']==0
assert {p for p,h in im.items() if maps[2][1][p]!=h}=={'playwright.repair.config.ts','tools/serve-dialog-harness.mjs','tests/browser/dynamic-tabs.spec.ts'}
prefixes=js(prep/'RECORD-PREFIXES.json');initial=js(prep/'DRAFT-CONTINUITY.json');mid=js(prep/'PRE-CANONICAL-CONTINUITY.json');assert len(prefixes)==len(initial['records'])==len(mid['records'])==10 and digest(prep/'PLAN.md')==initial['planSha256'] and digest(prep/'INTEGRATION.json')==mid['integrationSha256']
appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];c=next(r for r in mid['records'] if r['path']==p);f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes()
 assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256']
 assert sha(data[:c['beforeBytes']])==i['sha256']==c['beforeSha256'] and sha(data[:f['beforeBytes']])==c['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'B033 sealed report pending at capture' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base033Bytes':len(old),'initialEndBytes':c['beforeBytes'],'actualEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values())
assert identity['B033']=='PROVISIONAL_FINDING_CONFIRMED_SEALED_REPORT_PENDING' and not (prep/'B033-DISPOSITION.json').exists()
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths
representation=js(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json');assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
commands=js(out/'independent-commands/RESULTS.json');assert len(commands)==8 and [c['exit_code'] for c in commands]==[0]*7+[1]
for c in commands:assert digest(out/'independent-commands'/c['stdout'])==c['stdout_sha256'] and digest(out/'independent-commands'/c['stderr'])==c['stderr_sha256']
assert '66 passed' in read(out/'independent-commands/units-stdout.log')
resolution=js(out/'independent-commands/resolution-stdout.log');assert '/review-034/frontend/' in resolution['resolved'].replace('\\','/') and resolution['primitivesSha256']==digest(front/'packages/design-system/src/primitives.tsx')
browser=js(out/'delivery/ui/U00/browser-results.json');cases=results(browser);assert (browser['stats']['expected'],browser['stats']['unexpected'],browser['stats']['skipped'],browser['stats']['flaky'])==(227,1,0,0)
bad=[c for c in cases if c['status']!='passed'];assert len(bad)==1 and bad[0]['title']=='frozen redirect proposal requires exact evidence notes and reason and remains local' and 'while setting up "page"' in bad[0]['result']['error']['message']
assert sum(c['file']=='dynamic-tabs.spec.ts' and c['status']=='passed' for c in cases)==12
assert not (out/'POST-RUN-IDENTITY.json').exists() # Original runner stopped at browser exit1; retry has explicit pre/post identities.
retry=out/'independent-timeout-retry';assert js(retry/'RESULTS.json')['exit_code']==0 and js(retry/'browser-results.json')['stats']['expected']==1 and js(retry/'browser-results.json')['stats']['unexpected']==0
for n in ['PRE-RETRY-IDENTITY.json','POST-RETRY-IDENTITY.json']:j=js(retry/n);assert len(j['files'])==150 and j['mismatches']==0 and all(r['matches'] for r in j['files'])
assert digest(front/'tests/browser/frozen-dialogs.spec.ts')==digest(prior/'frontend/tests/browser/frozen-dialogs.spec.ts')
probes=[]
for name,passcount,failcount in [('independent-probes',5,1),('independent-tab-order-repair',1,0)]:
 q=out/name;j=js(q/'browser-results.json');assert (j['stats']['expected'],j['stats']['unexpected'])==(passcount,failcount);command=js(q/'COMMAND.json');assert digest(q/'stdout.log')==command['stdout_sha256'] and digest(q/'stderr.log')==command['stderr_sha256']
 for c in results(j):
  for a in c['result']['attachments']:
   if a['name']=='observations':assert json.loads(base64.b64decode(a['body']))=={'errors':[],'writes':[]}
 probes.append({'run':name,'passed':passcount,'failed':failcount,'observations':'EMPTY_ERRORS_AND_WRITES'})
old=read(front/'reviewer-tests/dynamic-tabs-extra.spec.ts');new=read(front/'reviewer-tests/dynamic-tabs-order-repair.spec.ts');a="await page.keyboard.press('Shift+Tab');await expect(page.getByRole('tabpanel',{name:'First C',exact:true})).toBeFocused();";b="await page.keyboard.press('Shift+Tab');await expect(page.getByLabel('First draft C',{exact:true})).toBeFocused();await page.keyboard.press('Shift+Tab');await expect(page.getByRole('tabpanel',{name:'First C',exact:true})).toBeFocused();await page.keyboard.press('Shift+Tab');await expect(tab(page,'First C')).toBeFocused();";assert old.count(a)==1 and old.replace(a,b)==new
native=js(out/'native-inspection/OBSERVATIONS.json');assert native['nativeLogs']==[] and native['emptyMetrics']['tablists']==0 and native['emptyMetrics']['focus']=='outside-after' and native['emptyMetrics']['scrollWidth']==390
cleanup=js(out/'RESOURCE-CLEANUP.json');assert all(not p['open'] for p in cleanup['ports']) and cleanup['viewer4870']=='UNTOUCHED_NOT_PROBED'
save('PRODUCER-HISTORY-REVIEW.json',{'targeted':runs,'inputChanges':diffs,'canonicalEnd':r['commands'][-1]['end'] if 'commands' in r else js(can/'RESULTS.json')['commands'][-1]['end'],'canonicalPasses':{'units':66,'browser':228},'literalTransformations':'Initial Tabs replacement/import/copy, harness import/branch and five runner replacements verified; final fallback line also changes CRLF to LF on that line.'})
save('SOURCE-REVIEW.json',{'contexts':contexts,'aspects':aspects,'playerRepair':rc,'finding':'S2B-SRC-033-F01 CLOSED_SCOPED','newFacts':0,'stageAcceptance':'NOT_GRANTED'})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','closedFinding':'S2B-SRC-033-F01','newFindings':[],'snapshotFiles':1227,'softwareInputs':134,'inputDelta':{'same':129,'modified':3,'new':2},'artifacts':16,'artifactsSame':7,'softwareIdentities':150,'unchangedPriorNonRecordFiles':len(unchanged),'sourceAspects':4,'sourceContexts':7,'playerRepairContexts':3,'producerRuns':[{'pass':1,'fail':11},{'pass':11,'fail':1},{'pass':12,'fail':0}],'producerCanonical':{'unitPass':66,'browserPass':228},'independent':{'unitPass':66,'originalBrowserPass':227,'originalBrowserPageSetupTimeout':1,'all12TabsPass':True,'unchangedCaseRetryPass':1,'originalFailurePreserved':True,'cause':'UNPROVEN','extraProbes':probes,'prePostIdentities':150,'nativeScope':'Populated keyboard/retained draft at390/800/1280 and empty390 keyboard exit; dynamic removal automated separately.'},'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B033PendingAtCapture':'Knowledge-time history preserved; sealed report existed before capture but delivery to A model occurred after its capture call returned.','semanticLedger':'828/147/208/61 unchanged OPEN;124queue inherited not resupplied;SEM004erratum retained','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
