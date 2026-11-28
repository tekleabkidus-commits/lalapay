"""Freeze bounded existing app copy work with exact evidence and ten additive records."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;FRONTEND=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-010';FINAL=OUT/'20260909T035349Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,text):p.write_text(text,encoding='utf-8')
if REQ.exists():raise SystemExit('Immutable010 already exists')
result=json.loads((FINAL/'RESULTS.json').read_text())
if result['status']!='PASS_SCOPED' or result['changedInputs']:raise SystemExit('Final verification not passing')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
if any(sha(FRONTEND/p)!=h for p,h in inputs.items()):raise SystemExit('Live source differs from tested source')
base=REQ.parent/'S2A-REQ-009';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='2c20872775981c2cf60a978b504735da1c3e7bdfe4af3564401c47e49541770d':raise SystemExit('009 manifest mismatch')
base_hashes={row['path']:row['sha256'] for row in json.loads(mp.read_text())['files']}
for rel,h in base_hashes.items():
 if sha(base/'snapshot'/rel)!=h:raise SystemExit('009 snapshot mismatch')
work=FRONTEND/'.verification/preparation-010-20260909T035349Z/frontend'
for rel,h in inputs.items():
 if sha(work/rel)!=h:raise SystemExit('Tested tree identity changed')
 target=FINAL/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
backup=FRONTEND/'.verification/preparation-010-previous-live-dist'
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

## REQ010 — existing app copy catalogs, {now}

Backoffice, SaaS administration and checkout now use103typed English presentation keys (46/34/23), preserving existing default wording. Each application component accepts an optional partial caller copy pack; its bootstrap stays in its own app. Test-only AppCopyHarness imports these actual components outside production builds. Existing structural states, routes, currency/decimal values, status codes, constraints and actions stay structural. No supported-language catalog, tenant pack delivery endpoint or translation approval is invented. Agent legacy copy, API-client/helper copy and approved locale/timezone delivery remain separate owned work.

Backoffice reviewedContextId now includes the exact displayed consequence, context and affirmation, so changed caller wording discards old checkbox consent and restores Cancel-first focus. Other app state, such as compact density, survives copy replacement. No shared primitive, dependency, collection, backend, rootCI or source-baseline change. prepare-copy.mjs and EXTRACTION-LEDGER.json record exact source spans,103keys/105extractions and before/after identities. Three bounded source aspects (SRC070-U0020,SRC079-U0019/U0021) are joined in SOURCE-CONTRACT.json; no whole-unit closure or original-queue mutation.

Actual verification: prototype20260909T035159Z clean install/types/boundaries/26units/fourbuilds/artifacts and10newbrowser cases PASS. The canonical test then added open expanded-dialog axe/overflow/screenshots to its existing three backoffice cases; final full20260909T035349Z passes70browser/26units and all six commands with changedInputs[]. Tests exercise actual2x app/shared packs at390/800/1280, content/action parity,44px targets, zero serious/critical axe, checkout ended/offline/unavailable/loading states, disabled Continue, density and severe keyboard/consequence behavior, unchanged decimal metrics, refresh status and changed-copy consent reset/default fallback. Eleven integrated app/harness files equal exact prototype bytes. There were no failing execution commands in this checkpoint. S2A visually inspected prototype mobile checkout/admin captures and final mobile/desktop expanded backoffice dialogs; all inspected layouts retain content and reachable actions. No new dependency audit, independent-build/negative-boundary, actual AT/device, authenticated financial or approved-translation qualification is claimed.

S2B-UI-008 independently CLOSED S2B-UI-007-F01/F02, high confidence for exact008scope. Report SHA256ffa93a85f7a85980603001d3f4748016ff78e73e7489e30c5e2a66cde96f12db; report-manifest SHA25670cbc8ee2d509777a04ce418f68edcb7f726a10b81aa8b32eee6dbf9b1336fb1, all910files verified by A. B verified708request files/88source-artifact identities, clean install/types/boundaries/26units/fourbuilds/artifacts/53submittedbrowser and7unchanged original B cases. Nine additional checks pass across preserved runs:14numeric jumps at390/1280, outside-page focus, pending keyboard/pointer/wheel/outside-focus cancellation and retry, unmount cleanup, timeout fallback and recovery. Console/page-error arrays are empty. Reviewer setup/style-locator failures and Windows npx invocation failure remain disclosed across separate runs; no single-clean-run claim. Actual built-gallery CUA distant/return jumps and native local review pass. No new source-fact, audit, independence, actual AT/device/backend qualification or internal-library race diagnosis. Immutable009truthfully retains pending-at-freeze status; this is the additive closure update. B009typed/copy review is PASS_SCOPED, high confidence with no confirmed finding. Report SHA2568c6cce1396dc88809331f590bcc0ba2c34eb869575663be66d71febec4587b3b; manifest SHA256303a9eed20e8d29b8127205b22751dea892e39aa8f21c2a0d935b84a9c7140bf, all565files verified by A. B independently passed60defaultbrowser/26units/build/checks and8StrictMode probes, including blank/padded/Unicode exact matching, native editing, context/challenge cycles, unchanged shared-pack consent, guards/trap/Enter/Space and expanded copy; console/page errors empty. Actual built CUA and six bounded source-aspect interpretations pass. No whole-unit or192fact rerun. B verified009newline reconciliation but its original failed producer integration command has no separate complete raw stream in009; that exit history remains producer disclosure, distinct from independently verified bytes. Shared chrome copy changes preserve unchanged review;010 changes its application reviewedContextId only for changed displayed consequence/context/affirmation.

Prior003 and006named closures and SUP-R002 remain intact. Pair SEM004 with erratum SHA2567540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417 as agent semantic source/text review by Codex S2B, never human/qualified-owner review. All192qualified fact interpretations and192fact-level implementation/integration gaps remain, distinct from124inventory gaps.171remaining surface units,967queue and195reading-only discrepancy are unchanged.

Design/contract: explicit copy props with default English. Implementation:103keys/three app components and bootstrap separation. Integration: no real tenant-language/auth/service binding. Verification: A70browser/26units plus listed checks; B010review pending. Enablement: local fixtures only. Continue agent/API/helper copy, exact-source financial dialogs/states and U0.01reconciliation. E0registry gates authenticated runtime fixtures, not preparation; generated contracts,E2auth/MFA/Files, applicable E2/E3/E5financial joins, cache/bundle policy, AT/device/PWA and deployed framing/retention remain open. Source2.1.0 and adopted Playbook/Kit1.0.1 govern. U0 acceptance NOT_GRANTED.
'''
details={'':'U0 parent: bounded existing-copy checkpoint; no stage advancement.','U0.01':'Three exact presentation aspects; original inventories/fact ledger/queues unchanged.','U0.02':'103additional app keys; no new primitive count. Remaining agent/API/helper copy and domain dialogs stay open.','U0.03':'App/component bootstrap split preserves separate four builds; cross-app test harness excluded from production artifacts. No rootCI/dependency changes.','U0.04':'Changing reviewed display context clears consent; no financial intent, authority, transport or error-recovery semantics changed.'}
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
write(OUT/'EXECUTION.md','# REQ010 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B reviews immutable010 after009 and reports bounded findings. A incorporates confirmed repairs in a successor while continuing agent/API/helper copy, exact-source financial dialogs/states and remaining semantic reconciliation. Preserve008closure, all prior qualifications/queues and owner gates. No stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()},indent=2)+'\n')
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-010','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B008Retest':'PASS_SCOPED_F01_F02_CLOSED','B009Review':'PASS_SCOPED_NO_FINDINGS','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text())
selected=set(records+built+[ROOT/a['path'] for a in source['unitAspects']]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-008/S2B-UI-008.md',ROOT/'supervision/reviews/S2B/retest-008/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-009/S2B-UI-009.md',ROOT/'supervision/reviews/S2B/review-009/REPORT-MANIFEST.json'])
selected.update(FRONTEND/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-010','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-009','snapshotRoot':'snapshot','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'103existing app copy keys,three app components,three source aspects,ten browser cases and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
request_manifest=REQ/'SNAPSHOT-MANIFEST.json';write(request_manifest,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-010.md',f'''# S2A-REQ-010 — existing app copy catalogs

S2A → S2B, {now}. Immutable manifest SHA256 `{sha(request_manifest)}`; {len(entries)}files, {len(inputs)}frontend inputs, {len(delta)}input deltas, {len(built)}artifacts. Exact prototype/full inputs and streams,103key extraction ledger, screenshots,3exact source aspects and all10execution/handoff appends are captured.

Review optional typed caller copy packs and unchanged default wording/behavior for backoffice, SaaS administration and checkout; app bootstrap separation, actual2x layouts and safe reset when displayed financial consequence/context/affirmation changes. No shared primitive, dependency, collection, backend, rootCI or source-baseline change. Agent/API/helper copy and actual tenant-language integration remain open. Prototype10newbrowser/26units pass; final20260909T035349Z70defaultbrowser/26units and all six commands pass unchanged tested inputs. The canonical test adds expanded open-dialog axe/overflow/screenshots after prototype. No new audit/independence/manualAT/device/owner acceptance claim.

All ten records add verified008F01/F02closure with exact B report/910-file manifest identities and preserved reviewer-run qualifications.009B review is PASS_SCOPED with no finding (report8c6cce1396dc88809331f590bcc0ba2c34eb869575663be66d71febec4587b3b;manifest303a9eed20e8d29b8127205b22751dea892e39aa8f21c2a0d935b84a9c7140bf,565verified files);010independent review pending, U0 NOT_GRANTED. Preserve prior named repairs, SEM004 plus attribution erratum,192qualified interpretations/open fact gaps,124inventory gaps,171remaining surface units and967queue/195reading-only discrepancy. A continues the remaining source-ready work in a separate successor.
''')
print(json.dumps({'request':'S2A-REQ-010','files':len(entries),'manifestSha256':sha(request_manifest),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
