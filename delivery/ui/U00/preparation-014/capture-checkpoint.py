"""Freeze tested helper-copy preparation and append ten owned continuity records."""
from pathlib import Path
import csv, datetime, hashlib, json, shutil, subprocess
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent; FRONT=ROOT/'frontend'
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-014'; BASE=REQ.parent/'S2A-REQ-013'
FINAL=OUT/'20260909T045804Z'; BASE_SHA='5a2beced0c8661c900bf801401a8d367346c774322c4c0852e2f32c21dbf3c0a'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,value): p.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,text): p.write_text(text,encoding='utf-8')
if REQ.exists(): raise SystemExit('Immutable014 already exists')
mp=BASE/'SNAPSHOT-MANIFEST.json'
assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']}
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text())
assert result['status']=='PASS_SCOPED' and not result['changedInputs']
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text())
assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert '88 passed' in (FINAL/'06-stdout.log').read_text() and '30 passed' in (FINAL/'03-stdout.log').read_text()
assert "setNotice('updated')" in (FRONT/'apps/agent-portal/src/App.tsx').read_text()
work=FRONT/'.verification/preparation-014-20260909T045804Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h
 p=FINAL/'inputs/frontend'/rel; p.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(work/rel,p)
reg=ROOT/'implementation-playbook-1.0.1/registers'
units={r['unit_id']:r for r in csv.DictReader((reg/'SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
docs={r['doc_id']:r for r in csv.DictReader((reg/'SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig',newline=''))}
aspects=[]
for uid,filename,aspect,gap in [
 ('SRC070-U0020','','Existing child catalogs accept caller packs and semantic results use current copy.','Static shell metadata, approved tenant packs and locale delivery remain open.'),
 ('SRC072-U0042','','Existing typed examples bind displayed consequences and reset consent when material copy changes.','No authenticated block/reversal/emergency, policy, audit or whole-unit acceptance.'),
 ('SRC079-U0019','','Expanded visible labels/hints/errors and consequence descriptions preserve semantic field identity.','No actual AT/device, authenticated validation or all-form qualification.'),
 ('SRC079-U0021','','Child expansion exercised at390/800/1280 with stable data and locale-independent decimal strings.','No new approved language, locale/timezone runtime or whole-unit acceptance.')]:
  row=units[uid]; path=ROOT/'implementation-playbook-1.0.1/reference/baseline-2.1.0'/docs[row['doc_id']]['source_path']
  assert sha(path)==docs[row['doc_id']]['sha256']
  exact='\n'.join(path.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])])
  assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
  aspects.append({'unitId':uid,'docId':row['doc_id'],'path':path.relative_to(ROOT).as_posix(),'fileSha256':sha(path),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256'],'boundedPreparationAspect':aspect,'remainingOwnedGap':gap,'wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'})
source={'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':[{'path':(reg/n).relative_to(ROOT).as_posix(),'sha256':sha(reg/n)} for n in ['SOURCE-UNITS.csv','SOURCE-DOCUMENTS.csv']],'unitAspects':aspects,'status':'FOUR_BOUNDED_PREPARATION_ASPECTS_ONLY'}
save(OUT/'SOURCE-CONTRACT.json',source)
backup=FRONT/'.verification/preparation-014-previous-live-dist'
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
common=f'\n\n## REQ014 — existing child copy, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\n'
details={'':'Parent: existing child copy interfaces and named B012 closure only.','U0.01':'Four exact aspects; original facts, gaps and queues unchanged.','U0.02':'Child copy/consent/results verified; source-defined financial dialogs continue.','U0.03':'Four builds/artifacts/boundaries pass; no dependency/root CI change.','U0.04':'Semantic UI state preserved; helpers/authority/transport unchanged.'}
records=[]; prefixes={}
for scope,detail in details.items():
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes(); assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f: f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before); records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes)
write(OUT/'EXECUTION.md','# Child-copy execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews immutable014; A proceeds with separately drafted source-defined deposit dialogs/states and other U0 preparation. Include B013 final disposition only after exact verification in a successor. Preserve all source qualifications/gaps and report immutability; no stage acceptance.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()}
save(OUT/'GIT-IDENTITY.json',identity)
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h]
assert len(delta)==8 and len(inputs)==95
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-014','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'finalInputManifestSha256':sha(FINAL/'INPUT-MANIFEST.json'),'B012Retest':'PASS_SCOPED_F01_CLOSED','B013Review':'PENDING','B014Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/a['path'] for a in aspects]+[ROOT/r['path'] for r in source['registerInputs']])
selected.update([ROOT/'supervision/reviews/S2B/retest-012/S2B-UI-012.md',ROOT/'supervision/reviews/S2B/retest-012/REPORT-MANIFEST.json'])
selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md',ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'])
REQ.mkdir(parents=True,exist_ok=False); entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT); target=REQ/'snapshot'/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,target)
 entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
manifest={'requestId':'S2A-REQ-014','createdAt':now,'type':'BOUNDED_FOUNDATION_REVIEW_REQUEST','baseImplementation':'S2A-REQ-013','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Existing child copy, four exact source aspects, eight browser cases, B012 closure and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'}
save(REQ/'SNAPSHOT-MANIFEST.json',manifest)
write(REQ.parent/'S2A-REQ-014.md',f"""# S2A-REQ-014 — existing child copy

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files,95 frontend inputs,eight deltas and{len(built)} artifacts. Review existing foundation/collection/typed child caller packs, semantic result identity, material versus equal/unrelated consent changes, retained state/focus and current partial/default copy. No new keys/dependencies/helpers/shared components/CSS/backend/root CI change. Four bounded source aspects and all ten paired appends captured.

Baseline20260909T045537Z executes one regression over unchanged013 app and reproduces stale collection result; six prerequisites/30units pass. Prototype20260909T045620Z passes clean install/30units/checks/eight new browser cases. Full20260909T045804Z passes88browser/30units/all six commands with unchanged inputs. Seven integrated files match prototype bytes; browser port substitution only. Exact failed/successful inputs and streams remain. B012 verified named F01 closure is appended by reference; B013 final review remains pending at capture. COPY-CONTRACT/CAPTURE-NARRATIVE explicitly qualify013's legacy fixture immutability wording: frozen array/readonly entry types versus individually frozen new projections. No new legacy deep-freeze guarantee. No whole-unit/192-fact/queue/stage acceptance, or new audit/independence/console-clean/AT/device/IME/authenticated qualification. Continue source-ready work; U0 NOT_GRANTED.
""")

assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-014','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built)}))
