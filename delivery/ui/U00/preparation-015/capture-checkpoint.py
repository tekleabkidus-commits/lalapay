"""Freeze tested helper-copy preparation and append ten owned continuity records."""
from pathlib import Path
import csv, datetime, hashlib, json, shutil, subprocess
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent; FRONT=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-015'; BASE=REQ.parent/'S2A-REQ-014'
FINAL=OUT/'20260909T052150Z'; BASE_SHA='2ac88a106e5bf2bce6e26742d41d5c3a9d98dd2769662866471b8a148e5a1ab5'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,value): p.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,text): p.write_text(text,encoding='utf-8')
if REQ.exists(): raise SystemExit('Immutable015 already exists')
mp=BASE/'SNAPSHOT-MANIFEST.json'
assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']}
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text())
assert result['status']=='PASS_SCOPED' and not result['changedInputs']
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert '97 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
assert "setNotice('updated')" in (FRONT/'apps/agent-portal/src/App.tsx').read_text()
for evidence in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=FRONT/'.verification'/f'preparation-015-{evidence.name}'/'frontend'
 for rel,h in json.loads((evidence/'INPUT-MANIFEST.json').read_text()).items():
  assert sha(work/rel)==h
  p=evidence/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());aspects=source['unitAspects']
for r in source['registerInputs']:assert sha(ROOT/r['path'])==r['sha256']
for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records']:assert sha(ROOT/r['path'])==r['fileSha256']
for name in ['B013-DISPOSITION.json','B014-DISPOSITION.json']:
 disposition=json.loads((OUT/name).read_text());report=ROOT/disposition['reportPath'];manifest=ROOT/disposition['manifestPath']
 assert sha(report)==disposition['reportSha256'] and sha(manifest)==disposition['manifestSha256']
 report_files=json.loads(manifest.read_text())['files'];assert len(report_files)==disposition['verifiedFiles']
 assert all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in report_files)
backup=FRONT/'.verification/preparation-015-previous-live-dist'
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
common=f'\n\n## REQ015 — supplied deposit dialogs, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\n'
details={'':'Parent: source-defined deposit fixture reviews and B013/B014 dispositions; no U0 acceptance.','U0.01':'Twelve bounded aspects and30 exact context/source units; original queues/facts unchanged.','U0.02':'Editable consent, exact/custom/PNF reviews and supplied error/terminal states; more financial dialogs remain.','U0.03':'Four builds/artifacts/boundaries pass; dependencies/root CI unchanged.','U0.04':'Four-state local constants map and draft invalidation; full generated map/auth/intent/transport integration remains open.'}
records=[]; prefixes={}
for scope,detail in details.items():
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes(); assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f: f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before); records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes)
write(OUT/'EXECUTION.md','# Supplied deposit-dialog execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews immutable015, including unchanged earlier tests and new editable-context cases, source-supplied money semantics and state qualifications. A continues016 agent inventory reconciliation and remaining withdrawal/frozen/on-behalf/checkout dialogs, static metadata and other U0 gaps. Preserve all evidence/owner gates and never infer stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()}
save(OUT/'GIT-IDENTITY.json',identity)
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h]
assert len(delta)==9 and len(inputs)==100
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-015','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B012Retest':'PASS_SCOPED_F01_CLOSED','B013Review':'PASS_SCOPED_NO_FINDINGS','B014Review':'PASS_SCOPED_NO_FINDINGS','B015Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/a['path'] for a in aspects]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-012/S2B-UI-012.md',ROOT/'supervision/reviews/S2B/retest-012/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-013/S2B-UI-013.md',ROOT/'supervision/reviews/S2B/review-013/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-014/S2B-UI-014.md',ROOT/'supervision/reviews/S2B/review-014/REPORT-MANIFEST.json'])
selected.update(ROOT/r['path'] for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records'])
selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False); entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT); target=REQ/'snapshot'/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-015','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-014','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Supplied deposit reviews, editable consent, four-state map, twelve exact source aspects, nine browser cases, B013/B014 dispositions and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
save(REQ/'SNAPSHOT-MANIFEST.json',manifest)
write(REQ.parent/'S2A-REQ-015.md',f"""# S2A-REQ-015 — supplied deposit dialogs

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,100 frontend inputs,nine deltas and{len(built)} artifacts. Review exact/custom/PNF local examples, supplied decimal consequences, edited draft/consent invalidation without native focus loss, stale/fresh/terminal handling and explicit four-state action map. Full state map/authority/intent/transport/late manual entry remain open. FIELD-CONTRACT maps fields and API owner joins; no route/preview DTO, policy or client financial arithmetic is invented. Submitted never auto-expires; awaiting detail alone may expire.

Prototype051250Z passes eight new cases/30units/clean install/checks. First canonical051543Z passes97browser/30units/all six commands with unchanged inputs, including new exact-review, console/page-error and native action-viewport assertions. Final two-file map delta is preserved in FINAL-ACTION-MAP; final052150Z again passes97browser/30units/all six commands with unchanged inputs. Both full input sets and raw histories are included. Twelve bounded aspects/30 exact source/context units and all ten normal record appends captured. Verified B013/B014 scoped passes appended by reference, including legacy immutability and reviewer-history qualifications. No whole-unit/192-fact/queue/stage acceptance; no new audit/independence/actual AT/device/IME/authenticated qualification. Separate016 reconciliation draft excluded. U0 NOT_GRANTED; A continues preparation.
""")

assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-015','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
