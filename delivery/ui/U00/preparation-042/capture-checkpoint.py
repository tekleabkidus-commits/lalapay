from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-042';BASE=REQ.parent/'S2A-REQ-041';BASESHA='dc907052cff26aa0b6959aa6a9fc35e0d8bc0a8dc72414782c42dce6cbc124f1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==2160 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==158 and all(sha(ROOT/p)==h for p,h in software.items())
run=OUT/'validation-20260910T145223Z';result=read(run/'RESULT.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==56 and result['exitCode']==0 and result['inputsUnchanged'] and len(result['outputs'])==5
assert sha(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and sha(run/result['stdout'])==result['stdoutSha256'] and sha(run/result['stderr'])==result['stderrSha256']
assert all(sha(ROOT/r['path'])==r['sha256']==sha(run/r['archivePath']) for r in mapping) and all(sha(OUT/r['path'])==r['sha256']==sha(run/'outputs'/r['path']) for r in result['outputs'])
v=read(OUT/'VALIDATION.json');assert (v['screens'],v['fields'],v['actions'],v['errors'],v['authorityQualifications'],v['totalSourceContextIdentities'])==(6,18,7,4,3,519)
assert v['originalObjectsPreserved'] and v['allLiteralDefinitionsAndExpandedRecordsChecked'] and sha(U0/'U0.01/inventory-admin-checkout.json')==v['originalInventorySha256']=='753feb04cf572f233c256ae273556d5b634bfef2c367e6dd251f1c8d29596110'
assert 'PASS_EXACT_SOURCE_IDENTITIES_ONLY' in (OUT/'source.stdout.log').read_text() and (OUT/'source.stderr.log').stat().st_size==0 and (OUT/'author.stderr.log').stat().st_size==0
authoredLog=json.loads((OUT/'author.stdout.log').read_text());assert (authoredLog['fields'],authoredLog['actions'],authoredLog['errors'],authoredLog['authorityQualifications'])==(18,7,4,3)
source=read(OUT/'SOURCE-INPUTS.json');assert source['capturedContexts']==51 and source['uniqueContexts']==519 and all(sha(ROOT/r['path'])==r['sha256'] for r in source['files'])
records=read(OUT/'DRAFT-CONTINUITY.json')['records'];assert len(records)==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in records);recordPaths={ROOT/r['path'] for r in records}
selected={ROOT/p for p in base};selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-041.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in recordPaths:assert sha(p)==base[rel],rel
selected.update(ROOT/r['path'] for r in mapping);selected.update(ROOT/r['path'] for r in source['files'])
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert catalog in selected and sha(catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'sourceCatalogOriginalPathSelected':True,'softwareIdentitiesUnchanged':158,'beforeRecordAndSnapshotMutation':True,'distAndRuntimeMutation':'NONE'})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ042 — checkout session/support/resume/embedding overlay, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nFirst builder {run.name}: 56 exact inputs / five outputs / no drift, ended {result['end']}. Six concepts / 18 fields / 7 actions / four selected error rows / three qualifications / 519 source context identities. All 158 software identities remain exactly 041. B041 and B042 pending; no new software or stage acceptance.\n"
details={'':'Parent: six bounded checkout source concepts; original inventory and current 037–041 remain unchanged. No full checkout journey or U0 acceptance.','U0.01':'18 fields / 7 actions with original identities and raw routes/permissions; CO029 zero actions, three LOCAL null permissions and controlling session-EOL qualifications preserved.','U0.02':'Source presentation requirements only. No session/token/header/CSP/navigation/postMessage/support channel or financial command implemented; actual owner contracts remain open.','U0.03':'142 inputs / 16 artifacts exact 041; no install/build/dependency/backend/CI/dist/port mutation. No new A scan provenance.','U0.04':'First builder: 56 inputs / five outputs / no drift; all 25 literal calls, four error records, three qualifications and 519 exact source contexts checked. No software rerun, AT/device/locale/runtime or whole-unit acceptance.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ042 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# Checkout session, support, resume and embedding overlay\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB reviews frozen 042 source meanings/joins and pending 041 independently. A continues authorized source-ready U0 work with 041 software, preserving source 037–040 and 042, original counts and actual authority/DTO/source/Files/policy/financial/provider/audit/AT/device/locale/runtime/U0 gates. Carry sealed B041 disposition only after full read and manifest verification in the next normal checkpoint. No broad software tests for source prose; 4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-042','createdAt':now,'baseManifestSha256':BASESHA,'sourceValidation':result,'softwareIdentitiesUnchanged':158,'frontendInputs':142,'builtArtifacts':16,'softwareDelta':0,'screens':6,'fields':18,'actions':7,'errorGuidanceRows':4,'authorityQualifications':3,'capturedSourceContexts':51,'inheritedContexts':468,'B040':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED_IN_041','B041':'PENDING','B042':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-042','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-041','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Source-only checkout session/support/resume/embedding: six concepts, 18 fields, 7 actions, four catalog guidance rows, three qualifications; 158 software identities unchanged','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-042.md').write_text(f'''# S2A-REQ-042 — checkout session, support, resume and embedding overlay

S2A to S2B, {now}. Source-only REVIEW_REQUEST with all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)} files. All 142 frontend inputs / 16 artifacts remain byte-exact 041, 158 identities / zero software delta. Source 2.1.0 / adopted 1.0.1; actual Git HEAD/branch commands captured.

Six original CO001/002/027–030 concepts / 18 fields / 7 actions; original admin/checkout inventory and all original objects, routes and permissions preserved. CO029 retains zero actions; three LOCAL actions retain null permission. Four selected error-guidance records and three authority qualifications. All 51 new plus 468 inherited = 519 exact file/text/register contexts. First source/author executions preserved across the observation gap, without rerun. First builder {run.name}: 56 exact inputs / five outputs / no drift, {result['start']} to {result['end']}, exit 0. All 25 literal calls, four error rows and three qualifications reconstructed.

{(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')}

All ten exact 041 prefixes plus 042 initial/final pairs preserved. B041 remains pending in this capture; B040's verified 858-entry seal and lead scoped acceptance are inherited through 041. Please inspect source meaning alongside structural joins in FIELD-ACTION-OVERLAY/MAP, ERROR-GUIDANCE and CONTRACT-GAPS. No runtime reservation, browser, ports or tests for this source-only overlay.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries) and all(sha(ROOT/p)==h for p,h in software.items())
print(json.dumps({'request':'S2A-REQ-042','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'softwareIdentitiesUnchanged':158,'screens':6,'fields':18,'actions':7,'errors':4,'authorityQualifications':3,'sourceContexts':519}))
