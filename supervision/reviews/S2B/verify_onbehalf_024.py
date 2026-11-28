from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, csv, base64, difflib, sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent; root=own.parents[2]; out=own/'review-024'; snap=out/'snapshot'; prior=own/'retest-023'; prep=snap/'delivery/ui/U00/preparation-024'
sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_bytes())
dispositions=[]
for name,count in [('B022-DISPOSITION.json',351),('B023-DISPOSITION.json',1093)]:
 d=read(prep/name); assert d['verifiedFiles']==count
 for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]: assert sha((root/d[p]).read_bytes())==d[h]
 m=read(root/d['manifestPath']);assert len(m['files'])==count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 dispositions.append(d)
prefix=read(prep/'RECORD-PREFIXES.json');continuity={r['path']:r['sha256'] for r in read(prep/'DRAFT-CONTINUITY.json')['records']};records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pairs=[[],[]]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[rel.as_posix()];middle=data[:p['beforeBytes']]
  assert middle.startswith(before) and sha(middle)==p['beforeSha256']==continuity[rel.as_posix()]
  first=middle[len(before):];last=data[len(middle):];pairs[0].append(first);pairs[1].append(last)
  assert b'B023 closure and024 draft continuity' in first and b'UNTESTED' not in first
  assert b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417' in data
  for s in ['REQ024','542','93','115','439','127','967','195','124','NOT_GRANTED','4870','all good','075833Z','080112Z','080535Z','080734Z','SEM004 still requires its agent-attribution erratum']:
   assert s.encode() in last,(rel,s)
  records.append({'path':rel.as_posix(),'prior023_preserved':True,'draft_append_bytes':len(first),'final_append_bytes':len(last),'sha256':sha(data)})
 assert all(p[0]==p[1] for p in pairs)
contract=read(prep/'SOURCE-CONTRACT.json');reads=read(prep/'SOURCE-READS.json')['records'];assert contract['sourceRelease']=='2.1.0' and contract['planningRelease']=='1.0.1'
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))}
for r in reads:
 data=(snap/r['path']).read_bytes();u=units[r['unitId']];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip()
 assert sha(data)==r['fileSha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and u['doc_id']==r['docId']
 assert int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine']
assert len(reads)==len({r['unitId'] for r in reads})==89 and len(contract['unitAspects'])==17
for r in contract['unitAspects']:
 matching=next(x for x in reads if x['unitId']==r['unitId']);assert all(matching[k]==r[k] for k in ['docId','path','startLine','endLine','text','fileSha256','textSha256']) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE'
(out/'READ-SOURCE-CONTEXT.txt').write_text('\n\n'.join(r['unitId']+' '+r['docId']+' '+str(r['startLine'])+'-'+str(r['endLine'])+'\n'+r['text'] for r in reads)+'\n',encoding='utf-8')
supp=read(out/'SUPPLEMENTAL-CONSENT-SOURCE.json')
for r in supp['records']:
 data=(out/'governing-source'/r['path']).read_bytes();assert sha(data)==r['sha256'];u=units[r['unit']]
 assert '\n'.join(data.decode('utf-8-sig').splitlines()[int(r['start_line'])-1:int(r['end_line'])]).strip()==r['text']==u['text']
capture=read(out/'CAPTURE-RESULT.json');assert capture['verified_files']==905 and capture['frontend_inputs']==118
delta=capture['frontend_delta'];changed=[r for r in delta if r['state']!='UNCHANGED'];assert len(delta)==118 and len(changed)==7 and sum(r['state']=='CHANGED' for r in changed)==2 and sum(r['state']=='ADDED' for r in changed)==5
identity=read(prep/'CHECKPOINT-IDENTITY.json');assert {r['path'] for r in changed}=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:
 actual=next(x for x in changed if x['path']==r['path']);assert actual['sha256']==r['afterSha256'] and actual['old_sha256']==r['beforeSha256']
assert len(identity['builtArtifacts'])==16 and sum(r['sameAs023'] for r in identity['builtArtifacts'])==13
for r in identity['builtArtifacts']:
 p=snap/r['path'];assert sha(p.read_bytes())==r['sha256'];old=prior/'snapshot'/r['path'];assert r['sameAs023']==(old.exists() and old.read_bytes()==p.read_bytes())
catalog=read(prep/'PACKAGING-PREFLIGHT.json')['sourceFixture'];assert sha((snap/catalog['path']).read_bytes())==catalog['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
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
runs=[];inputs_by_run={};tests_by_run={}
for name,count,expected,unexpected in [('prototype-20260909T075833Z',119,16,3),('prototype-20260909T080112Z',119,19,0),('prototype-20260909T080535Z',119,20,0),('20260909T080734Z',118,146,0)]:
 run=prep/name;im=read(run/'INPUT-MANIFEST.json');r=read(run/'RESULTS.json');assert len(im)==count and not r['changedInputs'] and sha((run/'INPUT-MANIFEST.json').read_bytes())==r['inputManifestSha256']
 for rel,h in im.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==h,(name,rel)
 for i,c in enumerate(r['commands'],1):
  assert c['exitCode']==(1 if unexpected and i==7 else 0)
  for stream in ['stdout','stderr']:assert sha((run/c.get(stream,f'{i:02d}-{stream}.log')).read_bytes())==c[stream+'Sha256']
 br=read(run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json'));stats=br['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,unexpected,0,0)
 tests=collect(br);tests_by_run[name]=tests;inputs_by_run[name]=im
 if not name.startswith('prototype'):
  assert im=={r['path'][9:]:r['sha256'] for r in delta};built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'name':name,'inputs':count,'command_exits':[x['exitCode'] for x in r['commands']],'browser_stats':stats})
