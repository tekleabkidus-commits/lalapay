"""Freeze tested helper-copy preparation and append ten owned continuity records."""
from pathlib import Path
import csv, datetime, hashlib, json, shutil, subprocess
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent; FRONT=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-013'; BASE=REQ.parent/'S2A-REQ-012'
FINAL=OUT/'20260909T044131Z'; BASE_SHA='371c32f59d774fa4b5ba1913c83a96aeea9904d2919b08ff62da0dd64f9736cc'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,value): p.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,text): p.write_text(text,encoding='utf-8')
if REQ.exists(): raise SystemExit('Immutable013 already exists')
mp=BASE/'SNAPSHOT-MANIFEST.json'
assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']}
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text())
assert result['status']=='PASS_SCOPED' and not result['changedInputs']
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert '80 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
assert "setNotice('updated')" in (FRONT/'apps/agent-portal/src/App.tsx').read_text()
work=FRONT/'.verification/preparation-013-20260909T044131Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h
 p=FINAL/'inputs/frontend'/rel; p.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(work/rel,p)
reg=ROOT/'implementation-playbook-1.0.1/registers'
units={r['unit_id']:r for r in csv.DictReader((reg/'SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
docs={r['doc_id']:r for r in csv.DictReader((reg/'SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig',newline=''))}
aspects=[]
for uid,filename,aspect,gap in [
 ('SRC070-U0017','01-FRONTEND-ARCHITECTURE.md','Optional display-only title/guidance by valid HTTP catalog code or UNKNOWN; safe support reference and operational metadata preserved.','Generated authenticated envelopes and production localization delivery remain open.'),
 ('SRC070-U0020','01-FRONTEND-ARCHITECTURE.md','Existing helper defaults and fixture labels have keyed caller copy; semantic identity and state survive pack replacement.','Remaining child pack interfaces, shell metadata, tenant pack delivery and full localization acceptance remain open.'),
 ('SRC079-U0021','10-ACCESSIBILITY-AND-RESPONSIVENESS.md','Expanded helper/fixture copy exercised at 390, 800 and 1280; null display is keyed while non-null decimal formatting remains unchanged.','No new approved language, locale/timezone provider, actual assistive technology or device qualification.')]:
  row=units[uid]; path=ROOT/'implementation-playbook-1.0.1/reference/baseline-2.1.0'/docs[row['doc_id']]['source_path']
  assert sha(path)==docs[row['doc_id']]['sha256']
  exact='\n'.join(path.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])])
  assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
  aspects.append({'unitId':uid,'docId':row['doc_id'],'path':path.relative_to(ROOT).as_posix(),'fileSha256':sha(path),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256'],'boundedPreparationAspect':aspect,'remainingOwnedGap':gap,'wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'})
source={'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':[{'path':(reg/n).relative_to(ROOT).as_posix(),'sha256':sha(reg/n)} for n in ['SOURCE-UNITS.csv','SOURCE-DOCUMENTS.csv']],'unitAspects':aspects,'status':'THREE_BOUNDED_PREPARATION_ASPECTS_ONLY'}
save(OUT/'SOURCE-CONTRACT.json',source)
backup=FRONT/'.verification/preparation-013-previous-live-dist'
assert not backup.exists()
built=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist'; live=FRONT/'apps'/app/'dist'; dst=backup/app/'dist'
 assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve())
 dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists(): shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src); assert sha(target)==sha(p); built.append(target)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
