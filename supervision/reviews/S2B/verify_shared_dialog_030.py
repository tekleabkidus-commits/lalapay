from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,zipfile,base64,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-030';snap=out/'snapshot';p=snap/'delivery/ui/U00/preparation-030';prior=own/'review-029/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda f:json.loads(f.read_bytes())
def rows(f):return list(csv.DictReader(f.open(encoding='utf-8-sig',newline='')))
def specs(report):
 def walk(x):
  yield from x.get('specs',[])
  for s in x.get('suites',[]):yield from walk(s)
 return list(walk(report))
def stats(f,passed,failed):
 d=read(f);assert d['stats']['expected']==passed and d['stats']['unexpected']==failed and d['stats']['skipped']==d['stats']['flaky']==0;return d
request=read(out/'SNAPSHOT-MANIFEST.json');assert sha((out/'SNAPSHOT-MANIFEST.json').read_bytes())=='52cefd97ac8697b6b6e2ee4ae04d38479884e2f39d5f65d381a4eb7edffce6b4' and len(request['files'])==955
for r in request['files']:
 b=(snap/r['path']).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes']
capture=read(out/'CAPTURE-RESULT.json');delta=capture['frontend_delta'];assert len(delta)==121 and len([r for r in delta if r['state']!='UNCHANGED'])==4 and len([r for r in delta if r['state']=='ADDED'])==2
identity=read(p/'CHECKPOINT-IDENTITY.json');assert identity['baseManifestSha256']==sha((own/'review-029/SNAPSHOT-MANIFEST.json').read_bytes()) and identity['stageAcceptance']=='NOT_GRANTED' and identity['B030']=='PENDING'
for r in identity['frontendDelta']:
 d=next(x for x in delta if x['path']==r['path']);assert d['old_sha256']==r['beforeSha256'] and d['sha256']==r['afterSha256']
artifact_rows=identity['builtArtifacts'];assert len(artifact_rows)==16 and sum(r['sameAs029'] for r in artifact_rows)==10
for r in artifact_rows:
 b=(snap/r['path']).read_bytes();assert sha(b)==r['sha256'];old=prior/r['path'];assert r['sameAs029']==(old.exists() and old.read_bytes()==b)
shared='frontend/packages/design-system/src/primitives.tsx';assert sha((snap/shared).read_bytes())=='51ced73ca17afa21e9d48e000e58c1c7bc845e610d306a7211659741c2662594' and sha((prior/shared).read_bytes())=='a906702ac377bfe2a3eaf955d270281e69fa55289d6ae0312106b7262dbb46d0'
old=(prior/shared).read_text(encoding='utf-8');new=(snap/shared).read_text(encoding='utf-8');assert old[old.index('function ReviewedDangerousDialog'):]==new[new.index('function ReviewedDangerousDialog'):]
assert "JSON.stringify([props.reviewedContextId,props.title,props.auditNotice,props.cancelLabel,props.confirmLabel,!!props.severe,props.severe?t('severeKeyboard'):null])" in new
legacy=[]
for n in ['016','019','022','025','027','028','029']:
 for filename in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=f'delivery/ui/U00/preparation-{n}/{filename}';b=(snap/rel).read_bytes();assert b==(own/f'review-{n}/snapshot'/rel).read_bytes();legacy.append({'path':rel,'sha256':sha(b)})
for rel in ['delivery/ui/U00/preparation-028/REMAINDER-AUDIT.json','delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv']:
 assert (snap/rel).read_bytes()==(prior/rel).read_bytes();legacy.append({'path':rel,'sha256':sha((snap/rel).read_bytes())})
representation=read(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json');assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')}
source=read(p/'SOURCE-READS.json')['records'];assert len(source)==6 and {r['unitId'] for r in source}=={'SRC077-U0023','SRC077-U0026','SRC077-U0036','SRC078-U0018','SRC079-U0009','SRC079-U0013'}
for r in source:
 data=(snap/r['path']).read_bytes();u=units[r['unitId']];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==docs[r['docId']]['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine']
