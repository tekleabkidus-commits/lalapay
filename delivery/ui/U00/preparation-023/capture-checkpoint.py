"""Freeze focused title repair after all checks and B021 identity verification."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-023';BASE=REQ.parent/'S2A-REQ-022';BASE_SHA='f5862914b3d10d22f0fdd4f87f83dd14f98b1905003009ced0f87b74503b24fc';FINAL=OUT/'20260909T071821Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and result['changedInputs']==[] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '126 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==113 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==5 and sum(r['beforeSha256'] is None for r in delta)==1
work=FRONT/'.verification/preparation-023-20260909T071821Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
for run in [p for p in OUT.iterdir() if p.is_dir() and (p.name.startswith('baseline-') or p.name.startswith('fixed-'))]:
 r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 assert all(sha(run/'inputs/frontend'/p)==h for p,h in json.loads((run/'INPUT-MANIFEST.json').read_text()).items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 s=json.loads((run/'SOURCE-INPUT.json').read_text());assert sha(run/s['archivePath'])==s['sha256']
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];assert len(reads)==4 and len(source['unitAspects'])==3
assert all(sha(ROOT/r['path'])==r['sha256'] for r in source['registerInputs']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
d=json.loads((OUT/'B021-DISPOSITION.json').read_text());assert sha(ROOT/d['reportPath'])==d['reportSha256'] and sha(ROOT/d['manifestPath'])==d['manifestSha256']
bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==d['verifiedFiles'] and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';s=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/s['path']==catalog and sha(catalog)==s['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
packet=OUT/'package-20260909T072450Z';pr=json.loads((packet/'RESULTS.json').read_text());assert pr['status']=='PASS_SELF_CONTAINED_INPUT_PREFLIGHT' and pr['priorSnapshotFallback']=='NONE' and not pr['changedInputs']
assert sha(packet/'PACKAGE-INPUTS.json')==pr['packageInputsSha256'] and '66 passed' in (packet/'02-stdout.log').read_text()
packetInputs=json.loads((packet/'PACKAGE-INPUTS.json').read_text());assert packetInputs=={'frontend/'+p:h for p,h in inputs.items()}|{s['path']:s['sha256']}
for i,c in enumerate(pr['commands'],1):assert c['exitCode']==0 and sha(packet/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(packet/f'{i:02d}-stderr.log')==c['stderrSha256']
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
selected=set(records+[catalog,mp,BASE.parent/'S2A-REQ-022.md',ROOT/d['reportPath'],ROOT/d['manifestPath'],ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in source['registerInputs']);selected.update(ROOT/r['path'] for r in reads)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert catalog in selected
assert all(ROOT/p in selected and sha(ROOT/p)==h for p,h in packetInputs.items())
for p in selected:assert len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260,('Transport path too long before capture mutation',str(p))
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':s,'selectedAtDeclaredPath':True,'exactCatalogInFinalPacket':True,'selectedPathsBeforeMetadata':len(selected),'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected),'qualification':'Checks exact named catalog presence and path lengths before dist/record/snapshot mutation; B retest closure remains separate.'})
backup=FRONT/'.verification/preparation-023-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists()
 dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs022':base.get(rel)==sha(target)})
assert len(built)==16
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ023 — literal build-title and fixture repair, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+f"\nB021 final report SHA256 {d['reportSha256']}, manifest {d['manifestSha256']}, {d['verifiedFiles']} verified files. Disposition {d['disposition']}; both named findings await023independent retest.\n"
details={'':'Parent: two bounded repairs with final66unit126browser evidence; no stage advancement.','U0.01':'Same metadata source basis;542facts93/208units115unnamed from022 remain interpretation-only with original967/195 preserved.','U0.02':'Four callback repairs preserve literal titles; no interactive primitive or visual change.','U0.03':'113inputs5deltas16artifacts; exact legacy catalog explicitly embedded with manifest preflight.','U0.04':'36new build-hook regression cases; all existing126browser cases pass; no auth/financial/runtime gate closed.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes());prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Focused title/packaging repair\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB retests immutable023 F01/F02, then reviews independent022source facts. A proceeds with separate024source-defined on-behalf deposit examples. Preserve exact source/owner/evidence gates, all history and user-approved visual direction; leave lead4870viewer untouched. No U0 acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-023','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'B021F01':'REPAIRED_PENDING_B_RETEST','B021F02':'PACKAGED_PENDING_B_RETEST','B022SourceReview':'PENDING','B023Retest':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
assert any(r['path']==s['path'] and r['sha256']==s['sha256'] for r in entries)
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-023','createdAt':now,'type':'FIX_RETEST','baseImplementation':'S2A-REQ-022','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'B021F01four title callback fixes and36actual-config tests; F02exact named catalog packaged;66unit126browser and ten continuity appends','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-023.md',f'''# S2A-REQ-023 — title and fixture repair

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`;{len(entries)}files,113frontendinputs5deltas4modified1new,16artifacts. Retest B021F01P3 replacement-string tokens using four app-local callbacks and36actual-config cases; F02P3 exact legacy catalog now embedded at its declared path with SHA{s['sha256']} and preflight. Source2.1.0/adopted1.0.1; same3metadata aspects/4units, no new semantic or whole-unit acceptance.

First071646test-helper type failure preserved; corrected071707baseline24fail12pass after types/boundaries. Fixed07174236pass and exact5file integration. Final071821all6checks66unit126browserPASS,changedInputs[]. Exact source/inputs/raw and B021report{d['reportSha256']}/manifest{d['manifestSha256']} ({d['verifiedFiles']}files) pinned. Preserve original02129unitpass1ENOENT and separately supplemented30unit126browser/context; currentdefaults/runtime were separate from catalog bug. All10records append bothfindings/repairs/histories/scopeduserfeedback/gaps. B022103source facts pending independently. Defaults released; A continues024on-behalf preparation; U0NOT_GRANTED.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-023','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built),'unchangedArtifacts':sum(r['sameAs022'] for r in artifactRows)}))
