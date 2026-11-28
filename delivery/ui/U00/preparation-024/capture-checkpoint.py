"""Freeze tested on-behalf preparation; validate transport before record/dist mutations."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-024';BASE=REQ.parent/'S2A-REQ-023';BASE_SHA='26147104b5f0496cf73846239d0708bdb3dff21c98c71949bfe9be4b82e0d02c';FINAL=OUT/'20260909T080734Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and result['changedInputs']==[] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '146 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==118 and all(sha(FRONT/p)==h for p,h in inputs.items())
assert sha(FINAL/'INPUT-MANIFEST.json')==result['inputManifestSha256']
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==7 and sum(r['beforeSha256'] is None for r in delta)==5
work=FRONT/'.verification/preparation-024-20260909T080734Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
prototypeOutcomes=[]
for run in sorted(OUT.glob('prototype-*')):
 if not run.is_dir():continue
 r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 assert all(sha(run/'inputs/frontend'/p)==h for p,h in json.loads((run/'INPUT-MANIFEST.json').read_text()).items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 s=json.loads((run/'SOURCE-INPUT.json').read_text());assert sha(run/s['archivePath'])==s['sha256']
 prototypeOutcomes.append({'run':run.name,'exits':[c['exitCode'] for c in r['commands']]})
assert len(prototypeOutcomes)==3 and prototypeOutcomes[0]['exits']==[0,0,0,0,0,0,1] and all(r['exits']==[0]*7 for r in prototypeOutcomes[1:])
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];assert len(reads)==89 and len(source['unitAspects'])==17
assert all(sha(ROOT/r['path'])==r['sha256'] for r in source['registerInputs']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
dispositions=[]
for name,count in [('B022',351),('B023',1093)]:
 d=json.loads((OUT/f'{name}-DISPOSITION.json').read_text());assert sha(ROOT/d['reportPath'])==d['reportSha256'] and sha(ROOT/d['manifestPath'])==d['manifestSha256']
 bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==d['verifiedFiles']==count and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles);dispositions.append(d)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';s=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/s['path']==catalog and sha(catalog)==s['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
continuity=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
selected=set(records+[catalog,mp,BASE.parent/'S2A-REQ-023.md',ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
for d in dispositions:selected.update([ROOT/d['reportPath'],ROOT/d['manifestPath']])
selected.add(ROOT/'supervision/reviews/S2B/review-022/FACT-REVIEW.csv')
assert sha(ROOT/'supervision/reviews/S2B/review-022/FACT-REVIEW.csv')==dispositions[0]['factReviewSha256']
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in source['registerInputs']);selected.update(ROOT/r['path'] for r in reads)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert catalog in selected and all(FRONT/p in selected for p in inputs)
for p in selected:assert len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260,('Transport path too long before capture mutation',str(p))
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':s,'selectedAtDeclaredPath':True,'exactCatalogInFinalPacket':True,'selectedPathsBeforeMetadata':len(selected),'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected),'qualification':'Exact118frontend inputs and declared legacy catalog selected; path lengths checked before dist/record/snapshot mutation. No new separate packet-only install claimed.'})
backup=FRONT/'.verification/preparation-024-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists()
 dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs023':base.get(rel)==sha(target)})
assert len(built)==16
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ024 — source-defined on-behalf deposit examples, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
for d in dispositions:common+=f"\nIndependent report {d['reportPath']}, SHA256 {d['reportSha256']}; manifest {d['manifestSha256']}, {d['verifiedFiles']} verified entries. {d['disposition']}.\n"
details={'':'Parent: bounded on-behalf implementation,66unit146browser; B022 qualified interpretation acceptance and B023 two repairs closed, no stage advancement.','U0.01':'17bounded aspects/89source-context units;542facts93/208units115unnamed remain all implementationOPEN. Preserve439/81/127 history and967/195/124 distinctions; complete addendum inventory continues.','U0.02':'App-local on-behalf maker/checker/PNF examples and keyed current-copy behavior; same21 shared interactive primitives. Generated forms/states and real accessibility/localization joins remain incomplete.','U0.03':'118inputs7deltas16artifacts; four app boundaries pass, exact legacy catalog explicitly embedded. No dependency/backend/rootCI change.','U0.04':'20new browser cases; full146browser66unitPASS with exact prototype failure/refinement history. Supplied state/evidence/MFA/cap/approval guards only; full authenticated/financial/Files/runtime joins remain OPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ024 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# On-behalf preparation checkpoint\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews immutable024 source/implementation/tests/ten records, including evidence wording and complete checker scope. A continues independent025 source inventory reconciliation for SaaS administration and its addenda, preserving all unnamed units and owner joins. Do not modify024 evidence. Retain current visual direction and lead4870viewer. No U0 acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-024','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'prototypeOutcomes':prototypeOutcomes,'B022SourceReview':'PASS_SCOPED_QUALIFIED_INTERPRETATIONS_ONLY','B023Retest':'F01_F02_CLOSED','B024Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
assert any(r['path']==s['path'] and r['sha256']==s['sha256'] for r in entries)
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-024','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-023','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'App-local source-defined on-behalf deposit examples;17bounded aspects89source-context units;66unit146browser; ten continuity appends; B022 interpretations and B023 repairs separately qualified','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-024.md',f'''# S2A-REQ-024 — on-behalf deposit review examples

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,118 frontend inputs,7 changes (2modified/5new),16 artifacts. Base023 manifest {BASE_SHA}; actual git exit{git.returncode}, commit {identity['commit']}. Source2.1.0/adopted1.0.1. U0/U0.01–04 remain NOT_GRANTED.

Review app-local exact/custom confirmation and single-approver PNF, supplied unavailable-agent context, evidence/amount/cap/MFA/permission guards, complete sealed maker/checker views, consent/focus/copy behavior and semantic-only notices. SOURCE-CONTRACT has17 bounded aspects; SOURCE-READS89 exact units. No generated API, real evidence/auth/approval/audit/provider/financial operation. FIELD-CONTRACT and CAPTURE-NARRATIVE define the complete scope, histories and gaps, including frontend encouragement versus domain/API required evidence and incomplete checker rejection remaining open.

Prototype075833Z16pass3test-selector failures; corrected080112Z19pass; refined080535Z20pass/all7checks66units. Six integrated files identical and seventh4997-to4320 only. Canonical080734Z all6 checks PASS,66unit146browser, no input drift; exact inputs/streams/builds/screenshots and catalog packaged. Three width checks cover custom-upward only; final390/1280 action-scroll screenshots visually inspected. No new canonical install/audit, real AT/device or full financial/integration acceptance.

All ten records preserve prefix history and append B022351-entry qualified103-interpretation pass/lead scoped acceptance, B0231093-entry independent F01/F02 closure, current implementation/tests/gaps and exact user feedback “all good”. Cumulative542facts93/208units115unnamed, every implementationOPEN, zero whole-unit acceptance; preserve439/81/127 and967/195/124 distinctions. Stable4870viewer untouched. Review only this immutable request; B owns its report and isolated tests. Default ports released after08:13:26Z. A continues independent025 source inventory outside024 fixed evidence.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-024','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built),'unchangedArtifacts':sum(r['sameAs023'] for r in artifactRows)}))