contract=read(p/'SOURCE-CONTRACT.json');assert len(contract['unitAspects'])==6
for r,ref in zip(contract['unitAspects'],source):assert all(r[k]==v for k,v in ref.items()) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE' and r['remainingOwnedGap'] and r['boundedPreparationAspect']
basis=read(p/'SOURCE-BASIS.json');assert basis['boundedAspects']==basis['contextUnits']==6 and basis['semanticMutation']=='NONE'
for r in basis['sourceRegisters']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run_names=['baseline-20260909T093711Z','fixed-20260909T093906Z','fixed-20260909T094147Z','20260909T094327Z'];maps=[];run_checks=[]
for idx,name in enumerate(run_names):
 q=p/name;m=read(q/'INPUT-MANIFEST.json');assert len(m)==121;maps.append(m)
 for rel,h in m.items():assert sha((q/'inputs/frontend'/rel).read_bytes())==h
 r=read(q/'RESULTS.json');assert r['inputManifestSha256']==sha((q/'INPUT-MANIFEST.json').read_bytes()) and r['changedInputs']==[];commands=r['commands'];assert [x['exitCode'] for x in commands]==([0,0,1] if idx<2 else [0,0,0] if idx==2 else [0]*6)
 for i,c in enumerate(commands,1):
  for stream in ['stdout','stderr']:assert sha((q/c.get(stream,f'{i:02d}-{stream}.log')).read_bytes())==c[stream+'Sha256']
 catalog=read(q/'SOURCE-INPUT.json');assert catalog['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and sha((snap/catalog['path']).read_bytes())==catalog['sha256']
 if idx<3:assert sha((q/catalog['archivePath']).read_bytes())==catalog['sha256'];br=stats(q/'repair-results.json',0 if idx<2 else 8,8 if idx<2 else 0)
 else:br=stats(q/'artifacts/browser-results.json',163,0);assert re.search(r'Tests\s+66 passed',re.sub(r'\x1b\[[0-9;]*m','',(q/'03-stdout.log').read_text(encoding='utf-8')))
 if idx<2:
  for s in specs(br):
   errors=[e for t in s['tests'] for v in t['results'] for e in v.get('errors',[])];assert len(errors)==1 and 'Received: checked' in errors[0]['message'] and 'toBeChecked' in errors[0]['message']
 run_checks.append({'run':name,'inputs':len(m),'commands':commands,'browser_stats':br['stats'],'input_drift':[]})
assert set(maps[0])==set(maps[1])==set(maps[2])==set(maps[3])
assert [k for k in maps[0] if maps[0][k]!=maps[1][k]]==['packages/design-system/src/primitives.tsx'] and maps[1]==maps[2]
assert maps[0]['packages/design-system/src/primitives.tsx']==sha((prior/shared).read_bytes()) and maps[1]['packages/design-system/src/primitives.tsx']==sha((snap/shared).read_bytes())
assert {k for k in maps[2] if maps[2][k]!=maps[3][k]}=={'playwright.repair.config.ts','tools/serve-dialog-harness.mjs','tests/browser/shared-review-copy.spec.ts'}
for rel,h in maps[3].items():assert sha((snap/'frontend'/rel).read_bytes())==h
integration=read(p/'INTEGRATION.json');assert len(integration['files'])==4 and integration['changesBeyondFourFiles']==[]
for r in integration['files']:
 rel=r['path'];before=prior/rel;draft=p/run_names[2]/'inputs'/Path(rel);data=(snap/rel).read_bytes();assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None) and sha(draft.read_bytes())==r['draftSha256'] and sha(data)==r['afterSha256']
 if rel.endswith('shared-review-copy.spec.ts'):assert draft.read_bytes().replace(b'4999',b'4320')==data
 else:assert draft.read_bytes()==data
