"""Seal041 after canonical checks; preflight before dist/record/request mutation."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-041';BASE=REQ.parent/'S2A-REQ-040';BASESHA='64014562769327eda247c8b686f8eb058b1ab3267a1e5566e9dba83c7235f64b'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==840 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
FINAL=OUT/'20260909T213739Z';result=read(FINAL/'RESULTS.json');assert result['status']=='PASS_SCOPED' and not result['changedInputs'] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '254 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=read(FINAL/'INPUT-MANIFEST.json');assert sha(FINAL/'INPUT-MANIFEST.json')==result['inputManifestSha256'] and len(inputs)==142 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==5 and sum(r['beforeSha256'] is None for r in delta)==2
work=FRONT/f'.verification/preparation-041-{FINAL.name}/frontend'
for p,h in inputs.items():
 assert sha(work/p)==h;dest=FINAL/'inputs/frontend'/p;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/p,dest)
history=[]
for name,passed,failed,primitive in [('211854',0,9,'1efe5201959eea7b9d35f5d9511cd6c78615f99f9907b4a50ecfef21f49cf365'),('212124',9,0,'4be8a3fb9e880695a0bdbc69c351cdea5bf518ed65c598a176c74c9aa8974bf3'),('212226',9,0,'4be8a3fb9e880695a0bdbc69c351cdea5bf518ed65c598a176c74c9aa8974bf3')]:
 run=OUT/f'prototype-20260909T{name}Z';r=read(run/'RESULTS.json');ri=read(run/'INPUT-MANIFEST.json');assert len(ri)==142 and not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 assert all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 stats=read(run/'repair-results.json')['stats'];assert stats['expected']==passed and stats['unexpected']==failed and stats['skipped']==stats['flaky']==0
 resolution=read(run/'PACKAGE-RESOLUTION.json');assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==ri['packages/design-system/src/primitives.tsx']==primitive and '/metric-context-041-prototype-' in resolution['resolved']
 history.append({'run':run.name,'inputs':142,'stats':stats,'qualification':'Nine original affected assertions fail; later assertions/loop cases unreached' if failed else 'Same original9 tests with fixed primitive' if name=='212124' else 'One literal undefined-case extension; same fixed primitive and9tests PASS'})
assert inputs['packages/design-system/src/primitives.tsx']=='4be8a3fb9e880695a0bdbc69c351cdea5bf518ed65c598a176c74c9aa8974bf3'
first=read(OUT/'prototype-20260909T211854Z/INPUT-MANIFEST.json');fixed=read(OUT/'prototype-20260909T212124Z/INPUT-MANIFEST.json');extended=read(OUT/'prototype-20260909T212226Z/INPUT-MANIFEST.json')
assert [p for p in first if first[p]!=fixed[p]]==['packages/design-system/src/primitives.tsx']
assert [p for p in fixed if fixed[p]!=extended[p]]==['tests/browser/metric-context.spec.ts']
extension=read(OUT/'PROBE-EXTENSION.json');assert extension['beforeSha256']==fixed['tests/browser/metric-context.spec.ts'] and extension['afterSha256']==extended['tests/browser/metric-context.spec.ts'] and extension['lineEndingsUnchanged']
integration=read(OUT/'INTEGRATION.json');assert len(integration['files'])==4 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
for r in integration['files']:
 p=ROOT/r['path'];draft=OUT/'draft'/p.relative_to(FRONT);assert sha(draft)==r['draftSha256'];data=draft.read_bytes();assert p.read_bytes()==(data.replace(b'4991',b'4320') if p.name=='metric-context.spec.ts' else data)
supplement=read(OUT/'INTEGRATION-SUPPLEMENT.json');assert sha(ROOT/supplement['path'])==supplement['afterSha256']==sha(OUT/'draft/tests/harness/dialog/TypedHarness.tsx') and supplement['beforeSha256']==base[supplement['path']]
failed=OUT/'20260909T212511Z';fr=read(failed/'RESULTS.json');fi=read(failed/'INPUT-MANIFEST.json');assert fr['status']=='INCOMPLETE_OR_FAILED' and not fr['changedInputs'] and len(fi)==142 and [c['exitCode'] for c in fr['commands']]==[0,0,0,0,0,1]
assert sha(failed/'INPUT-MANIFEST.json')==fr['inputManifestSha256']
assert '253 passed' in (failed/'06-stdout.log').read_text() and '1 failed' in (failed/'06-stdout.log').read_text()
assert all(sha(failed/'inputs/frontend'/p)==h for p,h in fi.items()) and [p for p,h in fi.items() if inputs[p]!=h]==['tests/harness/dialog/TypedHarness.tsx']
for c in fr['commands']:assert sha(failed/c['stdout'])==c['stdoutSha256'] and sha(failed/c['stderr'])==c['stderrSha256']
legacy=OUT/'legacy-prototype-20260909T213619Z';lr=read(legacy/'RESULTS.json');li=read(legacy/'INPUT-MANIFEST.json');ls=read(legacy/'repair-results.json')['stats'];assert lr['status']=='PASS_TARGETED' and not lr['changedInputs'] and len(li)==142 and ls['expected']==1 and ls['unexpected']==ls['skipped']==ls['flaky']==0
assert sha(legacy/'INPUT-MANIFEST.json')==lr['inputManifestSha256']
assert all(sha(legacy/'inputs/frontend'/p)==h for p,h in li.items()) and li['packages/design-system/src/primitives.tsx']==inputs['packages/design-system/src/primitives.tsx']
for i,c in enumerate(lr['commands'],1):assert c['exitCode']==0 and sha(legacy/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(legacy/f'{i:02d}-stderr.log')==c['stderrSha256']
lres=read(legacy/'PACKAGE-RESOLUTION.json');assert lres['runnerSha256']==sha(legacy/'RUNNER.py') and '/metric-context-041-legacy-prototype-' in lres['resolved'] and lres['localSharedSourceSha256']==inputs['packages/design-system/src/primitives.tsx']
assert (legacy/'inputs/frontend/tests/browser/typed-confirmation.spec.ts').read_bytes()==(FRONT/'tests/browser/typed-confirmation.spec.ts').read_bytes().replace(b'4320',b'4991')
history.append({'run':legacy.name,'inputs':142,'stats':ls,'qualification':'Existing copy test assertions unchanged; only runtime URL4320-to4991. One illustrative observation attribute repairs fixture; same product primitive.'})
source=read(OUT/'SOURCE-CONTRACT.json');assert len(source['records'])==2 and all(sha(ROOT/r['path'])==r['fileSha256'] for r in source['records'])
visual=read(OUT/'VISUAL-CONTINUITY.json');assert visual['sixImagesByteEqual'] and len(visual['images'])==6
for r in visual['images']:assert sha(OUT/'prototype-20260909T212124Z/test-results'/r['path'])==r['sha256']==sha(OUT/'prototype-20260909T212226Z/test-results'/r['path'])
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';fixture=read(FINAL/'SOURCE-INPUT.json');assert ROOT/fixture['path']==catalog and sha(catalog)==fixture['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
initial=read(OUT/'DRAFT-CONTINUITY.json');earlier=read(OUT/'PRE-CANONICAL-CONTINUITY.json');progress=read(OUT/'PRE-SECOND-CANONICAL-CONTINUITY.json');assert len(progress['records'])==len(earlier['records'])==10;records={ROOT/r['path'] for r in progress['records']}
for r in progress['records']:
 p=ROOT/r['path'];old=next(i for i in earlier['records'] if i['path']==r['path']);assert sha(p)==r['sha256'] and hashlib.sha256(p.read_bytes()[:r['beforeBytes']]).hexdigest()==r['beforeSha256']==old['sha256']
 assert hashlib.sha256(p.read_bytes()[:old['beforeBytes']]).hexdigest()==old['beforeSha256']==next(i['sha256'] for i in initial['records'] if i['path']==r['path'])
selected={ROOT/p for p in base if not p.startswith('frontend/')};selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-040.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records:assert sha(p)==base[rel],rel
selected.update(FRONT/p for p in inputs);selected.add(catalog);selected.update(ROOT/r['path'] for r in source['records'])
d=read(OUT/'B040-DISPOSITION.json');assert d['verifiedFiles']==858
for key in ['report','manifest']:
 p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future|{p for p,_ in builtSources}
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'sourceFixture':fixture,'declaredSourcePathSelected':True,'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-041-previous-live-dist';assert not backup.exists();artifacts=[];built=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifacts.append({'path':rel,'sha256':sha(target),'sameAs040':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ041 — Stale metric observation context, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nSecond canonical {FINAL.name}: all six checks PASS,66 units/254 browser cases,no drift, ended {result['commands'][-1]['end']}. First canonical212511Z retained253PASS1FAIL/exit1, fixture follow-up1PASS and its original142inputs/raw/trace separate.142 inputs/five-file delta(3modified2new),16artifacts/158identities;{sum(r['sameAs040'] for r in artifacts)} artifacts byte-equal040/036. No fresh A install/audit. B040858 fully read/first-verified plus lead scoped source acceptance carried; B041pending.\n"
details={'':'Parent: bounded local Metric correction; all original source inventories/current037–040 artifacts and real gates preserved.','U0.01':'Two already-read source contexts with exact hashes; no semantic-ledger/role/family advancement or full SaaS DTO.','U0.02':'Existing Metric requires nonblank observation context for STALE amount/badge. One legacy synthetic fixture observation added; no source authenticity/freshness/authority claim or new primitive/style/copy key.','U0.03':'142inputs5delta3modified2new16artifacts158identities; no dependencies/backend/globalCI/rootlock mutation. Original catalog path included.','U0.04':'Original9 real failures then fixed9PASS then undefined-case9PASS. First full253PASS1FAIL legacyfixture, affected1PASS, second canonical66/254 all6PASS. Three representative crops read/six final byte-equal, actual AT/device/runtime gates open.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ041 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json','actualContinuity':'PRE-CANONICAL-CONTINUITY.json','legacyFollowupContinuity':'PRE-SECOND-CANONICAL-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# Stale metric observation context\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB independently reviews frozen041 local primitive/source/failure/pass history and canonical artifacts. A continues source-ready U0 with current037 journeys/038debt/039funding/040metrics; all owner/DTO/Files/policy/source/audit/financial/AT/device/runtime/U0 gates remain. S1A scans frozen039 separately; stable4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-041','createdAt':now,'baseManifestSha256':BASESHA,'frontendDelta':delta,'frontendInputs':142,'builtArtifacts':artifacts,'targetedHistory':history,'firstCanonical':{'run':failed.name,'status':fr['status'],'browserPassed':253,'browserFailed':1,'exitCode':1,'cause':'Legacy stale copy fixture lacked observation; strict Unavailable selector now matched2','end':fr['commands'][-1]['end']},'finalCanonical':result,'B040':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED','B041':'PENDING','sourceContexts':2,'stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-041','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-040','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Shared stale Metric context guard and regression/legacy fixture;5file delta,66unit254browser','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-041.md').write_text(f'''# S2A-REQ-041 — Stale metric observation context

S2A to S2B,{now}. REVIEW_REQUEST U0.02 partial source-ready component correction with all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files.142frontendinputs/5delta(3modified2new)/16artifacts158identities; source2.1.0/adopted1.0.1/actualGit lookup retained.

Metric withholds STALE number/badge without non-null amount and nonblank string observation context; malformed context not rendered. Valid zero/contextualized stale values and caller-owned display text preserved. Presence is not timestamp/source/freshness/permission validation; amount formatter contract unchanged. No financial arithmetic, DTO/route/grant, style, copy key, dependency or new primitive. Initial fourfile integration exact draft except test4991→4320; subsequent TypedHarness one illustrative observation attribute exact draft. Two source rows and FIELD-CONTRACT expose limits.

Three142-input metric local-package runs:211854Z0PASS9 real first affected assertion failures;212124Z repairedprimitive/same9testsPASS;212226Z one literal undefined-case extension9PASS. First full212511Z five checksPASS then253browserPASS1FAIL/exit1 due legacy typed stale fixture missing context and strict Unavailable selector2matches; later copy assertions unreached. One fixture attribute repair; unchanged affected copy test1PASS in isolated legacy213619Z with runtime-only4320→4991 URLs. Exact scripts/inputs/localresolution/raw/traces/observations preserved. Three element images visually read, six final metric screenshot bytes equal firstfixed; focus-outline crop edge qualified. Second canonical{FINAL.name} all6PASS66unit254browser/no drift. No fresh A install/audit/actual AT/device/backend/source acceptance.

Allten exact040prefixes+041initial/actual/legacy-follow-up/final pairs carry fullread/first858B040 plus lead scoped source acceptance received before041capture. All current037journeys/038debt/039funding/040metrics/512rawcells/original172941329124 and prior source/failure/byte/native/print/timing/PLAYER/SEM004/967exact195124/82814720861 OPEN retained; legacy124 inheritednotresupplied. Actual authority/DTO/Files/policy/commercial/source/audit/financial/provider/ATdevice/runtime/U0 gates remain. S1A separately targets immutable039, scans currentlypaused for backend048; no A scan claim.

Please review source semantics, byte repair and failure/pass lineage against frozen inputs and independent runtime. No A runtime resources remain after canonical; stable4870 untouched/unprobed. Supervisor owns acceptance.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries) and all(sha(FRONT/p)==h for p,h in inputs.items())
print(json.dumps({'request':'S2A-REQ-041','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'inputs':142,'delta':5,'artifacts':16,'sameArtifacts':sum(r['sameAs040'] for r in artifacts),'unit':66,'browser':254}))
