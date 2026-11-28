from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'retest-026';snap=out/'snapshot';prior=own/'review-025/snapshot';old=own/'review-024';prep=snap/'delivery/ui/U00/preparation-026';sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_bytes())
d=read(prep/'B024-DISPOSITION.json');assert d['verifiedFiles']==1232 and d['findingId']=='S2B-UI-024-F01'
for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/d[p]).read_bytes())==d[h]
m=read(root/d['manifestPath']);assert len(m['files'])==1232
for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
capture=read(out/'CAPTURE-RESULT.json');delta=capture['frontend_delta'];assert capture['verified_files']==755 and len(delta)==119
changed=[r for r in delta if r['state']!='UNCHANGED'];assert len(changed)==2 and sum(r['state']=='UNCHANGED' for r in delta)==117
component='apps/backoffice/src/OnBehalfExamples.tsx';testrel='tests/browser/on-behalf-copy-repair.spec.ts';assert {r['path'] for r in changed}=={'frontend/'+component,'frontend/'+testrel}
identity=read(prep/'CHECKPOINT-IDENTITY.json');assert {r['path'] for r in identity['frontendDelta']}=={r['path'] for r in changed}
for r in identity['frontendDelta']:
 a=next(x for x in changed if x['path']==r['path']);assert a['sha256']==r['afterSha256'] and a['old_sha256']==r['beforeSha256']
assert len(identity['builtArtifacts'])==16
same=0
for r in identity['builtArtifacts']:
 assert sha((snap/r['path']).read_bytes())==r['sha256'];p=prior/r['path'];same+=int(p.exists() and p.read_bytes()==(snap/r['path']).read_bytes())
