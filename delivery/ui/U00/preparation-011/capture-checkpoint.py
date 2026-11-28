"""Freeze bounded existing app copy work with exact evidence and ten additive records."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;FRONTEND=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-011';FINAL=OUT/'20260909T041137Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,text):p.write_text(text,encoding='utf-8')
if REQ.exists():raise SystemExit('Immutable011 already exists')
result=json.loads((FINAL/'RESULTS.json').read_text())
if result['status']!='PASS_SCOPED' or result['changedInputs']:raise SystemExit('Final verification not passing')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
if any(sha(FRONTEND/p)!=h for p,h in inputs.items()):raise SystemExit('Live source differs from tested source')
base=REQ.parent/'S2A-REQ-010';mp=base/'SNAPSHOT-MANIFEST.json'
if sha(mp)!='3ae8a01492010a2ff7e1c4f1635de521ff848b20ca56a0180538d0d359e8f395':raise SystemExit('010 manifest mismatch')
base_hashes={row['path']:row['sha256'] for row in json.loads(mp.read_text())['files']}
for rel,h in base_hashes.items():
 if sha(base/'snapshot'/rel)!=h:raise SystemExit('010 snapshot mismatch')
work=FRONTEND/'.verification/preparation-011-20260909T041137Z/frontend'
for rel,h in inputs.items():
 if sha(work/rel)!=h:raise SystemExit('Tested tree identity changed')
 target=FINAL/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
backup=FRONTEND/'.verification/preparation-011-previous-live-dist'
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

## REQ011 — agent root and interaction copy, {now}

Agent App and InteractionGallery use 120 typed presentation keys: 93 root keys, including 18 preserved original names and 75 new keys, plus 27 gallery keys. This adds 102 keys. Optional partial caller packs preserve default English. App is separated from its own bootstrap and forwards only its gallery pack. Six data-state and seven intent-phase labels map from unchanged structural values. Revision uses keyed interpolation. The selected-player sentence interpolates an already-masked application fixture and separately keyed method display; no private account data is embedded in the catalog. Reference identifiers, decimal/currency values, timestamp, routes, controls and state-machine inputs remain structural. Existing combobox/collection catalogs and all shared/API/financial helpers remain unchanged.

The exact-deposit fixture's reviewedContextId includes the displayed consequence, player/method context and affirmation. Changing this reviewed copy clears checkbox consent and restores Cancel. Unrelated draft input survives. This is a local display/consent pattern, not an authorized financial command. No language catalog, approved translation, tenant endpoint, locale authority, backend, root CI, dependency or source-baseline change. Three bounded source aspects are bound in SOURCE-CONTRACT.json (SRC070-U0020, SRC079-U0019 and SRC079-U0021); no whole-unit or original semantic queue change.

Actual verification: final prototype 20260909T040951Z passes clean install, types, boundaries, 26 units, four builds/artifacts and four new browser cases. Full 20260909T041137Z passes 74 browser tests, 26 units and all six commands with changedInputs empty. Six integrated application/harness inputs match the final prototype bytes; canonical browser test differs only in local port/newline serialization. New tests use actual doubled root/gallery/shared packs at 390/800/1280, fixed-page control parity, associated field error/summary links, native drawer/tabs/revision, exact amount/reference/masked context, accessible confirmation, nested copy expansion, unchanged data-state controls and unchanged intent loss/MFA/conflict/reconfirmation/purge behavior. Changed-copy consent reset preserves the local draft. Horizontal layout, 44px targets and serious/critical axe checks pass. S2A inspected final mobile/desktop expanded confirmation captures. No new audit, negative-boundary/build-independence, real AT/device/IME, approved-translation or authenticated financial qualification is claimed.

Retained corrections: before execution, AST inspection found four existing camelCase t() key arguments misclassified as copy. Original generated files/ledger remain in draft-extraction-01; the extractor now skips existing t() arguments. Prototype 040341Z passed one new browser case and failed three at an invalid exact DOM-text locator for the amount cell with an aria-hidden mobile card-label span. Exact accessible-cell selection passes all four in 040535Z. Source review then separated the masked player from catalog text into an interpolated application value. Prototype 040814Z passed one and failed three only at the earlier nested-expansion expected sentence; the new method key and outer template each expand under the all-keys test pack. Corrected exact expected copy passes all four in 040951Z. Every attempt, input set, stream and trace remains; no failed run is relabeled passing. Root extraction line numbers explicitly use text after removal of the old inline catalog, with original full source bound by its hash. The 18 old key names are preserved. COPY-CONTRACT.md and DRAFT-CORRECTIONS.md explain these boundaries.

S2B-UI-010 is PASS_SCOPED, high confidence, no confirmed finding. Report SHA256 ed53156f6d1623e5d75a01be5d6042e1722e008dd87788bd246c4f8a57ed0990; manifest SHA256 6728eedfc2822ac011dabd9057f428284d6069fbe65efefe520ed0df8d6b6745, all 629 files verified by A. B independently verified 438 request files and 102 source/artifact identities, all 103 keys/105 original occurrences, 70 browser tests/26 units and seven additional probes. Ten matched old/new built body/control states are equal. Individual consequence/context/affirmation changes and reverts reset consent; unrelated/equal packs preserve it. B visuals, actual caller-pack CUA, three bounded source aspects and ten paired records pass. Six probes collect empty console/page-error arrays; the seventh has no separate console-clean assertion. No whole-unit/fact rerun, new audit/AT/device/IME/auth or stage acceptance. All earlier named 003/006/008 repairs, 009 scoped pass and SUP-R002 remain intact, including previously disclosed producer/reviewer setup limitations.

SEM004 remains paired with attribution erratum SHA256 7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417 as agent semantic source/text review by Codex S2B, never human or qualified-owner review. All 192 qualified fact interpretations and 192 implementation/integration gaps remain, distinct from 124 inventory gaps. The 171 remaining surface units, 967-unit queue and 195 reading-only discrepancy are unchanged.

Design/contract: explicit application copy packs and structural display parameters. Implementation: agent root/gallery keys and bootstrap separation. Integration: no tenant-language or authenticated service binding. Verification: A 74 browser/26 unit tests plus listed checks; independent B011 review pending. Enablement: local fixtures only. Continue API/helper copy, static metadata/child pack gaps, remaining exact-source dialogs/states and U0.01 reconciliation. E0 registry gates authenticated runtime fixtures, not preparation. Generated contracts, E2 auth/MFA/Files, applicable E2/E3/E5 financial joins, cache/bundle policy, AT/device/PWA and deployed framing/retention remain open. Frozen source 2.1.0 and adopted Playbook/Kit 1.0.1 govern. U0 acceptance NOT_GRANTED.
'''
details={'':'U0 parent: bounded agent presentation checkpoint; no stage advancement.','U0.01':'Three source aspects joined; inventories,192facts and queues unchanged.','U0.02':'102additional keys and explicit masked/revision interpolation; no new primitive count or domain financial dialog acceptance.','U0.03':'Agent bootstrap/component split keeps independent artifacts; test-only harness is outside app builds. No dependency/rootCI changes.','U0.04':'Display labels wrap unchanged structural states; reviewed-copy changes clear consent. No helper, authority, transport or financial-intent behavior change.'}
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
write(OUT/'EXECUTION.md','# REQ011 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B independently reviews immutable011. A repairs confirmed findings in a successor and continues API/helper copy, static shell/child pack gaps, remaining source-defined financial dialogs/states and semantic reconciliation. Preserve all source qualifications, queues and owner gates; no stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()},indent=2)+'\n')
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-011','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B008Retest':'PASS_SCOPED_F01_F02_CLOSED','B009Review':'PASS_SCOPED_NO_FINDINGS','B010Review':'PASS_SCOPED_NO_FINDINGS','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text())
selected=set(records+built+[ROOT/a['path'] for a in source['unitAspects']]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-008/S2B-UI-008.md',ROOT/'supervision/reviews/S2B/retest-008/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-009/S2B-UI-009.md',ROOT/'supervision/reviews/S2B/review-009/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-010/S2B-UI-010.md',ROOT/'supervision/reviews/S2B/review-010/REPORT-MANIFEST.json'])
selected.update(FRONTEND/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-011','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-010','snapshotRoot':'snapshot','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'102additional agent/gallery copy keys,structural interpolation,three source aspects,four browser cases and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
request_manifest=REQ/'SNAPSHOT-MANIFEST.json';write(request_manifest,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-011.md',f'''# S2A-REQ-011 — agent root and interaction copy

S2A → S2B, {now}. Immutable manifest SHA256 `{sha(request_manifest)}`; {len(entries)} files, {len(inputs)} frontend inputs, {len(delta)} deltas, {len(built)} artifacts. Exact raw prototype/full evidence, extraction ledger, corrections, screenshots, three source aspects and ten paired record appends are captured.

Review 120 typed keys (18 preserved/102 new), optional agent root/gallery packs, unchanged defaults and structural state/amount/reference/masked data, revision/player/method interpolation and changed-copy consent reset. Bootstrap remains app-local. No shared component, dependency, collection, API/financial helper, backend, root CI or baseline change. Root extraction line numbers use the documented post-inline-catalog-removal text; do not mistake them for original full-file line numbers.

Final prototype 040951Z passes four new browser/26 unit tests and checks. Full 20260909T041137Z passes 74 browser/26 unit tests and all six commands, changedInputs empty. Six integrated app/harness files equal final prototype bytes. Preserve pre-execution key classification correction,040341Z amount-locator failure and040814Z stale nested-copy expectation failure, with exact inputs/results/traces. No failed run is passing evidence. Final corrected cases cover visible layout, keyboard, values and unchanged local recovery transitions. No new audit/independence/AT/device/IME/approved tenant localization or authenticated financial claim.

All ten records add B010 scoped pass and exact report/629-file manifest verification, maintaining earlier closures and remaining gates. B011 review pending; U0 NOT_GRANTED. SEM004 stays paired with its attribution erratum; all192qualifications/gaps,124inventory gaps,171remaining units and967queue/195reading-only discrepancy remain unchanged. A continues remaining source-ready work in a separate successor.
''')
print(json.dumps({'request':'S2A-REQ-011','files':len(entries),'manifestSha256':sha(request_manifest),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
