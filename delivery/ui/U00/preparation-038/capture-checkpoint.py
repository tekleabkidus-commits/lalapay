from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-038';BASE=REQ.parent/'S2A-REQ-037';BASESHA='f218c46f64d10dca7772624b556052c25592c9ab9815e9c5a691e64c1ca7264f'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==566 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==156 and all(sha(ROOT/p)==h for p,h in software.items())
run=OUT/'validation-20260909T203918Z';result=read(run/'RESULT.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==34 and result['exitCode']==0 and result['inputsUnchanged'] and len(result['outputs'])==5
assert sha(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and sha(run/result['stdout'])==result['stdoutSha256'] and sha(run/result['stderr'])==result['stderrSha256']
assert all(sha(ROOT/r['path'])==r['sha256']==sha(run/r['archivePath']) for r in mapping) and all(sha(OUT/r['path'])==r['sha256']==sha(run/'outputs'/r['path']) for r in result['outputs'])
v=read(OUT/'VALIDATION.json');assert (v['screens'],v['fields'],v['actions'],v['errors'],v['totalSourceContextIdentities'])==(6,46,19,7,303)
assert v['originalObjectsPreserved'] and sha(U0/'U0.01/inventory-agent-backoffice.json')==v['originalInventorySha256']=='ea4ede17d1ea01ea06c4851c06d3abcec060990bcd7f9222e5fcb1c4a84b478a'
assert 'PASS_EXACT_SOURCE_IDENTITIES_ONLY' in (OUT/'source.stdout.log').read_text() and (OUT/'source.stderr.log').stat().st_size==0 and (OUT/'author.stderr.log').stat().st_size==0
source=read(OUT/'SOURCE-INPUTS.json');assert source['newExactContexts']==81 and all(sha(ROOT/r['path'])==r['sha256'] for r in source['files'])
records=read(OUT/'DRAFT-CONTINUITY.json')['records'];assert len(records)==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in records);recordPaths={ROOT/r['path'] for r in records}
selected={ROOT/p for p in base};selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-037.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in recordPaths:assert sha(p)==base[rel],rel
selected.update(ROOT/r['path'] for r in mapping);selected.update(ROOT/r['path'] for r in source['files'])
d=read(OUT/'B036-DISPOSITION.json');assert d['verifiedFiles']==1613
for key in ['report','manifest']:
 p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert catalog in selected and sha(catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'sourceCatalogOriginalPathSelected':True,'softwareIdentitiesUnchanged':156,'beforeRecordAndSnapshotMutation':True,'distAndRuntimeMutation':'NONE'})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ038 — Debt-workbench field/action overlay, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nFirst source builder {run.name} PASS:34 exact inputs/five outputs/no drift, ended {result['end']}. Six selected concepts/46field identities/19action identities/seven catalog guidance rows,303 source context identities. All156 software identities remain exactly036. B0361613 verified/lead scoped acceptance carried; B037 and B038 independent source reviews pending.\n"
details={'':'Parent: bounded field/action overlay, all original inventory/current037 journeys and software036 preserved. No complete role/workbench or stage acceptance.','U0.01':'46 fields/19 actions in BO051–056 annotated with source owner/visibility/immutability/input/state/refusal/uncertainty and explicit DTO/permission/Files gaps; original identities unchanged.','U0.02':'Source guidance for future patterns only; no component changes or live binding. Private hash/version machinery is not product copy.','U0.03':'140 inputs/16 artifacts byte-exact036; no install/build/dependency/backend/CI/dist/port mutation. Original error-catalog path retained.','U0.04':'Source extraction and first34input/fiveoutput builder pass without drift; seven catalog rows preserved. No software reruns solely for source annotations; all actual AT/device/runtime checks remain gates.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ038 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# Debt-workbench field/action overlay\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB independently reviews frozen038 source semantics and identity joins after037. A continues source-ready U0 inventory/components with current037 journeys and this separate field/action overlay. Original counts and all real authority/API/Files/policy/financial/AT/device/runtime/U0 gates remain open; no broad software tests for source prose. Stable4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-038','createdAt':now,'baseManifestSha256':BASESHA,'sourceValidation':result,'softwareIdentitiesUnchanged':156,'frontendInputs':140,'builtArtifacts':16,'softwareDelta':0,'screens':6,'fields':46,'actions':19,'errorGuidanceRows':7,'newSourceContexts':81,'inheritedContexts':222,'B036':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED','B037':'PENDING_INDEPENDENT_SOURCE_REVIEW','B038':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-038','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-037','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Source-only six-concept debt overlay:46fields19actions7error rows,156software identities unchanged','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-038.md').write_text(f'''# S2A-REQ-038 — Debt-workbench field/action overlay

S2A to S2B, {now}. Source-only REVIEW_REQUEST U0.01 partial field/action/state/error annotations with all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)} files. All140 frontend inputs/16 artifacts remain036 byte-exact,156 identities/zero software delta. Source2.1.0/adopted1.0.1; actual Git HEAD/branch commands captured.

The overlay covers all46 existing fields and19 actions in six concepts BO051–056, preserving original objects and raw compact routes/permissions. Seven owner catalog rows supply qualified guidance. Open-proposal route stays null and its allowed-action mapping remains open; policy collection read and case policy metadata read stay distinct. Private sealed payload/current-version plumbing is not product copy. Eight receipt-detail source concepts remain annotations inside aggregate fields, not ratified DTO properties or new historical field IDs.

81 new full contexts+222 inherited exact contexts=303 identities. First source extraction/author and first builder validation20260909T203918Z34inputs/fiveoutputs/no drift PASS; executable scripts/exact mapped inputs/raw outputs archived. Current037 sixteen journeys and original inventory172/941/329/124 remain unchanged. No software tests for source annotations, no API/permission/Files/policy/financial arithmetic or runtime binding.

Allten exact037 prefixes+038initial/final pairs carry fully read/verified B0361613 and lead static grouping acceptance, original runtime/byte/failed-test/native qualifications and prior B0351455/B034F01/current corrected034 inputs. Preserve037 pending-at-capture knowledge and B035seal20:11:37-before036capture20:11:48/modeldelivery-after timeline. B037/B038 reviews pending. Original967195124/82814720861/legacyqueue/SEM004 attribution and allrealgates stay OPEN; no whole-role/unit/U0 advancement.

Please inspect source meaning as well as deterministic coverage joins. FIELD-ACTION-MAP, FIELD-ACTION-OVERLAY, ERROR-GUIDANCE and CONTRACT-GAPS expose the annotations and unresolved contracts. No runtime ports reserved; stable4870 untouched.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries) and all(sha(ROOT/p)==h for p,h in software.items())
print(json.dumps({'request':'S2A-REQ-038','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'softwareIdentitiesUnchanged':156,'screens':6,'fields':46,'actions':19,'errors':7,'sourceContexts':303}))