assert same==13
contract=read(prep/'SOURCE-CONTRACT.json');reads=read(prep/'SOURCE-READS.json')['records'];basis=read(prep/'SOURCE-BASIS.json');oldprep=old/'snapshot/delivery/ui/U00/preparation-024'
assert contract['sourceRelease']=='2.1.0' and contract['planningRelease']=='1.0.1' and len(contract['unitAspects'])==20 and len(reads)==92
assert sha((oldprep/'SOURCE-CONTRACT.json').read_bytes())==basis['baseSourceContractSha256'] and sha((oldprep/'SOURCE-READS.json').read_bytes())==basis['baseSourceReadsSha256']
oldreads={r['unitId']:r for r in read(oldprep/'SOURCE-READS.json')['records']};current={r['unitId']:r for r in reads};assert all(current[k]==v for k,v in oldreads.items()) and set(current)-set(oldreads)==set(basis['addedUnits'])=={'SRC077-U0023','SRC077-U0026','SRC078-U0018'}
for r in read(oldprep/'SOURCE-CONTRACT.json')['unitAspects']:assert r in contract['unitAspects']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
for r in reads:
 b=(snap/r['path']).read_bytes();u=units[r['unitId']];text='\n'.join(b.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip();assert sha(b)==r['fileSha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine']
for r in contract['unitAspects']:assert all(current[r['unitId']][k]==r[k] for k in ['docId','path','startLine','endLine','text','fileSha256','textSha256']) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE'
for r in read(old/'SUPPLEMENTAL-CONSENT-SOURCE.json')['records']:assert current[r['unit']]['fileSha256']==r['sha256'] and current[r['unit']]['text']==r['text']
prefix=read(prep/'RECORD-PREFIXES.json');records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  b=(prior/rel).read_bytes();z=(snap/rel).read_bytes();p=prefix[rel.as_posix()];assert z.startswith(b) and len(b)==p['beforeBytes'] and sha(b)==p['beforeSha256'];append=z[len(b):];pair.append(append)
  for val in ['S2B-UI-024-F01','119','155','66','92','20','636','113','95','967','195','124','agent-attribution erratum','NOT_GRANTED','all good','4870','tool transcript','pending independent026 retest',d['reportSha256'],d['manifestSha256']]:assert val.encode() in append,(rel,val)
  records.append({'path':rel.as_posix(),'REQ025_prefix_preserved':True,'append_bytes':len(append),'sha256':sha(z)})
 assert pair[0]==pair[1]
for name in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
 rel=Path('delivery/ui/U00/preparation-025')/name;assert (snap/rel).read_bytes()==(prior/rel).read_bytes()
attempt=read(prep/'CAPTURE-ATTEMPTS.json');assert sha((prep/attempt['failedAttempt']['scriptPath']).read_bytes())==attempt['failedAttempt']['scriptSha256'] and sha((prep/'capture-checkpoint.py').read_bytes())==attempt['correctedScriptSha256']
a=(prep/'capture-first-attempt.py').read_text(encoding='utf-8');z=(prep/'capture-checkpoint.py').read_text(encoding='utf-8');assert a.replace('len(ri)==120','len(ri)==119').replace('original120inputs','original119inputs')==z
assert sha((prior/'frontend/playwright.repair.config.ts').read_bytes())==attempt['preexistingConfigSha256']
for r in attempt['verifiedUnchangedRecords']:assert sha((prior/r['path']).read_bytes())==r['sha256']
assert len(attempt['verifiedUnchangedRecords'])==10 and attempt['requestAbsent'] and attempt['distBackupAbsent'] and attempt['softwareChanged']=='NONE' and 'NOT_SEPARATELY_CAPTURED' in attempt['failedAttempt']['rawProcessStream']
def collect(raw):
 rows=[]
 def walk(s):
  for sp in s.get('specs',[]):
   for t in sp.get('tests',[]):
    for r in t.get('results',[]):
     aa=[]
     for a in r.get('attachments',[]):
      if a.get('contentType')=='application/json' and 'body' in a:
       b=base64.b64decode(a['body']);v=json.loads(b)
       if a['name']=='console-and-mutations':assert v=={'errors':[],'requests':[]}
       aa.append({'name':a['name'],'sha256':sha(b),'value':v})
     rows.append({'title':sp['title'],'status':r['status'],'errors':[x['message'] for x in r.get('errors',[])],'attachments':aa})
  for c in s.get('suites',[]):walk(c)
 for s in raw['suites']:walk(s)
 return rows
runs=[];ims={};browserrows={}
for name,expected,unexpected in [('baseline-20260909T083819Z',0,9),('fixed-20260909T084014Z',9,0),('20260909T084126Z',155,0)]:
 run=prep/name;im=read(run/'INPUT-MANIFEST.json');r=read(run/'RESULTS.json');assert len(im)==119 and not r['changedInputs'] and sha((run/'INPUT-MANIFEST.json').read_bytes())==r['inputManifestSha256'];ims[name]=im
 for rel,h in im.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==h
 for i,c in enumerate(r['commands'],1):
  assert c['exitCode']==(1 if unexpected and i==3 else 0)
  for s in ['stdout','stderr']:assert sha((run/c.get(s,f'{i:02d}-{s}.log')).read_bytes())==c[s+'Sha256']
 canonical=name.startswith('2026');br=read(run/('artifacts/browser-results.json' if canonical else 'repair-results.json'));s=br['stats'];assert (s['expected'],s['unexpected'],s['skipped'],s['flaky'])==(expected,unexpected,0,0);browserrows[name]=collect(br)
 source=read(run/'SOURCE-INPUT.json');source_path=snap/source['path'] if canonical else run/source['archivePath'];assert sha(source_path.read_bytes())==source['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
 if canonical:
  assert im=={r['path'][9:]:r['sha256'] for r in delta};built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'name':name,'input_count':119,'command_exits':[c['exitCode'] for c in r['commands']],'browser_stats':s})
baseline='baseline-20260909T083819Z';fixed='fixed-20260909T084014Z';canonical='20260909T084126Z'
assert set(ims[baseline])==set(ims[fixed])==set(ims[canonical]) and {k for k in ims[baseline] if ims[baseline][k]!=ims[fixed][k]}=={component}
assert {k for k in ims[fixed] if ims[fixed][k]!=ims[canonical][k]}=={testrel,'playwright.repair.config.ts','tools/serve-dialog-harness.mjs'}
assert (prep/baseline/'inputs/frontend'/component).read_bytes()==(prior/'frontend'/component).read_bytes()
assert (prep/fixed/'inputs/frontend'/testrel).read_bytes().replace(b'4998',b'4320')==(snap/'frontend'/testrel).read_bytes()
serverrel='tools/serve-dialog-harness.mjs';assert (prep/fixed/'inputs/frontend'/serverrel).read_text(encoding='utf-8').replace('4998','4320')==(snap/'frontend'/serverrel).read_text(encoding='utf-8')
assert (snap/'frontend/playwright.repair.config.ts').read_bytes()==(prior/'frontend/playwright.repair.config.ts').read_bytes()
for r in attempt['targetedArchives']:assert r['count']==119 and r['allArchivesMatch'] and ims[r['run']]['playwright.repair.config.ts']==r['configSha256']
for t in browserrows[baseline]:assert t['status']=='failed' and any('toBeChecked' in e for e in t['errors'])
integration=read(prep/'INTEGRATION.json');assert len(integration['files'])==2 and not integration['changesBeyondTwoFiles']
for r in integration['files']:
 p=prior/r['path'];assert r['beforeSha256']==(sha(p.read_bytes()) if p.exists() else None);assert sha((snap/r['path']).read_bytes())==r['afterSha256'] and sha((prep/fixed/'inputs'/r['path']).read_bytes())==r['draftSha256']
