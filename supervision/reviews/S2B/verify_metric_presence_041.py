from pathlib import Path
from datetime import datetime,timezone
import ast,base64,csv,hashlib,json,sys,zipfile
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-041';snap=out/'snapshot';prior=own/'review-040/snapshot';prep=snap/'delivery/ui/U00/preparation-041';front=out/'frontend'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(p.read_bytes())
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def win(s):return s.replace('\n','\r\n').encode()
def cases(j):
 rows=[]
 def walk(s):
  for sp in s.get('specs',[]):
   for t in sp['tests']:
    for r in t['results']:rows.append({'title':sp['title'],'file':sp['file'],'status':r['status'],'result':r})
  for ch in s.get('suites',[]):walk(ch)
 for s in j['suites']:walk(s)
 return rows
def stats(j,p,f):assert [j['stats'][k] for k in ['expected','unexpected','skipped','flaky']]==[p,f,0,0]
def observations(cs):
 found=[]
 for c in cs:
  for a in c['result'].get('attachments',[]):
   if a['name']=='observations':
    v=json.loads(base64.b64decode(a['body']));assert v=={'errors':[],'writes':[]};found.append({'title':c['title'],'observations':v})
 return found
assert digest(out/'SNAPSHOT-MANIFEST.json')=='dc907052cff26aa0b6959aa6a9fc35e0d8bc0a8dc72414782c42dce6cbc124f1'
m=js(out/'SNAPSHOT-MANIFEST.json');assert len(m['files'])==2160;paths=set();software=[];unchanged=[]
for r in m['files']:
 p=r['path'];assert not Path(p).is_absolute() and '..' not in Path(p).parts and p not in paths;paths.add(p);assert digest(snap/p)==r['sha256'] and (snap/p).stat().st_size==r['bytes']
 if p.startswith('frontend/'):assert digest(out/p)==r['sha256'];software.append(r)
 elif (prior/p).is_file() and not p.endswith(('EXECUTION.md','SESSION-HANDOFF.md')):assert (snap/p).read_bytes()==(prior/p).read_bytes(),p;unchanged.append(p)
assert len(software)==158 and sum('dist' not in Path(r['path']).parts for r in software)==142
delta=js(out/'CAPTURE-RESULT.json')['frontend_delta'];assert len(delta)==142 and [sum(r['state']==s for r in delta) for s in ['UNCHANGED','CHANGED','ADDED']]==[137,3,2]
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert len(identity['builtArtifacts'])==16 and sum(r['sameAs040'] for r in identity['builtArtifacts'])==10
for r in identity['builtArtifacts']:
 assert digest(snap/r['path'])==r['sha256'] and r['sameAs040']==((prior/r['path']).is_file() and digest(prior/r['path'])==r['sha256'])
 assert digest(prep/'20260909T213739Z/built'/r['path'].removeprefix('frontend/apps/'))==r['sha256']
