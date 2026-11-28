"""Freeze the large-list component with exact prototype and full-suite evidence and paired continuity."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-007'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding='utf-8')
if REQ.exists():raise SystemExit('Packet already exists')
runs=sorted(p for p in OUT.glob('20*') if p.is_dir());FINAL=runs[-1]
result=json.loads((FINAL/'RESULTS.json').read_text(encoding='utf-8'))
if result['status']!='PASS_SCOPED':raise SystemExit('Final complete suite did not pass')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
if any(sha(ROOT/'frontend'/p)!=h for p,h in inputs.items()):raise SystemExit('Live input differs from final test')
base=REQ.parent/'S2A-REQ-006';base_hashes={row['path']:row['sha256'] for row in json.loads((base/'SNAPSHOT-MANIFEST.json').read_text())['files']}
report=ROOT/'supervision/reviews/S2B/retest-006/S2B-UI-006.md';report_manifest=report.with_name('REPORT-MANIFEST.json')
if sha(report)!='e0b14e06617f05ac52e76b530693e332fbe197c371397cb72179a01bf9166c23':raise SystemExit('B closure changed')
semantic=ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md';erratum=ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md'
for run in runs:
 work=ROOT/'frontend/.verification'/f'preparation-007-{run.name}'/'frontend'
 for rel,h in json.loads((run/'INPUT-MANIFEST.json').read_text()).items():
  if sha(work/rel)!=h:raise SystemExit('Earlier input changed')
  target=run/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
built=[]
for p in (FINAL/'built').rglob('*'):
 if p.is_file():
  live=ROOT/'frontend/apps'/p.relative_to(FINAL/'built')
  if sha(live)!=sha(p):raise SystemExit('Current dist differs from final build')
  built.append(live)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
common=f'''

## REQ007 — large collection preparation, {now}

Shared VirtualizedTable is implemented with pinned @tanstack/react-virtual3.14.11/virtual-core3.17.9, variable row measurement, bounded mounted rows/overscan, stable row identities, focused-row retention, explicit replaced-window cleanup, absolute ARIA row positions and unknown totals. A25-row paged alternative and keyboard jump expose all supplied rows; mobile cards preserve the same cells/actions. Invalid jumps have associated inline error and linked summary. All component text is caller supplied; the English agent example uses keyed copy and actual2x keyed-text expansion. The local fixture computes one retained window of at most1,000rows from10,000synthetic records with explicit local filtering/window callbacks. It performs no IO, backend filter, authorization or financial calculation/action. Store-wide LRU, real query/sort/pagination DTOs and authenticated cache purges remain open.

Source aspects are bound to exact five frozen units in preparation-007/SOURCE-CONTRACT.json: SRC070-U0022, SRC071-U0016, SRC072-U0042, SRC077-U0028 and SRC079-U0017. Only the named presentation aspects are prepared; no whole-unit acceptance or original source-queue/ledger edit. Frontend10 form, keyboard, parity and expansion requirements also apply. Planning/Kit1.0.1 and source2.1.0 remain governing; no candidate adoption.

Verification: final{FINAL.name} runs types/boundaries/26units/fourbuilds/artifact checks/default45browser tests, all exit0 and unchanged input hashes. Seven new cases cover bounded DOM rows, first/last/shifted-window indices, focus retention/removal, keyboard jump and25-row paging, local filters, unknown total/no-match/loading/error/stale states, linked errors, resize in one session, native PageDown,44px targets,2xcopy, content parity, reduced motion and axe at390/800/1280. All earlier combobox/dangerous-dialog/default regressions pass. Independent prototype installation/build/unit/check runs and new-only browser results are separate from this final full-suite evidence. Actual install and npm audit report zero vulnerabilities at the recorded run time; no independent build/negative-boundary/manual AT/device/live integration run is claimed. Final screenshots and prototype mobile/desktop screenshots were inspected. Entire-element captures can show off-viewport fixed skip-link artifacts; the new tests verify it remains above the actual viewport, and viewport-only captures are included.

Retained failures: first prototype20260909T024839Z passed3newbrowser cases and failed3breakpoint cases due to real CSS layer-order regression affecting sidebar link contrast. Declaring the established token/reset/component layer order fixed it. Next prototype6/6 passed; after adding resize/native-scroll coverage, third7/7 passed. The third prototype RESULTS limitation still sayssix; its actual raw report containsseven. This is a stale descriptive count, not a missing test. First integrated run20260909T025501Z had42browser passes/3test failures: two audits compared different virtual row sets across breakpoints and one global locator matched newly repeated unavailable buttons. The audit now uses the same full25-row page at each width, while virtual rows receive separate tests; the older state assertion targets its own component. Before final verification, source review also added the invalid-row linked summary. All original logs, traces, source sets and corrections remain; no failed run is labeled passing. A failed exploratory relative-path read/copy and unmatched patch had no dependent source effect; final input hashes bind what was actually tested.

S2B-UI-005-F01 is CLOSED by independent S2B-UI-006, SHA256 `{sha(report)}`; manifest `{sha(report_manifest)}`. B ran38defaultbrowser and the original seven unchanged B probes, verified81source/artifact identities and actual CUA behavior; it did not rerun unchanged units/audit/negative/independence checks. Lead accepted this named closure. Prior003 F01/F02 and SUP-R002 attribution closure remain unchanged. Pair S2B-SEM-004 with erratum SHA256 `{sha(erratum)}` as agent semantic source/text review. All192 named interpretations retain their attached qualifications; all192implementation/integration gaps remain OPEN and distinct from124inventory gaps;171surface units,967queue and195reading-only discrepancy remain unchanged.

Design: new large-list presentation contract. Implementation: shared component/local example and tests built. Integration: no real data/service joins. Verification: A45browser/26units plus listed build/audit evidence; B007 review PENDING. Enablement: local contract fixtures only. Remaining source-ready work: source-defined dialog/state examples, all shipped legacy copy keys and further source reconciliation. Remaining integration/qualification gates: generated contracts, E0/rootCI, E2auth/MFA/Files, applicable E2/E3/E5financial joins, store/cache policy, numeric bundle policy, AT/device/PWA, deployed framing/retention. U0 acceptance NOT_GRANTED.
'''
details={'':'Parent U0 continues component/source preparation with no stage advancement.','U0.01':'Five exact-unit presentation aspects documented; the existing semantic ledger, inventories and source queues are unchanged.','U0.02':'VirtualizedTable is the twentieth counted primitive/composite export including AppFrame. New copy is keyed; full legacy localization and remaining source-defined dialogs/states are not complete.','U0.03':'One pinned workspace dependency and its core dependency added with clean prototype installs and audit. All four builds/artifacts and boundaries pass; no root CI/host/realm or numeric policy change.','U0.04':'Local measured rows/window identity/paging only; no transport, financial intent, event, query-store or authorization adapter added.'}
records=[]
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as file:file.write(common+'\nChild-specific disposition: '+detail+'\n')
  records.append(p)
with (U0/'U0.02/DESIGN-SYSTEM.md').open('a',encoding='utf-8') as file:file.write('\n\n## REQ007 large collection\n\nVirtualizedTable adds the twentieth counted export including AppFrame. Caller-owned contiguous retained windows, measured table/card rows, known/unknown totals, focused-row retention, paging and keyboard jump have local45browser/26unit plus build/audit evidence. See preparation-007/COMPONENT-CONTRACT.md and SOURCE-CONTRACT.json. Backend filtering/sorting/pagination/cache and AT/device qualification remain open. S2B-UI-005-F01 is independently closed at006;007 review is pending. Full legacy key migration and remaining dialog/state examples remain incomplete.\n')
write(OUT/'EXECUTION.md','# REQ007 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B reviews immutable REQ007 and reports bounded findings. A repairs confirmed findings in a successor while preparing source-defined financial dialog/state examples with authority-supplied fixture consequences and no client money arithmetic. Continue keyed-copy migration for shipped components and remaining semantic reconciliation. Preserve the192qualified fact interpretations/gaps, original queues and all integration/manual qualification gates. No source-candidate adoption or stage acceptance.\n')
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()},indent=2)+'\n')
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-007','createdAt':now,'base':'S2A-REQ-006','baseManifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B006ReportSha256':sha(report),'B007Review':'PENDING','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
sources=[ROOT/row['path'] for row in json.loads((OUT/'SOURCE-CONTRACT.json').read_text(encoding='utf-8'))['unitAspects']]
selected=set(records+built+sources+[U0/'U0.02/DESIGN-SYSTEM.md',report,report_manifest,semantic,erratum,Path(__file__).resolve()])
selected.update(ROOT/'frontend'/p for p in inputs)
selected.update(ROOT/'implementation-playbook-1.0.1/registers'/name for name in ['SOURCE-UNITS.csv','SOURCE-DOCUMENTS.csv'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.add(ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-007','createdAt':now,'type':'COMPONENT_REVIEW_REQUEST','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'Large-list component, keyed local window/filter fixture, seven new browser cases, dependency changes and exact failure/pass evidence; ten paired append records','baseImplementation':'S2A-REQ-006','snapshotRoot':'snapshot','files':entries,'stageAcceptance':'NOT_GRANTED'}
mp=REQ/'SNAPSHOT-MANIFEST.json';write(mp,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-007.md',f'''# S2A-REQ-007 — large collection preparation

S2A → S2B, {now}. [Immutable manifest](S2A-REQ-007/SNAPSHOT-MANIFEST.json) SHA256 `{sha(mp)}`, {len(entries)}files. Base006 is unchanged. There are{len(inputs)}current frontend inputs,{len(delta)}deltas and16final built artifacts; exact earlier tested inputs/raw logs/traces and all ten execution/handoff appends are included. Review preparation-007/COMPONENT-CONTRACT.md, SOURCE-CONTRACT.json and EXECUTION.md.

Review scope: measured virtual table/card rows and bounded DOM, absolute row count/index semantics with unknown totals, focused row persistence/removal, replaced-window measurement/element cleanup,25-row page alternative and native keyboard/jump navigation, local filtering/window callbacks without claimed backend integration, errors/loading/empty/stale rendering,44px/parity/2xcopy/axe and CSS layer-order preservation. All new example copy is keyed; tenant languages and old copy remain open. Dependency @tanstack/react-virtual3.14.11 pins virtual-core3.17.9; install/audit evidence is included.

Final{FINAL.name}: six commands pass,45browser/26units, fourbuilds/artifacts/boundaries/types and no changed inputs. New dependency audit0. Prototype3/3failure,6pass,7pass and integrated42pass/3fixture-assumption failures are retained honestly. The final parity audit compares the same25rendered rows at every width; it does not demand an identical variable-height virtual overscan window. A linked invalid-row error summary was added before final verification. See the execution record for the stale prototype descriptive count and setup-command errors. No manual AT/device or authenticated integration claim.

B006 independently closed S2B-UI-005-F01; earlier closures and SEM004+attribution erratum retained. All192factgaps and broader queues remain open/unchanged. Five exact source-unit aspects are described with remaining obligations; no full-unit closure. B007 review PENDING and U0 NOT_GRANTED. Keep this packet immutable and test a separate checkout. A continues source-defined dialog/state and localization preparation separately, with any integrated changes captured later.
''')
print(json.dumps({'request':'S2A-REQ-007','files':len(entries),'manifestSha256':sha(mp),'frontendInputs':len(inputs),'frontendDelta':len(delta),'finalRun':FINAL.name}))
