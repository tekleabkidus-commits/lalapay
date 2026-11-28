"""Freeze bounded typed-confirmation/copy work with exact evidence and ten additive records."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;FRONTEND=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-009';FINAL=OUT/'20260909T034113Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,text):p.write_text(text,encoding='utf-8')
if REQ.exists():raise SystemExit('Immutable009 already exists')
result=json.loads((FINAL/'RESULTS.json').read_text())
if result['status']!='PASS_SCOPED' or result['changedInputs']:raise SystemExit('Final verification not passing')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
if any(sha(FRONTEND/p)!=h for p,h in inputs.items()):raise SystemExit('Live source differs from tested source')
base=REQ.parent/'S2A-REQ-008';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='18ea22284d80521ac2f499c7212d2b5d1bf5601725dc4dcd1e5bbeb3aa4f21a3':raise SystemExit('008 manifest mismatch')
base_hashes={row['path']:row['sha256'] for row in json.loads(mp.read_text())['files']}
for rel,h in base_hashes.items():
 if sha(base/'snapshot'/rel)!=h:raise SystemExit('008 snapshot mismatch')
work=FRONTEND/'.verification/preparation-009-20260909T034113Z/frontend'
for rel,h in inputs.items():
 if sha(work/rel)!=h:raise SystemExit('Tested tree identity changed')
 target=FINAL/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
backup=FRONTEND/'.verification/preparation-009-previous-live-dist'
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

## REQ009 — typed confirmation and shared copy, {now}

TypedConfirmationDialog adds caller-defined exact, case-sensitive nonblank text alongside the existing checkbox. It resets both on reviewedContextId or expected-challenge replacement and close/reopen; ordinary rerenders retain consent. Busy/caller restriction guard confirmation. Existing Cancel-first focus, modal trap, Escape, severe Enter suppression, Space and invoker restoration remain. Three backoffice examples exercise block/reversal/emergency interaction classes only. REVIEW is a synthetic challenge, not an approved action policy; no command, authorization, MFA, approval or audit authority is supplied.

Seventeen existing built-in strings move to typed English component keys with an optional caller-provided DesignSystemCopyProvider pack and existing shared-utils interpolation. Existing English defaults remain. No tenant languages, translation approvals or pack endpoint are invented. Other app/API-client/helper copy, actual locale configuration and all exact owner financial consequences remain open. Six bounded source aspects are bound in preparation-009/SOURCE-CONTRACT.json: SRC072-U0042, SRC070-U0020, SRC079-U0009/U0013/U0019/U0021. No whole-unit closure or source-queue mutation.

Actual verification: prototype20260909T033433Z clean install/types/boundaries/26units/fourbuilds/artifacts and seven new browser cases PASS. Final full20260909T034113Z passes60browser/26units and all six commands with changedInputs[]. New cases cover exact text/checkbox, context/challenge/reopen reset, ordinary rerender, busy/restriction guards, shared pack/interpolation, three confirmation classes at390/800/1280,44px targets, reduced motion and zero serious/critical axe findings. S2A inspected mobile/desktop Block dialog captures. Actual AT/device, approved translations, authenticated golden journeys, new dependency audit, independence and root CI are NOT_RUN in this checkpoint. Nine integrated files equal exact tested prototype bytes; canonical browser test differs only by local ports and Windows newline serialization.

Retained setup failure: integrate-draft.py copied the overlay then exited1 when comparing a CRLF canonical test to the LF draft. Orchestration started the full suite before inspecting that exit. reconcile-integration.py verified all nine identities,68other008inputs unchanged and equal normalized canonical test text, without changing source. DRAFT-FAILURES.md also preserves the earlier guarded primitive matcher failure. Neither failed setup is relabeled passing; exact final input manifest identifies the successful verification.

B008 final disposition was pending at this freeze. B reported that all708request files,88frontend/artifact identities,53submittedbrowser/26units and original failing probes plus real-size geometry passed; additional lifecycle checks were still being reconciled. This progress is not a closure: S2B-UI-007-F01/F02 remain OPEN pending its immutable final report. Prior003 named closures and006combobox closure remain intact. Pair S2B-SEM-004 with attribution erratum SHA2567540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417 as agent semantic source/text review by Codex S2B, never human/qualified-owner review. SUP-R002 remains closed. All192qualified named interpretations and all192fact-level implementation/integration gaps remain, distinct from124inventory gaps;171remaining surface units,967queue and195reading-only discrepancy remain unchanged.

Design/contract: caller text challenge plus copy override. Implementation: shared component and local class examples. Integration: no backend/auth/financial binding. Verification: A60browser/26units plus listed checks; B009 review pending. Enablement: local fixtures only. Remaining source-ready work includes shipped-copy migration, exact-source dialogs/states and remaining semantic reconciliation. E0/registry gates authenticated runtime fixtures, not this preparation; generated contracts, E2auth/MFA/Files, applicable E2/E3/E5financial joins, cache/bundle policy, AT/device/PWA and deployed framing/retention remain open. Source2.1.0 and Playbook/Kit1.0.1 govern. U0 acceptance NOT_GRANTED.
'''
details={'':'U0 parent: bounded typed/copy checkpoint submitted; no stage advancement.','U0.01':'Six source aspects joined without changing original inventories,192facts or source queues.','U0.02':'TypedConfirmationDialog is the21st counted primitive/composite including AppFrame; copy provider is infrastructure. Seventeen shared labels keyed; other shipped copy and domain dialogs remain open.','U0.03':'Four builds, artifact/boundary checks pass; no dependency/rootCI changes. Test-only harness stays outside application artifacts.','U0.04':'Caller review consent and text only; no intent, authority, error recovery, transport or event semantics changed.'}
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
write(OUT/'EXECUTION.md','# REQ009 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B reviews this immutable typed/copy checkpoint after finalizing008. A incorporates confirmed findings in a successor and continues shipped-copy keys, exact-source financial dialogs/states and remaining semantic reconciliation. Preserve all prior source qualifications, reading-list discrepancy, owner gates and lack of stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()},indent=2)+'\n')
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-009','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B008Retest':'PENDING_FINAL_DISPOSITION','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text())
selected=set(records+built+[ROOT/a['path'] for a in source['unitAspects']]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update(FRONTEND/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-009','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-008','snapshotRoot':'snapshot','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'Typed confirmation,17shared copy keys,3local classes,6source aspects,7browser regressions and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
request_manifest=REQ/'SNAPSHOT-MANIFEST.json';write(request_manifest,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-009.md',f'''# S2A-REQ-009 — typed confirmation and component copy

S2A → S2B, {now}. Immutable manifest SHA256 `{sha(request_manifest)}`;{len(entries)}files,{len(inputs)}frontend inputs,{len(delta)}input deltas,{len(built)}built artifacts. Exact inputs/raw command streams, prototype and full results, screenshots, six source-aspect joins and all ten execution/handoff appends are captured.

Review caller-defined exact text with checkbox consent, context/challenge/reopen resets, ordinary rerender preservation, busy/restriction guards, native modal editing/keyboard/focus, and keyed built-in copy/interpolation. Three local classes are component examples, not authenticated block/reversal/emergency actions. No dependency, collection, backend, rootCI or source-baseline change. See preparation-009/COPY-AND-CONFIRMATION-CONTRACT.md and SOURCE-CONTRACT.json.

A prototype7newbrowser/26units PASS; final20260909T034113Z60defaultbrowser/26units and all six commands PASS with changedInputs[]. Original failed integration byte guard and reconciliation are disclosed; only CRLF normalization differed. No new audit/independence/manualAT/device/owner acceptance is claimed. B008 final closure was pending at this freeze; apply its actual later disposition additively. B009 independent review pending; U0 NOT_GRANTED.

Preserve previous named repairs, SEM004 plus attribution erratum,192qualified interpretations/open fact gaps,124inventory gaps,171unreconciled surface units and original967queue/195reading-only discrepancy. A continues remaining shipped-copy migration, source-defined dialogs/states and semantic reconciliation in a separate successor.
''')
print(json.dumps({'request':'S2A-REQ-009','files':len(entries),'manifestSha256':sha(request_manifest),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
