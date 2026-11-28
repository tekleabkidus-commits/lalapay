"""Freeze minimal B017 repair, exact failed/passing evidence and ten continuity appends."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-018';BASE=REQ.parent/'S2A-REQ-017';FINAL=OUT/'20260909T061144Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,t):p.write_text(t,encoding='utf-8')
assert not REQ.exists()
mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='bed17e3905fda9cad7ec8f2b3e9cd2647afb7d1efb2bb2e637b4742477ec71d3'
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and not result['changedInputs'] and len(result['commands'])==6
assert all(r['exitCode']==0 and sha(FINAL/r['stdout'])==r['stdoutSha256'] and sha(FINAL/r['stderr'])==r['stderrSha256'] for r in result['commands'])
assert '109 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==105 and all(sha(FRONT/p)==h for p,h in inputs.items())
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==2
baseline=OUT/'baseline-20260909T061028Z';old=json.loads((baseline/'RESULTS.json').read_text());assert not old['changedInputs'] and [r['exitCode'] for r in old['commands']]==[0,1]
for i,r in enumerate(old['commands'],1):assert sha(baseline/f'{i:02d}-stdout.log')==r['stdoutSha256'] and sha(baseline/f'{i:02d}-stderr.log')==r['stderrSha256']
b=json.loads((OUT/'B017-DISPOSITION.json').read_text());BROOT=ROOT/'supervision/reviews/S2B';report=ROOT/b['reportPath'];bm=ROOT/b['manifestPath']
assert sha(report)==b['reportSha256'] and sha(bm)==b['manifestSha256'];bf=json.loads(bm.read_text())['files'];assert len(bf)==b['verifiedFiles'] and all(sha(BROOT/r['path'])==r['sha256'] for r in bf)
erratum=json.loads((OUT/'SOURCE-IDENTITY-ERRATUM.json').read_text());assert sha(ROOT/erratum['prosePath'])==erratum['proseSha256'] and sha(ROOT/erratum['correctImplementationPath'])==erratum['correctImplementationSha256']
for r in erratum['exactSourceRows']:assert sha(ROOT/r['path'])==r['fileSha256']
work=FRONT/'.verification/preparation-018-20260909T061144Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
backup=FRONT/'.verification/preparation-018-previous-live-dist';assert not backup.exists();built=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist'
 assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve())
 dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target)
assert len(built)==16
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ018 — B017 method-copy repair and exact-code erratum, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text()+'\n\nB017 final identity: report '+b['reportSha256']+'; manifest '+b['manifestSha256']+f"; {b['verifiedFiles']} files verified. "+b['evidence']+'\n'
details={'':'Parent: F01 implementation repair and F02 prose erratum; independent retest pending.','U0.01':'Protected-code correction only; source019150-fact draft excluded. Prior289/57/151 measures unchanged.','U0.02':'Rendered method-copy identity repaired; both issue/claim regressions pass and non-material state is retained.','U0.03':'105 inputs/2 deltas/16 artifacts; all six checks pass, no dependency/root CI change.','U0.04':'Material review invalidation repaired; authenticated versions/authority/transport remain open.'}
records=[];prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes());prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before);records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# B017 repair execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently retests F01 method-copy identity and F02 exact-code erratum from immutable018. A continues independent019 source reconciliation. Preserve the two baseline failures, prior017bytes and source-draft relocation history; do not infer closure before B disposition. U0 NOT_GRANTED.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-018','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B017Review':'F01_P2_F02_P3_CONFIRMED','B018Retest':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[report,bm,mp,BASE.parent/'S2A-REQ-017.md',ROOT/erratum['prosePath'],ROOT/erratum['correctImplementationPath']])
selected.update(ROOT/r['path'] for r in erratum['exactSourceRows']);selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md',U0/'preparation-019/DRAFT-RELOCATION.md',U0/'preparation-019/RELOCATION-IDENTITY.json'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dst=REQ/'snapshot'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst);entries.append({'path':rel.as_posix(),'bytes':dst.stat().st_size,'sha256':sha(dst)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-018','createdAt':now,'type':'FIX_RETEST','baseImplementation':'S2A-REQ-017','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'B017F01 rendered method-copy consent repair and F02 protected-code prose erratum; two new regressions, preserved failed baseline and109-case final','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-018.md',f'''# S2A-REQ-018 — B017 method-copy repair and protected-code erratum

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,105 frontend inputs,two deltas,16 artifacts. Retest F01 after the minimal rendered t('bank') reviewed-context addition, including issue/claim change and revert, retained drafts/Cancel focus, guarded callback and equal/unrelated/default-equivalent preservation. Retest F02 against the additive exact-code erratum; correct017 implementation and all017 bytes remain unchanged.

Baseline061028Z clean install passes; both new browser regressions fail on retained checked consent in unchanged017 (2 targeted cases only). Final061144Z109browser/30units/all six checksPASS, unchanged inputs; exact inputs/raw failed and passing streams retained. B017 report{b['reportSha256']} and manifest{b['manifestSha256']} verified across{b['verifiedFiles']} files. All ten normal record appends captured. Independent019source draft is excluded beyond relocation identity; no source-ledger acceptance or new dependency audit/AT/device/authenticated qualification. B018 retest pending; no self-closure or U0 acceptance. A continues source-ready work.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-018','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
