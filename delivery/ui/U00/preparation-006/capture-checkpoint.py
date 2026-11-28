"""Freeze the named combobox editing repair and append all five record pairs once."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-006';FINAL=OUT/'20260909T024421Z';BEFORE=OUT/'20260909T024213Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding='utf-8')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
if REQ.exists():raise SystemExit('Immutable packet already exists')
result=json.loads((FINAL/'RESULTS.json').read_text(encoding='utf-8'))
if result['status']!='PASS_SCOPED':raise SystemExit('Final run did not pass')
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text(encoding='utf-8'))
if any(sha(ROOT/'frontend'/p)!=h for p,h in inputs.items()):raise SystemExit('Current inputs differ from tested inputs')
base=REQ.parent/'S2A-REQ-005';base_manifest=json.loads((base/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'));base_hashes={row['path']:row['sha256'] for row in base_manifest['files']}
report=ROOT/'supervision/reviews/S2B/review-005/S2B-UI-005.md';report_manifest=report.with_name('REPORT-MANIFEST.json')
if not report_manifest.exists():raise SystemExit('Wait for B report freeze')
semantic=ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md';erratum=ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md';lead=ROOT/'supervision/reviews/LEAD/SUP-R002-review-attribution.md'
for run in [BEFORE,FINAL]:
 work=ROOT/'frontend/.verification'/f'preparation-006-{run.name}'/'frontend'
 for rel,h in json.loads((run/'INPUT-MANIFEST.json').read_text(encoding='utf-8')).items():
  if sha(work/rel)!=h:raise SystemExit('Retained input changed')
  target=run/'inputs/frontend'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,target)
common=f'''

## REQ006 — native combobox text-focus repair, {now}

S2B-UI-005 requested one P2 repair, S2B-UI-005-F01: native modifier shortcuts and pointer caret placement retained a suggestion after interaction returned to text. B's frozen report SHA256 `{sha(report)}` is at {report.relative_to(ROOT).as_posix()}; its manifest SHA256 is `{sha(report_manifest)}`. The verified early-return line in005 is45; the initial peer message said43. B independently passed the submitted33browser/26unit suite and found four reproductions through additional imported-component probes and the actual built gallery. No stage acceptance resulted.

Implementation006 clears the active suggestion for native caret/selection navigation before the Ctrl/Meta return, and for input pointer/click events. It preserves browser default editing, modifier/AT shortcut dispatch, composition handling, explicit option selection, current/disabled guards, Tab/Escape and nested drawer behavior. The component and one new regression file are the only frontend source deltas relative to005. No dependency, transport, financial-helper, source baseline or root CI change. Planning/Kit1.0.1 and frozen source2.1.0 remain in force.

Actual verification: before20260909T024213Z has33browser passes and5expected failures on unchanged005component bytes (Ctrl+Home, Ctrl+Left, Ctrl+Shift+Left, Ctrl+A, pointer caret placement). After20260909T024421Z has38browser and26unit passes, types/boundaries/fourbuilds/artifact checks all exit0 and unchanged tested inputs. The new tests verify native caret/selection positions, no stale Enter commit and explicit subsequent keyboard/pointer selection. Both raw stream sets, exact inputs, failure traces and built outputs are retained. No new manual AT/device, audit, independence or live/backend run is claimed. B retest of006 is PENDING; F01 remains OPEN pending that retest. Prior003 F01/F02 closures remain unchanged.

SUP-R002 is CLOSED by the lead's additive attribution verification at {lead.relative_to(ROOT).as_posix()}. Pair S2B-SEM-004 (SHA256 `{sha(semantic)}`) with its erratum (SHA256 `{sha(erratum)}`) as agent semantic source/text review by S2B. No human or qualified-owner review is asserted. All192 named interpretations retain their qualifications and all192 fact-level implementation/integration gaps remain OPEN, distinct from124inventory gaps;171surface units and the original967queue/195reading-only discrepancy remain unchanged.

Design: named focus defect repaired. Contract: local restricted-choice component only. Implementation: two-file repair delta. Integration: none. Verification: A passes38browser/26units and listed checks; B retest pending. Enablement: local fixtures only. Remaining U0 work includes large-list draft007 (not part of006), source-defined dialog/state examples, shipped copy keys and source reconciliation; runtime/auth/generated-contract, financial/E2/E3/E5, CI/bundle-policy, AT/device/PWA and hosted framing/retention gates remain OPEN. U0 acceptance NOT_GRANTED.
'''
details={'':'Parent U0 continues bounded preparation; no stage advancement.','U0.01':'No source ledger, queue or inventory content changed. Preserve192 fact qualifications and closure gaps.','U0.02':'Combobox native editing focus repaired; legacy text keys, large-list implementation, remaining dialogs/state examples and manual AT/device qualification remain open.','U0.03':'Four artifacts and boundaries pass. No dependency, host, build realm or CI change.','U0.04':'Only local suggestion-focus state changed; financial intent, uncertainty, permission and realtime contracts are unchanged.'}
records=[]
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  with p.open('a',encoding='utf-8') as file:file.write(common+'\nChild-specific disposition: '+detail+'\n')
  records.append(p)
write(OUT/'EXECUTION.md','# REQ006 execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nS2B independently retests S2B-UI-005-F01 against immutable REQ006. A preserves this packet and repairs confirmed findings in a successor. Continue separate large-list draft007 and its source contract, then source-defined dialog/state examples, keyed shipped copy and remaining semantic reconciliation. No authenticated backend fixture or source-candidate adoption is implied. Stage acceptance remains NOT_GRANTED.\n')
built=[]
for p in (FINAL/'built').rglob('*'):
 if p.is_file():
  live=ROOT/'frontend/apps'/p.relative_to(FINAL/'built')
  if sha(live)!=sha(p):raise SystemExit('Live artifacts differ from final build')
  built.append(live)
delta=[{'path':'frontend/'+p,'beforeSha256':base_hashes.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base_hashes.get('frontend/'+p)!=h]
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
write(OUT/'GIT-IDENTITY.json',json.dumps({'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':git.stdout.decode().strip() if git.returncode==0 else None},indent=2)+'\n')
sources=[ROOT/'implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend'/name for name in ['01-FRONTEND-ARCHITECTURE.md','10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md']]
write(OUT/'CHECKPOINT-IDENTITY.json',json.dumps({'request':'S2A-REQ-006','createdAt':now,'base':'S2A-REQ-005','baseManifestSha256':sha(base/'SNAPSHOT-MANIFEST.json'),'baseAttributionAddendumSha256':sha(REQ.parent/'S2A-REQ-005-ADDENDUM/SNAPSHOT-MANIFEST.json'),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'BReportSha256':sha(report),'BReportManifestSha256':sha(report_manifest),'BRetest':'PENDING','stageAcceptance':'NOT_GRANTED'},indent=2)+'\n')
selected=set(records+built+sources+[report,report_manifest,semantic,erratum,lead,Path(__file__).resolve()])
selected.update(ROOT/'frontend'/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.add(ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md')
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-006','createdAt':now,'type':'REPAIR_REVIEW_REQUEST','commit':None if git.returncode else git.stdout.decode().strip(),'scope':'S2B-UI-005-F01 native text focus repair; two frontend input deltas, exact before/after evidence and ten append-only records','baseImplementation':'S2A-REQ-005','snapshotRoot':'snapshot','files':entries,'stageAcceptance':'NOT_GRANTED'}
mp=REQ/'SNAPSHOT-MANIFEST.json';write(mp,json.dumps(manifest,indent=2)+'\n')
write(REQ.parent/'S2A-REQ-006.md',f'''# S2A-REQ-006 — combobox native text focus repair

S2A → S2B, {now}. New immutable packet for S2B-UI-005-F01; [manifest](S2A-REQ-006/SNAPSHOT-MANIFEST.json) SHA256 `{sha(mp)}`, {len(entries)} files. Base005 plus its attribution addendum remain unchanged. Exact frontend delta: SearchableCombobox.tsx and new combobox-editing-repair.spec.ts. All{len(inputs)}current frontend inputs and16rebuilt artifacts are captured, with exact before/after trees and raw evidence. No source candidate, dependencies, backend, shared root files or B output changed.

Review focus: clearing aria-activedescendant before native modifier caret/selection commands and on input pointer interaction without preventing defaults; native selection/caret positions; Enter does not commit an explored option after returning to text; explicit option selection still commits; all existing guards/IME/Tab/Escape/nested drawer behavior. Before33pass/5expectedfail; after38browser/26units and all six commands pass. See delivery/ui/U00/preparation-006/EXECUTION.md and CHECKPOINT-IDENTITY.json. No audit, independence, actual AT/device or integration rerun claimed. B retest pending; F01 OPEN and stage acceptance NOT_GRANTED.

All five execution/handoff pairs append exact state and lead SUP-R002 attribution closure, preserving older byte prefixes. S2B-SEM-004 remains paired with its erratum as agent semantic source/text review;192named qualifications and all192implementation gaps remain. Large-list007 is a separate unexecuted draft outside this packet. Keep reviewed006 inputs immutable; B tests a new isolated copy. A continues independent authorized preparation and returns any further shared implementation in a successor checkpoint.
''')
print(json.dumps({'request':'S2A-REQ-006','files':len(entries),'manifestSha256':sha(mp),'frontendInputs':len(inputs),'frontendDelta':len(delta),'BReportSha256':sha(report),'BReportManifestSha256':sha(report_manifest)}))