oldname='prototype-20260909T075833Z';repairname='prototype-20260909T080112Z';finalname='prototype-20260909T080535Z';canonical='20260909T080734Z';testrel='tests/browser/on-behalf-dialogs.spec.ts'
assert {k for k in inputs_by_run[oldname] if inputs_by_run[oldname][k]!=inputs_by_run[repairname][k]}=={testrel}
a=(prep/oldname/'inputs/frontend'/testrel).read_text(encoding='utf-8');b=(prep/repairname/'inputs/frontend'/testrel).read_text(encoding='utf-8');assert a.replace('[role="dialog"]','dialog[open]')==b
failed=[r for r in tests_by_run[oldname] if r['status']=='failed'];assert len(failed)==3 and all('viewport' in r['title'] or 'layout' in r['title'] for r in failed)
protoinputs=inputs_by_run[finalname];finalinputs=inputs_by_run[canonical];assert set(protoinputs)-set(finalinputs)=={'playwright.prototype.config.ts'}
assert {k for k in finalinputs if finalinputs[k]!=protoinputs[k]}=={testrel,'tools/serve-dialog-harness.mjs'}
for rel in [testrel,'tools/serve-dialog-harness.mjs']:assert (prep/finalname/'inputs/frontend'/rel).read_text(encoding='utf-8').replace('4997','4320')==(snap/'frontend'/rel).read_text(encoding='utf-8')
draft=read(prep/'DRAFT-IDENTITY.json');integration=read(prep/'INTEGRATION.json');assert draft['files']==integration['files'] and len(draft['files'])==7
for r in draft['files']:
 rel=r['path'];old=prior/'snapshot/frontend'/rel;assert r['beforeSha256']==(sha(old.read_bytes()) if old.exists() else None);assert sha((prep/'draft'/rel).read_bytes())==r['draftSha256']==sha((snap/'frontend'/rel).read_bytes())
 assert rel==testrel or (prep/finalname/'inputs/frontend'/rel).read_bytes()==(snap/'frontend'/rel).read_bytes()
