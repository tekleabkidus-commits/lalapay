from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,difflib,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'retest-023';snap=out/'snapshot';prior=own/'review-022';old=own/'review-021';folder=snap/'delivery/ui/U00/preparation-023';sha=lambda b:hashlib.sha256(b).hexdigest()
d=json.loads((folder/'B021-DISPOSITION.json').read_bytes());assert d['verifiedFiles']==1001
for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/d[p]).read_bytes())==d[h]
m=json.loads((root/d['manifestPath']).read_bytes());assert len(m['files'])==1001
for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
prefix=json.loads((folder/'RECORD-PREFIXES.json').read_bytes());records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block);p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256']
  for required in [d['reportSha256'],d['manifestSha256'],'29unitPASS1ENOENT','715file omission','24hook probes12pass12fail','test helper','B022source review remains separate/pending','542','115','statusesOPEN','52partialfiles','agent-attribution erratum','all good','No specific inspected screen/viewport','NOT_GRANTED']:assert required.encode() in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ022_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
for name in ['SOURCE-CONTRACT.json','SOURCE-READS.json']:assert (folder/name).read_bytes()==(old/'snapshot/delivery/ui/U00/preparation-021'/name).read_bytes()
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());reads=json.loads((folder/'SOURCE-READS.json').read_bytes());refs=[]
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
for r in reads['records']:
 data=(snap/r['path']).read_bytes();assert sha(data)==r['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip();u=units[r['unitId']];assert text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'];refs.append(r['unitId'])
assert len(refs)==4 and len(contract['unitAspects'])==3
(out/'READ-SOURCE-CONTEXT.txt').write_bytes((old/'READ-SOURCE-CONTEXT.txt').read_bytes())
basis=json.loads((folder/'SOURCE-BASIS.json').read_bytes())
for r in basis['files']:assert sha((snap/r['path']).read_bytes())==r['sha256']
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==113;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==5 and sum(r['state']=='CHANGED' for r in actual.values())==4 and sum(r['state']=='ADDED' for r in actual.values())==1
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert identity['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
for r in json.loads((prior/'CAPTURE-RESULT.json').read_bytes())['frontend_delta']:assert r['state']=='UNCHANGED'
apps=['agent-portal','backoffice','saas-admin','iframe-checkout'];configs={f'apps/{a}/vite.config.ts' for a in apps};testfile='tests/document-title.test.ts';normalized=[]
for rel in configs:
 before=(old/'snapshot/frontend'/rel).read_text(encoding='utf-8');after=(snap/'frontend'/rel).read_text(encoding='utf-8');assert before.replace("'__LALAPAY_DOCUMENT_TITLE__',title","'__LALAPAY_DOCUMENT_TITLE__',()=>title")==after;normalized.append(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='REQ021/'+rel,tofile='REQ023/'+rel)))
