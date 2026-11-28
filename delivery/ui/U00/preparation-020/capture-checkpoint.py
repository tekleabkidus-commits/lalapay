"""Freeze tested helper-copy preparation and append ten owned continuity records."""
from pathlib import Path
import csv, datetime, hashlib, json, shutil, subprocess
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent; FRONT=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-020'; BASE=REQ.parent/'S2A-REQ-019'
FINAL=OUT/'20260909T063544Z'; BASE_SHA='352dace066488b2bcefbeb3a7d044d7e2d759c8ee33156c444b9e8e45bad5aad'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,value): p.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,text): p.write_text(text,encoding='utf-8')
if REQ.exists(): raise SystemExit('Immutable020 already exists')
mp=BASE/'SNAPSHOT-MANIFEST.json'
assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']}
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text())
assert result['status']=='PASS_SCOPED' and not result['changedInputs']
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert '122 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
assert "setNotice('updated')" in (FRONT/'apps/agent-portal/src/App.tsx').read_text()
for evidence in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=FRONT/'.verification'/f'preparation-020-{evidence.name}'/'frontend'
 for rel,h in json.loads((evidence/'INPUT-MANIFEST.json').read_text()).items():
  assert sha(work/rel)==h
  p=evidence/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());aspects=source['unitAspects']
for r in source['registerInputs']:assert sha(ROOT/r['path'])==r['sha256']
for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records']:assert sha(ROOT/r['path'])==r['fileSha256']
for name in ['B018-DISPOSITION.json']:
 disposition=json.loads((OUT/name).read_text());report=ROOT/disposition['reportPath'];manifest=ROOT/disposition['manifestPath']
 assert sha(report)==disposition['reportSha256'] and sha(manifest)==disposition['manifestSha256']
 report_files=json.loads(manifest.read_text())['files'];assert len(report_files)==disposition['verifiedFiles']
 assert all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in report_files)
backup=FRONT/'.verification/preparation-020-previous-live-dist'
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
common=f'\n\n## REQ020 — staff frozen-review examples, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\n'
details={'':'Parent: staff frozen-review local examples, B018 closures and honest copy-fallback test correction; no U0 acceptance.','U0.01':'Twelve bounded aspects/76exact source-context units;019150fact review pending and original measures preserved.','U0.02':'Three financial review kinds, pending/checker cards, evidence and current-copy gates; on-behalf/checkout and more source work remain.','U0.03':'Four builds/artifacts/boundaries pass;110inputs/8deltas; no dependency/rootCI change.','U0.04':'Local authority/subject/payload consistency examples only; generated map/real approval/MFA/Files/intent remain open.'}
records=[]; prefixes={}
for scope,detail in details.items():
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes(); assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f: f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before); records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes)
write(OUT/'EXECUTION.md','# Staff frozen-review execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews immutable020 staff frozen-review examples after its source019 review. A continues on-behalf/checkout and remaining exact source reconciliation/static metadata. Preserve local-only gates and all prior histories. No new interpretation, authenticated integration or U0 acceptance is inferred.\n')

git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()}
save(OUT/'GIT-IDENTITY.json',identity)
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h]
assert len(delta)==8 and len(inputs)==110
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-020','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B012Retest':'PASS_SCOPED_F01_CLOSED','B013Review':'PASS_SCOPED_NO_FINDINGS','B014Review':'PASS_SCOPED_NO_FINDINGS','B015Review':'PASS_SCOPED_NO_FINDINGS','B016Review':'PASS_SCOPED_NAMED_INTERPRETATIONS_ONLY','B017Review':'F01_F02_CLOSED_BY_B018','B018Retest':'PASS_SCOPED_F01_F02_CLOSED','B019Review':'PENDING','B020Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/a['path'] for a in aspects]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-012/S2B-UI-012.md',ROOT/'supervision/reviews/S2B/retest-012/REPORT-MANIFEST.json'])
selected.update([ROOT/'supervision/reviews/S2B/review-013/S2B-UI-013.md',ROOT/'supervision/reviews/S2B/review-013/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-014/S2B-UI-014.md',ROOT/'supervision/reviews/S2B/review-014/REPORT-MANIFEST.json'])
selected.update(ROOT/r['path'] for r in json.loads((OUT/'SOURCE-READS.json').read_text())['records'])
selected.update([ROOT/'supervision/reviews/S2B/review-015/S2B-UI-015.md',ROOT/'supervision/reviews/S2B/review-015/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-016/S2B-SEM-016.md',ROOT/'supervision/reviews/S2B/review-016/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-016/FACT-REVIEW.csv'])
selected.update([ROOT/'supervision/reviews/S2B/retest-018/S2B-UI-018.md',ROOT/'supervision/reviews/S2B/retest-018/REPORT-MANIFEST.json'])
selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False); entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT); target=REQ/'snapshot'/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-020','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-019','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Staff frozen-review trio, supplied pending/checker gates, twelve source aspects, thirteen new browser cases, B018 closures and two corrected fallback assertions','files':entries,'stageAcceptance':'NOT_GRANTED'}
save(REQ/'SNAPSHOT-MANIFEST.json',manifest)
write(REQ.parent/'S2A-REQ-020.md',f"""# S2A-REQ-020 — staff frozen-review examples

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,110frontend inputs,eight deltas and{len(built)} artifacts. Review three financial proposal kinds with required evidence/notes/reason, PAID reference/duplicate guard, supplied pending/checker exact payload display, private current/MFA/permission/self/hash/closed guards, copy/draft consent invalidation and scope privacy. FIELD-CONTRACT keeps real approval/evidence/Files/authority and revoked-hold/full-cause paths open. All results remain local notices, with no optimistic approval/withdrawal/money changes.

Prototype063258Zall seven commandsPASS,16browser =13newfrozen+2corrected actual-empty-pack withdrawal cases+1unchanged claimed/frozen case selected bygrep. Generator initially expected15; actualextra explicitly preserved. Six integrated inputs byte-equal prototype; two browser files differ only4991to4320. Final063544Z122browser/30units/all six canonical checksPASS, changedInputs[]. B018 report56516bd35506fcdd750fbb5f8ffdba422287a86dd5afe2e02a0daee8186b4236 and manifest1193344bd56b89639bcee8f6a878d615ee258d6e5221ee4e42fd293d15d2ac98 verified791files: B017F01/F02CLOSED. Submitted018undefined-copy no-op and B's original2expectation failures/corrected2fallbackpasses remain qualified;020uses actualempty-pack events. Twelve bounded aspects/76exact source units, histories/screens and all ten normal appends captured. B019150fact reviewpending; no whole-unit/newaudit/actualAT/device/authenticated/stage qualification. U0NOT_GRANTED; A continues independent preparation.
""")

assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-020','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
