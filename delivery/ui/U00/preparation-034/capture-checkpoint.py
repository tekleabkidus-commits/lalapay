"""Freeze dynamic Tabs and narrow source repair after exact runtime/history checks."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-034';BASE=REQ.parent/'S2A-REQ-033';BASE_SHA='d30ce5ad973a3ad4327f7c7361ce4a8e674dc26433f5563a626b5abed1bb6ba9';FINAL=OUT/'20260909T190800Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,s):p.write_text(s,encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert len(base)==407 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and not result['changedInputs'] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '228 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==134 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==5 and sum(r['beforeSha256'] is None for r in delta)==2
work=FRONT/'.verification/preparation-034-20260909T190800Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
history=[]
for name,passed,failed in [('prototype-20260909T190251Z',1,11),('prototype-20260909T190504Z',11,1),('prototype-20260909T190600Z',12,0)]:
 run=OUT/name;r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256'];ri=json.loads((run/'INPUT-MANIFEST.json').read_text());assert len(ri)==134 and all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['unexpected']==failed and stats['expected']==passed and stats['skipped']==0
 assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 resolution=json.loads((run/'PACKAGE-RESOLUTION.json').read_text());assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==ri['packages/design-system/src/primitives.tsx'] and '/dynamic-tabs-034-prototype-' in resolution['resolved']
 history.append({'run':name,'inputCount':134,'stats':stats,'localPrimitiveSha256':resolution['localSharedSourceSha256'],'qualification':'Original failure and first-unreached assertion limits retained' if failed else 'Local12case pass; no real AT/device/auth qualification'})
integration=json.loads((OUT/'INTEGRATION.json').read_text());assert len(integration['files'])==5 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];basis=json.loads((OUT/'SOURCE-BASIS.json').read_text());assert len(reads)==7 and len(source['unitAspects'])==4
assert all(sha(ROOT/r['path'])==r['sha256'] for r in basis['sourceRegisters']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
repair=json.loads((OUT/'role-repair/REPAIR-RESULT.json').read_text());assert repair['status']=='PASS_NARROW_SOURCE_REPAIR' and repair['unaffectedJourneys']==11
assert all(sha(OUT/'role-repair'/r['path'])==r['sha256'] for r in repair['outputs'])
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';sourceInput=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/sourceInput['path']==catalog and sha(catalog)==sourceInput['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
initial=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());continuity=json.loads((OUT/'PRE-CANONICAL-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
for r in continuity['records']:
 assert next(i['sha256'] for i in initial['records'] if i['path']==r['path'])==r['beforeSha256'];assert hashlib.sha256((ROOT/r['path']).read_bytes()[:r['beforeBytes']]).hexdigest()==r['beforeSha256']
selected={ROOT/p for p in base if not p.startswith('frontend/')};selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-033.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records:assert sha(p)==base[rel],rel
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in reads);selected.update(ROOT/r['path'] for r in basis['sourceRegisters'])
disposition=None
if (OUT/'B033-DISPOSITION.json').exists():
 disposition=json.loads((OUT/'B033-DISPOSITION.json').read_text())
 for key in ['report','manifest']:
  p=ROOT/disposition[key+'Path'];assert sha(p)==disposition[key+'Sha256'];selected.add(p)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future=[OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']]
preflight=selected|set(future)|{p for p,_ in builtSources};assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in preflight)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':sourceInput,'selectedAtDeclaredPath':True,'frontendInputs':134,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in preflight),'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-034-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs033':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ034 — Dynamic tabs and player-journey correction, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nCanonical {FINAL.name} all6 checks PASS:66unit228browser/no input drift, ended {result['commands'][-1]['end']}.134inputs5deltas3modified2new,16artifacts/150identities; {sum(r['sameAs033'] for r in artifactRows)} artifacts byte-equal to033. No new install/audit.\n"
if disposition:common+=f"\nSealed B033 verified: {disposition['reportPath']} SHA256 {disposition['reportSha256']}, manifest {disposition['manifestSha256']}, {disposition['verifiedFiles']} entries; {disposition['disposition']}. Source finding locally repaired here and independently awaiting retest; report is not rewritten.\n"
else:common+='\nB033 sealed report pending at capture; provisional player-expiry P2 independently confirmed and locally repaired, not independently closed. B034 pending.\n'
details={'':'Parent:134inputs5deltas16artifacts/150identities;66unit228browser. Source player-flow repair and new shared Tabs scope await independent review.','U0.01':'One PLAYER steps[3] source repair,11journeys/allotherplayerfields unchanged.033matrix/roster/coverage unchanged; use corrected034 authored/generated files for future work. No exhaustive-role or whole-source-unit acceptance.','U0.02':'Shared Tabs reconciles removed/empty items, honest keyed empty copy, local focus recovery and modified-key handling.21primitives unchanged; full caller identity/auth/AT/device/locale gatesOPEN.','U0.03':'134inputs3modified2new16artifacts; exact local package resolution throughout; canonical no drift. No dependency/backend/rootCI changes; catalog original path verified.','U0.04':'134-input baseline1PASS11fail,first patch11PASS1fail,refined12PASS; canonical66unit228browser. First-assertion limitations and traces preserved; threewidth/keyboards/axe local only. No new software test for source-only player repair.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ034 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'intermediateContinuity':'PRE-CANONICAL-CONTINUITY.json','initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Dynamic Tabs and source repair\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews034 shared Tabs and narrowly corrected PLAYER journey. Preserve033 frozen and all source/permission/integration gaps. Continue new source-ready U0 work, including upload completion/scan-state patterns and unrepresented role branches, outside fixed packets. Future journey generation must use corrected034 role-repair author/data with unchanged033 matrix/roster/gaps. No idle broad retests; stable4870 untouched.\n')
identity={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);identity[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
identity['commit']=identity['head']['stdout'].strip() if identity['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-034','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'targetedHistory':history,'B033':'SEALED_FINDING_VERIFIED_LOCAL_REPAIR_RETEST_PENDING' if disposition else 'PROVISIONAL_FINDING_CONFIRMED_SEALED_REPORT_PENDING','B034':'PENDING','tabsSourceContexts':7,'boundedTabsAspects':4,'playerRepairContexts':3,'stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-034','createdAt':now,'type':'FIX_RETEST','baseImplementation':'S2A-REQ-033','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Shared dynamic Tabs repair plus narrow source PLAYER submitted/expiry correction;12newcases66unit228browser;10records','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-034.md',f'''# S2A-REQ-034 — dynamic Tabs and player-journey source repair

S2A to S2B,{now}. FIX_RETEST/new bounded U0.02 shared component repair and U0.01 PLAYER source correction. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files.134inputs5deltas3modified2new,16artifacts/150identities. Source2.1.0/adopted1.0.1. Actual checkout C:/Users/Kidus/Documents/ChatGPT/Lapay; HEAD/branch raw commands in GIT-IDENTITY; safe immutable file/hash identity.

Tabs removal/initial-empty selection, no resurrection, focus recovery, empty localized status and modified keys. Caller owns allowed items/identity; still-permitted hidden panels retain drafts.21primitives, no newdependency/API/permission/financial/upload behavior. FIELD-CONTRACT and four bounded aspects/seven exact source contexts; local SC01/partial AC01/03–05, no full AT/device/runtime/U0 acceptance.

Targeted190251Z1PASS11true fails,190504Z11PASS1empty-return focus fail,190600Z12PASS;134inputs each/localresolution/hash/raw/traces. Later assertions not reached in first-failing cases remain qualified. Five integrated files exact except4994→4320. Canonical190800Z all6PASS66unit228browser/no drift. Original catalog/path preflight/owned prior-dist backup. Three final targeted images visually inspected. No freshinstall/audit; no newsoftwaretests for prose.

role-repair corrects only UIJ-033-PLAYER-01 steps[3] across executed author/authored/generated artifacts: accepted submission stops payment-window expiry; pre-submit expiry/late-paid support and lost submit race separate; session EOL separate authority.11otherjourneys/allotherplayerfields equal;three exact prior contexts;first source repairPASS.033 remains frozen and representative-only. B033 sealed status is in CHECKPOINT-IDENTITY/B033-DISPOSITION if present; local repair awaits independent closure. Use corrected034 role files in subsequent generation with unchanged033matrix/roster/coverage.

All10 exact033prefixes plus initial/actual progress/final matching appends. B031/B032 scoped lead dispositions and all timeout/selector/guard/print/privacy/legacy967195124/82814720861/SEM004attribution histories remain. All Auth/Files/report/canonical/digest/page/support/audit/assignment/clipboard/staff/telemetry/AT/device/locale/provider/runtime/U0 gatesOPEN.

Please validate actual shared behavior/compatibility and independent source finding repair, exact failed/passing/raw/software/source identities and ten-record continuity. B owns review files; A continues independent source-ready U0 work outside frozen packet. Defaults released after canonical;4870 untouched. No inferred review/stage acceptance.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-034','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':134,'frontendDelta':5,'builtArtifacts':16,'unchangedArtifacts':sum(r['sameAs033'] for r in artifactRows),'B033sealed':bool(disposition)}))
