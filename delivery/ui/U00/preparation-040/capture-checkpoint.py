from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-040';BASE=REQ.parent/'S2A-REQ-039';BASESHA='bf19839087b0c02c09b4de32b43992a851ac387c096ecb12c40fc38c16e45f6c'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==744 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==156 and all(sha(ROOT/p)==h for p,h in software.items())
run=OUT/'validation-20260909T211115Z';result=read(run/'RESULT.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==48 and result['exitCode']==0 and result['inputsUnchanged'] and len(result['outputs'])==5
assert sha(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and sha(run/result['stdout'])==result['stdoutSha256'] and sha(run/result['stderr'])==result['stderrSha256']
assert all(sha(ROOT/r['path'])==r['sha256']==sha(run/r['archivePath']) for r in mapping) and all(sha(OUT/r['path'])==r['sha256']==sha(run/'outputs'/r['path']) for r in result['outputs'])
v=read(OUT/'VALIDATION.json');assert (v['screens'],v['fields'],v['actions'],v['errors'],v['totalSourceContextIdentities'])==(4,57,4,3,468)
assert v['originalObjectsPreserved'] and v['allLiteralDefinitionsAndExpandedRecordsChecked'] and sha(U0/'U0.01/inventory-admin-checkout.json')==v['originalInventorySha256']=='753feb04cf572f233c256ae273556d5b634bfef2c367e6dd251f1c8d29596110'
assert 'PASS_EXACT_SOURCE_IDENTITIES_ONLY' in (OUT/'source.stdout.log').read_text() and (OUT/'source.stderr.log').stat().st_size==0 and (OUT/'author.stderr.log').stat().st_size==0
source=read(OUT/'SOURCE-INPUTS.json');assert source['capturedContexts']==52 and source['uniqueContexts']==468 and all(sha(ROOT/r['path'])==r['sha256'] for r in source['files'])
records=read(OUT/'DRAFT-CONTINUITY.json')['records'];assert len(records)==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in records);recordPaths={ROOT/r['path'] for r in records}
selected={ROOT/p for p in base};selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-039.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in recordPaths:assert sha(p)==base[rel],rel
selected.update(ROOT/r['path'] for r in mapping);selected.update(ROOT/r['path'] for r in source['files'])
for n,count in [('B039-DISPOSITION.json',762)]:
 d=read(OUT/n);assert d['verifiedFiles']==count
 for key in ['report','manifest']:
  p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert catalog in selected and sha(catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'sourceCatalogOriginalPathSelected':True,'softwareIdentitiesUnchanged':156,'beforeRecordAndSnapshotMutation':True,'distAndRuntimeMutation':'NONE'})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ040 — SaaS metric field/action overlay, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nFirst source builder {run.name} PASS:48 exact inputs/five outputs/no drift, ended {result['end']}. Four selected concepts/57fields/4actions/3 shared catalog rows,468 source context identities. All156 software identities remain exactly036. B039762 verified plus separate lead scoped source acceptance carried.040 review pending.\n"