server_before=(p/run_names[2]/'inputs/frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8');server_after=(snap/'frontend/tools/serve-dialog-harness.mjs').read_text(encoding='utf-8');assert server_before.replace('4999','4320')==server_after
canonical=p/run_names[3]
for r in artifact_rows:assert sha((canonical/'built'/Path(r['path']).relative_to('frontend/apps')).read_bytes())==r['sha256']
diagnostic=read(p/'SHARED-RESOLUTION-DIAGNOSTIC.json');assert diagnostic['firstRunnerSha256']==sha((p/'run-regression-shared-resolution-first-attempt.py').read_bytes()) and diagnostic['nodeResolutionExitCode']==0 and (p/'shared-resolution-diagnostic.stdout.log').read_text(encoding='utf-8')==diagnostic['nodeResolution']
resolution=read(p/run_names[2]/'PACKAGE-RESOLUTION.json');assert resolution['exitCode']==0 and resolution['localSharedSourceSha256']==sha((snap/shared).read_bytes()) and resolution['runnerSha256']==sha((p/'run-regression.py').read_bytes())==sha((p/run_names[2]/'RUNNER.py').read_bytes()) and '/consent-repair-030-fixed-20260909T094147Z/frontend/packages/design-system/src/index.ts' in resolution['resolved']
trace_checks=[]
for name in run_names[:2]:
 traces=list((p/name).rglob('trace.zip'));assert len(traces)==8
 for f in traces:
  z=zipfile.ZipFile(f);matches=[]
  for n in z.namelist():
   if n.endswith('.network'):
    for line in z.read(n).decode().splitlines():
     x=json.loads(line).get('snapshot',{});url=x.get('request',{}).get('url','')
     if '/design-system/src/primitives.tsx' in url:assert '/Lapay/frontend/packages/design-system/src/primitives.tsx' in url and x['response']['status']==200;matches.append(url)
  assert matches;trace_checks.append({'trace':f.relative_to(out).as_posix(),'live_shared_module_urls':matches,'qualification':'Network URL evidence supports external live module resolution; no archived response-body byte identity is claimed.'})
