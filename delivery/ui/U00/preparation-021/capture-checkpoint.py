"""Freeze the verified four-app title package once; preserve prior histories."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-021';BASE=REQ.parent/'S2A-REQ-020'
FINAL=OUT/'20260909T065203Z';BASE_SHA='9ba952c1007e6605cbb04f1859d122f3b8cab17f6ab73675027971ec544199b8'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists(),'Immutable021 already exists'
assert sha(BASE/'SNAPSHOT-MANIFEST.json')==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads((BASE/'SNAPSHOT-MANIFEST.json').read_text())['files']}
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
assert result['status']=='PASS_SCOPED' and result['changedInputs']==[] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert '126 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
assert (FINAL/'04-stderr.log').read_bytes()==b''
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h]
assert len(inputs)==112 and len(delta)==20 and sum(r['beforeSha256'] is None for r in delta)==2
for evidence in sorted(p for p in OUT.glob('20*') if p.is_dir()):
 work=FRONT/'.verification'/f'preparation-021-{evidence.name}'/'frontend'
 for rel,h in json.loads((evidence/'INPUT-MANIFEST.json').read_text()).items():
  assert sha(work/rel)==h
  p=evidence/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());aspects=source['unitAspects']
assert len(aspects)==3
for r in source['registerInputs']:assert sha(ROOT/r['path'])==r['sha256']
reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];assert len(reads)==4
for r in reads:assert sha(ROOT/r['path'])==r['fileSha256']
dispositions=[]
for name in ['B019-DISPOSITION.json','B020-DISPOSITION.json']:
 d=json.loads((OUT/name).read_text());dispositions.append(d)
 assert sha(ROOT/d['reportPath'])==d['reportSha256'] and sha(ROOT/d['manifestPath'])==d['manifestSha256']
 rows=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(rows)==d['verifiedFiles']
 assert all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in rows)
backup=FRONT/'.verification/preparation-021-previous-live-dist';assert not backup.exists()
built=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist'
 assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists()
 dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target)
assert len(built)==16
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
common=f'\n\n## REQ021 — keyed application document titles, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\n'
details={'':'Parent: four keyed metadata defaults and current-copy updates; B019/B020 scoped passes captured, no U0 acceptance.','U0.01':'Three bounded aspects/four exact units;439 named facts81/208units127unnamed and all original selection measures unchanged.','U0.02':'Four new title keys and one nonvisual shared metadata helper; more source-defined dialogs, tenant language delivery and AT remain open.','U0.03':'112inputs20deltas16artifacts; all four builds and existing boundaries pass; no dependency/rootCI changes.','U0.04':'Four runtime title replacements preserve current dialog consent/focus and state; no authenticated or generated contract claim.'}
records=[];prefixes={}
for scope,detail in details.items():
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before);records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Keyed document-title execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews immutable021. A continues remaining backoffice/SaaS/checkout source reconciliation and source-defined on-behalf/checkout examples. Preserve original967/195 discrepancy,439fact/81unit interpretation-only scope, source2.1.0, adopted1.0.1, all histories and disabled integration gates. No U0 acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-021','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B017Review':'F01_F02_CLOSED_BY_B018','B018Retest':'PASS_SCOPED_F01_F02_CLOSED','B019Review':'PASS_SCOPED_150_INTERPRETATIONS_ONLY','B020Review':'PASS_SCOPED_NO_FINDINGS','B021Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/r['path'] for r in source['registerInputs']]+[ROOT/r['path'] for r in reads])
selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
for d in dispositions:selected.update([ROOT/d['reportPath'],ROOT/d['manifestPath']])
selected.add(ROOT/'supervision/reviews/S2B/review-019/FACT-REVIEW.csv')
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-021','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-020','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Four keyed built/runtime document titles; four browser cases and three source aspects; B019/B020 dispositions and ten continuity appends','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-021.md',f'''# S2A-REQ-021 — keyed document titles

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)}files,112frontend inputs,20deltas (18changed/2new),16artifacts. Source2.1.0/adopted Playbook/Kit1.0.1. Review exact prior English defaults from four new app-copy keys into escaped built HTML and runtime plain document.title, title-only state/consent/focus preservation and four test cases. The shared helper is nonvisual. Tenant copy delivery, approved pack/locale authority, lang/direction and actual AT remain open.

Prototype064804Z seven checks/30units/four browser passes retained with four extensionless-import warnings. Explicit .ts-only refinement yields065016Z same checks/passes and empty build stderr. Nineteen integration inputs byte-equal; one browser spec has only port changes. Final065203Z all six checks/30units/126browser pass,16artifacts,changedInputs[],empty build stderr. Exact inputs/raw histories retained. Three bounded aspects/four source units; no whole-unit/semantic queue mutation.

B019 report2c5c552ff0355ee920ceba5fbb97247e1a540843b7cc4bb807334f692e0b546a, manifestab71c80cb522ac7fa77630e8d062db2a7fa5ea997e2af9b39382aa79bc97aa45 verified220files:150interpretations pass only. Intermediate061547 exact inputs absent/history-only; original060823/final062041 provenance retained. B020 reportf0560ed9e6cce1b882f49eb9bc24bee3c17f235ad74732d12a48680e8b551a84, manifeste005a61464bed109793e31748d43c3625d45ab3814d1ebbefaf220a19b8f9be2 verified849files: nofindings,122browser30units/eight new probes. Persist its per-case draft/intact-hold/incomplete-evidence qualifications and reviewer helper/assertion history. All10 parent/child records appended. Actual noHEAD recorded; U0NOT_GRANTED. A continues independent source reconciliation while B reviews this immutable snapshot. Default test ports are released.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-021','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
