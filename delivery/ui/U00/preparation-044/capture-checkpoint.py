"""Capture current044 evidence without recursively repackaging historical checkpoints."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-044';BASE=REQ.parent/'S2A-REQ-043'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='3e85afd08acf8ec6ff9265bd3c090fe7b7e9e41d6c816d8344c16daf1c0d2b07'
run=OUT/'20260910T153730Z';result=read(run/'RESULTS.json');inputs=read(run/'INPUT-MANIFEST.json');integration=read(OUT/'INTEGRATION.json')
assert result['status']=='PASS_SCOPED' and len(result['commands'])==6 and not result['changedInputs'] and len(inputs)==148
assert all(sha(ROOT/'frontend'/p)==h==sha(run/'inputs/frontend'/p) for p,h in inputs.items())
assert len(integration['artifacts'])==16 and all(sha(ROOT/r['path'])==r['sha256'] for r in integration['artifacts'])
for i,r in enumerate(result['commands'],1):
 assert r['exitCode']==0 and sha(run/r['stdout'])==r['stdoutSha256'] and sha(run/r['stderr'])==r['stderrSha256']
assert '79 passed' in (run/'03-stdout.log').read_text() and '17 passed' in (run/'06-stdout.log').read_text()
assert sha(ROOT/'frontend/packages/design-system/src/primitives.tsx')=='4be8a3fb9e880695a0bdbc69c351cdea5bf518ed65c598a176c74c9aa8974bf3'
records=read(OUT/'REDIRECTION-CONTINUITY.json')['records'];assert len(records)==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in records)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'
assert sha(catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
selected={ROOT/'frontend'/p for p in inputs}|{ROOT/r['path'] for r in integration['artifacts']}|{ROOT/r['path'] for r in records}|{U0/'U0-EXIT-ASSESSMENT.md',catalog}
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
# Exact current requirement/source inputs, plus small immutable references to prior evidence.
for r in read(OUT/'SOURCE-INPUTS.json')['files']:
 if r['path'].startswith('implementation-'):
  assert sha(ROOT/r['path'])==r['sha256'];selected.add(ROOT/r['path'])
for r in read(OUT/'ASSESSMENT-INPUTS.json')['files']:
 p=ROOT/r['path']
 if not r['path'].startswith('frontend/') and 'preparation-' not in r['path'] and p!=U0/'U0-EXIT-ASSESSMENT.md':
  assert sha(p)==r['sha256'];selected.add(p)
for row in read(OUT/'DOWNSTREAM-OWNERS.json')['screens']:
 selected.add(ROOT/row['inventoryPath'])
 for r in row['derivedOwningTasks']:
  assert sha(ROOT/r['taskPath'])==r['taskSha256'];selected.add(ROOT/r['taskPath'])
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 selected.add(ROOT/'implementation-playbook-1.0.1/ui/U00'/scope/'README.md')
for name in ['08-FRONTEND-STATE-MANAGEMENT.md','09-FRONTEND-SECURITY.md','10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md']:
 p=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/frontend'/name
 assert p.exists();selected.add(p)
references=[]
for n in ['041','042','043']:
 p=REQ.parent/f'S2A-REQ-{n}'/'SNAPSHOT-MANIFEST.json';selected.add(p);references.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'reuse':'Previously verified immutable checkpoint. Historical snapshot bytes are not recopied into044.'})
for n in ['041','042','043']:
 d=read(OUT/f'B{n}-DISPOSITION.json')
 for k,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:
  p=ROOT/d[k];assert sha(p)==d[h];selected.add(p);references.append({'path':d[k],'sha256':d[h],'reuse':f'Full report read and {d["verifiedFiles"]} entries verified earlier in044; no repeated historical chain run.'})
d=read(OUT/'ASSESSMENT-REVIEW-DISPOSITION.json')
for k,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:
 p=ROOT/d[k];assert sha(p)==d[h];selected.add(p)
selected.add(ROOT/'supervision/dispatches/U0-foundation-exit-consolidation.md')
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json','HISTORICAL-REFERENCES.json']}
paths=selected|future
def archive(p):
 rel=p.relative_to(ROOT).as_posix()
 # Keep runnable code and required catalog in their original paths. All other entries
 # have explicit short archivePath mappings to avoid Windows path-length failures.
 return rel if rel.startswith('frontend/') or p==catalog else 'e/'+hashlib.sha256(rel.encode()).hexdigest()[:24]+p.suffix
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/archive(p)))<260 for p in paths)
assert len({archive(p) for p in paths})==len(paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/archive(p))) for p in paths),'catalogOriginalPath':catalog.relative_to(ROOT).as_posix(),'softwareInputs':148,'artifacts':16,'archivePathsExplicit':True,'beforeFinalRecordAndSnapshotMutation':True,'integrationPreviouslyVerified':'INTEGRATION.json; prior dist retained within checked workspace backup'})
save(OUT/'HISTORICAL-REFERENCES.json',{'scope':'Reuse previous verified seals without recursive historical copying. Use those immutable snapshots for prior raw failures/source evidence. Current044 exact probe inputs, raw failures and final outputs are included here.','references':references})
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
common=f'''\n\n## REQ044 — U0 exit assessment and composed lifecycle package, {now}

Lead consolidation replaces the automatic domain-overlay sequence. The saved deposit plan/read evidence (150 new +632 inherited contexts) remains unimplemented; no all-checkout overlay or new source-unit acceptance exists. U0-EXIT-ASSESSMENT maps16 deliverables/20ACs/3parent gates/6exit items, now explicitly ten named U0 screens separately from172 downstream concepts. All172 inherited task joins are indexed; ten remain unmapped, all mappings still provisional. C01/C02 incorporation is pending B inspection; C03 both fail-closed obsolete Backoffice/Checkout markers remain plannedP2.

P1 integrates eight source/test files (six new/two modified),148 inputs/16 artifacts;13 artifacts and all shared primitive bytes unchanged041. App-owned cache/draft/intent/statement/realtime composition demonstrates edited/new intent, current submit versions, exact unchanged retry/MFA request, distinct processing/conflict/refetch/reconfirmation, local draft discard, explicit synthetic rejection/finality, two-view immutable resource, pinned revisions, authority/render/pending/late-result purge. Debounced polite summaries, announced refresh and alert/linked submit-error summary are wired and checked. No actual auth, request or financial effect.

Final isolated20260910T153730Z: types/boundaries/79unit/fourbuilds/artifacts/17affectedbrowser PASS; no drift, end15:38:20.099283UTC. New12 lifecycle cases plus five original agent/galleries, three widths/expandedcopy/reducedmotion/keyboard/targets/axe, empty recorded writes/errors/storage. Three expanded images viewed. All promoted bytes equal tested inputs/builds. No full254 rerun, no fresh install/scan/actual AT/device/locale/deployed proof. Temporary4310–13/4320 and4991 test servers released;4870 untouched/unprobed.

Failures preserved: initial unit probe TS2322 revision number-to-string type error (units not run), fixed targeted34unit pass; first9 then expanded12 browser passes. Code inspection corrected invalid/empty ready promotion and added unit assertions. Assessment owner-index path formatter U2 instead of U02 failed before assessment/index mutation, then corrected exact paths. Exploratory guessed filenames/Windows wildcard errors and node color warnings remain qualified. These are not clean-first-attempt claims.

B041 report48ae0e880a904ac1874089bcda6faf97e4d080b1f7f89a3b0e19c52e224056b5/manifest1bc796d83b77b3df425154f68b99b4b37611400121e9c7fb8d0092d76c4437e5,2666 entries; B042 report684b2b16add9af140227861c6c96c75af1c1401b143944e49511c6662a3cac54/manifeste11f1d078233e33e66494f8a5faf72579e5f1e88f7344690372e6bcc07c9e37a,2274; B043 reportb74e15ee71ea73a1f3fe95c6ea65e7fbef692d37543ba7dc216dd9009884d373/manifest79bc4cdd19ba629c7721a5b193bac342d332630342ba5c7860c06b2065318ed5,2383. All fully read, independently seal-verified and lead scoped dispositions read in044; earlier pending-at-capture chronology unchanged. B041 original253pass/one unchanged Backoffice screenshot timeout across unobserved gap, separate zero-selected retry then corrected1pass, unresolved cause, native full-page anomaly, missing native write instrumentation and verifier-label correction remain explicit. Not an uninterrupted full B pass. B042/043 are source-only, no software evidence added.

B assessment challenge80fc4d277c47c8763e7d25805035178f92d7470c7b588f137e5961f3edbf8ed6/manifest7cb7937ae77dc2c1dac6f81629c42129d2bb94b34f44d9c53abfa0cdb5d1279f fully read/46 verified; lead scoped planning disposition read. Lead wrong initial manifest filename then corrected46 verification is preserved as lead path error. No C01/C02 closure from acknowledgment.

Allten043 prefixes plus044initial/redirection/final are retained. Source2.1.0/adopted1.0.1; source3 and rejected demo excluded. Original172/941/329/124 and967/exact195 versus828/147/208/61 distinctions remain; zero whole units or U0 substages accepted. Historical failures/print/PLAYER/SEM004 agent-attribution erratum/legacy124 qualifications reused via prior seals. Actual Auth/DTO/Files/permissions/audit/policy/source/provider/financial/AT/device/locale/deployed/runtime gates remain OPEN. Route-surviving ownership, query/focus/TTL/reference/feature adapters and real release evidence are still missing. No backend/CI/rootlock/global-register edits. P2 is next cohesive work after independent044 review/confirmed repairs.
'''
details={'':'Parent: assessment complete as a planning artifact; P1 locally implemented and verified, U0 OPEN.','U0.01':'Ten named U0 screens separated from172 concepts; ten inherited unmapped joins explicit, P4 source/task semantics remain.','U0.02':'Same21 shared interactive primitives, primitive hash unchanged; local lifecycle copy/error/announcement wiring, actual AT and full matrix OPEN.','U0.03':'148 inputs/16 artifacts,13 artifacts same041. Four builds valid; both current independence marker repairs remain P2, not run/claimed here.','U0.04':'Composed owner/resources/drafts/intents/statements/realtime and rendered purge implemented;79unit/17affectedbrowser. Actual query/auth/session/Files and route retention remain OPEN.'}
prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();prior=(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes();assert before.startswith(prior) and '## REQ044 — U0 exit assessment and composed lifecycle package'.encode('utf-8') not in before
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'base043Bytes':len(prior),'base043Sha256':hashlib.sha256(prior).hexdigest(),'continuity':'DRAFT-CONTINUITY.json then REDIRECTION-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# U0 assessment and lifecycle implementation\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB reviews immutable044 implementation and changed assessment/C01/C02. Confirmed repairs first. Then cohesiveP2: four-shell state/authority conformance and both stale independence mutation probes with actual delta guards. Retained old assets do not prove real old-session completion. All stages and real-owner qualifications remain OPEN; do not restart automatic domain-overlay checkpoints.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-044','createdAt':now,'inputs':148,'artifacts':16,'changedSourceFiles':8,'newSourceFiles':6,'same041Artifacts':13,'unitTests':79,'affectedBrowserTests':17,'finalRun':run.name,'assessmentSha256':sha(U0/'U0-EXIT-ASSESSMENT.md'),'B041to043':'FULL_READ_SEALS_VERIFIED_LEAD_SCOPED_DISPOSITIONS_READ','assessmentReview':'46_SEAL_VERIFIED_C01_C02_INCORPORATED_PENDING_REVIEW_C03_P2','stageAcceptance':'NOT_GRANTED'})
selected.update(future)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT).as_posix();target=REQ/'snapshot'/archive(p);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
 entries.append({'path':rel,'archivePath':archive(p),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-044','createdAt':now,'type':'REVIEW_REQUEST','snapshotRoot':'snapshot','archiveConvention':'Resolve each entry by archivePath, not path. Runnable frontend and original error catalog retain original paths; other current evidence uses explicit short aliases. Historical snapshots are referenced, not recopied.','commit':git['commit'],'files':entries,'stageAcceptance':'NOT_GRANTED'})
request=f'''# S2A-REQ-044 — U0 exit assessment and composed lifecycle package

S2A to S2B, {now}. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)} entries. **Resolve each entry with archivePath.** Current runnable148 frontend inputs/16 artifacts and required original error-catalog path are preserved; other current evidence has short explicit aliases. Prior041–043 snapshots/seals are referenced in HISTORICAL-REFERENCES, not recursively recopied. Check current044 exact probes/raw failures/final builds and allten records; no historical-chain rerun requested merely for assessment.

P1 implements app-owned resource/draft/intent/statement/realtime lifecycle, authority and late-result purge, unchanged retry/MFA/current submit versions, edit/conflict/reconfirmation/outcomes, pinned revisions, offline/refetch without replay and accessible feedback. Final types/bounds/79units/fourbuilds/artifacts/17affectedbrowser passed; all promoted bytes equal tested inputs/builds. Eight source/test changes, six new/two modified,13/16 artifacts same041, shared primitives unchanged. See LIFECYCLE-CONTRACT, INTEGRATION, EXECUTION and exact raw run20260910T153730Z. All first failures and targeted precursors retained.

Assessment maps16D/20AC/3gates/6exit items; C01 ten exact U0 names and172 separate downstream concepts (ten inherited joins missing), C02 specific local announcements/errors, C03 both obsolete independence markers retainedP2. B041–043 and lead scoped acceptance plus46-entry assessment challenge/lead direction carried once in substantive records, with original pending chronology and all qualifications. Please independently inspect/retest changed P1, changed assessment and C01/C02; do not treat local fixture proof as real Auth/Files/financial/AT/device/deployed or U0 acceptance. P2 is next cohesive work after confirmed repairs.4870 untouched/unprobed.
'''
(REQ.parent/'S2A-REQ-044.md').write_text(request,encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['archivePath'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-044','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'inputs':148,'artifacts':16,'units':79,'affectedBrowser':17,'archivePathRequired':True}))