pb=snap/'implementation-playbook-1.0.1';docs={r['doc_id']:r for r in csv.DictReader((pb/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))};units={r['unit_id']:r for r in csv.DictReader((pb/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))}
contract=js(prep/'SOURCE-CONTRACT.json');contexts=contract['records'];assert len(contexts)==2 and contract['wholeUnitsAccepted']==0 and contract['stageAcceptance']=='NOT_GRANTED'
for c in contexts:
 u=units[c['unitId']];d=docs[c['docId']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['fileSha256']==digest(p)==d['sha256'] and text==c['text']==u['text'] and sha(text.encode())==c['textSha256']==u['text_sha256'];assert (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line']))
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert digest(snap/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
names=['prototype-20260909T211854Z','prototype-20260909T212124Z','prototype-20260909T212226Z','20260909T212511Z','legacy-prototype-20260909T213619Z','20260909T213739Z'];maps=[];runs=[];trace_checks=[]
for index,(name,passed,failed) in enumerate(zip(names,[0,9,9,253,1,254],[9,0,0,1,0,0])):
 run=prep/name;im=js(run/'INPUT-MANIFEST.json');r=js(run/'RESULTS.json');assert len(im)==142 and not r['changedInputs'] and digest(run/'INPUT-MANIFEST.json')==r['inputManifestSha256'];maps.append(im)
 for p,h in im.items():assert digest(run/'inputs/frontend'/p)==h
 canonical='prototype' not in name;assert [c['exitCode'] for c in r['commands']]==([0]*5 if canonical else [0,0])+[1 if failed else 0]
 for i,c in enumerate(r['commands'],1):assert digest(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and digest(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 if canonical:assert '66 passed' in read(run/'03-stdout.log')
 else:
  resolution=js(run/'PACKAGE-RESOLUTION.json');runner=prep/('run-legacy-regression.py' if index==4 else 'run-regression.py');assert resolution['exitCode']==0 and resolution['localSharedSourceSha256']==im['packages/design-system/src/primitives.tsx'] and resolution['runnerSha256']==digest(run/'RUNNER.py')==digest(runner) and name.replace('legacy-prototype','legacy-prototype') in resolution['resolved'];assert read(run/'package-resolution.stdout.log').strip()==resolution['resolved'] and not (run/'package-resolution.stderr.log').read_bytes()
  si=js(run/'SOURCE-INPUT.json');assert si['path']==catalog and digest(run/si['archivePath'])==si['sha256']==digest(snap/catalog)
 j=js(run/('artifacts/browser-results.json' if canonical else 'repair-results.json'));stats(j,passed,failed);cs=cases(j);assert len(cs)==passed+failed
 obs=observations([c for c in cs if c['file']=='metric-context.spec.ts']);assert len(obs)==(9 if index!=4 else 0)
 for c in cs:
  if c['status']!='passed':
   msg=c['result']['error']['message']
   if index==0:assert ('toHaveCount' in msg and '.badge' in msg) if c['title'].startswith('metric at') else ('toHaveText' in msg and '1,234.50 ETB' in msg)
   else:assert index==3 and 'strict mode violation' in msg and 'resolved to 2 elements' in msg and c['file']=='typed-confirmation.spec.ts'
   a=next(a for a in c['result']['attachments'] if a['name']=='trace');tp=run/'test-results'/Path(a['path']).parent.name/'trace.zip';assert tp.is_file()
   with zipfile.ZipFile(tp) as z:rows=[json.loads(x) for x in z.read('test.trace').splitlines()]
   errors=[v for v in rows if v.get('type')=='after' and v.get('error')];assert errors
   trace_checks.append({'path':tp.relative_to(prep).as_posix(),'sha256':digest(tp),'errors':errors})
 runs.append({'run':name,'inputs':142,'pass':passed,'fail':failed,'commands':r['commands'],'observations':len(obs),'failures':[{'title':c['title'],'message':c['result']['error']['message']} for c in cs if c['status']!='passed']})
diff=lambda a,b:{p for p in a.keys()|b.keys() if a.get(p)!=b.get(p)}
primitive='packages/design-system/src/primitives.tsx';spec='tests/browser/metric-context.spec.ts';typed='tests/harness/dialog/TypedHarness.tsx';typedtest='tests/browser/typed-confirmation.spec.ts';serve='tools/serve-dialog-harness.mjs';config='playwright.repair.config.ts'
assert diff(maps[0],maps[1])=={primitive} and diff(maps[1],maps[2])=={spec} and diff(maps[3],maps[5])=={typed}
assert diff(maps[2],maps[3])=={spec,serve,config} and diff(maps[4],maps[5])=={spec,serve,config,typedtest}
for p,h in maps[5].items():assert digest(front/p)==h
old=(prior/'frontend'/primitive).read_bytes();tree=ast.parse(read(prep/'repair-metric.py'));literals={t.id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant) for t in n.targets if isinstance(t,ast.Name)}
a=literals['before'];b=literals['after'];assert old.count(a)==1;expected=old.replace(a,b).replace(b"{state === 'STALE' && <StatusBadge",b"{valid && state === 'STALE' && <StatusBadge",1).replace(b'{asOf && <p className="hint">{asOf}</p>}',b'{hasAsOf && <p className="hint">{asOf}</p>}',1);assert expected==(front/primitive).read_bytes()==(prep/'draft'/primitive).read_bytes();assert (old.count(b'\r\n'),expected.count(b'\r\n'))==(135,136)
a=(prep/names[1]/'inputs/frontend'/spec).read_bytes();b=(prep/names[2]/'inputs/frontend'/spec).read_bytes();assert a.count(b'for(const asOf of [null,')==1 and a.replace(b'for(const asOf of [null,',b'for(const asOf of [undefined,null,')==b
ext=js(prep/'PROBE-EXTENSION.json');assert sha(a)==ext['beforeSha256'] and sha(b)==ext['afterSha256']
integration=js(prep/'INTEGRATION.json');assert len(integration['files'])==4
for r in integration['files']:
 rel=r['path'].removeprefix('frontend/');p=prep/'draft'/rel;data=(snap/r['path']).read_bytes();assert digest(p)==r['draftSha256']==maps[2][rel] and sha(data)==r['afterSha256'];assert (p.read_bytes().replace(b'4991',b'4320') if rel==spec else p.read_bytes())==data
 assert r['beforeSha256']==(digest(prior/r['path']) if (prior/r['path']).exists() else None);assert (len(data),data.count(b'\r\n'),data.count(b'\n'))==(r['bytes'],r['CRLF'],r['LF'])
old=(prior/'frontend'/typed).read_bytes();anchor=b'<Metric label="Stale example" amount="0.00" currency="ETB" state="STALE" basis="Supplied example basis"/>';assert old.count(anchor)==1;assert old.replace(anchor,anchor.replace(b'/>',b' asOf="Illustrative saved observation: 09 September 2026, 20:00 UTC"/>'))==(front/typed).read_bytes()==(prep/'draft'/typed).read_bytes();assert old.count(b'\r\n')==(front/typed).read_bytes().count(b'\r\n')==0
assert (front/typedtest).read_bytes()==(prior/'frontend'/typedtest).read_bytes();assert (front/typedtest).read_bytes().replace(b'4320',b'4991')==(prep/names[4]/'inputs/frontend'/typedtest).read_bytes()
for index in [0,1,2,4]:
 run=prep/names[index];assert win(read(front/serve).replace('port:4320','port:4991'))==(run/'inputs/frontend'/serve).read_bytes()
 rt=ast.parse(read(run/'RUNNER.py'));calls=[n for n in ast.walk(rt) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='write_text' and n.args and isinstance(n.args[0],ast.Constant) and isinstance(n.args[0].value,str) and 'defineConfig' in n.args[0].value];assert len(calls)==1;assert win(calls[0].args[0].value)==(run/'inputs/frontend'/config).read_bytes()
vis=js(prep/'VISUAL-CONTINUITY.json');assert len(vis['images'])==6
for r in vis['images']:assert digest(prep/names[1]/'test-results'/r['path'])==digest(prep/names[2]/'test-results'/r['path'])==r['sha256']
prefixes=js(prep/'RECORD-PREFIXES.json');phases=[js(prep/n)['records'] for n in ['DRAFT-CONTINUITY.json','PRE-CANONICAL-CONTINUITY.json','PRE-SECOND-CANONICAL-CONTINUITY.json']];assert len(prefixes)==10 and all(len(p)==10 for p in phases);records=[];pairs={}
for p,f in prefixes.items():
 data=(snap/p).read_bytes();base=(prior/p).read_bytes();rows=[next(r for r in phase if r['path']==p) for phase in phases]+[f];assert data.startswith(base) and len(base)==rows[0]['beforeBytes'] and sha(base)==rows[0]['beforeSha256']
 for a,b in zip(rows,rows[1:]):assert sha(data[:a['beforeBytes']])==a['beforeSha256'] and sha(data[:b['beforeBytes']])==a['sha256']==b['beforeSha256']
 append=data[f['beforeBytes']:];assert win(read(prep/'CAPTURE-NARRATIVE.md')) in append and b'254' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];pairs.setdefault(scope,[]).append([data[rows[i]['beforeBytes']:rows[i+1]['beforeBytes']] for i in range(3)]+[append]);records.append({'path':p,'before040Bytes':len(base),'phaseStarts':[r['beforeBytes'] for r in rows],'finalBytes':len(data),'status':'EXACT'})
assert len(pairs)==5 and all(len(v)==2 and v[0][1:]==v[1][1:] for v in pairs.values())
for p,f in prefixes.items():
 data=(snap/p).read_bytes();a=next(r for r in phases[0] if r['path']==p);b=next(r for r in phases[1] if r['path']==p);initial=data[a['beforeBytes']:b['beforeBytes']];assert initial.count(('Record scope: '+p+'.').encode())==1
 normalized=initial.replace(('Record scope: '+p+'.').encode(),b'Record scope: <CURRENT_RECORD>.')
 if 'first_initial' not in globals():first_initial=normalized
 assert normalized==first_initial
bd=js(prep/'B040-DISPOSITION.json');assert digest(own.parent.parent.parent/bd['reportPath'])==bd['reportSha256'];bm=own.parent.parent.parent/bd['manifestPath'];assert digest(bm)==bd['manifestSha256'];bs=js(bm);assert len(bs['files'])==858
for r in bs['files']:assert digest(own/r['path'])==r['sha256']
assert js(prep/'b040-verification.stdout.log')['verifiedFiles']==858 and not (prep/'b040-verification.stderr.log').read_bytes()
commands=js(out/'independent-commands/RESULTS.json');assert len(commands)==8 and [c['exit_code'] for c in commands]==[0]*7+[1]
for c in commands:assert digest(out/'independent-commands'/c['stdout'])==c['stdout_sha256'] and digest(out/'independent-commands'/c['stderr'])==c['stderr_sha256']
assert '66 passed' in read(out/'independent-commands/units-stdout.log');res=js(out/'independent-commands/resolution-stdout.log');assert '/review-041/frontend/' in res['resolved'].replace('\\','/') and res['primitivesSha256']==digest(front/primitive)
original=out/'independent-original-browser';j=js(original/'delivery/ui/U00/browser-results.json');stats(j,253,1);cs=cases(j);metric=[c for c in cs if c['file']=='metric-context.spec.ts'];assert len(metric)==9 and all(c['status']=='passed' for c in metric) and len(observations(metric))==9
fail=[c for c in cs if c['status']!='passed'];assert len(fail)==1 and fail[0]['title']=='backoffice 390px: accessibility, parity and no storage' and fail[0]['status']=='timedOut' and 'screenshot' in json.dumps(fail[0]['result']['errors'])
for r in js(out/'independent-timeout-retry/ORIGINAL-ARCHIVE-MANIFEST.json')['files']:assert digest(original/r['path'])==r['sha256'] and (original/r['path']).stat().st_size==r['bytes']
for folder,exit_code,passed in [('independent-timeout-retry',1,0),('independent-timeout-retry-02',0,1)]:
 p=out/folder;r=js(p/'RESULTS.json');assert r['exit_code']==exit_code and digest(p/'stdout.log')==r['stdout_sha256'] and digest(p/'stderr.log')==r['stderr_sha256'];stats(js(p/'browser-results.json'),passed,0)
 if passed:assert r['command'][-1]=='backoffice 390px: accessibility, parity and no storage$'
 else:assert 'No tests found' in read(p/'stdout.log')
 for n in ['PRE-RETRY-IDENTITY.json','POST-RETRY-IDENTITY.json']:v=js(p/n);assert len(v['files'])==158 and v['mismatches']==0 and all(x['matches'] for x in v['files'])
native=js(out/'native-inspection/OBSERVATIONS.json');assert native['nativeLogs']==[] and len(native['images'])==3 and native['observations'][0]['focus']=='Refresh fixture'
for r in native['observations']:assert r['documentWidth']<=r['width'] and len(r['metrics'])==3 and all(x['scrollWidth']<=x['width'] for x in r['metrics']) and '1,000.00 ETB' in r['metrics'][2]['text'] and 'Illustrative saved observation' in r['metrics'][2]['text']
for n in ['RESOURCE-CLEANUP.json','NATIVE-RESOURCE-CLEANUP.json']:j=js(out/n);assert all(not p['open'] for p in j['ports']) and j['viewer4870']=='UNTOUCHED_NOT_PROBED'
save('SOURCE-REVIEW.json',{'contexts':contexts,'contract':contract,'meaning':'Presence-only guard; original nonblank context displayed verbatim. Caller authenticates timestamp, source completeness and authorized availability. Existing amount formatter syntax/currency behavior unchanged. Full SaaS DTO/count/timestamp/NO_ACTIVITY/authority not implemented.','newFacts':0,'stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'runs':runs,'failureTraces':trace_checks,'literalRepairs':'THREE_PRIMITIVE_SUBSTITUTIONS_ONE_UNDEFINED_CASE_ONE_TYPED_ASOF_ATTRIBUTE','inputDeltas':[sorted(diff(a,b)) for a,b in zip(maps,maps[1:])],'integrationFiles':5,'sixVisualIdentities':vis,'B040SealVerifiedFiles':858})
save('RECORD-CONTINUITY-REVIEW.json',records)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':2160,'softwareInputs':142,'inputDelta':{'same':137,'modified':3,'new':2},'artifacts':16,'artifactsSame':10,'softwareIdentities':158,'unchangedPriorNonRecordFiles':len(unchanged),'sourceContexts':2,'producerHistory':{'baseline':'0PASS9FAIL','repaired':'9PASS','undefinedExtension':'9PASS','canonicalFirst':'66units253PASS1fixtureFAIL','legacyFixture':'1PASS','canonicalFinal':'66units254PASS'},'independent':{'units':66,'originalBrowser':'253PASS1unchangedBackoffice390ScreenshotTimeout','originalCommand':commands[-1],'metricCases':9,'metricEmptyObservations':9,'reviewerFirstRetry':'0SELECTED due leading^ filter exit1','correctedNarrowRetry':'1PASS unchanged case, separate','originalCause':'UNRESOLVED; overlaps reported overnight supervision gap, no uninterrupted full-suite PASS','prePostIdentities':158,'native':'Actual built SaaS390/800/1280 normal copy; refresh click retains focus, three viewport images, logs empty. Fullpage stitching anomaly retained separately; no native write instrumentation.','newTests':'NONE_EXTRA; submitted nine-case matrix sufficient for bounded presence change'},'records':'TEN_040_PREFIXES_FOUR_APPEND_PHASES_FIVE_EQUAL_PAIRS','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
