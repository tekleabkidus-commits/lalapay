"""Freeze source addenda and unchanged021 software; embed omitted fixture explicitly."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-022';BASE=REQ.parent/'S2A-REQ-021';BASE_SHA='7b17c70786b83c9d87089d976a05b4fba33c57fdb73885d1acd68c3f630fb628'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
val=OUT/'validation-20260909T071001Z';result=json.loads((val/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
assert sha(OUT/'build-reconciliation.py')==result['scriptSha256']
for run in sorted(OUT.glob('validation-*')):
 r=json.loads((run/'RESULT.json').read_text());assert sha(run/'stdout.log')==r['stdoutSha256'] and sha(run/'stderr.log')==r['stderrSha256'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256']
 assert all(sha(run/'inputs'/i['path'])==i['sha256'] for i in json.loads((run/'INPUT-MANIFEST.json').read_text()))
 assert all(sha(run/'outputs'/o['path'])==o['sha256'] for o in r['outputs'])
for o in result['outputs']:assert sha(OUT/o['path'])==o['sha256']
validated=json.loads((OUT/'VALIDATION.json').read_text());assert validated['facts']==103 and validated['newUnits']==12 and all(sha(ROOT/r['path'])==r['sha256'] for r in validated['inputs'])
inputs=json.loads((BASE/'snapshot/delivery/ui/U00/preparation-021/20260909T065203Z/INPUT-MANIFEST.json').read_text());assert len(inputs)==112 and all(sha(FRONT/p)==h for p,h in inputs.items())
built=[ROOT/p for p in base if p.startswith('frontend/apps/') and '/dist/' in p];assert len(built)==16 and all(sha(p)==base[p.relative_to(ROOT).as_posix()] for p in built)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';catalogSha='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557';assert sha(catalog)==catalogSha
assert catalog.relative_to(ROOT).as_posix() not in base
assert sha(ROOT/'supervision/requests/S2A/S2A-REQ-020/snapshot'/catalog.relative_to(ROOT))==catalogSha
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'from':'S2A-REQ-021','manifestSha256':BASE_SHA,'frontendInputs':inputs,'builtArtifacts':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in built],'frontendDelta':[],'newSoftwareTests':'NONE','producer021Evidence':'Final065203Z126browser30unit/all6checksPASS on full original fixture context; B021 supplemented final pending; catalog title token defect acknowledged for023 repair.'})
save(OUT/'PACKAGING-021-QUALIFICATION.json',{'original021ManifestSha256':BASE_SHA,'original021Files':715,'omittedFrom021Snapshot':catalog.relative_to(ROOT).as_posix(),'sha256':catalogSha,'exactFrozen020BytesVerify':True,'includedIn022':True,'BPreliminaryFinding':'S2B-UI-021-F02_P3; FINAL_PENDING','failedIndependentAttempt':'install/types/boundaries pass then29unitPASS1ENOENT before exact supplemental catalog restored; preserve B raw evidence','BClosure':'PENDING','applicationDelta':[]})
common=f'\n\n## REQ022 — backoffice addendum facts, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\n'
details={'':'Parent:103new source facts, exact catalog packaging supplement and confirmed021 defects carried; no stage closure.','U0.01':'12new units/103facts;542facts93of208units115unnamed. Ten selected units outside967 explicitly allocated; original967/195 unchanged.','U0.02':'Addenda inform future components; no new software behavior or whole-unit acceptance.021 build-title token repair prioritized023.','U0.03':'112inputs16artifacts unchanged021; exact omitted legacy fixture included with packaging qualification; no new build/test claim.','U0.04':'Current version/revision/evidence/policy/permission relationships named, no runtime authorization, cap arithmetic or provider call.'}
records=[];prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes());prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before);records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Backoffice addendum facts\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nA prioritizes023 build-title token repair with baseline/fixed literal-token regression and a self-contained exact error-catalog fixture. B reviews021 final/023repair then103source interpretations in022. Preserve source2.1.0/adopted1.0.1, all history and incomplete integration gates.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-022','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':[],'sourceFacts':103,'newFactBearingUnits':12,'combinedNamedFacts':542,'combinedFactBearingUnits':93,'unitsWithoutNamedFacts':115,'wholeUnitAcceptance':'NOT_CLAIMED','B021Review':'PRELIMINARY_F01_F02_CONFIRMED_FINAL_PENDING','B022Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/r['path'] for r in validated['inputs']]+[catalog,mp,BASE.parent/'S2A-REQ-021.md']);selected.update(FRONT/p for p in inputs);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-022','createdAt':now,'type':'BOUNDED_SEMANTIC_SOURCE_REVIEW_REQUEST','baseImplementation':'S2A-REQ-021','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'103proposed facts12backoffice addendum/cross-cutting units;172source-context joins, preserved selections, exact021software and explicit legacy catalog supplement','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-022.md',f'''# S2A-REQ-022 — backoffice addendum facts

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`;{len(entries)}files. Review103individually authored facts/12newfrontend03units with172exactsource-context joins and REVIEW-LEDGER qualifications. AllimplementationstatusesOPEN. Derived542facts93of208units115unnamed; original967/195 and prior004/016/019 unchanged. Ten selectedaddenda are outside967 but inside208, allocatedU14/U13/U8; explicit supplemental membership does not schedule laterstage implementation. First070908Zproducer false-membership assumption failed, corrected071001Z passes with exact per-run inputs/outputbytes/raw retained.

112frontendinputs16artifacts unchanged021; no newsoftwaretests/builds. Exact legacycatalogSHA{catalogSha} is included and021715packet omission/29pass1ENOENT/supplemented-run qualification recorded. PreliminaryB021F01build-title token defect acknowledged;023focusedrepair follows, finalB021pending. All10records append facts/failures/gaps. Source2.1.0/adopted1.0.1; no wholeunit, qualified-owner or U0acceptance. Review source022 after priority023repair as appropriate.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-022','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'facts':103,'newUnits':12,'frontendDelta':0}))
