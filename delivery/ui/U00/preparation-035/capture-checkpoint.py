"""Freeze local funding attachment presentation after exact canonical evidence checks."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-035';BASE=REQ.parent/'S2A-REQ-034';BASE_SHA='a9bf53d6f412cb29482052ac25d15eb55e2814d629671e37b565516c0c1a3572';FINAL=OUT/'20260909T193621Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,s):p.write_text(s,encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']};assert len(base)==1227 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and not result['changedInputs'] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '242 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==140 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==8 and sum(r['beforeSha256'] is None for r in delta)==6
work=FRONT/'.verification/preparation-035-20260909T193621Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
history=[]
for name,passed,failed in [('prototype-20260909T193039Z',10,4),('prototype-20260909T193217Z',14,0)]:
 run=OUT/name;r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256'];ri=json.loads((run/'INPUT-MANIFEST.json').read_text());assert len(ri)==140 and all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['unexpected']==failed and stats['expected']==passed and stats['skipped']==0
 assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 resolution=json.loads((run/'PACKAGE-RESOLUTION.json').read_text());assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==ri['packages/design-system/src/primitives.tsx']==inputs['packages/design-system/src/primitives.tsx'] and '/funding-proof-035-prototype-' in resolution['resolved']
 history.append({'run':name,'inputCount':140,'stats':stats,'localPrimitiveSha256':resolution['localSharedSourceSha256'],'qualification':'Four first status-body selectors ambiguous against closed Drawer; later assertions unreached' if failed else 'Scoped selector repair only;14 local cases pass'})
integration=json.loads((OUT/'INTEGRATION.json').read_text());assert len(integration['files'])==8 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];basis=json.loads((OUT/'SOURCE-BASIS.json').read_text());assert len(reads)==20 and len(source['unitAspects'])==5
assert all(sha(ROOT/r['path'])==r['sha256'] for r in basis['sourceRegisters']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
qa=json.loads((OUT/'visual-qa/OBSERVATIONS.json').read_text());assert len(qa['observations'])==2 and not qa['errors'] and not qa['writes'] and all(r['skipTop']==-100 and r['skipBottom']==-52 and r['activeTag']=='BUTTON' and r['documentWidth']<=r['width'] for r in qa['observations'])
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';sourceInput=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/sourceInput['path']==catalog and sha(catalog)==sourceInput['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
initial=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());continuity=json.loads((OUT/'PRE-CANONICAL-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
for r in continuity['records']:
 assert next(i['sha256'] for i in initial['records'] if i['path']==r['path'])==r['beforeSha256'];assert hashlib.sha256((ROOT/r['path']).read_bytes()[:r['beforeBytes']]).hexdigest()==r['beforeSha256']
# Retain source/history and current corrected journey inputs without recursively copying034's runtime archive.
selected={ROOT/p for p in base if not p.startswith(('frontend/','delivery/ui/U00/preparation-034/'))}
selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-034.md'])
selected.update(U0/'preparation-034'/n for n in ['CHECKPOINT-IDENTITY.json','CAPTURE-NARRATIVE.md','FIELD-CONTRACT.md','SOURCE-CONTRACT.json','SOURCE-READS.json','20260909T190800Z/RESULTS.json','20260909T190800Z/INPUT-MANIFEST.json','20260909T190800Z/SOURCE-INPUT.json'])
selected.update(p for p in (U0/'preparation-034/role-repair').rglob('*') if p.is_file())
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records:assert sha(p)==base[rel],rel
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in reads);selected.update(ROOT/r['path'] for r in basis['sourceRegisters'])
dispositions=[]
for n in ['033','034']:
 if (OUT/f'B{n}-DISPOSITION.json').exists():
  d=json.loads((OUT/f'B{n}-DISPOSITION.json').read_text())
  for key in ['report','manifest']:
   p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
  dispositions.append(d)
assert any(d.get('finding')=='S2B-SRC-033-F01' for d in dispositions)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future=[OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']]
preflight=selected|set(future)|{p for p,_ in builtSources};assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in preflight)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':sourceInput,'selectedAtDeclaredPath':True,'frontendInputs':140,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in preflight),'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-035-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs034':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ035 — Local funding attachment presentation, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nCanonical {FINAL.name} all6 checks PASS:66unit242browser/no input drift, ended {result['commands'][-1]['end']}.140inputs8deltas2modified6new,16artifacts/156identities; {sum(r['sameAs034'] for r in artifactRows)} artifacts byte-equal to034. No new install/audit.\n"
for d in dispositions:common+=f"\nSealed review verified: {d['reportPath']} SHA256 {d['reportSha256']}, manifest {d['manifestSha256']}, {d['verifiedFiles']}entries; {d['disposition']}. Earlier provisional/capture-time status is unchanged history.\n"
has034=any('review-034' in d['reportPath'] for d in dispositions)
if not has034:common+='\nB034 seal pending at capture; sourceF01 local034repair and provisionalruntime update are not independent final closure. B035 pending.\n'
details={'':'Parent:140inputs8deltas16artifacts/156identities;66unit242browser. New local attachment scope awaits independent review; allchildren retain gates.','U0.01':'Five bounded attachment aspects20contexts, no semantic facts or complete role/field/action coverage.033sourcefinding/current034 corrected journey artifacts and explicit remaining gaps carried.','U0.02':'Existing21primitives reused in localProofExample; upload/scan/reuse conditions and informationalDrawer/currentcopy. Actualpreview/request submission disabled; attachment condition never grants authority.','U0.03':'140inputs2modified6new16artifacts; localpackage resolution verified, canonical no drift. No dependency/backend/rootCI change; originalpathcatalog selected.','U0.04':'First10PASS4selector failures→14PASS, allraw/inputs/traces; two390viewport observations verified. Canonical66unit242browser. No actual Files/Auth/scan/finance/AT/device/locale/runtime qualification.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ035 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'intermediateContinuity':'PRE-CANONICAL-CONTINUITY.json','initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Funding attachment local presentation\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews035 source-specific upload/scan/reuse presentation and exact local runtime/history. Preserve034 corrected player journey and033 matrix/roster gaps; no frozen rewrites or idle broad reruns. A continues independent source-ready U0 components/states and unrepresented role branches, retaining actual E2/Files/Auth/financial/AT/device/runtime gates. Stable4870 untouched.\n')
identity={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);identity[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
identity['commit']=identity['head']['stdout'].strip() if identity['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-035','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'targetedHistory':history,'B033':'SEALED_FINDING_VERIFIED_LOCAL034REPAIR','B034':'SEALED_DISPOSITION_INCLUDED' if has034 else 'PROVISIONAL_UPDATE_SEALED_REPORT_PENDING','B035':'PENDING','sourceContexts':20,'boundedAspects':5,'stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-035','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-034','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Local funding attachment condition presenter;14newcases66unit242browser;5aspects20contexts/10records','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-035.md',f'''# S2A-REQ-035 — local funding attachment presentation

S2A to S2B,{now}. REVIEW_REQUEST U0.02-SC01/partial AC01/03–05 plus allU0children records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files;140inputs8deltas2modified6new,16artifacts/156identities. Source2.1.0/adopted1.0.1; actual checkout/HEAD/branch commands in GIT-IDENTITY, immutable file/hash basis.

Review the local agent attachment-condition example: requiredmissing/optionalproofless, upload completion/persisteddigest prerequisite versus scan-gatedfinance/read, source-provided quarantine/used/blocked/reuse, exact localbindings/flags and currentcopy/context/print/escapedmetadata. All realFiles/preview/request submission remain disabled. Local Inspect is informational only; no permission/MFA/financial decision. Same21primitives/no newdependency/API. FIELD-CONTRACT and fiveaspects20full sourcecontexts preserve owner and actual integration gaps.

Targeted193039Z140inputs10PASS4closedDrawer duplicate-body selector failures beforelaterassertions;193217Z11scopedselector edits only/14PASS/no drift. Bothrunners/localsharedhash/raw/inputs/traces archived. Eightfilesexactexcept4993→4320. Canonical193621Zall6PASS66unit242browser/no drift. Firstthreeelementimages inspected; tall390skipoverlay qualified by two unmodified390viewport captures with activeInspectbutton/skiptop-100/bottom-52/nooverflow/errors/writes. Printmaskvisualonly; filename remains in authorized DOM/state. Newproofcopy doubled, sharedgenericexpansion inherited separately. No freshinstall/audit or actual AT/device/Files/runtime qualification.

SealedB033431/reportF01 verified; corrected034 PLAYER journey artifacts carried unchanged for futuregeneration. B034status is in CHECKPOINT-IDENTITY and sealeddisposition if available; preserve original227PASS/page-fixturetimeout exit1, narrowunchangedretry,reviewerShiftTabexpectation repair and pendingknowledge. All10 exact034prefixes plus035initial/actualprogress/finalpairs; original967195124/82814720861/SEM004 attribution, B031/B032 lead scoped history andallrealreport/Auth/Files/finance/provider/AT/device/runtime/U0 gatesOPEN.

Please independently validate source-specific distinctions without treating fixtureflags as authority, local actor/privacy/focus/layout behavior, exact failed/passing input/history and tenrecordcontinuity. B owns review; A continues independent source-ready work outside the frozen packet. Defaults released after canonical;4870 untouched. No stage advancement or inferred acceptance.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-035','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':140,'frontendDelta':8,'builtArtifacts':16,'unchangedArtifacts':sum(r['sameAs034'] for r in artifactRows),'B034sealed':has034}))
