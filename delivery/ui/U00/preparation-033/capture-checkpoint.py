"""Freeze033 source role baseline; preflight and verify exact history before all-ten append."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-033';BASE=REQ.parent/'S2A-REQ-032';BASE_SHA='2dba6b8a08de97093718aba3d92824be932c1bc7cbc5f191bfee9eeb7446a2e7'
RUN=OUT/'validation-20260909T185304Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,s):p.write_text(s,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text(encoding='utf-8'))['files']};assert len(base)==1178
assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((RUN/'RESULT.json').read_text());assert result['exitCode']==0 and result['inputsUnchanged']
mapping=json.loads((RUN/'INPUT-ARCHIVE-MAP.json').read_text());assert len(mapping)==25 and sha(RUN/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256']
assert all(sha(ROOT/r['path'])==r['sha256']==sha(RUN/r['archivePath']) for r in mapping)
for r in result['runs']:
 assert r['exitCode']==0 and sha(RUN/r['stdout'])==r['stdoutSha256'] and sha(RUN/r['stderr'])==r['stderrSha256']
assert len(result['outputs'])==10 and all(sha(OUT/r['path'])==r['sha256']==sha(RUN/'outputs'/r['path']) for r in result['outputs'])
v=json.loads((OUT/'VALIDATION.json').read_text());assert (v['actors'],v['representativeJourneys'],v['rawRoleCells'],v['sourceContexts'])==(12,12,512,184)
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==148 and all(sha(ROOT/p)==h for p,h in software.items())
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert sha(ROOT/catalog)==base[catalog]=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'baseRequest':'S2A-REQ-032','baseManifestSha256':BASE_SHA,'inputs':132,'artifacts':16,'identities':[{'path':p,'sha256':h} for p,h in software.items()],'newSoftwareChecks':'NONE_SOURCE_ONLY','qualification':'Prior producer and independent B03266unit216browser remain scoped historical evidence, not033 reruns.'})
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
continuity=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());prefixes={}
for r in continuity['records']:
 p=ROOT/r['path'];original=(BASE/'snapshot'/r['path']).read_bytes();assert p in records and len(original)==r['beforeBytes'] and hashlib.sha256(original).hexdigest()==r['beforeSha256']
 assert p.read_bytes().startswith(original) and sha(p)==r['sha256'] and b'## REQ033 ' not in p.read_bytes()
 prefixes[r['path']]={'beforeBytes':p.stat().st_size,'beforeSha256':sha(p),'base032PrefixBytes':len(original),'base032PrefixSha256':r['beforeSha256'],'intermediateContinuity':'DRAFT-CONTINUITY.json initial033 progress'}
assert len(prefixes)==10
# Keep unchanged canonical source/history records; do not duplicate the prior032 runtime archive.
selected={ROOT/p for p in base if not p.startswith('delivery/ui/U00/preparation-032/')}
selected.update([mp,REQ.parent/'S2A-REQ-032.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in records:assert sha(p)==base[rel],rel
selected.update(ROOT/r['path'] for r in mapping)
for n,count in [('031',1340),('032',1499)]:
 d=json.loads((OUT/f'B{n}-DISPOSITION.json').read_text());assert d['verifiedFiles']==count
 for field in ['report','manifest']:
  p=ROOT/d[field+'Path'];assert sha(p)==d[field+'Sha256'];selected.add(p)
selected.update(U0/'preparation-032'/n for n in ['CHECKPOINT-IDENTITY.json','CAPTURE-NARRATIVE.md','FIELD-CONTRACT.md','SOURCE-CONTRACT.json','20260909T180555Z/RESULTS.json','20260909T180555Z/INPUT-MANIFEST.json','20260909T180555Z/SOURCE-INPUT.json'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future=['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']
assert all(p.exists() for p in selected)
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected|{OUT/n for n in future})
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceCatalog':catalog,'sha256':sha(ROOT/catalog),'selected':True,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected|{OUT/n for n in future}),'validationInputs':25,'baseFilesVerified':1178,'beforeRecordAndSnapshotMutation':True})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ033 — Role baseline and representative journeys, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
details={'':'Parent:12 actors/12 representative journeys,64matrix rows/512cells,184contexts; no software changes. Independent B031/B032 and lead scoped acceptances recorded, B033 pending.','U0.01':'Role and journey map bounded planning:39existing inventory references; all unrepresented role/family/branch contracts open. No complete role or AC01–05 acceptance.','U0.02':'Authority/copy/state planning only. Shared21primitives unchanged; next remaining source-ready components and behavior.','U0.03':'132inputs16artifacts/148identities exact032; no build/install/dependency/runtime changes. Catalog original path and all short archive paths checked.','U0.04':'Three source-only validation runs, first matcher failure preserved; final25inputs10outputs PASS. No new software or actual AT/device/Auth/Files/financial/provider tests.'}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Role and journey baseline\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews033 role matrix/qualifiers and representative coverage. A continues independent source-ready U0.02 components/states/keyed copy, then unrepresented U0.01 branches. No032 reruns or frozen rewrites. Preserve all10 records, actual integration gates and stable4870.\n')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'cwd':str(ROOT),'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-033','createdAt':now,'baseManifestSha256':BASE_SHA,'actors':12,'representativeJourneys':12,'matrixRows':64,'rawCells':512,'sourceContexts':184,'validationInputs':25,'builderListedInputs':17,'softwareChanged':False,'softwareIdentities':148,'semanticFactsAdded':0,'wholeRolesCovered':0,'B031':'PASS_SCOPED_LEAD_ACCEPTED_LOCAL_DISPLAY_ONLY','B032':'PASS_SCOPED_LEAD_ACCEPTED_LOCAL_MASK_SYNTHETIC_ONLY','B033':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-033','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-032','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Source-only12actor baseline/12representative journeys/64rawmatrixrows512cells/184contexts; exact032software; tenrecordappends/B031B032 scoped closure','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-033.md',f'''# S2A-REQ-033 — source role baseline and representative journeys

S2A to S2B, {now}. REVIEW_REQUEST for U0/U0.01, partial SC role/journey map and AC01–03 planning; AC04–05 NOT RUN. Source2.1.0/adopted1.0.1. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)} files. Actual checkout/branch/HEAD command results are in GIT-IDENTITY.json; immutable file/hash evidence is authoritative.

Review12actors/12representatives/39inventory references,57default+7extension rows/512exact raw cells,8shorthand mappings, separate statement prose mapping and184full exact contexts. Validate against source and the named U0.01 prompt, preserving DEC-016/SoD/dual/realm/qualifier distinctions and original empty-versus-absent journey schema. This is not exhaustive role/family/action/state coverage or a source grant. ROLE-JOURNEY-MAP, ROLE-ROSTER, ROLE-MATRIX, JOURNEYS and COVERAGE-GAPS identify the work and remaining owners. No semantic facts added:828/147/208/61 remain OPEN,967/exact195/124 inherited distinctions retained. Legacy124queue not resupplied; SEM004 agent-attribution erratum attached.

Exact commands/results are in three validation directories:185034Z23inputs review verification PASS then substring matcher failure;185052Z23inputs both PASS/nineoutputs;185304Z25inputs both PASS/tenoutputs,17builder-listed inputs. All scripts/raw/mapped inputs and prior failure retained. No frontend/build change or software retest:132inputs16artifacts/148identities same032. Catalog present at original path. All ten records preserve032 prefixes plus initial033 progress and matching final append pairs.

B0311340/B0321499file reports verified and lead scoped acceptances carried without rewriting pending-at-capture histories. Original031 full180pass/timeout exit1, narrow retry; reviewer selector failures/affected-only fixes; A032true guard failure/first-loop limitation; print DOM/state retention; all report/Auth/Files/audit/assignment/clipboard/staff/telemetry/AT/device/locale/provider/runtime/U0 gaps retained in CAPTURE-NARRATIVE and dispositions.

Please independently check exact extraction, semantic qualifications, source/inventory joins and explicit remaining coverage. No product or stage acceptance requested beyond this bounded source artifact. A owns only frontend/UI delivery/handoffs/S2A requests; B owns review. A can continue new source-ready U0.02 work outside this fixed packet. No server/test-data resources held; user viewer4870 untouched. Missing generated routes/DTOs and actual integration remain disabled/incomplete owner gates, never invented or waived.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-033','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'softwareIdentitiesUnchanged':148,'sourceContexts':184,'actors':12,'representativeJourneys':12}))