(out/'NORMALIZED-CONFIG-DELTA.diff').write_text('\n'.join(normalized),encoding='utf-8')
assert len(identity['builtArtifacts'])==16
for r in identity['builtArtifacts']:assert r['sameAs022'] and sha((snap/r['path']).read_bytes())==r['sha256'] and (snap/r['path']).read_bytes()==(prior/'snapshot'/r['path']).read_bytes()==(old/'snapshot'/r['path']).read_bytes()
specs=[('baseline-20260909T071646Z',[2]),('baseline-20260909T071707Z',[0,0,1]),('fixed-20260909T071742Z',[0,0,0]),('20260909T071821Z',[0]*6)];runs=[];sets={};catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';catalogsha='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
for name,exits in specs:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==113;sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest
 assert [r['exitCode'] for r in result['commands']]==exits and result['changedInputs']==[] and result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes())
 for i,r in enumerate(result['commands'],1):assert sha((run/r.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==r['stdoutSha256'] and sha((run/r.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==r['stderrSha256']
 source=json.loads((run/'SOURCE-INPUT.json').read_bytes());assert source['path']==catalog and source['sha256']==catalogsha
 if 'archivePath' in source:assert sha((run/source['archivePath']).read_bytes())==catalogsha
 runs.append({'name':name,'inputs':113,'exits':exits,'input_manifest_sha256':result['inputManifestSha256']})
first,baseline,fixed,final=[x[0] for x in specs]
assert set(sets[first])==set(sets[baseline])==set(sets[fixed]);assert {k for k in sets[first] if sets[first][k]!=sets[baseline][k]}=={testfile};assert {k for k in sets[baseline] if sets[baseline][k]!=sets[fixed][k]}==configs;assert sets[fixed]==sets[final]=={r['path'][9:]:r['sha256'] for r in delta}
firsttest=(folder/first/'inputs/frontend'/testfile).read_text(encoding='utf-8');basetest=(folder/baseline/'inputs/frontend'/testfile).read_text(encoding='utf-8');assert firsttest.replace('await hook(html,','await hook.call({} as ThisParameterType<typeof hook>,html,')==basetest
(out/'PRODUCER-TEST-HELPER-CORRECTION.diff').write_text(''.join(difflib.unified_diff(firsttest.splitlines(True),basetest.splitlines(True),fromfile=first,tofile=baseline)),encoding='utf-8')
assert 'this' in (folder/first/'01-stdout.log').read_text(encoding='utf-8') and '24 failed | 12 passed (36)' in (folder/baseline/'03-stdout.log').read_text(encoding='utf-8') and '36 passed (36)' in (folder/fixed/'03-stdout.log').read_text(encoding='utf-8') and '66 passed (66)' in (folder/final/'03-stdout.log').read_text(encoding='utf-8')
integration=json.loads((folder/'INTEGRATION.json').read_bytes());draft=json.loads((folder/'DRAFT-IDENTITY.json').read_bytes());assert integration['files']==draft['files'] and len(draft['files'])==5
for r in draft['files']:
 before=prior/'snapshot/frontend'/r['path'];assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None);assert sha((folder/'draft'/r['path']).read_bytes())==r['draftSha256']==sha((snap/'frontend'/r['path']).read_bytes())==sha((folder/fixed/'inputs/frontend'/r['path']).read_bytes())
built=[p for p in (folder/final/'built').rglob('*') if p.is_file()];assert len(built)==16
for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(folder/final/'built')).read_bytes()
producerstats=json.loads((folder/final/'artifacts/browser-results.json').read_bytes())['stats'];assert (producerstats['expected'],producerstats['unexpected'],producerstats['skipped'],producerstats['flaky'])==(126,0,0,0) and (folder/final/'04-stderr.log').read_bytes()==b''
pack=folder/'package-20260909T072450Z';package=json.loads((pack/'PACKAGE-INPUTS.json').read_bytes());expected={r['path']:r['sha256'] for r in delta};expected[catalog]=catalogsha;assert len(package)==114 and package==expected
for rel,digest in package.items():assert sha((snap/rel).read_bytes())==digest
pr=json.loads((pack/'RESULTS.json').read_bytes());assert pr['packageInputsSha256']==sha((pack/'PACKAGE-INPUTS.json').read_bytes()) and pr['changedInputs']==[] and pr['priorSnapshotFallback']=='NONE' and [r['exitCode'] for r in pr['commands']]==[0,0]
for i,r in enumerate(pr['commands'],1):assert sha((pack/f'{i:02d}-stdout.log').read_bytes())==r['stdoutSha256'] and sha((pack/f'{i:02d}-stderr.log').read_bytes())==r['stderrSha256']
assert '66 passed (66)' in (pack/'02-stdout.log').read_text(encoding='utf-8')
preflight=json.loads((folder/'PACKAGING-PREFLIGHT.json').read_bytes());assert preflight['selectedAtDeclaredPath'] and preflight['exactCatalogInFinalPacket'] and preflight['sourceFixture']['sha256']==catalogsha
request=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes());assert catalog in {r['path'] for r in request['files']} and sha((out/catalog).read_bytes())==sha((snap/catalog).read_bytes())==catalogsha
commands=json.loads((out/'independent-commands/RESULTS.json').read_bytes());assert len(commands)==7 and [r['exit_code'] for r in commands]==[0]*7
for r in commands:assert sha((out/'independent-commands'/r['stdout']).read_bytes())==r['stdout_sha256'] and sha((out/'independent-commands'/r['stderr']).read_bytes())==r['stderr_sha256']
assert '66 passed (66)' in (out/'independent-commands/units-stdout.log').read_text(encoding='utf-8') and (out/'independent-commands/build-stderr.log').read_bytes()==b''
stats=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(126,0,0,0)
probe=json.loads((out/'BUILD-TITLE-PROBES.json').read_bytes());assert len(probe['rows'])==probe['passed']==24 and probe['failed']==0 and all(r['matches'] for r in probe['rows']);oldprobe=json.loads((old/'BUILD-TITLE-PROBES.json').read_bytes());assert oldprobe['failed']==12
for a,b in zip(probe['rows'],oldprobe['rows']):assert all(a[k]==b[k] for k in ['app','title','currentDefault','expected']) and a['actual']==a['expected']
assert (out/'frontend/reviewer-build-titles.mjs').read_bytes()==(old/'frontend/reviewer-build-titles.mjs').read_bytes()
cmd=json.loads((out/'independent-build-probes/COMMAND.json').read_bytes());assert cmd['exit_code']==0 and cmd['original_B021_probe_byte_identical']
for name,key in [('stdout.log','stdout_sha256'),('stderr.log','stderr_sha256')]:assert sha((out/'independent-build-probes'/name).read_bytes())==cmd[key]
post=json.loads((out/'POST-RUN-IDENTITY.json').read_bytes());assert len(post['files'])==129 and post['mismatches']==0 and all(r['matches'] for r in post['files'])
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'B021_disposition':d,'source_context_units':refs,'bounded_aspects':3,'source_contract_unchanged_from021':True,'frontend_inputs':113,'frontend_deltas':list(actual.values()),'artifacts_unchanged_from021_and022':16,'producer_runs':runs,'producer_final_browser':producerstats,'packaging_preflight_inputs':114,'packaging_preflight_commands':pr['commands'],'independent_commands':commands,'independent_browser':stats,'original_B021_hook_regression':{'cases':24,'passed':24,'failed':0,'same_script_and_inputs':True},'closed_findings':['S2B-UI-021-F01 P3','S2B-UI-021-F02 P3'],'result':'PASS_SCOPED','new_findings':[],'B022_source_review':'PENDING_SEPARATE; captured281bytes verified, not semantically accepted','stage_acceptance':'NOT_GRANTED','limitations':contract['qualifications'],'native_browser':'No additional native session: runtime sources and all16artifacts unchanged; prior021runtime/native evidence preserved; canonical browser126 rerun.'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'result':'PASS_SCOPED','closed_findings':result['closed_findings'],'records':10,'source_units':4,'producer_runs':runs,'packaging_inputs':114,'independent_browser':stats,'original_B021_hook_regression':result['original_B021_hook_regression']},indent=2))
