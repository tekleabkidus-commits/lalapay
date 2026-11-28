from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-039';BASE=REQ.parent/'S2A-REQ-038';BASESHA='38e8851353db7a6dabba673b5d65096e67b629c3b483011ef708ff64f6b142e7'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==645 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==156 and all(sha(ROOT/p)==h for p,h in software.items())
run=OUT/'validation-20260909T210012Z';result=read(run/'RESULT.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==46 and result['exitCode']==0 and result['inputsUnchanged'] and len(result['outputs'])==5
assert sha(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and sha(run/result['stdout'])==result['stdoutSha256'] and sha(run/result['stderr'])==result['stderrSha256']
assert all(sha(ROOT/r['path'])==r['sha256']==sha(run/r['archivePath']) for r in mapping) and all(sha(OUT/r['path'])==r['sha256']==sha(run/'outputs'/r['path']) for r in result['outputs'])
v=read(OUT/'VALIDATION.json');assert (v['screens'],v['fields'],v['actions'],v['errors'],v['totalSourceContextIdentities'])==(3,22,8,11,416)
assert v['originalObjectsPreserved'] and v['allLiteralAuthorArgumentsChecked'] and sha(U0/'U0.01/inventory-agent-backoffice.json')==v['originalInventorySha256']=='ea4ede17d1ea01ea06c4851c06d3abcec060990bcd7f9222e5fcb1c4a84b478a'
assert 'PASS_EXACT_SOURCE_IDENTITIES_ONLY' in (OUT/'source.stdout.log').read_text() and (OUT/'source.stderr.log').stat().st_size==0 and (OUT/'author.stderr.log').stat().st_size==0
source=read(OUT/'SOURCE-INPUTS.json');assert source['capturedContexts']==113 and source['uniqueContexts']==416 and all(sha(ROOT/r['path'])==r['sha256'] for r in source['files'])
records=read(OUT/'DRAFT-CONTINUITY.json')['records'];assert len(records)==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in records);recordPaths={ROOT/r['path'] for r in records}
selected={ROOT/p for p in base};selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-038.md'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in recordPaths:assert sha(p)==base[rel],rel
selected.update(ROOT/r['path'] for r in mapping);selected.update(ROOT/r['path'] for r in source['files'])
for n,count in [('B037-DISPOSITION.json',584),('B038-DISPOSITION.json',663)]:
 d=read(OUT/n);assert d['verifiedFiles']==count
 for key in ['report','manifest']:
  p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert catalog in selected and sha(catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'sourceCatalogOriginalPathSelected':True,'softwareIdentitiesUnchanged':156,'beforeRecordAndSnapshotMutation':True,'distAndRuntimeMutation':'NONE'})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ039 — Funding field/action overlay, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nFirst source builder {run.name} PASS:46 exact inputs/five outputs/no drift, ended {result['end']}. Three selected concepts/22fields/8actions/11 selected catalog rows,416 source context identities. All156 software identities remain exactly036. B037584 and B038663 verified plus lead scoped source acceptance carried.039 review pending.\n"
details={'':'Parent: bounded funding field/action overlay; original inventory/current037 journeys/038 debt overlay/software036 unchanged. No whole-role/workflow/U0 acceptance.','U0.01':'22 fields/8 actions in AG028/AG029/BO019 annotated; original objects/routes/permissions preserved. Proof-view null route and exact per-action permission remain open.','U0.02':'Source guidance for future patterns; private upload/digest/seal/version/intent is not product copy. No component changes or live binding.','U0.03':'140 inputs/16 artifacts byte-exact036. No install/build/dependency/backend/CI/dist/port mutation. Original declared catalog path retained.','U0.04':'First source extraction/author and46input/fiveoutput builder PASS/no drift; all30 literal calls checked argument by argument,11 raw catalog rows/416 identities. No software rerun or actual AT/device/runtime acceptance.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ039 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# Funding field/action overlay\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB reviews frozen039 source meaning and exact joins. A continues source-ready U0 with current037 journeys and038/039 overlays; original counts and real authority/API/Files/policy/financial/AT/device/runtime/U0 gates remain open. No broad software tests for source prose. Stable4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-039','createdAt':now,'baseManifestSha256':BASESHA,'sourceValidation':result,'softwareIdentitiesUnchanged':156,'frontendInputs':140,'builtArtifacts':16,'softwareDelta':0,'screens':3,'fields':22,'actions':8,'errorGuidanceRows':11,'capturedSourceContexts':113,'inheritedContexts':303,'B037':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED','B038':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED','B039':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-039','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-038','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Source-only three-concept funding overlay:22fields8actions11error rows,156software identities unchanged','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-039.md').write_text(f'''# S2A-REQ-039 — Funding field/action overlay

S2A to S2B, {now}. Source-only REVIEW_REQUEST U0.01 partial field/action/state/error annotations with all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)} files. All140 frontend inputs/16 artifacts remain036 byte-exact,156 identities/zero software delta. Source2.1.0/adopted1.0.1; actual Git HEAD/branch commands captured.

All22 existing fields/8 actions in AG028/AG029/BO019 have annotations with original objects and raw routes/permissions retained. Proof-view route stays null and exact per-action permission unratified. Eleven selected catalog rows supply qualified guidance, not exhaustive endpoint contracts. Private upload ID/digest/seal/version/intent is not product copy. No separate staff-topup BO038 workflow, financial arithmetic or generated API/Files binding.

Full domains29 and selected actual owner rows:113 captured plus303 inherited contexts=416 exact identities. First source extraction/author and first validation20260909T210012Z46inputs/fiveoutputs/no drift PASS21:00:12.293870–21:00:13.036504UTC. Every argument of30 literal calls checked, exact errors/source/original-object joins retained. Executable scripts/exact mapped inputs/raw outputs archived. Current037 sixteen journeys and038 debt overlay/original172/941/329/124 inventory unchanged. No software tests/runtime/browser/ports;4870 untouched.

Source meaning separates agent entry from staff review/approval; completed attached upload/persisted digest from scan-gated finance/serve and configured proofless null; one-open PER KIND; wizard AVAILABLE advisory versus locked execution guards; feature OFF/new entry versus existing review; dual pending versus same-commit financial execution; cash-out reviewer exclusion and requester/eligible staff separation; atomic linked withdrawal/reject/expiry, server blocklist, immutable tuple and original-identity uncertainty.

Allten exact038prefixes plus039initial/final pairs carry fully read/first-verified B037584 and B038663 plus lead scoped acceptance. B037seal20:43:08 preceded038capture20:43:48/model delivery after; frozen pending knowledge is unchanged. B038+lead reached A before039capture. All prior036/035/034/031/032 failures/bytes/native/print/timing, correctedPLAYER/F01, original967195124/82814720861/legacyqueue/SEM004 and real gates stay OPEN. No whole-role/unit/U0 advancement.

Please inspect source meaning as well as deterministic joins. FIELD-ACTION-MAP, FIELD-ACTION-OVERLAY, ERROR-GUIDANCE and CONTRACT-GAPS expose annotations and remaining contracts. No runtime reservation needed.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries) and all(sha(ROOT/p)==h for p,h in software.items())
print(json.dumps({'request':'S2A-REQ-039','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'softwareIdentitiesUnchanged':156,'screens':3,'fields':22,'actions':8,'errors':11,'sourceContexts':416}))