for r in read(prep/'DRAFT-IDENTITY.json')['draftFiles']:assert sha((prep/'draft'/r['path']).read_bytes())==r['sha256']
for r in read(out/'B024-PROBE-REUSE.json')['copied']:assert sha((out/'frontend'/r['path']).read_bytes())==r['sha256']==sha((old/'frontend'/r['path']).read_bytes())
probes=[];counts={'material_and_edit_resets':0,'checker_guards':0,'recorded_title_states':0};titles=[]
for name,total in [('independent-probes',13),('independent-probes-notice-02',2)]:
 raw=read(out/name/'results.json');s=raw['stats'];assert (s['expected'],s['unexpected'],s['skipped'],s['flaky'])==(total,0,0,0);c=read(out/name/'COMMAND.json');assert c['exit_code']==0
 for stream in ['stdout','stderr']:assert sha((out/name/(stream+'.log')).read_bytes())==c[stream+'_sha256']
 tests=collect(raw);assert len(tests)==total
 for t in tests:
  for a in t['attachments']:
   if a['name']=='material-edits':assert len(a['value'])==18;counts['material_and_edit_resets']+=18
   if a['name']=='checker-guards':assert len(a['value'])==48 and all(x['blocked'] for x in a['value']);counts['checker_guards']+=48
   if a['name']=='review-heading-transitions':assert len(a['value'])==2 and all(not x['checked'] and x['disabled'] and x['focus']=='Cancel' for x in a['value']);counts['recorded_title_states']+=2;titles.append(t['title'])
 probes.append({'run':name,'stats':s,'tests':tests})
assert counts=={'material_and_edit_resets':90,'checker_guards':48,'recorded_title_states':14} and len(titles)==7
default=read(out/'delivery/ui/U00/browser-results.json')['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(155,0,0,0)
for r in read(out/'independent-commands/RESULTS.json'):
 assert r['exit_code']==0
 for s in ['stdout','stderr']:assert sha((out/'independent-commands'/r[s]).read_bytes())==r[s+'_sha256']
post=read(out/'POST-RUN-IDENTITY.json');assert len(post['files'])==135 and not post['mismatches']
native=read(out/'cua/native-consent-transitions.json');assert len(native)==5
for r in native:assert not r['checked'] and r['disabled'] and r['focus']=='Cancel' and [x['value'] for x in r['drafts']]==['2500.00','B026 native evidence','B026 native reason']
complete=read(out/'cua/native-completion.json');assert complete['dialogs']==0 and complete['focus']=='Confirm customized on behalf' and 'No approval, deposit resolution or financial action was submitted.' in complete['text']
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','closed_findings':['S2B-UI-024-F01 P2'],'new_findings':[],'request_files':755,'frontend_inputs':119,'frontend_delta':changed,'built_artifacts':16,'unchanged_artifacts':13,'software_identities':135,'source_context_units':92,'unchanged024_source_units':89,'added_consent_units':basis['addedUnits'],'bounded_aspects':20,'records':records,'paired_appends':5,'B024_disposition':d,'capture_attempts':attempt,'producer_runs':runs,'producer_baseline_failures':browserrows[baseline],'producer_fixed_copy_checks':{'cases':9,'fresh_change_restore_resets':18,'equal_packs':18,'outside_unused':9},'independent_browser':default,'independent_probes':probes,'independent_counts':counts,'native':native,'native_completion':complete,'prior025_source_ledger':'UNCHANGED_NOT_REREVIEWED; B025 final source pass is separate from historical pending capture label','scope_limits':contract['qualifications'],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['result','closed_findings','request_files','frontend_inputs','software_identities','source_context_units','bounded_aspects','paired_appends','independent_browser','independent_counts']},indent=2))