draft=read(p/'DRAFT-CONTINUITY.json');dr={r['path']:r for r in draft['records']};prefix=read(p/'RECORD-PREFIXES.json');record_checks=[]
for stage in ['','U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  key=rel.as_posix();before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();d=dr[key];pr=prefix[key];assert data.startswith(before) and len(before)==d['beforeBytes'] and sha(before)==d['beforeSha256'] and sha(data[:pr['beforeBytes']])==d['sha256']==pr['beforeSha256'];block=data[pr['beforeBytes']:];pair.append(block)
  for text in ['121','163','66','828','147','61','967','195','124','093711Z','093906Z','094147Z','094327Z','B028','B029','all good','A030repair remainsindependentpending','attributionerratum']:assert text.encode() in block,(key,text)
  record_checks.append({'path':key,'REQ029_prefix_preserved':True,'progress_prefix_verified':True,'sha256':sha(data)})
 assert pair[0]==pair[1],stage
dispositions={}
for n,count,facts_count in [('028',364,74),('029',349,65)]:
 d=read(p/f'B{n}-DISPOSITION.json');assert d['verifiedFiles']==count
 for pathkey,hashkey in [('reportPath','reportSha256'),('manifestPath','manifestSha256'),('factReviewPath','factReviewSha256')]:assert sha((root/d[pathkey]).read_bytes())==d[hashkey]
 m=read(root/d['manifestPath']);assert len(m['files'])==count and len(rows(root/d['factReviewPath']))==facts_count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 dispositions[n]=d
checks=read(out/'independent-commands/RESULTS.json');assert [r['name'] for r in checks]==['install','resolution','types','boundaries','units','build','artifacts','browser'] and all(r['exit_code']==0 for r in checks)
for r in checks:
 for name in ['stdout','stderr']:assert sha((out/'independent-commands'/r[name]).read_bytes())==r[name+'_sha256']
b_resolution=read(out/'independent-commands/resolution-stdout.log');assert '/review-030/frontend/' in b_resolution['resolved'].replace('\\','/') and b_resolution['primitivesSha256']==sha((snap/shared).read_bytes())
post=read(out/'POST-RUN-IDENTITY.json');assert post['mismatches']==0 and len(post['files'])==137 and all(r['matches'] for r in post['files'])
for r in request['files']:
 if r['path'].startswith('frontend/'):assert sha((out/r['path']).read_bytes())==r['sha256']
b_browser=stats(out/'delivery/ui/U00/browser-results.json',163,0);assert re.search(r'Tests\s+66 passed',re.sub(r'\x1b\[[0-9;]*m','',(out/'independent-commands/units-stdout.log').read_text(encoding='utf-8')))
probe=stats(out/'independent-probes/results.json',5,1);repair=stats(out/'independent-focus-repair/results.json',1,0);assert len(specs(probe))==6 and len(specs(repair))==1
for directory,expected_exit in [('independent-probes',1),('independent-focus-repair',0)]:
 r=read(out/directory/'COMMAND.json');assert r['exit_code']==expected_exit
 for name in ['stdout','stderr']:assert sha((out/directory/(name+'.log')).read_bytes())==r[name+'_sha256']
observations=[]
for report in [probe,repair]:
 for s in specs(report):
  for t in s['tests']:
   for r in t['results']:
    for a in r.get('attachments',[]):
     if a['name']=='observations':v=json.loads(base64.b64decode(a['body']));assert v=={'errors':[],'writes':[]};observations.append({'test':s['title'],**v})
assert len(observations)==7
original=(out/'frontend/reviewer-tests/shared.spec.ts').read_bytes();assert (out/'independent-probes/source/shared.spec.ts').read_bytes()==original;corrected=(out/'frontend/reviewer-tests/focus-repair.spec.ts').read_bytes();assert original.decode('utf-8').replace("}await box.check();await update(page,{outside:'New outside content'","}await box.check();await input.focus();await update(page,{outside:'New outside content'").replace('\n','\r\n').encode('utf-8')==corrected
native=read(out/'native/states.json');assert len(native['transitions'])==6 and native['freshAffirmationBeforeEveryTransition']
for r in native['transitions']:v=r['state'];assert v['checked'] is False and v['disabled'] is True and v['focus']=='Cancel B030' and v['draft']=='B030 native retained draft'
completion=read(out/'native/completion.json');assert completion['escape']=={'dialogOpen':False,'completions':'Local completions: 0','focus':'Open B030'} and completion['completion']=={'dialogOpen':False,'completions':'Local completions: 1','focus':'Open B030'} and completion['reopen']=={'checked':False,'draft':'B030 native retained draft'} and completion['logs']==[]
cleanup=read(out/'RESOURCE-CLEANUP.json');assert all(not r['listening'] for r in cleanup['ports']) and cleanup['closed_tab']=='24' and cleanup['native_server_exit']==1
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':955,'frontend_inputs':121,'frontend_delta':identity['frontendDelta'],'built_artifacts':16,'built_artifacts_unchanged':10,'software_identities':137,'source_units':source,'source_aspects':6,'new_semantic_facts':0,'representation':representation['combined'],'legacy_identities':legacy,'legacy_queue_qualification':'REQ030 does not resupply semantic-004/UNIT-RECONCILIATION-QUEUE.json. Its124-gap history remains in unchanged frozen prior evidence; no new030 byte verification of that omitted file is claimed.','producer_runs':run_checks,'producer_resolution_failure_traces':trace_checks,'integration':integration,'records':record_checks,'paired_final_appends':5,'prior_dispositions':dispositions,'independent_commands':checks,'independent_browser_stats':b_browser['stats'],'B_probes':{'first_stats':probe['stats'],'corrected_stats':repair['stats'],'observations':observations,'qualification':'One reviewer focus precondition corrected; original source/trace/raw retained. No product failure inferred.'},'native':native,'native_completion':completion,'resources':cleanup,'scope':'Shared dialog-owned labels/tier/keyboard consent reset only; domain and editable consequences remain caller-owned; no new policy,grant,API,money,layout,dependency or primitive','disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','frontend_inputs','built_artifacts','built_artifacts_unchanged','software_identities','source_aspects','new_semantic_facts','paired_final_appends','disposition']},indent=2))
