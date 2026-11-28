"""Freeze combobox preparation, exact failures/successes and append-only continuity once."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-005';FINAL=OUT/'20260909T022409Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding='utf-8')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
result=json.loads((FINAL/'RESULTS.json').read_text(encoding='utf-8'))
if result['status']!='PASS_SCOPED':raise SystemExit('Final preparation run did not pass')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
if any(sha(ROOT/'frontend'/p)!=h for p,h in inputs.items()):raise SystemExit('Current frontend differs from final tested inputs')
base=REQ.parent/'S2A-REQ-003';base_rows=json.loads((base/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'))['files'];base_hashes={x['path']:x['sha256'] for x in base_rows}
report=ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md'
if sha(report)!='80c0f523e3d22e896f73077bff8c3e6db3fffc9d67e24c07a625c9ad4a926583':raise SystemExit('Semantic review identity changed')
REQ.mkdir(parents=True,exist_ok=False)
for run_name in ['20260909T021749Z','20260909T022042Z']:
 old_inputs=json.loads((OUT/run_name/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
 work=ROOT/'frontend/.verification'/f'preparation-005-{run_name}'/'frontend'
 for rel,h in old_inputs.items():
  if sha(work/rel)!=h:raise SystemExit('Retained tested input changed')
  target=OUT/run_name/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)

contract='''# SearchableCombobox contract and limits

Owner sources: frozen frontend/01 §5 requires combobox primitives; frontend/10 §§2–4,6–8 requires native semantics, keyboard/assistive-technology focus, visible labels/errors,44px targets and responsive/localized layouts. Source snapshots and hashes are in this checkpoint. The [W3C APG combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) was consulted on 2026-09-09 as an interaction reference, not a change to product policy.

This component is an editable, restricted-choice field. Typing filters supplied labels; only explicit activation of an enabled current option calls onChange. Value identities must be stable and unique. The caller supplies already-authorized choices, current value, labels/hints/errors and all message text. It performs no API call or permission decision and never converts an arbitrary query into a selected value. No money value is calculated or submitted by this example.

Keyboard implementation uses input focus plus aria-activedescendant for suggestions. Arrows explore enabled choices; Enter commits. Escape closes the popup with the previous selection retained, before a containing drawer handles a second Escape. Tab follows ordinary page navigation and discards uncommitted search. Native editing keys retain browser behavior; navigation back to text clears the active descendant. Composition Enter does not commit a suggestion. Pointer activation retains input focus; disabled options are rechecked before onChange. External selection updates clear stale query/suggestion state without relying on blur. Options remain ordinary full rendered choices: this is not a large-data virtualization implementation.

The in-flow list avoids viewport-edge clipping, has a bounded scroll region and token-sized options/toggle. Loading and no matches are announced separately from the option list. Error text is associated with the input. Disabling the component disables both input and toggle. Dynamic server result loading, full locale-sensitive search rules, real IME/mobile keyboards, screen readers and authorized option projection remain integration/qualification work; current results are from local fixtures and Edge automation.

The agent gallery's new copy is keyed in foundation-copy.ts and uses the existing typed translator/interpolation helper. SearchableCombobox has no built-in English messages; callers pass them. This is only the current English review copy and does not introduce tenant languages or translation packs. Existing components/gallery copy outside this new example still needs key migration. Harness-only labels are test data, not shipped application copy.

## Actual tests and retained failures

- Run20260909T021749Z: type/boundary/26units/fourbuilds/artifact checks passed; browser28passed/5failed. A global option locator counted other native selects; a normal Playwright click correctly refused an aria-disabled option. These were test-fixture/actionability failures. Raw logs/traces and the exact earlier source set are retained. The disabled-pointer test now forces only that pointer dispatch to verify the component's guard; it still asserts that selection does not change. Option counts are scoped to this widget; target auditing still covers all visible interactive controls.
- Before run20260909T022042Z, code inspection also added active-descendant clearing for native text-navigation keys and tests for it. Existing translator interpolation replaced ad hoc placeholder replacement. That run passes all six commands,26units and33browser checks.
- The external-selection regression was then strengthened to dispatch the parent fixture update while input focus remains in the edited field. Clicking the parent button would first blur and could conceal stale query state. Final run20260909T022409Z passes all six commands,26units and33browser checks, with zero changed inputs, no skipped/flaky browser tests and no serious/critical axe findings in the tested normal/no-results/loading/expanded states. Only this test was changed after the previous passing run; application/build inputs were unchanged.
- Seven new browser cases cover explicit-only keyboard selection and disabled skipping; no-results, composition Enter and Tab/Escape; native editing and pointer guards; loading/disabled/error/external selection; touch/44px/2x literal copy/reduced motion at390/800/1280; and nested drawer Escape/focus return. These supplement26 earlier browser tests. Touch and composition are simulated, not physical device or real IME observations. Expanded mobile and desktop component screenshots were visually inspected and show no obstructed actions.

All commands run in fresh isolated sibling trees using run-preparation.py with read-only external dependency junctions, local copied @lalapay sources, and the existing frozen catalog source fixture. Separate raw stdout/stderr hashes, input manifests, outputs and traces are retained per run. No new audit, negative-boundary probe or build-independence rerun is claimed. Prior B F01/F02 closure remains evidence for the repaired baseline; new code requires its own review.
'''
write(OUT/'COMPONENT-CONTRACT.md',contract)
write(OUT/'NEXT-ACTION.md','''# Next concrete U0 actions

Read REQ005 and the current child handoffs; await S2B's scoped combobox review and repair confirmed findings in a new snapshot. Keep the packet immutable.

Continue independently with source-ready large-list preparation: frontend/02 assigned-deposit virtualization, frontend/03 §6 all lists virtualize/server-filter, frontend/10 §6 correct AT row semantics and shared frontend/01 table/card/virtualization requirements. Build a local collection primitive and clear fixture-level callback contract, with measured/expanded row behavior, keyboard access/parity and explicit unknown-total/loading/empty/error/stale states. A server-filter callback is not a real backend adapter; do not invent endpoint pagination/DTOs. Browser-visible row/position semantics must be tested, not inferred from a library name. Use a new bounded checkpoint.

Remaining work also includes source-defined financial dialog/state examples (with owner-provided consequences, no client money arithmetic), full keyed copy migration for actually shipped components, further semantic reconciliation of the171 remaining frontend02–05 units and broader967queue, and manual AT/device/PWA qualification. Keep all192 reviewed fact-gap obligations open until their actual local/integration evidence exists. Current planning1.0.1/source2.1.0 remains authoritative until an explicit later adoption.
''')
common=f'''\n\n## S2A-REQ-005: searchable combobox preparation — {now}

Current Playbook/Kit1.0.1 under SUP-007, frozen source2.1.0. S2A `01a082f0-3a43-7b03-8cdd-bda7bacbb1ae`, reviewer S2B `01a082f0-efb7-7212-9b0f-e44153dc2e62`. [Component contract/evidence]({(OUT/'COMPONENT-CONTRACT.md').as_posix()}) and [next actions]({(OUT/'NEXT-ACTION.md').as_posix()}) give exact scope and limits. Request005 has its own immutable manifest;003/004 are preserved.

**S2A-U002-CB-001:** added shared SearchableCombobox, keyed English agent review example and a drawer composition harness. It filters supplied labels and commits only explicitly selected current enabled choices; no query, disabled option, loading result or Escape/Tab becomes a selection. Native input focus, active descendant, arrow/Enter, text editing, composition-Enter guard, external-value reset, pointer guard and nested Escape semantics are implemented. Error/hint/status relationships and44px controls are visible. Caller-supplied text uses the existing typed translator. There is no API/permission binding, new tenant language or financial operation. All option rows are currently rendered; large-data virtualization remains separate unfinished work.

Files: design-system/SearchableCombobox.tsx and export/styles; agent FoundationInputs.tsx/foundation-copy.ts/main.tsx; combobox.spec.ts/expanded target audit; test-only ComboboxHarness.tsx/dispatcher; isolated run-preparation.py. Exact file hashes/delta are in CHECKPOINT-IDENTITY.json. Source frontend/01 §5 and frontend/10 §§2–4,6–8; U0.02-SC01, U0.02-AC01/03/05 receive bounded evidence. Existing two-tier DangerousDialog and API/state helpers are unchanged.

**Verification:** final20260909T022409Z runs typecheck, boundary check,26unit tests,fourapp builds,artifact checks and33browser tests: all exit0, no changed inputs. Seven browser cases are new. They cover loaded/no-result/loading/error/disabled/external selection, keyboard/pointer behavior, simulated touch/composition,44px/2xcopy/reduced-motion widths390/800/1280 and nested drawer Escape/return. Initial28pass/5test-fixture failures and the intermediate33pass run are retained, with exact inputs/raw streams/traces and reasons for fixes. The final parent-update test holds focus while changing props; no blur-driven false pass. Mobile/desktop expanded screenshots were inspected. No new live/backend/manual-screen-reader/real-device/production test, dependency audit or independence run is claimed. Current local artifacts match the final verified build; prior live outputs remain retained in frontend/.verification.

**Independent semantic review:** [S2B-SEM-004]({report.as_posix()}) SHA256 `80c0f523e3d22e896f73077bff8c3e6db3fffc9d67e24c07a625c9ad4a926583` accepts the192 named fact interpretations with attached context, with no confirmed semantic defect. It does not accept full37-unit completeness,171remaining units, product implementation or stage exit. All192fact gaps (including the eight partial examples) remain OPEN and distinct from the original124inventory gaps. Retain its qualifications: read-only deposit actions versus the separately gated post-terminal manual entry; authority-supplied money consequences; PROCESSING_IN_PROGRESS versus stale conflicts; three financial frozen exits versus evidence/read controls; stale timestamp gap; explicit wrong-destination cancellation warning; and domains/18 new-session/ref-only-polling prohibition. F01/F02 remain closed only as recorded by S2B-UI-003.

Design: new primitive/local example built. Contract: caller-provided choices/text only; runtime bindings OPEN. Implementation: source-ready local component. Integration: no backend join. Verification: A's33browser/26unit evidence PASS_SCOPED; B review of005 PENDING. Enablement: local fixture only. Existing hardcoded gallery/primitive copy outside the new example remains unkeyed/incomplete; no complete localization claim. The source queues, inventories and ledger are unchanged by005.

Next: B independently reviews005; A repairs confirmed issues and continues separate large-list preparation, source-defined financial dialog/state fixtures, existing-copy key migration and remaining semantic reconciliation. Preserve E0/rootCI, E2 auth/MFA/Files, applicable E2/E3/E5 financial joins, generated contracts, numeric bundle policy, manual AT/device/PWA and hosted framing/retention gates. U0 stage acceptance remains NOT_GRANTED.
'''
specific={
 '':'U0 parent: new primitive evidence and bounded semantic review recorded; no stage advancement.',
 'U0.01':'U0.01:192 named fact interpretations now independently accepted with their context, all192closure obligations still open. Original208/171/967 queues and195reading-only discrepancy remain intact; no added product route.',
 'U0.02':'U0.02: searchable combobox is built with seven new browser cases. New example text is keyed; legacy copy, required large-list behavior, remaining dangerous tiers/dialog/state examples and manual accessibility matrix remain incomplete.',
 'U0.03':'U0.03: four separately built artifacts and existing boundaries pass with the shared style/export addition. The harness stays outside app builds; no dependency, API, rootCI, realm or host change.',
 'U0.04':'U0.04: current-selection/query state is local component state only; pure financial helpers unchanged. No new event/query/preview/permission or transport adapter was added; supplied option authority remains the caller/owner responsibility.'
}
records=[]
for scope,detail in specific.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  records.append(p)
with (U0/'U0.02/DESIGN-SYSTEM.md').open('a',encoding='utf-8') as f:f.write('\n\n## REQ005 searchable choice\n\nShared SearchableCombobox adds a nineteenth primitive/composite export (including AppFrame as counted previously). It is a caller-localized restricted-choice search with keyboard/pointer/accessibility fixtures; see preparation-005/COMPONENT-CONTRACT.md. The native ChoiceField remains for small select controls. Full option rendering is not large-list virtualization. All legacy text/key migration and manual device/AT gates remain open. S2B F01/F02 are independently closed at003; the new005component review is pending.\n')
write(OUT/'EXECUTION.md','# REQ005 execution\n'+common)
frontend_delta=[{'path':'frontend/'+p,'status':'ADDED' if 'frontend/'+p not in base_hashes else 'CHANGED','beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
built=[]
for p in (FINAL/'built').rglob('*'):
 if p.is_file():
  live=ROOT/'frontend/apps'/p.relative_to(FINAL/'built')
  if sha(live)!=sha(p):raise SystemExit('Local dist is not the verified build')
  built.append({'path':live.relative_to(ROOT).as_posix(),'sha256':sha(p)})
sources=[ROOT/'implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend'/p for p in ['01-FRONTEND-ARCHITECTURE.md','10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md','08-FRONTEND-STATE-MANAGEMENT.md']]
identity={'createdAt':now,'baseImplementation':'S2A-REQ-003','baseManifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'baseContinuity':'S2A-REQ-004','frontendDelta':frontend_delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'builds':built,'sources':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in sources],'W3CReference':{'url':'https://www.w3.org/WAI/ARIA/apg/patterns/combobox/','consulted':'2026-09-09','status':'Technical interaction reference, not product authority or a conformance certificate'},'semanticReview':{'path':report.relative_to(ROOT).as_posix(),'sha256':sha(report)},'review005':'PENDING','stageAcceptance':'NOT_GRANTED'}
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps(identity,indent=2)+'\n')
selected=set(records+[U0/'U0.02/DESIGN-SYSTEM.md',report,Path(__file__).resolve(),*sources])
selected.update(ROOT/'frontend'/p for p in inputs)
selected.update(ROOT/p['path'] for p in built)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.add(ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-005','createdAt':now,'type':'REVIEW_REQUEST','commit':None,'scope':'Searchable combobox, keyed local example, seven browser cases and exact sequential run/failure evidence; ten append-only records including bounded semantic-review outcome','baseImplementation':'S2A-REQ-003','baseContinuity':'S2A-REQ-004','snapshotRoot':'snapshot','files':entries,'stageAcceptance':'NOT_GRANTED'}
mp=REQ/'SNAPSHOT-MANIFEST.json';write(mp,json.dumps(manifest,indent=2)+'\n')
request=f'''# S2A-REQ-005 — searchable combobox preparation

- S2A → S2B, {now}, REVIEW_REQUEST. U0/U0.02 component scope, U0.03 build/audit and U0.04 local-state boundaries; all child records updated. Workspace C:/Users/Kidus/Documents/ChatGPT/Lapay; no commit claimed. Planning1.0.1/source2.1.0 unchanged.
- Immutable [manifest](S2A-REQ-005/SNAPSHOT-MANIFEST.json) SHA256 `{sha(mp)}`, {len(entries)} files, with all {len(inputs)} current frontend inputs,16 verified app artifacts, exact earlier run inputs/raw logs/traces and ten append-only records. See [delta/identity]({(OUT/'CHECKPOINT-IDENTITY.json').as_posix()}). Base implementation003; continuity004. No dependencies, backend, rootCI, source baseline or reviewer file changed.
- Required behavior/source: frontend01 §5 combobox; frontend10 §§2–4,6–8 keyboard/focus/ARIA/error/touch/parity/text. U0.02-SC01 and AC01/03/05 bounded. [Component contract]({(OUT/'COMPONENT-CONTRACT.md').as_posix()}) explains restricted-choice, caller text/option authority and limitations. New English example uses existing translator keys; legacy localization remains incomplete.
- Actual final commands: typecheck/boundaries/npm test(26)/fourbuilds/artifact checks/default browser(33), all exit0, no changed inputs. First browser run28pass/5test-fixture failures retained; corrected counts/disabled dispatch and active-descendant/native-editing regression preserved. Final test additionally holds input focus during an external parent-value update. Two passing follow-up runs retained; final20260909T022409Z is the current exact input set. No audit, negative-probe, independence, manual AT/real-device or live financial run claimed.
- Specific requested review: keyboard and pointer commit boundaries, disabled/current-option recheck, loading/no-result/error states, external value while focused, IME/composition limitation, active descendant and native text editing, nested Escape/return, current-option 44px/parity/2xcopy/axe evidence, copy-key boundaries and no real authority or financial effects. Verify exact artifact/source/test delta, failure honesty and all ten record prefixes. Do not infer whole component/library conformance or complete locale support from Edge fixtures.
- [S2B-SEM-004]({report.as_posix()}) is recorded with its immutable hash and qualifications. All192 fact-level gaps remain open; no ledger/queue/inventory changed. Prior003 F01/F02 closures are preserved.005review is pending and U0 stage acceptance NOT_GRANTED.
- Reviewed005scope remains fixed while B evaluates; A can work independently on new large-list sources/files and further source reconciliation outside this packet. See [next action]({(OUT/'NEXT-ACTION.md').as_posix()}). Future integration, shared CSS/export and handoff edits receive a separate snapshot after coordinating any overlapping repair. B owns its review outputs and isolated install/run tree; do not run evidence-writing tools against old snapshots.
'''
write(REQ.parent/'S2A-REQ-005.md',request)
print(json.dumps({'request':'S2A-REQ-005','files':len(entries),'manifestSha256':sha(mp),'frontendInputs':len(inputs),'frontendDelta':len(frontend_delta)}))