common=f'''

## REQ013 — helper display copy, {now}

Existing ERROR_CATALOG operational metadata remains unchanged. mapProblem accepts an optional display pack keyed by valid HTTP code or UNKNOWN plus a generic allowlisted-field message; backend message/detail/status/retryable never select copy or recovery. Non-HTTP entries retain UNKNOWN mapping. Only string overrides select display text, otherwise the existing English falls back. Unknown and field defaults now have explicit keys. stateFixtures returns immutable title/detail projections over eight unchanged fixture ids/states; the default records remain immutable. The developer fixture notice has an explicit key. formatMoney has optional keyed null-display copy, preserving null versus zero and all non-null decimal formatting. There is no new i18n engine or dependency.

Agent App and its gallery forward caller problem/state packs. Existing semantic notice repair012 remains present. The test-only app harness expands all HTTP/default/fixture copy and replaces packs while a local intent is pending. No tenant language, policy, endpoint, authenticated identity, permission or financial authority is invented. No client money arithmetic or live action was added. These are three bounded aspects of SRC070-U0017, SRC070-U0020 and SRC079-U0021, with exact source text/file/register hashes in SOURCE-CONTRACT.json; no whole-unit or semantic-queue acceptance is claimed.

Isolated prototype20260909T043038Z passed clean install, types, boundaries,30 unit tests, four builds/artifact checks and three new browser cases. Seven canonical helper/application/unit files match exact prototype input bytes. The browser test additionally gained actual offscreen skip-link geometry and viewport screenshots after the prototype, plus canonical port/newline changes; INTEGRATION.json records this distinction. Full run20260909T044131Z passed80 browser and30 unit tests and all six commands with changedInputs empty. The four new unit cases verify operational metadata for every HTTP code, unknown/non-HTTP and field allowlist behavior, immutable fixture projections and null versus zero/exact formatting. Browser cases at390/800/1280 exercise mapped messages, all eight states, safe support details, pending intent through pack replacement/default fallback, targets, overflow and axe. S2A inspected mobile/desktop element and actual viewport captures. Actual skip-link geometry remains offscreen; the whole-element capture artifact is documented. Long native select text can truncate in the closed control while full copy remains in its options and associated visible notice. No application styling changed.

Complete prototype and full-run inputs, raw streams, results, screenshots, final artifacts, draft/integration scripts and identity history are preserved. The older unexecuted helper adapter based on011 is preserved under draft-before-notice-repair and was never integrated; adapters were regenerated from repaired012 before the successful prototype. The earlier directory-check setup error remains disclosed in PLAN.md/012history. No new audit, negative boundary/build independence, console-clean, IME, actual assistive technology/device, approved localization or authenticated financial qualification is claimed.

B011 F01 is locally repaired in immutable012 (manifest371c32f59d774fa4b5ba1913c83a96aeea9904d2919b08ff62da0dd64f9736cc); B012 retest is pending at this checkpoint and no closure is inferred. Prior003/006/008 named repairs,009/010 scoped passes and SUP-R002 remain intact. SEM004 remains paired with attribution erratum7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417 as agent source/text review by Codex S2B, never human/qualified-owner review. All192 qualified interpretations and192 implementation/integration gaps remain, distinct from124 inventory gaps. The171 remaining surface units,967 queue and195 reading-only discrepancy are unchanged.

Design/contract: optional display adapters over existing semantic keys. Implementation: six existing source/harness files plus two new test files. Integration: local fixtures only. Verification: A scoped pass; independent B013 pending. Enablement: no production enablement. Continue remaining child copy interfaces/static metadata, source-defined financial dialogs/states and U0.01 reconciliation. E0 registry gates authenticated runtime fixtures, not UI preparation. Generated contracts,E2 auth/MFA/Files, applicable E2/E3/E5 financial joins, cache/bundle, AT/device/PWA and deployed framing/retention stay open. Frozen source2.1.0 and adopted Playbook/Kit1.0.1 govern. U0 acceptance NOT_GRANTED.
'''
details={'':'Parent: bounded helper display preparation; no stage closure.','U0.01':'Three exact source aspects bound; no inventory, fact-ledger or queue mutation.','U0.02':'Error/fixture/null copy adapters exercised; child copy and source-defined dialogs remain.','U0.03':'Four builds/artifacts/boundaries pass; dependencies and root CI unchanged.','U0.04':'Error recovery/cache metadata, state ids and pending intent preserved; no transport integration.'}
records=[]; prefixes={}
for scope,detail in details.items():
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes(); assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f: f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before); records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes)
write(OUT/'EXECUTION.md','# Helper-copy execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews immutable013. A continues child pack interfaces, then source-defined financial dialogs/states and exact-source reconciliation. Preserve012 retest status as pending until its final report is verified; repair confirmed findings in successors. No stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()}
save(OUT/'GIT-IDENTITY.json',identity)
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h]
assert len(delta)==8 and len(inputs)==93
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-013','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B012Retest':'PENDING','B013Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/a['path'] for a in aspects]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False); entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT); target=REQ/'snapshot'/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-013','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-012','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Helper display adapters, three exact source aspects, four unit/three browser cases and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
save(REQ/'SNAPSHOT-MANIFEST.json',manifest)
write(REQ.parent/'S2A-REQ-013.md',f'''# S2A-REQ-013 — helper display copy

S2A to S2B, {now}. Immutable manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,93 frontend inputs,8 deltas and{len(built)} artifacts. Review optional code-keyed error copy, immutable fixture display projections, null-format fallback and caller adapters. Check unchanged code/channel/recovery/cache/support/field semantics and unchanged money formatting, state ids and pending intent. The012 semantic notice repair is retained; its B retest remains pending at capture.

Prototype20260909T043038Z: clean install,30 units/types/boundaries/four builds/artifacts and3 new browser cases pass. Final20260909T044131Z:80 browser/30 units and all six commands pass,changedInputs empty. Seven integrated files equal prototype inputs; canonical browser adds actual skip-link geometry/viewport evidence after prototype. Full histories and all ten record appends are included. Three exact source aspects only; no whole-unit/192-fact/queue acceptance. No new audit/independence/console-clean/IME/AT/device/authenticated/approved-language qualification. See COPY-CONTRACT.md and EXECUTION.md for limits and older unexecuted draft history. U0 NOT_GRANTED; A continues source-ready preparation.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-013','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
