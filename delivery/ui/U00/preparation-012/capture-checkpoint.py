"""Freeze bounded existing app copy work with exact evidence and ten additive records."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;FRONTEND=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-012';FINAL=OUT/'20260909T042727Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,text):p.write_text(text,encoding='utf-8')
if REQ.exists():raise SystemExit('Immutable012 already exists')
result=json.loads((FINAL/'RESULTS.json').read_text())
if result['status']!='PASS_SCOPED' or result['changedInputs']:raise SystemExit('Final verification not passing')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
if any(sha(FRONTEND/p)!=h for p,h in inputs.items()):raise SystemExit('Live source differs from tested source')
base=REQ.parent/'S2A-REQ-011';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='e97ead093f85e5daad046cc5bee937eb5d7910a21efd378b3b3a0026263330f1':raise SystemExit('011 manifest mismatch')
base_hashes={row['path']:row['sha256'] for row in json.loads(mp.read_text())['files']}
for rel,h in base_hashes.items():
 if sha(base/'snapshot'/rel)!=h:raise SystemExit('011 snapshot mismatch')
for run in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=FRONTEND/'.verification'/f'preparation-012-{run.name}'/'frontend'
 for rel,h in json.loads((run/'INPUT-MANIFEST.json').read_text()).items():
  if sha(work/rel)!=h:raise SystemExit('Retained tested tree identity changed')
  target=run/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
backup=FRONTEND/'.verification/preparation-012-previous-live-dist'
if backup.exists():raise SystemExit('Artifact backup already exists')
built=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 source=FINAL/'built'/app/'dist';live=FRONTEND/'apps'/app/'dist';saved=backup/app/'dist'
 if not live.resolve().is_relative_to((FRONTEND/'apps'/app).resolve()) or not saved.resolve().is_relative_to((FRONTEND/'.verification').resolve()):raise SystemExit('Move target outside intended frontend scope')
 saved.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(saved))
 shutil.copytree(source,live)
 for p in source.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(source)
   if sha(target)!=sha(p):raise SystemExit('Artifact identity mismatch')
   built.append(target)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
common=f'''

## REQ012 — stored notice copy repair, {now}

S2B-UI-011 requested one P2 repair, F01: the agent root stores already-translated refresh and local-confirmation result text, so an existing notice stays in the old wording after copyPack replacement. B's final report SHA256 is 86e862931b4db4bfb88d253036f4517ad241d99ca41e507344883ceacac276a8; manifest d8895d10aad8a2a954edc0883b7d9e02fa24a92fdc1d71e70e5085abc0e714b5, all 1,016 files verified by A. Final App locations are line13 state,17 refresh,19 render and28 confirmation; preliminary 12/16/18 reporting was corrected. B verified 806 request files/106 source-artifact identities, 74 submitted browser/26 unit tests and builds/checks, while nine independent cases had seven passes and two F01 failures. Actual CUA reproduced both. The other passing probes establish material-copy consent reset, harmless/equal-pack preservation, revision/state retention and ten equal old/new built states. Only the old/new comparison separately asserted empty console/page errors; no claim applies that assertion to the other eight probes.

The narrow repair stores null or one of the two existing semantic notice keys and translates the current identity during render. Current notices have no dynamic parameters. Copy replacement or default fallback updates existing visible text without replaying refresh/confirmation. No initial notice is invented; latest-notice precedence, dialog closure/focus, local draft/revision and pending intent remain. Only App.tsx and one new browser regression file differ from011. Catalogs, helpers, shared primitives, dependencies, collection, backend, root CI and source baseline are unchanged. This is a repair within the previously reviewed SRC070-U0020 copy aspect, not new whole-unit or semantic acceptance.

Actual before run20260909T042329Z binds unchanged011application bytes and the three new tests: types, boundaries,26units,fourbuilds/artifacts pass;74browser cases pass and all three new cases fail exactly on stale notice text. After20260909T042727Z passes77browser/26unit tests and all six commands with changedInputs empty. The regressions cover refresh and local review notices, caller replacement/default fallback, latest notice, no invented initial result, stable closed dialog/invoker and retained draft, revision and pending intent. Both complete source input sets, raw streams/results and original failure traces are preserved. No new audit, negative-boundary/build-independence, actual AT/device/IME, approved localization or authenticated financial qualification is claimed. F01 remains OPEN pending independent012retest.

Separate helper-copy preparation was moved from012 to013 before integration/execution. A PowerShell parent-check expression produced a nonterminating parameter-set error; the subsequent explicit-path move still ran. A separate terminating System.IO.Path check verified both resolved directories under delivery/ui/U00 and the saved draft in013. This setup touched no frozen packet or frontend source. The unexecuted pre-repair App adapter was preserved and regenerated from repaired source before an isolated013prototype. No013code or prototype is part of this packet. PLAN.md records this setup; do not label the failed check as successful.

B011 independently verified 120 keys,18 preserved names/102 additions,87 extraction occurrences, ten equal old/new states, four producer prototype histories and all ten prior record prefixes/appends. The three bounded source interpretations remain qualified; there was no whole-unit or192-fact rerun. Prior003/006/008 named repairs,009/010 scoped passes and SUP-R002 remain intact. SEM004 stays paired with attribution erratum SHA2567540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417 as agent source/text review by Codex S2B, never human or qualified-owner review. All192qualified fact interpretations and192implementation/integration gaps, distinct from124inventory gaps, remain;171surface units,967queue and195reading-only discrepancy are unchanged.

Design/contract: semantic notice identity. Implementation: one application file and three focused regressions. Integration: none. Verification: A before74pass/3fail,after77pass and26units/checks; independent B012pending. Enablement: local fixtures only. Continue separate013helper copy, other copy/metadata interfaces, remaining exact-source dialogs/states and U0.01reconciliation. E0registry gates authenticated runtime fixtures, not preparation. Generated contracts,E2auth/MFA/Files, applicable E2/E3/E5financial joins, cache/bundle, AT/device/PWA and deployed framing/retention remain open. Frozen source2.1.0 and adopted Playbook/Kit1.0.1 govern. U0 acceptance NOT_GRANTED.
'''
details={'':'U0 parent: one named notice defect repaired locally; independent retest pending.','U0.01':'No inventory, fact-ledger or source-queue mutation; previous source qualifications remain.','U0.02':'Existing notice copy follows current caller/default pack; no new component or catalog key.','U0.03':'Four builds/artifacts/boundaries pass with unchanged dependencies and rootCI.','U0.04':'Semantic notice state only; no authority, financial intent, event or transport behavior change.'}
records=[];prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  prior=p.read_bytes();frozen=(base/'snapshot'/p.relative_to(ROOT)).read_bytes()
  if not prior.startswith(frozen):raise SystemExit('Continuity prefix changed')
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(prior),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as file:file.write(common+'\nChild-specific disposition: '+detail+'\n')
  if not p.read_bytes().startswith(prior):raise SystemExit('Append altered prefix')
  records.append(p)
write(OUT/'RECORD-PREFIXES.json',json.dumps(prefixes,indent=2)+'\n')
write(OUT/'EXECUTION.md','# REQ012 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B independently retests F01 against immutable012, including both unchanged B reproductions and preservation cases. A fixes confirmed findings in a successor, then integrates separately exercised013helper-copy work from the repaired base and continues remaining source-ready copy/dialog/state and semantic work. Preserve all historical evidence, qualifications and owner gates; no stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()},indent=2)+'\n')
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-012','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B008Retest':'PASS_SCOPED_F01_F02_CLOSED','B009Review':'PASS_SCOPED_NO_FINDINGS','B010Review':'PASS_SCOPED_NO_FINDINGS','B011Review':'CHANGES_REQUESTED_F01','B012Retest':'PENDING','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text())
selected=set(records+built+[ROOT/a['path'] for a in source['unitAspects']]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-008/S2B-UI-008.md',ROOT/'supervision/reviews/S2B/retest-008/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-009/S2B-UI-009.md',ROOT/'supervision/reviews/S2B/review-009/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-010/S2B-UI-010.md',ROOT/'supervision/reviews/S2B/review-010/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-011/S2B-UI-011.md',ROOT/'supervision/reviews/S2B/review-011/REPORT-MANIFEST.json'])
selected.update(FRONTEND/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-012','createdAt':now,'type':'NARROW_REPAIR_REVIEW_REQUEST','baseImplementation':'S2A-REQ-011','snapshotRoot':'snapshot','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'F01 semantic notice keys,current copy rendering,three regressions,before/after evidence and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
request_manifest=REQ/'SNAPSHOT-MANIFEST.json';write(request_manifest,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-012.md',f'''# S2A-REQ-012 — stored notice copy repair

S2A → S2B, {now}. Immutable manifest SHA256 `{sha(request_manifest)}`; {len(entries)} files, {len(inputs)} frontend inputs, {len(delta)} deltas and {len(built)} artifacts. Exact before/after sources, raw streams/results/traces, final B011 report identities and all ten normal record appends are captured.

Retest S2B-UI-011-F01. App stores null or an existing notice key and translates it with current copy during render; no current notice needs parameters. Only App.tsx and a new three-case browser regression file changed. Verify both original B notice reproductions, removal/default fallback, no replay or invented initial notice, latest notice and preserved draft/revision/intent/dialog state. No helper, catalog, dependency, shared component, collection, backend, root CI or source change.

Before20260909T042329Z has74browser passes/3expected notice failures on unchanged011app; after20260909T042727Z has77browser passes/26unit passes and all six checks passing with unchanged input hashes. Both complete input sets and raw histories remain. No new audit/independence/AT/device/IME/authenticated qualification. F01 OPEN pending B012; U0 NOT_GRANTED.

B011 report86e862931b4db4bfb88d253036f4517ad241d99ca41e507344883ceacac276a8 and manifestd8895d10aad8a2a954edc0883b7d9e02fa24a92fdc1d71e70e5085abc0e714b5 are verified across1,016files. Prior closures and all source qualifications/gaps/queues remain, with SEM004 paired with its attribution erratum. Helper draft013 is separate and not included; its old App adapter was preserved and regenerated from the repair. PLAN.md discloses the nonterminating directory-check setup error and subsequent scope verification. Continue source-ready work; no stage acceptance.
''')
print(json.dumps({'request':'S2A-REQ-012','files':len(entries),'manifestSha256':sha(request_manifest),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