refine=read(prep/'REFINEMENT-FINAL.json')
for r in refine['files']:
 oldbytes=(prep/repairname/'inputs/frontend'/r['path']).read_bytes()
 if r['path']==testrel:oldbytes=oldbytes.decode('utf-8').replace('\r\n','\n').replace('4997','4320').encode('utf-8')
 assert sha(oldbytes)==r['beforeSha256'] and sha((snap/'frontend'/r['path']).read_bytes())==r['finalSha256']
for r in read(out/'independent-commands/RESULTS.json'):
 assert r['exit_code']==0
 for s in ['stdout','stderr']:assert sha((out/'independent-commands'/r[s]).read_bytes())==r[s+'_sha256']
post=read(out/'POST-RUN-IDENTITY.json');assert len(post['files'])==134 and not post['mismatches']
default=read(out/'delivery/ui/U00/browser-results.json')['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(146,0,0,0)
probes=[]
for name,expected,unexpected in [('independent-probes',8,7),('independent-probes-notice-02',0,2)]:
 d=read(out/name/'results.json');assert (d['stats']['expected'],d['stats']['unexpected'],d['stats']['skipped'],d['stats']['flaky'])==(expected,unexpected,0,0);c=read(out/name/'COMMAND.json');assert c['exit_code']==1
 for s in ['stdout','stderr']:assert sha((out/name/(s+'.log')).read_bytes())==c[s+'_sha256']
 probes.append({'run':name,'stats':d['stats'],'tests':collect(d)})
counts={'material_and_edit_resets':0,'checker_guards':0,'confirmed_title_transitions':0};confirmed=[]
for n,probe in enumerate(probes):
 for t in probe['tests']:
  for a in t['attachments']:
   if a['name']=='material-edits':assert len(a['value'])==18;counts['material_and_edit_resets']+=18
   if a['name']=='checker-guards':assert len(a['value'])==48 and all(x['blocked'] for x in a['value']);counts['checker_guards']+=48
   if a['name']=='review-heading-transitions':
    assert len(a['value'])==2 and all(x['checked'] and not x['disabled'] for x in a['value']);counts['confirmed_title_transitions']+=2;confirmed.append({'title':t['title'],'transitions':a['value']})
assert counts=={'material_and_edit_resets':90,'checker_guards':48,'confirmed_title_transitions':14} and len(confirmed)==7
native=read(out/'cua/native-consent-transitions.json');assert len(native)==5 and all(r['checked'] and not r['disabled'] for r in native[:4]);assert not native[-1]['checked'] and native[-1]['disabled'] and native[-1]['focus']=='Cancel'
complete=read(out/'cua/native-completion.json');assert complete['result']['dialogs']==0 and complete['result']['focus']=='Confirm customized on behalf' and 'No approval, deposit resolution or financial action was submitted.' in complete['result']['text'];assert [x['value'] for x in complete['afterMethod']['fields']][:3]==['2500.00','B native reviewed receipt evidence','B native customized received amount']
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'result':'CHANGES_REQUESTED','confirmed_findings':['S2B-UI-024-F01 P2'],'records':records,'paired_draft_and_final_appends':5,'prior_dispositions':dispositions,'source_context_units':89,'bounded_aspects':17,'supplemental_consent_sources':supp,'frontend_inputs':118,'frontend_delta':changed,'artifact_count':16,'unchanged_artifacts':13,'producer_runs':runs,'producer_selector_failures':failed,'integration':'Six exact files; browser spec4997-to4320 only. Prototype server/config remain outside integration.','independent_browser':default,'independent_probes':probes,'independent_counts':counts,'confirmed_title_cases':confirmed,'native':native,'native_completion':complete,'scope_limits':contract['qualifications'],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'result':result['result'],'records':len(records),'source_context_units':89,'bounded_aspects':17,'runs':runs,'independent_browser':default,'counts':counts},indent=2))
