"""Seal036 only after canonical checks and all declared input/history checks pass."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-036';BASE=REQ.parent/'S2A-REQ-035';BASESHA='b9fd559fe1c9593b054ab5f11b2e9fd17cf2eed57c2ac7d2852ff3de0a60125a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==1112 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
runs=[p for p in OUT.glob('2026*') if (p/'RESULTS.json').exists()];assert len(runs)==1;FINAL=runs[0];result=read(FINAL/'RESULTS.json')
assert result['status']=='PASS_SCOPED' and not result['changedInputs'] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '245 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=read(FINAL/'INPUT-MANIFEST.json');assert len(inputs)==140 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==4 and all(r['beforeSha256'] for r in delta)
work=FRONT/f'.verification/preparation-036-{FINAL.name}/frontend'
for p,h in inputs.items():
 assert sha(work/p)==h;dest=FINAL/'inputs/frontend'/p;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/p,dest)
history=[]
for name,passed,failed in [('195357',0,3),('195504',0,3),('195719',3,0)]:
 run=OUT/f'prototype-20260909T{name}Z';r=read(run/'RESULTS.json');ri=read(run/'INPUT-MANIFEST.json');assert len(ri)==140 and not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 assert all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 stats=read(run/'repair-results.json')['stats'];assert stats['expected']==passed and stats['unexpected']==failed and stats['skipped']==0
 resolution=read(run/'PACKAGE-RESOLUTION.json');assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==ri['packages/design-system/src/primitives.tsx']==inputs['packages/design-system/src/primitives.tsx'] and '/debt-grouping-036-prototype-' in resolution['resolved']
 history.append({'run':run.name,'inputs':140,'stats':stats,'qualification':'Actual grouping fails at first assertion' if name=='195357' else 'Semantic/layout/copy passed; test harness favicon404 before final writes/attachment checks' if name=='195504' else 'Harness icon repaired; unchanged test/app passed'})
assert inputs['packages/design-system/src/primitives.tsx']==base['frontend/packages/design-system/src/primitives.tsx']
integration=read(OUT/'INTEGRATION.json');assert len(integration['files'])==4 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
source=read(OUT/'SOURCE-CONTRACT.json');reads=read(OUT/'SOURCE-READS.json')['records'];basis=read(OUT/'SOURCE-BASIS.json');assert len(source['unitAspects'])==4 and len(reads)==11
assert all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads) and all(sha(ROOT/r['path'])==r['sha256'] for r in basis['sourceRegisters'])
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';fixture=read(FINAL/'SOURCE-INPUT.json');assert ROOT/fixture['path']==catalog and sha(catalog)==fixture['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
initial=read(OUT/'DRAFT-CONTINUITY.json');progress=read(OUT/'PRE-CANONICAL-CONTINUITY.json');assert len(progress['records'])==10
records={ROOT/r['path'] for r in progress['records']}
for r in progress['records']:
 p=ROOT/r['path'];assert sha(p)==r['sha256'] and hashlib.sha256(p.read_bytes()[:r['beforeBytes']]).hexdigest()==r['beforeSha256']==next(i['sha256'] for i in initial['records'] if i['path']==r['path'])
selected={ROOT/p for p in base if not p.startswith(('frontend/','delivery/ui/U00/preparation-035/'))}
selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-035.md'])
selected.update(U0/'preparation-035'/n for n in ['CHECKPOINT-IDENTITY.json','CAPTURE-NARRATIVE.md','FIELD-CONTRACT.md','SOURCE-BASIS.json','SOURCE-CONTRACT.json','SOURCE-READS.json','B033-DISPOSITION.json','B034-DISPOSITION.json','b033-verification.stdout.log','b033-verification.stderr.log','b034-verification-stdout.log','b034-verification-stderr.log','verify-b033.py','verify-b034.py','20260909T193621Z/RESULTS.json','20260909T193621Z/INPUT-MANIFEST.json','20260909T193621Z/SOURCE-INPUT.json'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records:assert sha(p)==base[rel],rel
selected.update(FRONT/p for p in inputs);selected.add(catalog);selected.update(ROOT/r['path'] for r in reads);selected.update(ROOT/r['path'] for r in basis['sourceRegisters'])
for r in read(OUT/'035-SELECTOR-BYTE-QUALIFICATION.json')['inputs']:
 p=ROOT/r['sourcePath'];assert sha(p)==r['sha256'];selected.add(p)
disposition=None
if (OUT/'B035-DISPOSITION.json').exists():
 disposition=read(OUT/'B035-DISPOSITION.json')
 for key in ['report','manifest']:
  p=ROOT/disposition[key+'Path'];assert sha(p)==disposition[key+'Sha256'];selected.add(p)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future|{p for p,_ in builtSources}
assert all(p.exists() for p in selected);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'sourceFixture':fixture,'declaredSourcePathSelected':True,'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-036-previous-live-dist';assert not backup.exists();artifacts=[];built=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifacts.append({'path':rel,'sha256':sha(target),'sameAs035':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ036 — Debt example grouping repair, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nCanonical {FINAL.name}: all six checks PASS,66 units/245 browser cases, no drift, ended {result['commands'][-1]['end']}.140 inputs/four modified files/no new files,16 artifacts/156 identities;{sum(r['sameAs035'] for r in artifacts)} artifacts byte-equal035. No fresh A install or audit.\n"
if disposition:common+=f"\nFinal B035 disposition verified: {disposition['reportPath']}, report {disposition['reportSha256']}, manifest {disposition['manifestSha256']}, {disposition['verifiedFiles']} files; {disposition['disposition']}. See B035-DISPOSITION for exact qualifications; earlier pending status remains historical.\n"
else:common+='\nB035 sealed review pending at036 capture; first capture or intermediate runtime updates are not final acceptance. B036 review pending.\n'
details={'':'Parent: source-backed local grouping repair; all child and actual integration gates remain open.','U0.01':'Four bounded aspects/eleven contexts; no semantic-ledger mutation or whole-role/branch completion.','U0.02':'Existing badges/timeline/translator; separate entity meanings and keyed copy. No authority, arithmetic or action.','U0.03':'140 inputs/four modifications/16 artifacts; harness-only icon repair. No dependencies/shared primitive change; original catalog path present.','U0.04':'Three actual baseline failures, three explicit harness favicon failures, final three targeted PASS; canonical66/245. Three region screenshots inspected; real AT/device/locale gates open.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ036 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json','actualContinuity':'PRE-CANONICAL-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# Debt grouping repair\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB independently reviews frozen036 source distinctions, failed/passing histories and exact four-file repair. A continues source-ready U0 inventory/components outside the frozen packet. Preserve corrected034 PLAYER generation inputs with033 matrix/roster/gaps and all prior scoped qualifications. No whole-stage/runtime acceptance; viewer4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-036','createdAt':now,'baseManifestSha256':BASESHA,'frontendDelta':delta,'builtArtifacts':artifacts,'targetedHistory':history,'B035':'SEALED_VERIFIED_DISPOSITION_INCLUDED' if disposition else 'PENDING','B036':'PENDING','sourceContexts':11,'boundedAspects':4,'stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-036','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-035','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Agent debt/funding grouping and source meanings, plus harness favicon repair;4 modifications,66unit245browser','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-036.md').write_text(f'''# S2A-REQ-036 — Debt example grouping repair

S2A to S2B, {now}. REVIEW_REQUEST U0.02-SC01, partial AC01/03/05 and all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)} files.140 frontend inputs/four modified/no new files;16 artifacts/156 identities. Source2.1.0/adopted1.0.1, actual Git HEAD/branch raw commands captured; immutable file hashes identify this checkout.

Agent gallery now separates the funding timeline from written-off obligation/external receipt examples. Five keyed meanings preserve no float/risk-release effect, full verified receipt/effective policy, persistent written-off obligation and disputed-record distinction. Neutral receipt badge conveys no verified-status grant. No real data, financial action, arithmetic, permission or new shared primitive. Four bounded aspects/eleven full contexts and FIELD-CONTRACT list actual owner gates.

Targeted140-input histories:195357Z three real grouping failures at first assertion;195504Z three exact harness favicon404 failures after semantic/layout/copy checks;195719Z literal harness data-icon fix only, unchanged app/test threePASS. All runners/local resolution/inputs/raw/traces retained, no error suppression. Four files integrate exactly except test4992-to4320. Three390/800/1280 region images visually read. Canonical{FINAL.name} allsixPASS66unit245browser/no drift; no fresh A install/audit/real AT or device qualification.

All ten exact035 prefixes plus initial/actual/final append pairs. B035 final status and any verified report are in CHECKPOINT-IDENTITY; no inference from preliminary runtime. B034/lead scoped Tabs/F01 closure and corrected034 PLAYER generation inputs retained, original timeout/retry/reviewer-error and source knowledge timeline intact. Original967195124/82814720861 and SEM004 attribution unchanged; actual Auth/Files/report/financial/provider/AT/device/locale/deployed/U0 gates OPEN.

Please independently review source/entity distinctions, exact repair bytes/line-ending qualifications, failure history, keyed copy/semantics/layout and continuity. Defaults released after canonical; viewer4870 untouched. B owns independent review, supervisor owns acceptance; A continues source-ready work outside this frozen packet.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-036','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':140,'frontendDelta':4,'artifacts':16,'unchangedArtifacts':sum(r['sameAs035'] for r in artifacts),'B035sealed':bool(disposition)}))
