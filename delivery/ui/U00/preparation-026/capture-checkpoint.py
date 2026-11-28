"""Freeze focused consent repair only after full checks and exact B024 report verification."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-026';BASE=REQ.parent/'S2A-REQ-025';BASE_SHA='2ecb486f0441e757949b9dfc3ec9cb8527749086df94ff1f9be60f444c07cdfc';FINAL=OUT/'20260909T084126Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==281 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and result['changedInputs']==[] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '155 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==119 and all(sha(FRONT/p)==h for p,h in inputs.items()) and sha(FINAL/'INPUT-MANIFEST.json')==result['inputManifestSha256']
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==2 and sum(r['beforeSha256'] is None for r in delta)==1
work=FRONT/'.verification/preparation-026-20260909T084126Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
history=[]
for mode,stamp in [('baseline','20260909T083819Z'),('fixed','20260909T084014Z')]:
 run=OUT/f'{mode}-{stamp}';r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 ri=json.loads((run/'INPUT-MANIFEST.json').read_text());assert len(ri)==119 and all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['unexpected']==(9 if mode=='baseline' else 0) and stats['expected']==(0 if mode=='baseline' else 9) and stats['skipped']==0
 s=json.loads((run/'SOURCE-INPUT.json').read_text());assert sha(run/s['archivePath'])==s['sha256'];assert [c['exitCode'] for c in r['commands']]==([0,0,1] if mode=='baseline' else [0,0,0])
 history.append({'run':run.name,'exits':[c['exitCode'] for c in r['commands']],'stats':stats})
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];assert len(reads)==92 and len(source['unitAspects'])==20
assert all(sha(ROOT/r['path'])==r['sha256'] for r in source['registerInputs']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
d=json.loads((OUT/'B024-DISPOSITION.json').read_text());assert sha(ROOT/d['reportPath'])==d['reportSha256'] and sha(ROOT/d['manifestPath'])==d['manifestSha256']
bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==d['verifiedFiles'] and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';s=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/s['path']==catalog and sha(catalog)==s['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
selected=set(records+[catalog,mp,BASE.parent/'S2A-REQ-025.md',ROOT/d['reportPath'],ROOT/d['manifestPath'],ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in source['registerInputs']);selected.update(ROOT/r['path'] for r in reads)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
selected.update([U0/'preparation-025/FACT-LEDGER.json',U0/'preparation-025/CURRENT-REPRESENTATION.json',U0/'preparation-025/NAVIGATION-DISCREPANCY.json',U0/'preparation-025/REVIEW-LEDGER.md'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
for p in selected:assert len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260,('Transport path too long before mutation',str(p))
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':s,'selectedAtDeclaredPath':True,'exactCatalogInFinalPacket':True,'frontendInputs':119,'selectedPathsBeforeMetadata':len(selected),'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected),'qualification':'Exact declared catalog and current input selection plus transport path lengths checked before dist/record/snapshot mutation. No new packet-only install claimed.'})
backup=FRONT/'.verification/preparation-026-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists()
 dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs025':base.get(rel)==sha(target)})
assert len(built)==16
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ026 — current-copy consent repair, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+f"\nB024 report SHA256 {d['reportSha256']}, manifest {d['manifestSha256']}, {d['verifiedFiles']} verified files. Finding repaired pending independent026 retest.\n"
details={'':'Parent: B024 consent finding repaired in119inputs2deltas;66unit155browser, pendingB026closure.','U0.01':'025636facts113/208units95unnamed interpretation review remains separate/pending;92repair-context units20bounded aspects, no new semantic facts or whole-unit acceptance.','U0.02':'Actual displayed action/regime/confirm/audit wording now joins reviewed context; draft preservation and equal/unrelated-copy behavior retained; same21shared interactive primitives.','U0.03':'119inputs2deltas16artifacts; four bundles pass. Exact source catalog embedded; no dependency/backend/rootCI change.','U0.04':'9new regressions: baseline9true consent failures then9fixedPASS; full155browser66unitPASS. B024 histories/qualifications and real evidence/auth/financial/AT/runtime gates remainOPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ026 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Current-copy consent repair\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently retests immutable026 consent repair and reviews025SaaSfacts separately. A continues027remainingcheckout source inventory while retaining every owner/source/implementation gate and the stable4870viewer. No024/025/026snapshot mutation or stage advancement.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-026','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'targetedHistory':history,'B024F01':'REPAIRED_PENDING_B026_RETEST','AAdditionalCopyCases':'CONFIRM_LABEL_AUDIT_NOTICE_SAME_MECHANISM_REPAIRED','B025SourceReview':'PENDING','B026Retest':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-026','createdAt':now,'type':'FIX_RETEST','baseImplementation':'S2A-REQ-025','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'B024current-copy consent repair plus confirmation-label/audit cases;9regressions66unit155browser;92source contexts20bounded aspects; ten record appends','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-026.md',f'''# S2A-REQ-026 — current-copy consent repair

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files.119frontendinputs2deltas1modified1new,16artifacts. Base025{BASE_SHA}, actualgitexit{git.returncode}/commit{identity['commit']}. Source2.1.0/adopted1.0.1;U0andchildrenNOT_GRANTED.

Retest B024-F01P2: five action titles and dual/single regime titles now use the actual resolved displayed values in reviewedContextId. Same treatment for A-confirmed confirmation-label/audit-notice omissions. Current-copy changes/true default restoration clear consent/focusCancel/preserve drafts; equal/unused/outsidecopy preserves consent/editorfocus. No business/permission/financial/evidence/approval policy or visual/dependency change. Source92contexts20bounded aspects retains024 plus3consent/intent units;025636facts113/208units95unnamed/allimplementationOPEN remain separate.

Baseline083819Ztypes/boundaryPASSthen9true checkbox-consent failures at firstchangedwording, original119inputs/raw/traces preserved. Fixed084014Z9browser/types/boundaryPASS;18change/restore resets,18equalpack and9outside/unusedpreservations. Integratedsourceexact, test4998-to4320only. Canonical084126Z all6checks66unit155browserPASS/noinputdrift; catalog exactoriginalpath and allfinalinputs/built artifacts included. No newinstall/audit/actualAT or financialintegration claim.

B024finalreport{d['reportSha256']}/manifest{d['manifestSha256']} ({d['verifiedFiles']}verifiedfiles) and all10append-only records carry exactreview/failedproducer/reviewertest histories and qualifications. B024-F01 repaired pendingindependent026closure. B025SaaSfactreview remainsindependent. Defaultsreleased afterfinalrun;Acontinues027checkoutsource inventory. Userexact“all good” visualdirection andlead4870viewer unchanged; everyactualauth/Files/provider/money/locale/device/deployed andstagegate remainsOPEN.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-026','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built),'unchangedArtifacts':sum(r['sameAs025'] for r in artifactRows)}))
