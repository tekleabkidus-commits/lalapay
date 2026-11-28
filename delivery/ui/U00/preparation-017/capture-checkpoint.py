"""Freeze tested helper-copy preparation and append ten owned continuity records."""
from pathlib import Path
import csv, datetime, hashlib, json, shutil, subprocess
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent; FRONT=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-017'; BASE=REQ.parent/'S2A-REQ-016'
FINAL=OUT/'20260909T055549Z'; BASE_SHA='c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,value): p.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,text): p.write_text(text,encoding='utf-8')
if REQ.exists(): raise SystemExit('Immutable017 already exists')
mp=BASE/'SNAPSHOT-MANIFEST.json'
assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']}
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text())
assert result['status']=='PASS_SCOPED' and not result['changedInputs']
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert '107 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
assert "setNotice('updated')" in (FRONT/'apps/agent-portal/src/App.tsx').read_text()
for evidence in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=FRONT/'.verification'/f'preparation-017-{evidence.name}'/'frontend'
 for rel,h in json.loads((evidence/'INPUT-MANIFEST.json').read_text()).items():
  assert sha(work/rel)==h
  p=evidence/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());aspects=source['unitAspects']
for r in source['registerInputs']:assert sha(ROOT/r['path'])==r['sha256']
for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records']:assert sha(ROOT/r['path'])==r['fileSha256']
for name in ['B015-DISPOSITION.json','B016-DISPOSITION.json']:
 disposition=json.loads((OUT/name).read_text());report=ROOT/disposition['reportPath'];manifest=ROOT/disposition['manifestPath']
 assert sha(report)==disposition['reportSha256'] and sha(manifest)==disposition['manifestSha256']
 report_files=json.loads(manifest.read_text())['files'];assert len(report_files)==disposition['verifiedFiles']
 assert all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in report_files)
backup=FRONT/'.verification/preparation-017-previous-live-dist'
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
common=f'\n\n## REQ017 — supplied withdrawal dialogs, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\n'
details={'':'Parent: source-defined withdrawal fixture reviews and verified B015/B016 dispositions; no U0 acceptance.','U0.01':'Twelve bounded aspects/80 exact source units; B01697 interpretations scoped-pass;289 facts/57 units/151 unnamed units; implementation gaps OPEN.','U0.02':'Withdrawal reasons, unpaid/claim dialogs, keyed copy and private versions; more financial dialogs remain.','U0.03':'Four builds/artifacts/boundaries pass; dependencies/root CI unchanged.','U0.04':'Four-state local action map, stale/scope/reason invalidation; generated map/auth/intent/transport remain open.'}
records=[]; prefixes={}
for scope,detail in details.items():
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes(); assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f: f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before); records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes)
write(OUT/'EXECUTION.md','# Supplied withdrawal-dialog execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews immutable017 source/code/tests, private versions, reason outcome/consent, missing-proof and scope states. A continues independent exact backoffice source reconciliation, then remaining frozen/on-behalf/checkout dialogs, static metadata and other U0 gaps. Preserve owner gates and never infer stage acceptance.\n')

git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()}
save(OUT/'GIT-IDENTITY.json',identity)
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h]
assert len(delta)==7 and len(inputs)==105
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-017','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B012Retest':'PASS_SCOPED_F01_CLOSED','B013Review':'PASS_SCOPED_NO_FINDINGS','B014Review':'PASS_SCOPED_NO_FINDINGS','B015Review':'PASS_SCOPED_NO_FINDINGS','B016Review':'PASS_SCOPED_NAMED_INTERPRETATIONS_ONLY','B017Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/a['path'] for a in aspects]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-012/S2B-UI-012.md',ROOT/'supervision/reviews/S2B/retest-012/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-013/S2B-UI-013.md',ROOT/'supervision/reviews/S2B/review-013/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-014/S2B-UI-014.md',ROOT/'supervision/reviews/S2B/review-014/REPORT-MANIFEST.json'])
selected.update(ROOT/r['path'] for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records'])
selected.update([ROOT/'supervision/reviews/S2B/review-015/S2B-UI-015.md',ROOT/'supervision/reviews/S2B/review-015/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-016/S2B-SEM-016.md',ROOT/'supervision/reviews/S2B/review-016/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-016/FACT-REVIEW.csv'])
selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False); entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT); target=REQ/'snapshot'/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-017','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-016','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Supplied withdrawal reviews, reason outcomes, private versions, four-state map, twelve exact source aspects, ten browser cases, B015/B016 dispositions and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
save(REQ/'SNAPSHOT-MANIFEST.json',manifest)
write(REQ.parent/'S2A-REQ-017.md',f"""# S2A-REQ-017 — supplied withdrawal dialogs

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,105 frontend inputs,seven deltas and{len(built)} artifacts. Review grouped reason/outcome examples, assigned/processing action map, unpaid confirmation/payout-reference path, hard duplicate/missing-proof gates, private version/material-copy consent invalidation, editor focus and removed-scope/claimed/frozen privacy. FIELD-CONTRACT maps source facts and remaining owner joins. No transport, real reveal/Files policy, routing calculation or financial transition is invented.

Prototype054507Z passed ten new browser cases,30units,clean install and checks. Two explicit post-prototype copy strings changed: redirect exhaustion/no replacement leads to cancellation; required proof has no accepted attachment. INTEGRATION.json pins all seven deltas and those exact strings; canonical browser port only differs. Final055549Z passes107browser/30units/all six commands with unchanged inputs. Prototype/final exact inputs, raw histories and screenshots preserved. Twelve bounded aspects/80 exact context/source units and all ten normal record appends captured. B015/B016 scoped passes verified across1003/174 files; B016 all97 implementation statuses remain OPEN,289 facts across57/208 units and151 without named facts. Original192/37/171 records,967 queue and195 discrepancy remain unchanged; SEM004 stays paired with its agent-review attribution erratum. No whole-unit/stage/newaudit/independence/actual AT/device/IME/authenticated qualification. U0 NOT_GRANTED. A continues independent source preparation while B reviews this immutable packet.
""")

assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-017','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
