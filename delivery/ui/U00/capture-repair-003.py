"""Append exact repair continuity and capture immutable REQ003; refuse repeated execution."""
from pathlib import Path
import datetime,hashlib,json,shutil

ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'delivery/ui/U00'
EVIDENCE=OUT/'repair-003'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-003'
FINAL=EVIDENCE/'default-20260909T014915Z'
AFTER=EVIDENCE/'after-20260909T014653Z'
BEFORE=EVIDENCE/'before-20260909T014459Z'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if REQ.exists():raise SystemExit('REQ003 already exists; immutable checkpoint must not be overwritten')
for p in [FINAL,AFTER]:
 if json.loads((p/'RESULTS.json').read_text(encoding='utf-8'))['status']!='PASS_SCOPED':raise SystemExit('Required repair run did not pass')
final_inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
if any(sha(ROOT/'frontend'/p)!=h for p,h in final_inputs.items()):raise SystemExit('Current frontend differs from final tested inputs')
REQ.mkdir(parents=True)
old_checks=[]
for name in ['S2A-REQ-001','S2A-REQ-002']:
 base=REQ.parent/name
 manifest=json.loads((base/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'))
 errors=[f['path'] for f in manifest['files'] if sha(base/'snapshot'/f['path'])!=f['sha256']]
 if errors:raise SystemExit(f'Prior immutable snapshot changed: {errors}')
 old_checks.append({'request':name,'manifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'files':len(manifest['files']),'mismatches':errors})

# Preserve each exact tested source set, including the earlier runner versions and config.
for evidence_run in [BEFORE,EVIDENCE/'after-20260909T014619Z',AFTER]:
 inputs=json.loads((evidence_run/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
 working=ROOT/'frontend/.verification'/f'repair-003-{evidence_run.name}'/'frontend'
 for rel,identity in inputs.items():
  p=working/rel
  if sha(p)!=identity:raise SystemExit(f'Evidence input changed: {p}')
  target=evidence_run/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)

(EVIDENCE/'FAILURE-HISTORY.md').write_text('''# REQ003 preserved failures

- `before-20260909T014459Z`: four unchanged application builds passed; five new browser regressions failed as expected. The disclosure measured 24px at 390/800/1280 and the desktop error link 21px. Both standard and severe dialog tests retained checked consent after changing the amount/recipient. Raw stdout/stderr, measurements, screenshots, traces and exact pre-fix inputs are retained. The original 001 component/app sources are unchanged in this baseline; the audit and harness are new failing tests.
- `after-20260909T014619Z`: typecheck and boundary checks passed. Unit tests were 25 passed / 1 failed because the new isolated runner omitted the existing test's frozen `implementation-playbook-1.0.0/.../api/09-ERROR-CATALOG.md` source. The initial runner then tried to copy nonexistent dist outputs and raised FileNotFoundError; it did not emit a RESULTS.json. Its raw logs and exact input files remain. This is a test-environment/runner failure, not a passed unit result or a product change. This note is reconstructed at capture time from retained logs and the actual command output; no historical success is invented.
- S2A-FIX-008 repaired that runner by copying the exact frozen source, saving its hash, persisting command records incrementally and skipping absent output directories after a failure. The source test was not changed or weakened. `after-20260909T014653Z` passed all six commands and 26 unit / 26 browser tests. The final default-command config adjustment then passed `npm run typecheck` and `npm run test:browser` (26) in `default-20260909T014915Z`, reusing the verified artifacts only after all build inputs matched.
- Browser command stderr contains Node NO_COLOR/FORCE_COLOR warnings. Neither browser suite had skipped, flaky or unexpected tests after repair. Dependency audit and build-independence probes were not repeated for this repair; previous A/B outcomes remain dated evidence. No manual assistive technology/device, production/provider or live financial check was performed.
''',encoding='utf-8')

source_paths=[ROOT/'implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend'/name for name in ['10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md','08-FRONTEND-STATE-MANAGEMENT.md','09-FRONTEND-SECURITY.md']]
source_paths.append(ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
source_rows=[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in source_paths]
report_path=ROOT/'supervision/reviews/S2B/review-001/S2B-UI-001.md'
if sha(report_path)!='ee4dcf86283a2b5f154f7c89a3adcddca536fee2b8aa1a13d2480af075c7e174':raise SystemExit('Reviewer report identity changed')

common=f'''\n\n## S2A-REQ-003: confirmed foundation repairs — {now}

Current planning remains Playbook/Kit 1.0.1, frozen source 2.1.0, under SUP-007. Implementer S2A `01a082f0-3a43-7b03-8cdd-bda7bacbb1ae`; independent reviewer S2B `01a082f0-efb7-7212-9b0f-e44153dc2e62`. The previous 001/002 snapshots remain immutable. [Repair execution]({(EVIDENCE/'EXECUTION.md').as_posix()}) and [request]({(REQ.parent/'S2A-REQ-003.md').as_posix()}) give exact files, source hashes, commands and preserved failures.

The immutable [S2B-UI-001 report]({report_path.as_posix()}) (SHA256 `ee4dcf86283a2b5f154f7c89a3adcddca536fee2b8aa1a13d2480af075c7e174`) requests two P2 changes. S2A-FIX-006 addresses S2B-UI-001-F01: Support details was 24px and the desktop error link 21px; both now use the 44px target token. Target/parity audits include visible links and disclosures in default and error states at 390/800/1280, with field-link focus and disclosure keyboard activation. Source frontend/10 **§6** (the early §5 citation was corrected); U0.02-AC05, U0.03-AC05 and proposed map SRC079-U0017.

S2A-FIX-007 addresses S2B-UI-001-F02: DangerousDialog previously retained affirmation across changed facts. Required stable `reviewedContextId` keys the reviewed dialog; replacing it synchronously drops consent and restores Cancel-first review. Unchanged ReactNode rerenders retain consent, while changed amount/recipient, worse consequences, restoring an earlier preview and closing/reopening require new affirmation. Callers must bind this identity to all material reviewed intent/preview/authority facts; static galleries supply fixed synthetic identities. This is a component contract, with no invented backend preview field or executed mutation. Source frontend/08 §10 and frontend/09 §6; U0.02-AC02 and U0.04 future confirmation integration; proposed maps SRC077-U0036/SRC078-U0018 remain partial.

Verification: five expected-failing baseline regressions are retained. After repair, typecheck, boundaries, 26 units, four builds, artifact checks and 26 browser checks pass in an isolated copy. The final default `npm run test:browser` includes the new harness and passes all 26 tests, with a fresh typecheck; build inputs matched the prior passing build exactly. Cancel-first, forward/reverse focus containment, severe Enter blocking, Escape/Space and opener return pass. The first isolated unit run failed because its source fixture was omitted; S2A-FIX-008 repairs the runner and retains that failure. [Failure history]({(EVIDENCE/'FAILURE-HISTORY.md').as_posix()}) preserves exact limits. No dependency audit or independence rerun is claimed.

Design: scoped repair implemented. Contract: reusable consent identity defined; real server identity/adapters still OPEN. Implementation: both findings repaired locally. Integration: no live backend integration. Verification: A's affected tests PASS_SCOPED, B retest PENDING. Enablement: contract-only local fixtures; no production operation. **Neither finding is independently closed by A, and U0 acceptance remains NOT_GRANTED.** B independently verified the earlier 26 unit / 16 browser, 8 negative probes / 5 supplemental browser and build independence within the original limits; these results do not close semantic or integration gaps.

All previous child deliverable/AC/SC dispositions and gaps remain except the scoped evidence qualified above. Full 967-unit semantic allocation, keyed translations/tenant packs, remaining primitives and dangerous tiers, NVDA/VoiceOver/device/PWA matrix, generated auth/Files/MFA/permission/event/financial adapters, numeric checkout budget, deployed framing/retention and E0/E2/E3/E5 joins remain OPEN. The duplicate consequence copy is a known optional presentation refinement; no extra claim of screen-reader qualification is made.

Next: S2B verifies immutable REQ003 and independently retests F01/F02; A repairs further confirmed findings in a new snapshot. If the repairs pass, carry remaining source-preparation and integration work forward under supervisor scheduling. Do not use review silence or fixture passes to advance the stage.
'''
scopes={
 '':'U0 parent: F01/F02 repairs apply to the shared foundation, with all four child records and handoffs appended. Existing 16 deliverable/20 AC dispositions remain scoped/partial; no stage exit.',
 'U0.01':'U0.01: inventories and the 967-row queue are unchanged. The 60-unit supplement is qualified by F01/F02 at the three source IDs above; no semantic completion or product route is added. Continue explicit allocation gaps after scoped retest.',
 'U0.02':'U0.02: token-based target repair and context-bound dialog consent are built and tested. AC02/AC05 gain repair evidence; other component/localization/assistive-technology gaps remain. The shared API now requires reviewedContextId at each caller.',
 'U0.03':'U0.03: the broader browser audit and isolated regression harness are wired into the default command. Four app builds pass and their exact files are published locally; previous outputs remain under frontend/.verification. No root CI, dependency, realm or deployment change.',
 'U0.04':'U0.04: pure state-helper source and 21 dedicated tests remain unchanged; all 26 units pass. Dynamic affirmation is repaired at the shared component boundary. Binding a real server intent/preview/authority identity to that boundary is still an integration obligation; generic pure fixtures are not generated contracts.'
}
records=[]
for scope,disposition in scopes.items():
 addition=common+f'\nChild-specific disposition: {disposition}\n'
 for p in [OUT/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as f:f.write(addition)
  records.append(p)

design_append=f'''\n\n## REQ003 reusable confirmation and target contract — {now}

S2B-UI-001 F01/F02 were confirmed and locally repaired. ErrorSummary links are flex targets with token min width/height; native summary retains its disclosure semantics with token minimum dimensions. The audit now includes anchors/disclosures and validation states.

DangerousDialog requires a stable `reviewedContextId`. Callers must replace it whenever the reviewed intent, preview, amount, recipient, authority or material consequences change, including a worse consequence. They must retain it for an ordinary render of identical facts. The component keys its reviewed instance by this ID, so replaced context synchronously discards checkbox state and reopens with Cancel focused. Closing also clears consent. Do not use a freshly allocated ReactNode, put secrets in this identity, or treat the local identity as authorization. Production intent/preview/version mapping remains with the owning adapter contract. Current two app examples have fixed synthetic facts and fixed fixture IDs; the isolated test harness exercises changing facts. See repair-003/EXECUTION.md for exact failing and passing evidence; B retest remains pending.
'''
with (OUT/'U0.02/DESIGN-SYSTEM.md').open('a',encoding='utf-8') as f:f.write(design_append)
with (OUT/'U0.04/STATE-CONTRACT-STANDARD.md').open('a',encoding='utf-8') as f:f.write('\n\n## REQ003 integration obligation\n\n'+scopes['U0.04']+' The new reviewedContextId contract is documented in U0.02/DESIGN-SYSTEM.md and the repair execution. A changed amount/recipient still terminates the owner intent and requires a fresh preview; resetting the checkbox alone does not execute those server-state operations. B retest remains pending.\n')

base_files={f['path']:f['sha256'] for f in json.loads((REQ.parent/'S2A-REQ-001/SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'))['files']}
supp_files={f['path']:f['sha256'] for f in json.loads((REQ.parent/'S2A-REQ-002/SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'))['files']}
prior_files=base_files|supp_files
frontend_delta=[{'path':'frontend/'+p,'status':'ADDED' if 'frontend/'+p not in prior_files else 'CHANGED','beforeSha256':prior_files.get('frontend/'+p),'afterSha256':h} for p,h in final_inputs.items() if prior_files.get('frontend/'+p)!=h]
build_identity=[]
for p in (FINAL/'built').rglob('*'):
 if p.is_file():
  rel=p.relative_to(FINAL/'built');live=ROOT/'frontend/apps'/rel
  if sha(live)!=sha(p):raise SystemExit(f'Live artifact does not match verified bytes: {live}')
  build_identity.append({'path':live.relative_to(ROOT).as_posix(),'sha256':sha(p)})
identity={'createdAt':now,'priorSnapshots':old_checks,'reviewReport':{'path':report_path.relative_to(ROOT).as_posix(),'sha256':sha(report_path)},'sources':source_rows,'frontendDelta':frontend_delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'buildIdentity':build_identity,'currentInputsMatch':True,'BRetest':'PENDING'}
(EVIDENCE/'IDENTITY.json').write_text(json.dumps(identity,indent=2)+'\n',encoding='utf-8')

execution=f'''# REQ003 repair execution

Captured {now}. Scope: U0.02 AC02/AC05, U0.03 AC05 and U0.04 confirmation integration boundary. Active planning 1.0.1; frozen source 2.1.0. Exact source identities, all frontend changes, unchanged prior snapshots and built artifact identities are in [IDENTITY.json](IDENTITY.json).

{common}

## Exact command/evidence index

| Run | Commands and actual outcome | Evidence |
|---|---|---|
| before-20260909T014459Z | `npm run build` exit0; `npm exec -- playwright test foundation-repairs.spec.ts --config playwright.repair.config.ts` exit1, five expected assertion failures | RESULTS.json, raw separate logs, attachments/traces; exact inputs retained |
| after-20260909T014619Z | typecheck exit0; boundaries exit0; `npm test` exit1, 25 pass/1 missing source file; runner then failed copying missing dist | Raw logs and inputs; FAILURE-HISTORY.md; no RESULTS.json was emitted |
| after-20260909T014653Z | typecheck, boundaries, npm test (26), four builds, artifact check, repair-config browser suite (26): all exit0 | RESULTS.json, six raw stdout/stderr pairs, browser JSON, screenshots, tested builds and inputs |
| default-20260909T014915Z | typecheck and default `npm run test:browser` (26): exit0; no changed inputs | RESULTS.json, two raw stream pairs, browser JSON, screenshots, exact build reuse identity |

All commands execute in isolated sibling workspaces under frontend/.verification and write into their own delivery tree. External dependencies are read-only junctions; internal @lalapay aliases resolve to the copied sources. The frozen API catalog source is copied explicitly for its existing unit test. All input manifests are byte hashes; logs preserve separate raw stdout/stderr without decoding substitutions. The final standard browser command starts all four local artifact servers plus the test-only Vite dialog harness on 127.0.0.1:4320. No harness enters any application build. To retest in an independent copy, reproduce the sibling source path from SOURCE-INPUT.json, install the unchanged locked dependencies, build and run the default browser command. Do not point internal aliases back to a mutable A tree or write test outputs into prior evidence.

The desktop agent screenshot was visually inspected after the fix: support disclosure spacing and component layout remain usable. Automated measurements cover the error link/disclosure, keyboard field focus and disclosure activation. No manual screen reader was used. Earlier 001/002 evidence and this review's expected failures remain immutable after capture. The optional duplicate consequence presentation remains unchanged; it does not substitute for source required context or consent.

Local dist files are exact copies of the verified build; earlier live generated outputs were moved to frontend/.verification/repair-003-previous-live-dist. No source was deleted, no Git commit was fabricated and no backend/shared CI/global register/reviewer file was edited.
'''
(EVIDENCE/'EXECUTION.md').write_text(execution,encoding='utf-8')

selected=set(records+[OUT/'U0.02/DESIGN-SYSTEM.md',OUT/'U0.04/STATE-CONTRACT-STANDARD.md',Path(__file__).resolve(),*source_paths])
selected.update(ROOT/'frontend'/p for p in final_inputs)
selected.update(ROOT/p['path'] for p in build_identity)
selected.update(p for p in EVIDENCE.rglob('*') if p.is_file())
entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-003','createdAt':now,'type':'FIX_RETEST','baseRequests':old_checks,'reviewId':'S2B-UI-001','findings':['S2B-UI-001-F01','S2B-UI-001-F02'],'commit':None,'scope':'Touch targets and context-bound consent; complete current frontend inputs/builds plus preserved before/after evidence and ten appended records','snapshotRoot':'snapshot','files':entries,'excluded':['node_modules and mutable junctions','Original 001/002 unchanged source inventory and unrelated evidence (retained in their snapshots)','Scratch workspace copies except exact input files and copied command artifacts'],'acceptance':'NOT_GRANTED'}
manifest_path=REQ/'SNAPSHOT-MANIFEST.json';manifest_path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
request=f'''# S2A-REQ-003 — F01/F02 exact repair retest

- Request timestamp: {now}; S2A → S2B. Type FIX_RETEST. U0 / U0.02 / U0.03 / U0.04 with U0.01 source-map qualifications.
- Workspace C:/Users/Kidus/Documents/ChatGPT/Lapay, unchanged initial/no-HEAD repository state. No commit is claimed. Immutable [manifest](S2A-REQ-003/SNAPSHOT-MANIFEST.json) SHA256 `{sha(manifest_path)}`, {len(entries)} files under snapshot/.
- Bases 001 `fa9a1b0ced8cfb5d4877b97d4754bc51b276caaf0b0b869f67bf4b9a911139ef` and 002 `df176a085c9f6ccbffa30a9fb765f6e9b206d833ebc2637dda13a7a6e831ef0a` remain hash-verified unchanged. Reviewer [S2B-UI-001]({report_path.as_posix()}) SHA256 `{sha(report_path)}` requested these changes.
- Exact frontend changes are in [repair identity]({(EVIDENCE/'IDENTITY.json').as_posix()}); full source and generated build inputs are captured. Two app entries now provide fixed IDs for fixed synthetic dialog contexts. No dependencies, backend, root CI, shared registers, reviewer records or frozen source were modified.
- Governing owners: frontend/10 §6 (targets), frontend/08 §10 (fresh previews/reconfirmation), frontend/09 §6 (DangerousDialog). Frozen hashes included. ACs: U0.02-AC02/05, U0.03-AC05 and U0.04 future adapter obligation. Proposed supplement SRC079-U0017/SRC077-U0036/SRC078-U0018 remains partial; all other inventory/semantic gaps remain open.
- Actual outcomes: five baseline assertion failures preserved; repaired six-command run passes 26 unit and 26 browser tests plus typecheck/boundary/build/artifact checks; final default-command wiring passes typecheck and all 26 browser tests. Exact times/cwd/streams/hashes and the first omitted-source runner failure are in [repair execution]({(EVIDENCE/'EXECUTION.md').as_posix()}) and [failure history]({(EVIDENCE/'FAILURE-HISTORY.md').as_posix()}). No audit, independence, manual AT/device or live integration rerun is claimed.
- Specific request: independently verify F01 at 390/800/1280 in default and validation states including field-link focus/disclosure keyboard behavior; verify F02 changed-context and worse-consequence reset, no restored stale consent, unchanged rerender, close/reopen, Cancel/Enter/Space/focus/return. Review the required stable reviewedContextId contract and its two fixture callers. Verify all ten record appends preserve original bytes and distinguish local repair from B closure. Retest in B's isolated copy, using the captured current config/harness and the exact sibling API source fixture; write outputs only in B's own evidence.
- Mutation ownership remains S2A for frontend/delivery/UI handoffs and S2B for its review records. Current reviewed files stay fixed while B evaluates; A can prepare independent source allocation outside this fixed snapshot. Findings are LOCALLY_REPAIRED_RETEST_PENDING. Source semantics, real API/auth/Files/preview joins, numeric bundle policy, localization/manual/device/hosting gates and full U0 acceptance remain OPEN/NOT_GRANTED.
- Next: return an immutable scoped retest to S2A and supervisor; further confirmed defects receive a new checkpoint. Neither silence nor fixture PASS advances the stage.
'''
(REQ.parent/'S2A-REQ-003.md').write_text(request,encoding='utf-8')
print(json.dumps({'request':'S2A-REQ-003','files':len(entries),'manifestSha256':sha(manifest_path),'frontendDelta':frontend_delta,'finalInputs':len(final_inputs),'priorSnapshots':old_checks}))