details={'':'Parent: bounded SaaS metrics field/action overlay; original inventory/current037 journeys/038debt/039funding/software036 unchanged. No whole-role/dashboard/U0 acceptance.','U0.01':'57 fields/4 actions in SA035–038; original objects/raw routes/permissions retained. Local detail null permission and owner-policy/audit links remain qualified.','U0.02':'Source guidance only; server values/availability/source completeness and SaaS authority/audit not implemented by local components. No financial formulas or pricing editor.','U0.03':'140 inputs/16 artifacts byte-exact036; no install/build/dependency/backend/CI/dist/port mutation. S1A separate scan uses frozen039; no new A scan/build provenance.','U0.04':'First source/author and48input/fiveoutput builder PASS/no drift;33 literal field definitions/4 action definitions/all57+4 expansions/3raw errors/468identities checked. No software rerun/AT/device/runtime acceptance.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ040 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# SaaS metric field/action overlay\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB reviews frozen040 SaaS metric source meaning/joins. A continues source-ready U0 with current037 journeys/038debt/039funding/040metrics overlays, preserving counts and actual authority/DTO/audit/source/commercial/Files/financial/AT/device/runtime/U0 gates. No broad software tests for source prose; stable4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
assert (OUT/'LEAD-B039-DISPOSITION.md').exists()
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-040','createdAt':now,'baseManifestSha256':BASESHA,'sourceValidation':result,'softwareIdentitiesUnchanged':156,'frontendInputs':140,'builtArtifacts':16,'softwareDelta':0,'screens':4,'fields':57,'actions':4,'errorGuidanceRows':3,'capturedSourceContexts':52,'inheritedContexts':416,'B039':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED','B040':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-040','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-039','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Source-only four-concept SaaS metric overlay:57fields4actions3shared error rows,156software identities unchanged','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-040.md').write_text(f'''# S2A-REQ-040 — SaaS metric field/action overlay

S2A to S2B, {now}. Source-only REVIEW_REQUEST U0.01 with all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)} files. All140 frontend inputs/16 artifacts remain036 byte-exact,156 identities/zero software delta. Source2.1.0/adopted1.0.1; actual Git HEAD/branch commands captured.

Four selected SA035–038 concepts/57fields/4actions,33 literal field definitions expanded onto existing identities. Original admin/checkout inventory753feb04cf572f233c256ae273556d5b634bfef2c367e6dd251f1c8d29596110 and all original objects/raw routes/permissions unchanged. Local metric detail retains LOCAL route/null permission; no owner-policy/audit route or effective grant invented. Operational and commercial require distinct conjunctive SaaS permissions/capabilities and actual audited SaaSContext. No tenant mutation, messaging, billing/pricing/collection workflow or client money arithmetic.

52 fully read/captured contexts+416 inherited=468 exact identities. First source/author and first validation20260909T211115Z48inputs/fiveoutputs/no drift PASS21:11:15.860320–21:11:16.312784UTC. Static33 definition/four action/screen-list/three-error reconstruction and all57/4 expanded values, originals/routes/permissions/source contexts retained. Three shared catalog rows are not exhaustive endpoint errors or source-availability HTTP mappings.

Source meaning preserves first-ever ACTIVE onboarding versus request activity, immutable PRODUCTION integration history and approved exclusion/version/completeness, missing history Unavailable notzero, creation R versus finality C/latest verified revisions/manual/provider-unfinalized separation, commercial issued/posted/as-of/recurring distinct bases and unresolvedDEC027 sources. Availability null/zero/stale and last_activity_at null/NO_ACTIVITY special case explicit. Inactivity is a cue not churn or tenant action.

Allten exact039prefixes+040initial/final pairs carry fullread/first762 B039 seal and separate lead scoped acceptance received before040capture; historical plan/verification pending knowledge qualified separately. All prior B037/B038/B036/B035/B034/031/032 source/failure/byte/native/print/timing/PLAYER/SEM004 history retained. Current037 journeys/038debt/039funding/original172941329124 unchanged. Original967/exact195/124/82814720861 OPEN,legacy124 inheritednotresupplied. Actual authority/DTO/source/audit/Files/policy/commercial/financial/AT/device/runtime/U0 gates OPEN. No whole-role/unit acceptance.

No runtime reservation/browser/ports/tests;4870 untouched. S1A separately uses frozen039 for authorized backend-owned scan work, no new A build/scan claim. Please inspect source meaning alongside deterministic joins in FIELD-ACTION-OVERLAY/MAP, ERROR-GUIDANCE and CONTRACT-GAPS.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries) and all(sha(ROOT/p)==h for p,h in software.items())
print(json.dumps({'request':'S2A-REQ-040','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'softwareIdentitiesUnchanged':156,'screens':4,'fields':57,'actions':4,'errors':3,'sourceContexts':468}))
