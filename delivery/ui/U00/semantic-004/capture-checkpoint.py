"""Capture a bounded documentation-only checkpoint and append all current UI records once."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
U0=OUT.parent;REQ=ROOT/'supervision/requests/S2A/S2A-REQ-004'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,text):p.write_text(text,encoding='utf-8')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
validation=json.loads((OUT/'VALIDATION.json').read_text(encoding='utf-8'))
if validation['status']!='PASS_IDENTITY_AND_ANCHORS_ONLY':raise SystemExit('Semantic identity/anchor validation must pass first')
for row in validation['inputManifest']:
 if sha(ROOT/row['path'])!=row['sha256']:raise SystemExit('Semantic input changed after validation: '+row['path'])
base=REQ.parent/'S2A-REQ-003';base_manifest=json.loads((base/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'))
if sha(base/'SNAPSHOT-MANIFEST.json')!='8b47d653b450f518a8874f2c369026689475370f6d4419f801f20d45da382c6b':raise SystemExit('Unexpected repair base')
frontend_files=[x for x in base_manifest['files'] if x['path'].startswith('frontend/')]
for row in frontend_files:
 if sha(ROOT/row['path'])!=row['sha256']:raise SystemExit('Application changed during documentation checkpoint')
report=ROOT/'supervision/reviews/S2B/retest-003/S2B-UI-003.md'
if sha(report)!='b44af6cc399d58a2287cca0a3a6c2f843438e3c8f5d385e6bdb1328d3e067afb':raise SystemExit('Independent closure report changed')
REQ.mkdir(parents=True,exist_ok=False)
common=f'''\n\n## S2A-REQ-004: semantic preparation and independent repair closure — {now}

Active planning remains Playbook/Kit 1.0.1 under SUP-007, frozen source 2.1.0. S2A `01a082f0-3a43-7b03-8cdd-bda7bacbb1ae`; reviewer S2B `01a082f0-efb7-7212-9b0f-e44153dc2e62`. Supervisor directed continued U0.01 reconciliation while REQ003 was under review, then remaining source-ready primitives/localization. This is continuing authorized preparation, not stage advancement.

**Review closure:** [S2B-UI-003]({report.as_posix()}) SHA256 `b44af6cc399d58a2287cca0a3a6c2f843438e3c8f5d385e6bdb1328d3e067afb` independently closes S2B-UI-001-F01 and F02 at REQ003 `8b47d653b450f518a8874f2c369026689475370f6d4419f801f20d45da382c6b`. This supersedes the previous retest-pending status without changing historical records. B verified all 398 files, rebuilt identical artifacts, passed its default 26 browser checks plus two original B regressions and observed the repaired targets/consent in CUA. B's unit/audit/negative/independence results were not rerun or relabeled. Closure is limited to those component defects; **U0 stage acceptance remains NOT_GRANTED**.

**S2A-SEM-004:** [Semantic review ledger]({(OUT/'REVIEW-LEDGER.md').as_posix()}) and [fact ledger]({(OUT/'FACT-LEDGER.json').as_posix()}) propose 192 fact-level obligations across 37 exact source units: 67 agent, 29 staff, 41 SaaS, 55 checkout facts. These include 76 field facts, 27 action facts, 29 state facts and specific privacy/role/consequence/error constraints. Every fact has the exact literal source anchor, unit/path/range/text and document identity, applicable authority/role source, original planning selection, fact-specific example or candid implementation gap, owner and closure evidence. Of these, 184 are owned implementation gaps, seven have narrowly identified static examples, and one reconciles expired-session trust precedence with a partial safe shell example. These counts describe preparation, not semantic or implementation completion.

The [208-unit reconciliation queue]({(OUT/'UNIT-RECONCILIATION-QUEUE.json').as_posix()}) preserves every frontend02–05 unit. Thirty-seven have bounded manual facts proposed; 171 others (including structural/reference units) remain NOT_RECONCILED_IN_THIS_CHECKPOINT. Of the selected 37, 25 were outside the original 967-unit U0 queue and 12 were inside it. The [navigation discrepancy]({(OUT/'NAVIGATION-DISCREPANCY.json').as_posix()}) preserves original reading-list vs candidate assignments globally and for each surface. The original 967-unit queue, 172-screen catalogs, 60-unit supplement and planning registers are unchanged. No clause completeness or product-route implementation is inferred from a range overlap or a broad file link.

Source-sensitive decisions are explicit: deposit amount consequences require server authority rather than client money arithmetic; the frozen-exit case has only its three owner exits; PNF-on-behalf evidence stays encouraged, not mandatory by invention; operational activity/onboarding and billed/collected/MRR bases remain distinct; internal frozen/recovery states remain generic Processing to players; cancellation comes from `cancellable: true`; expired-session public-ref wording in frontend/05 is subordinated to its named trust owner domains/18 (fresh session or tenant UI, never ref-only public polling). No new language, business policy, permission expansion, endpoint DTO or backend binding is invented.

**Verification:** `python delivery/ui/U00/semantic-004/build-reconciliation.py` passes exact document/unit hashes, literal anchors, current example anchors and original selection equality, with zero reported identity/anchor errors. This is source/evidence validation only. The initial generator duplicated the docs-engineering path and failed before writing outputs; [retained failure]({(OUT/'BUILD-FAILURE-001.txt').as_posix()}) explains the repair. A Windows output-encoding discovery failure and one backtick-separated source-anchor correction remain in VALIDATION.json. No application, dependency or browser test changed or reran for this documentation checkpoint; all 74 current frontend source/build files still match REQ003.

Design: bounded source proposal. Contract: owner constraints traced; generated/runtime bindings OPEN. Implementation: no application change. Integration: unavailable/gated as before. Verification: identity/anchor checks pass; independent semantic review PENDING. Enablement: no new feature enabled. U0.01-AC01/02/03 gain partial traceability; AC04/05 full product state and assistive-technology journeys remain unrun. All previous deliverable/AC/SC dispositions remain except the independent repair closure and this bounded new evidence.

Next: B reviews REQ004's exact semantic delta, role/privacy/error interpretations and candid gaps; A repairs confirmed semantic defects in a new snapshot. Independently, now that F01/F02 are closed, continue the source-ready searchable keyboard combobox, large-list behavior, required dialog/state examples and shipped-component localization keys, with exact source-based tests and no invented tenant language packs. Finish remaining semantic units in further coherent packets. E0 database readiness gates authenticated fixtures only and does not block these local preparations. E0/E2/E3/E5 joins, complete source allocation, translations, remaining components, manual AT/device/PWA and hosted policy/retention remain open.
'''
dispositions={
 '':'U0 parent: both confirmed repair findings are independently closed. This packet adds documentation only; all children retain their separate incomplete gates.',
 'U0.01':'U0.01: 192 field/action/role/state/consequence facts are proposed at exact source units, with 184 implementation gaps and eight partial examples. The remaining 171 surface units and the original 967-unit semantic debt remain explicit. Independent semantic acceptance pending.',
 'U0.02':'U0.02: F01/F02 closed by S2B-UI-003. Semantic facts identify missing exact/customized/PNF/claim, frozen-exit/on-behalf and checkout confirmation/state examples. No additional primitive or dialog was implemented by this packet. Next build searchable keyboard combobox, then source-ready list/dialog/localization work.',
 'U0.03':'U0.03: source and 16 built artifacts remain byte-identical to REQ003; no tooling/CI/realm/hosting change. Reading-list/candidate discrepancies remain preserved rather than reassigned in shared registers.',
 'U0.04':'U0.04: pure helpers unchanged; live reviewed-context identity, owner state maps, cancellation/refetch/finality and expired-session authorization remain integration obligations. Source ledger does not turn error guidance into an executing adapter.'
}
records=[]
for scope,detail in dispositions.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  records.append(p)
write(OUT/'EXECUTION.md','# S2A-REQ-004 bounded semantic preparation\n'+common+'\nThe review ledger is the readable entry point. FACT-LEDGER.json contains exact evidence joins; VALIDATION.json hashes all consumed inputs. No fixture behavior was tested here.\n')
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'createdAt':now,'baseRequest':'S2A-REQ-003','baseManifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'currentFrontendFilesMatched':len(frontend_files),'frontendChanged':False,'independentRepairReport':{'path':report.relative_to(ROOT).as_posix(),'sha256':sha(report)},'semanticValidationSha256':sha(OUT/'VALIDATION.json'),'stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
selected=set(records+[report,Path(__file__).resolve()])
selected.update(ROOT/r['path'] for r in validation['inputManifest'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-004','createdAt':now,'type':'REVIEW_REQUEST','baseRequest':'S2A-REQ-003','baseManifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'commit':None,'scope':'Documentation-only bounded semantic fact reconciliation and ten append-only records recording independent F01/F02 closure','snapshotRoot':'snapshot','files':entries,'stageAcceptance':'NOT_GRANTED'}
mp=REQ/'SNAPSHOT-MANIFEST.json';write(mp,json.dumps(manifest,indent=2)+'\n')
request=f'''# S2A-REQ-004 — source semantics and repair-closure records

- S2A → S2B, {now}, REVIEW_REQUEST. U0 / U0.01 with all child continuity updates. Actual shared workspace C:/Users/Kidus/Documents/ChatGPT/Lapay; no commit/HEAD claim. Planning1.0.1, source2.1.0 remain current.
- Immutable [manifest](S2A-REQ-004/SNAPSHOT-MANIFEST.json): SHA256 `{sha(mp)}`, {len(entries)} files. Base REQ003 `8b47d653b450f518a8874f2c369026689475370f6d4419f801f20d45da382c6b`; all74 current frontend files match. No app code/build/dependency/test changed; captured three frontend entries are read-only example context.
- Read [semantic review ledger]({(OUT/'REVIEW-LEDGER.md').as_posix()}), then [fact ledger]({(OUT/'FACT-LEDGER.json').as_posix()}), [unit queue]({(OUT/'UNIT-RECONCILIATION-QUEUE.json').as_posix()}) and [navigation discrepancy]({(OUT/'NAVIGATION-DISCREPANCY.json').as_posix()}). Exact source document/unit hashes and anchor validation are in VALIDATION.json. 192 specific obligations across37 source units,184 owned gaps/eight partial examples;171 other frontend02–05 units remain explicitly unreconciled. The original967 queue,172-entry inventory and60 supplement remain unchanged.
- Governing sources: frontend02 §§4–5, frontend03 §§4–5, frontend04 §2A, frontend05 §§3–5; security03 §§5–7; frontend08 monetary-state rule; domains18 trust precedence. Exact fact-level ranges/versions/text are retained. No global count or citation overlap is treated as completion. ACs U0.01-AC01/02/03 partial; AC04/05 full product journeys remain unrun.
- Requested review: check fact semantics against exact anchors/context owners, including assignment/role/privacy, mandatory versus optional evidence, three frozen exits, no client money arithmetic, SaaS metric bases, generic Processing, cancellable projection and expired-session authority precedence. Confirm gaps and limited static examples are candid. Verify original reading/candidate discrepancy and ten record prefixes are preserved. If any fact is overbroad or misses a clause, identify its stable UISEM-004 ID; do not infer full-unit or stage completeness.
- Command actually run: `python delivery/ui/U00/semantic-004/build-reconciliation.py`, PASS_IDENTITY_AND_ANCHORS_ONLY with zero errors; input/output identities recorded. Initial wrong source-root failure and encoding/anchor discovery corrections retained. No runtime/browser/AT/device test ran for this packet. Source hash checks are not semantic acceptance.
- [S2B-UI-003]({report.as_posix()}) closes F01/F02; all ten records now cite the immutable report/hash and preserve prior pending/failure history. Closure does not grant U0 exit/integration. No B report, shared register, source baseline, backend or root CI was edited.
- Scope frozen for B: new semantic-004 evidence and record append. A continues separately with the source-ready combobox/large-list/dialog/localization package now that REQ003 is closed. Each resulting code package receives its own snapshot/test evidence. Remaining semantic/live integration/manual-device/hosting gates stay OPEN; no new tenant language/policy/endpoint is invented.
'''
write(REQ.parent/'S2A-REQ-004.md',request)
print(json.dumps({'request':'S2A-REQ-004','files':len(entries),'manifestSha256':sha(mp),'frontendUnchangedFiles':len(frontend_files)}))
