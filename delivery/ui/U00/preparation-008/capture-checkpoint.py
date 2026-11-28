"""Freeze the two named collection repairs and all five continuity pairs once."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-008';FINAL=OUT/'20260909T032520Z';GEOMETRY=OUT/'geometry-20260909T032520Z-03'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding='utf-8')
if REQ.exists():raise SystemExit('Immutable packet exists')
if json.loads((FINAL/'RESULTS.json').read_text())['status']!='PASS_SCOPED':raise SystemExit('Final full suite not passed')
geometry=json.loads((GEOMETRY/'RESULTS.json').read_text())
if geometry['status']!='PASS_SCOPED' or geometry['observations']!=28 or geometry['consoleErrors']:raise SystemExit('Final geometry/console checks not passed')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
if any(sha(ROOT/'frontend'/p)!=h for p,h in inputs.items()):raise SystemExit('Current source differs from final tested source')
base=REQ.parent/'S2A-REQ-007';base_hashes={row['path']:row['sha256'] for row in json.loads((base/'SNAPSHOT-MANIFEST.json').read_text())['files']}
report=ROOT/'supervision/reviews/S2B/review-007/S2B-UI-007.md';report_manifest=report.with_name('REPORT-MANIFEST.json')
if sha(report)!='cb842b64c57101f78ef0a70bb534d8237e2ea891e336e2e8bd150f7629d6e73f' or sha(report_manifest)!='0c8aed89b60c8ef1945e83506b19a878b595923777f72f642575830a7ef4d8a2':raise SystemExit('B report identity mismatch')
semantic=ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md';erratum=ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md'
for run in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=ROOT/'frontend/.verification'/f'preparation-008-{run.name}'/'frontend'
 for rel,h in json.loads((run/'INPUT-MANIFEST.json').read_text()).items():
  if sha(work/rel)!=h:raise SystemExit('Retained tested source changed')
  target=run/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
built=[]
for p in (FINAL/'built').rglob('*'):
 if p.is_file():
  live=ROOT/'frontend/apps'/p.relative_to(FINAL/'built')
  if sha(live)!=sha(p):raise SystemExit('Live artifact differs from final verified build')
  built.append(live)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
common=f'''

## REQ008 — collection focus and visible-jump repairs, {now}

S2B-UI-007 found two P2 defects on valid component inputs: F01 dropped focus to BODY when a retained-window reset removed a paged DOM row still present in the data; F02 focused an off-screen pinned row during successive mobile variable-height jumps. Frozen report SHA256 `{sha(report)}`, manifest `{sha(report_manifest)}`. B's45defaultbrowser/26unit/build/audit checks passed while its extra probes had4pass/2fail; both failed geometry diagnostics remain evidence. No complete internal-library race diagnosis is claimed.

F01 repair checks rendered page membership and restores only focus lost by row removal to the collection viewport; outside controls keep their focus. F02 retains its pending target until measured geometry is visible for two frames, retries public scrolling as needed and brings the row into outer page view before focus. New keyboard/pointer/wheel/outside-focus movement cancels pending navigation without preventing native behavior. Request-origin focus is recorded before asynchronous layout, and a bounded unsuccessful attempt reports caller-localized failure rather than false completion. Row-ref measurement runs after the React commit, ignoring disconnected nodes, to avoid adapter lifecycle warnings. See preparation-008/REPAIR-CONTRACT.md for precise behavior and limits. Dependencies and backend/financial/source contracts are unchanged.

Actual A verification: before20260909T031522Z has50browser passes/2expected failures on unchanged007component bytes. Intermediate031816Z passes52;032042Z passes53 after the newer outside-focus guard/test. The separate032042Zgeometry run passes28visible-focus observations but emits React development lifecycle warnings; its runner/results remain, and it is not console-clean evidence. Final032520Z after post-commit measurement passes types, boundaries,26units, fourbuilds/artifacts and53defaultbrowser cases, with unchanged tested inputs. Separate final geometry/console check records28numeric row/viewport/focus observations across original/taller windows,390/1280 and two trials each, all visible and fewer than40mounted rows, with zero console errors. Final mobile/desktop geometry screenshots were inspected. Raw command streams, exact earlier input sets, traces, results and script identities are retained. No new audit, negative-boundary, build-independence, actual AT/device or authenticated integration run is claimed; B retest is PENDING and both007findings remain OPEN until it closes them.

Strict geometry attempt032520Z and-02 each pass all28geometry observations but fail for one test-host favicon404. CONSOLE-DIAGNOSTIC.json identifies /favicon.ico. A middleware installed after Vite fallback did not handle it; final-03 installs and verifies the exact204icon response before the internal fallback, with no console-error filtering. Component/application bytes are unchanged across those three attempts. All strict raw streams/results remain. The older032042Zgeometry-only invocation has no separately captured complete raw console log; its emitted lifecycle warning is disclosed, not presented as console-clean evidence.

B007 also verified the five exact source-aspect identities and their bounded interpretations/remaining gaps as agent source/text review. This does not close whole units or implementation. Preserve prior003 and006named repairs and SUP-R002 closure. Pair S2B-SEM-004 with its attribution erratum SHA256 `{sha(erratum)}` as agent semantic source/text review; no human or qualified-owner review is asserted. All192named qualifications and all192implementation/integration gaps remain, distinct from124inventory gaps. The171remaining surface units,967queue and195reading-only discrepancy are unchanged.

Design/contract: rendered focus and observable jump completion. Implementation: narrow component/copy/test-harness repair. Integration: no real query/cache/authority adapter. Verification: A53browser/26units plus28supplemental observations; B008pending. Enablement: local fixtures only. Typed-confirmation/shared-copy work is an unexecuted009draft outside this packet. Remaining source-ready dialogs/states, shipped-copy keys and semantic reconciliation continue; E0/rootCI, E2auth/MFA/Files, applicable E2/E3/E5financial joins, generated contracts, cache/bundle policy, AT/device/PWA and hosted framing/retention gates stay open. Planning/Kit1.0.1 and source2.1.0 remain governing. U0 acceptance NOT_GRANTED.
'''
details={'':'U0 parent: two named collection defects repaired locally, independent retest pending; no stage advancement.','U0.01':'No inventory, source queue or192fact ledger edits. Five007source-aspect interpretations remain bounded agent review with implementation gaps.','U0.02':'Only collection focus/jump behavior and its local failure text changed; typed confirmation and shared-copy work remain separate009draft.','U0.03':'Fourbuilds/artifacts/boundaries pass with unchanged dependency lock and root CI; new harness stays outside app builds.','U0.04':'Local page/focus/jump lifecycle only. No query-store, financial intent, event, authorization or transport change.'}
records=[]
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as file:file.write(common+'\nChild-specific disposition: '+detail+'\n')
  records.append(p)
write(OUT/'EXECUTION.md','# REQ008 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B independently retests both S2B-UI-007 findings against immutable008, including actual focus and geometry plus outside-control preservation. A repairs further confirmed findings in a successor. Continue independent009typed-confirmation/shared-copy draft and then exact-source financial dialog/state examples and remaining semantic reconciliation. Preserve the192qualified fact interpretations/gaps, original queues and all integration/qualification gates. No source candidate adoption or stage acceptance.\n')
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()},indent=2)+'\n')
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-008','createdAt':now,'base':'S2A-REQ-007','baseManifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'geometryResultsSha256':sha(GEOMETRY/'RESULTS.json'),'B007ReportSha256':sha(report),'B008Retest':'PENDING','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
sources=[ROOT/'implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend'/name for name in ['01-FRONTEND-ARCHITECTURE.md','10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md']]
selected=set(records+built+sources+[report,report_manifest,semantic,erratum,U0/'preparation-007/SOURCE-CONTRACT.json',Path(__file__).resolve()])
selected.update(ROOT/'frontend'/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and 'vite-cache' not in p.parts and 'console-diagnostic-cache' not in p.parts)
selected.add(ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-008','createdAt':now,'type':'REPAIR_REVIEW_REQUEST','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'S2B-UI-007-F01/F02 rendered-focus and visible-jump repairs, eight regressions, measured geometry/console evidence and ten paired appends','baseImplementation':'S2A-REQ-007','snapshotRoot':'snapshot','files':entries,'stageAcceptance':'NOT_GRANTED'}
mp=REQ/'SNAPSHOT-MANIFEST.json';write(mp,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-008.md',f'''# S2A-REQ-008 — collection focus and visible-jump repair

S2A → S2B, {now}. [Immutable manifest](S2A-REQ-008/SNAPSHOT-MANIFEST.json) SHA256 `{sha(mp)}`, {len(entries)}files. Base007 unchanged;{len(inputs)}current frontend inputs,{len(delta)}input deltas,16final artifacts, exact earlier input sets/raw streams/failure traces and ten paired record appends. No dependency, backend, root CI, source baseline or009draft change included.

Retest S2B-UI-007-F01 and F02. F01 considers rendered page membership and preserves outside focus. F02 waits for visible measured placement rather than node presence, supports successive variable-height jumps, cancels for newer native interaction/focus and reports bounded failure honestly. Ref measurement runs outside the React commit. Review the cancellation/cleanup paths, geometry criterion, optional localized failure text and existing caller compatibility. See preparation-008/REPAIR-CONTRACT.md and EXECUTION.md.

Before50pass/2expectedfail; intermediate52pass and53pass; final20260909T032520Z53browser/26units plus allsixcommandsPASS, changedInputs[]. A separate final28-observation geometry check passes across two trials each at390/1280 with numeric focus/row/viewport data and zero console errors. The earlier28-observation geometry-only run emitted lifecycle warnings and is preserved as such. Exact raw final streams/runner hashes and screenshots are included. No new audit, independence, manual AT/device or backend qualification claim. Both findings OPEN pending B008; U0 NOT_GRANTED.

All five execution/handoff pairs append the current status and bounded007source-aspect review. Original192fact decisions/qualifications/gaps,124inventory gaps and source queues remain unchanged, with SEM004 paired with its attribution erratum. Keep this packet immutable and retest in a fresh isolated checkout. A continues separate009typed-confirmation/shared-copy preparation and remaining source work without claiming stage acceptance.
''')
print(json.dumps({'request':'S2A-REQ-008','files':len(entries),'manifestSha256':sha(mp),'frontendInputs':len(inputs),'frontendDelta':len(delta)}))
