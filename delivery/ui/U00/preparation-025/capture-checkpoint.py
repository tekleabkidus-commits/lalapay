"""Freeze SaaS source reconciliation with exact unchanged024 software and ten prefixes."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-025';BASE=REQ.parent/'S2A-REQ-024';BASE_SHA='1f034b2ad5716607eb160be80e0970766eb233d87212ebdceccc1f70a4d37d72';RUN=OUT/'validation-20260909T083105Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==905 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((RUN/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
assert sha(RUN/'stdout.log')==result['stdoutSha256'] and sha(RUN/'stderr.log')==result['stderrSha256'] and sha(RUN/'INPUT-MANIFEST.json')==result['inputManifestSha256'] and sha(RUN/'INPUT-ARCHIVE-MAP.json')==result['inputArchiveMapSha256']
mapping=json.loads((RUN/'INPUT-ARCHIVE-MAP.json').read_text());im=json.loads((RUN/'INPUT-MANIFEST.json').read_text());assert {r['path']:r['sha256'] for r in mapping}=={r['path']:r['sha256'] for r in im}
assert all(sha(RUN/r['archivePath'])==r['sha256']==sha(ROOT/r['path']) for r in mapping)
assert len(result['outputs'])==6 and all(sha(RUN/'outputs'/r['path'])==r['sha256']==sha(OUT/r['path']) for r in result['outputs'])
v=json.loads((OUT/'VALIDATION.json').read_text());assert v['facts']==94 and v['newUnits']==20 and v['priorFactsPreserved']==542 and v['sourceContextUnits']==270
facts=json.loads((OUT/'FACT-LEDGER.json').read_text())['facts'];assert len(facts)==94 and all(f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' for f in facts)
reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];assert len(reads)==270
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==134
assert all(sha(ROOT/p)==h for p,h in software.items())
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert sha(ROOT/catalog)==base[catalog]=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'baseRequest':'S2A-REQ-024','baseManifestSha256':BASE_SHA,'inputs':118,'builtArtifacts':16,'identities':[{'path':p,'sha256':h} for p,h in software.items()],'newSoftwareChecks':'NONE','qualification':'Exact024 bytes; producer66unit146browser is prior evidence. B024 preliminary title-consent finding remainsOPEN and final review pending.'})
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
selected=set(records+[mp,BASE.parent/'S2A-REQ-024.md',ROOT/catalog,ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
selected.update(ROOT/p for p in software);selected.update(ROOT/r['path'] for r in im)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
selected.update([U0/'preparation-024/B022-DISPOSITION.json',U0/'preparation-024/B023-DISPOSITION.json',U0/'preparation-024/CHECKPOINT-IDENTITY.json',U0/'preparation-024/20260909T080734Z/RESULTS.json',U0/'preparation-024/20260909T080734Z/INPUT-MANIFEST.json',U0/'preparation-024/20260909T080734Z/SOURCE-INPUT.json'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceCatalog':catalog,'sha256':sha(ROOT/catalog),'selected':True,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected),'shortArchiveInputs':len(mapping),'beforeRecordAndSnapshotMutation':True})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ025 — SaaS inventory source reconciliation, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
details={'':'Parent:94new source facts/20units, no software change. PreliminaryB024-F01 consent defect remainsOPEN; next separate026repair.','U0.01':'636facts113/208units95withoutnamedfacts;270source-context identities. Preserve prior542/93/115,439/81/127 and967/195/124. All implementationOPEN, no whole-unit acceptance.','U0.02':'SaaS page/dialog/permission/feature/copy/source obligations inventoried; no new primitive or component. Title-consent defect in024 requires026 repair.','U0.03':'Exact024118inputs16artifacts carried; no build/dependency/backend change. Original-path catalog and short input archives explicitly checked.','U0.04':'94source assertions are required behavior/tests only; no new executed application cases. Prior024146browser66unit remains limited by preliminary independent consent finding and open real integration/AT/state matrices.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ025 ' not in before
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# SaaS source reconciliation\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews exact02594source facts/270contexts/20unit membership and source joins independently after024. A repairs confirmed024title/wording consent invalidation in separate026 with before/after and full regression checks; carry B final findings when published. Preserve immutable024/025, all history and user visual feedback; keep4870viewer. No stage advancement.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-025','createdAt':now,'baseManifestSha256':BASE_SHA,'facts':94,'newUnits':20,'sourceContextUnits':270,'combinedFacts':636,'combinedNamedUnits':113,'unnamedUnits':95,'softwareChanged':False,'B024':'PRELIMINARY_F01_OPEN_FINAL_REVIEW_PENDING','B025':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-025','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-024','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'94SaaS source facts20new units270contexts; no software changes; ten record appends with preliminary024consent findingOPEN','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-025.md',f'''# S2A-REQ-025 — SaaS inventory reconciliation

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files.94individually authored facts across20previously unnamed frontend04 units;270exactsource-context joins. Cumulative636facts113of208units95withoutnamedfacts; all implementationOPEN, no whole-unit acceptance.20selectedunits are in208,17in967and3outside. Preserve exact195reading-only,124separate gaps and prior542/93/115 plus439/81/127 history. Source2.1.0/adopted1.0.1, U0/U0.01–04NOT_GRANTED.

Review FACT-LEDGER,REVIEW-LEDGER,SOURCE-READS and exact083105Zvalidation inputs/outputs. First archived validation passed94anchors/20disjointunits/270source identities/priorbyteandqueuepreservation;{len(mapping)}short-mapped inputs and6outputs/rawstreams. Specialjoins:five-versus-eight protectedset; SaaStemplate/action ownership versus allowedtenantrelabeling; provider/capability permission mapping; compactroute/permission andfeature-boundary prefix; offboardingrecourse; distinct emergency scopes andfrozenexemption; businessavailability/production/commercialgates. No fact is software evidence.

Exact024118frontendinputs16artifacts remain unchanged,905basefiles verified. Original-path legacycatalog packaged. No new software tests/build/audit. PreliminaryB024-F01P2 confirmedsourceomission in action-title consent identity remainsOPEN, independent final report/probes pending; A proceeds separate026repair. All10records append actualsourcework, qualifications, prior B022/B023scopedoutcomes, preliminarydefect andnextaction. User exact“all good” visualdirection and4870viewer remain. B owns independent immutable025review; A will not mutate024/025 snapshots.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-025','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'sourceFacts':94,'newUnits':20,'validationInputs':len(mapping),'softwareIdentitiesUnchanged':len(software)}))
