"""Freeze additive source facts and unchanged repaired018 software identities."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-019';BASE=REQ.parent/'S2A-REQ-018'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,t):p.write_text(t,encoding='utf-8')
assert not REQ.exists()
mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='852bcf3ff05857eaad7f339b09b17fcd3161be06245e21faeef7f1b509eafd9e'
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
validation=OUT/'validation-20260909T062041Z';result=json.loads((validation/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
assert sha(OUT/'build-reconciliation.py')==result['scriptSha256'] and sha(OUT/'VALIDATION.json')==result['validationSha256'] and sha(validation/'stdout.log')==result['stdoutSha256'] and sha(validation/'stderr.log')==result['stderrSha256']
validated=json.loads((OUT/'VALIDATION.json').read_text());assert validated['facts']==150 and validated['newUnits']==24 and all(sha(ROOT/r['path'])==r['sha256'] for r in validated['inputs'])
relocation=json.loads((OUT/'RELOCATION-IDENTITY.json').read_text());assert all(sha(ROOT/r['preservedPath'])==r['sha256'] for r in relocation['preservedFiles'])
inputs=json.loads((BASE/'snapshot/delivery/ui/U00/preparation-018/20260909T061144Z/INPUT-MANIFEST.json').read_text());assert len(inputs)==105 and all(sha(FRONT/p)==h for p,h in inputs.items())
built=[ROOT/p for p in base if p.startswith('frontend/apps/') and '/dist/' in p];assert len(built)==16 and all(sha(p)==base[p.relative_to(ROOT).as_posix()] for p in built)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'from':'S2A-REQ-018','manifestSha256':sha(mp),'frontendInputs':inputs,'builtArtifacts':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in built],'frontendDelta':[],'newSoftwareTests':'NONE','producer018Evidence':'Final061144Z109browser/30units/all six checksPASS; B018independent retest pending, no new019software qualification'})
common=f'\n\n## REQ019 — backoffice catalog source facts, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text()+'\n'
details={'':'Parent:150 proposed backoffice facts and unchanged018 software, no stage closure.','U0.01':'24 new units;439facts/81of208units/127unnamed representation only; prior004/016 and967/195 preserved.','U0.02':'Catalog facts inform future staff screens; source019 does not extend component/software acceptance.','U0.03':'105inputs/16artifacts exact018carry-forward; no new builds/tests.','U0.04':'Staff owner/scope/version/approval relationships named; no runtime binding or permission granted.'}
records=[];prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes());prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before);records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Backoffice catalog fact execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews150 new source interpretations and their exact context after018retet. A continues remaining source-defined staff/checkout dialog preparation and source reconciliation. All new150 implementation statuses remain OPEN. Never equate81fact-bearing units with whole-unit acceptance or127unnamed units with the complete implementation backlog.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-019','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':[],'sourceFacts':150,'newFactBearingUnits':24,'combinedNamedFacts':439,'combinedFactBearingUnits':81,'unitsWithoutNamedFacts':127,'wholeUnitAcceptance':'NOT_CLAIMED','B018Retest':'PENDING','B019Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/r['path'] for r in validated['inputs']]);selected.update(FRONT/p for p in inputs);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([mp,BASE.parent/'S2A-REQ-018.md',ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'supervision/reviews/S2B/review-016/S2B-SEM-016.md',ROOT/'supervision/reviews/S2B/review-016/REPORT-MANIFEST.json',ROOT/'supervision/reviews/S2B/review-017/S2B-UI-017.md',ROOT/'supervision/reviews/S2B/review-017/REPORT-MANIFEST.json'])
selected.update(ROOT/r['sourcePath'] for r in json.loads((U0/'semantic-004/UNIT-RECONCILIATION-QUEUE.json').read_text())['units'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dst=REQ/'snapshot'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst);entries.append({'path':rel.as_posix(),'bytes':dst.stat().st_size,'sha256':sha(dst)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-019','createdAt':now,'type':'BOUNDED_SEMANTIC_SOURCE_REVIEW_REQUEST','baseImplementation':'S2A-REQ-018','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'150 proposed backoffice catalog facts across24 new units; unchanged018software,preserved queues,relocation history and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-019.md',f'''# S2A-REQ-019 — backoffice catalog source facts

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files. Review150 individually authored facts across24 new frontend03 classification/shell/catalog units, with exact source/role/owner/context joins and REVIEW-LEDGER qualifications. All150 implementation statusesOPEN; no whole-unit/route/permission or software acceptance inferred.

Final source validation062041Zexit0 checks exact anchors/sources/uniqueids, prior004192facts+01697facts/208joins,24disjointnewunits and967/195 selection. Proposed representation439facts/81of208units/127unnamed. Original004/016 counts and124separateinventorygaps unchanged. Pre-relocation018060823Z and019061547Z validations preserved with byte-exact historical input mapping; only062041Z is final mechanical record validation.

All105frontend inputs/16artifacts match018 exactly; no new software tests/builds. B018 retestpending atcapture. All ten normal records append this disposition. Source2.1.0/Kit1.0.1govern; semantic agent review requested, no human/qualified-owner or U0acceptance. A continues independent source-ready preparation.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-019','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'facts':150,'newUnits':24,'frontendDelta':0}))
