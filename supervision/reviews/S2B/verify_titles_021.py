from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,base64,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-021';snap=out/'snapshot';prior=own/'review-020';folder=snap/'delivery/ui/U00/preparation-021';sha=lambda b:hashlib.sha256(b).hexdigest()
dispositions=[]
for name,count in [('B019',220),('B020',849)]:
 d=json.loads((folder/(name+'-DISPOSITION.json')).read_bytes());assert d['verifiedFiles']==count
 for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]:assert sha((root/d[p]).read_bytes())==d[h]
 m=json.loads((root/d['manifestPath']).read_bytes());assert len(m['files'])==count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 dispositions.append(d)
prefix=json.loads((folder/'RECORD-PREFIXES.json').read_bytes());records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/'snapshot'/rel).read_bytes();data=(snap/rel).read_bytes();assert data.startswith(before);block=data[len(before):];pair.append(block);p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256']
  for required in [*sum([[d['reportSha256'],d['manifestSha256']] for d in dispositions],[]),'439','127','statusesOPEN','061547','erratum','NOT_GRANTED','four Vite build warnings','decision drafts may persist','actual-empty-pack correction']:assert required.encode() in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ020_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
contract=json.loads((folder/'SOURCE-CONTRACT.json').read_bytes());reads=json.loads((folder/'SOURCE-READS.json').read_bytes());assert contract['sourceRelease']==reads['sourceRelease']=='2.1.0' and contract['planningRelease']==reads['planningRelease']=='1.0.1'
for r in contract['registerInputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
units={r['unit_id']:r for r in csv.DictReader((snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig',newline=''))};refs=[]
for r in reads['records']:
 data=(snap/r['path']).read_bytes();assert sha(data)==r['fileSha256'];text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]).strip();u=units[r['unitId']];assert text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];refs.append({'unit':r['unitId'],'lines':[r['startLine'],r['endLine']],'source_register_join':True})
assert len(refs)==len({r['unit'] for r in refs})==4 and len(contract['unitAspects'])==3
for r in contract['unitAspects']:
 matching=next(x for x in reads['records'] if x['unitId']==r['unitId']);assert all(matching[k]==r[k] for k in ['docId','path','startLine','endLine','text','fileSha256','textSha256']) and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['semanticQueueMutation']=='NONE'
(out/'READ-SOURCE-CONTEXT.txt').write_text('\n\n'.join(r['unitId']+' '+r['docId']+' '+str(r['startLine'])+'-'+str(r['endLine'])+'\n'+r['text'] for r in reads['records'])+'\n',encoding='utf-8')
delta=json.loads((out/'CAPTURE-RESULT.json').read_bytes())['frontend_delta'];assert len(delta)==112;actual={r['path']:r for r in delta if r['state']!='UNCHANGED'};assert len(actual)==20 and sum(r['state']=='CHANGED' for r in actual.values())==18 and sum(r['state']=='ADDED' for r in actual.values())==2
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert set(actual)=={r['path'] for r in identity['frontendDelta']}
for r in identity['frontendDelta']:assert actual[r['path']]['sha256']==r['afterSha256'] and actual[r['path']]['old_sha256']==r['beforeSha256']
draft=json.loads((folder/'DRAFT-IDENTITY.json').read_bytes())
for r in draft['files']:
 before=prior/'snapshot'/r['source'];assert (sha(before.read_bytes()) if before.exists() else None)==r['beforeSha256'];assert sha((folder/r['draft']).read_bytes())==r['draftSha256']==sha((snap/r['source']).read_bytes())
runs=[];input_sets={};browsers={}
for name,count,expected in [('prototype-20260909T064804Z',113,4),('prototype-20260909T065016Z',113,4),('20260909T065203Z',112,126)]:
 run=folder/name;inputs=json.loads((run/'INPUT-MANIFEST.json').read_bytes());result=json.loads((run/'RESULTS.json').read_bytes());assert len(inputs)==count;input_sets[name]=inputs
 for rel,digest in inputs.items():assert sha((run/'inputs/frontend'/rel).read_bytes())==digest,(name,rel)
 for i,r in enumerate(result['commands'],1):assert r['exitCode']==0 and sha((run/r.get('stdout',f'{i:02d}-stdout.log')).read_bytes())==r['stdoutSha256'] and sha((run/r.get('stderr',f'{i:02d}-stderr.log')).read_bytes())==r['stderrSha256']
 assert result['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and not result['changedInputs']
 browser=json.loads((run/('artifacts/prototype-browser-results.json' if name.startswith('prototype') else 'artifacts/browser-results.json')).read_bytes());browsers[name]=browser;stats=browser['stats'];assert (stats['expected'],stats['unexpected'],stats['skipped'],stats['flaky'])==(expected,0,0,0)
 unitlog=(run/('04-stdout.log' if name.startswith('prototype') else '03-stdout.log')).read_text(encoding='utf-8');assert '30 passed' in unitlog
 buildstderr=(run/('05-stderr.log' if name.startswith('prototype') else '04-stderr.log')).read_text(encoding='utf-8')
 assert buildstderr.count('without a file extension')==4 if name.endswith('064804Z') else buildstderr==''
 if not name.startswith('prototype'):
  assert inputs=={r['path'][9:]:r['sha256'] for r in delta} and result['inputManifestSha256']==identity['finalInputManifestSha256'];built=[p for p in (run/'built').rglob('*') if p.is_file()];assert len(built)==16
  for p in built:assert p.read_bytes()==(snap/'frontend/apps'/p.relative_to(run/'built')).read_bytes()
 runs.append({'run':name,'inputs':count,'command_exits':[r['exitCode'] for r in result['commands']],'browser_stats':stats,'units_passed':30,'build_stderr_bytes':len(buildstderr.encode())})
oldname='prototype-20260909T064804Z';newname='prototype-20260909T065016Z';finalname='20260909T065203Z';appnames=['agent-portal','backoffice','saas-admin','iframe-checkout'];configs={f'apps/{a}/vite.config.ts' for a in appnames}
assert set(input_sets[oldname])==set(input_sets[newname]);assert {k for k in input_sets[oldname] if input_sets[oldname][k]!=input_sets[newname][k]}==configs
for rel in configs:
 before=(folder/oldname/'inputs/frontend'/rel).read_text(encoding='utf-8');after=(folder/newname/'inputs/frontend'/rel).read_text(encoding='utf-8');assert before.replace("'./src/app-copy'","'./src/app-copy.ts'")==after
refinement=json.loads((folder/'CONFIG-IMPORT-REFINEMENT.json').read_bytes())
for r in refinement['files']:
 rel=r['path'][6:];assert sha((folder/oldname/'inputs/frontend'/rel).read_bytes())==r['beforeSha256'] and sha((folder/r['path']).read_bytes())==r['afterSha256']
for r in refinement['priorDraftIdentity']['files']:assert sha((folder/oldname/'inputs'/r['source']).read_bytes())==r['draftSha256']
integration=json.loads((folder/'INTEGRATION.json').read_bytes());assert integration['baseManifestSha256']==sha((prior/'SNAPSHOT-MANIFEST.json').read_bytes());identical=[]
for r in integration['files']:
 rel=r['path'];before=prior/'snapshot/frontend'/rel;assert r['beforeSha256']==(sha(before.read_bytes()) if before.exists() else None);assert sha((snap/'frontend'/rel).read_bytes())==r['afterSha256'];assert sha((folder/newname/'inputs/frontend'/rel).read_bytes())==r['prototypeSha256']
 if r['afterSha256']==r['prototypeSha256']:identical.append(rel)
assert len(identical)==19
protoinputs=input_sets[newname];finalinputs=input_sets[finalname];assert set(protoinputs)-set(finalinputs)=={'playwright.prototype.config.ts'}
portfiles={'tests/browser/document-title.spec.ts','tools/serve-dialog-harness.mjs'};assert {k for k in finalinputs if finalinputs[k]!=protoinputs[k]}==portfiles
for rel in portfiles:assert (folder/newname/'inputs/frontend'/rel).read_text(encoding='utf-8').replace('4996','4320').replace('4992','4310')==(snap/'frontend'/rel).read_text(encoding='utf-8')
tooling=json.loads((folder/'LOCAL-TOOLING-REFERENCE.json').read_bytes())
for p,h in [('viteTypesPath','viteTypesSha256'),('tsconfigPath','tsconfigSha256')]:assert sha((out/tooling[p]).read_bytes())==tooling[h]
request=json.loads((out/'SNAPSHOT-MANIFEST.json').read_bytes());source=json.loads((folder/finalname/'SOURCE-INPUT.json').read_bytes());assert source['path'] not in {r['path'] for r in request['files']};assert sha((out/source['path']).read_bytes())==source['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557';assert (out/source['path']).read_bytes()==(prior/'snapshot'/source['path']).read_bytes();assert not (snap/source['path']).exists()
commands=[]
for sub,exits in [('independent-commands',[0,0,0,1]),('independent-commands-02',[0,0,0,0])]:
 rows=json.loads((out/sub/'RESULTS.json').read_bytes());assert [r['exit_code'] for r in rows]==exits
 for r in rows:assert sha((out/sub/r['stdout']).read_bytes())==r['stdout_sha256'] and sha((out/sub/r['stderr']).read_bytes())==r['stderr_sha256']
 commands.append({'folder':sub,'commands':rows})
assert 'ENOENT' in (out/'independent-commands/units-stderr.log').read_text(encoding='utf-8') and '1 failed | 29 passed (30)' in (out/'independent-commands/units-stdout.log').read_text(encoding='utf-8') and '30 passed (30)' in (out/'independent-commands-02/units-stdout.log').read_text(encoding='utf-8')
assert (out/'independent-commands-02/build-stderr.log').read_bytes()==b''
default=json.loads((out/'delivery/ui/U00/browser-results.json').read_bytes())['stats'];assert (default['expected'],default['unexpected'],default['skipped'],default['flaky'])==(126,0,0,0)
raw=json.loads((out/'independent-probes/results.json').read_bytes());assert (raw['stats']['expected'],raw['stats']['unexpected'],raw['stats']['skipped'],raw['stats']['flaky'])==(4,0,0,0);tests=[]
def walk(s):
 for spec in s.get('specs',[]):
  for t in spec.get('tests',[]):
   for r in t.get('results',[]):
    assert r['status']=='passed';attachments=[]
    for a in r.get('attachments',[]):
     if a.get('contentType')=='application/json' and 'body' in a:
      b=base64.b64decode(a['body']);v=json.loads(b)
      if a['name']=='console-and-mutations':assert v=={'errors':[],'requests':[]}
      if a['name']=='runtime-title-observations':assert len(v)==5 and all(all(x['same'].values()) and (x['title'] is None or x['actual']==x['title']) for x in v)
      attachments.append({'name':a['name'],'sha256':sha(b),'value':v})
    tests.append({'title':spec['title'],'status':r['status'],'attachments':attachments})
 for c in s.get('suites',[]):walk(c)
for s in raw['suites']:walk(s)
assert len(tests)==4
command=json.loads((out/'independent-probes/COMMAND.json').read_bytes());assert command['exit_code']==0 and sha((out/'independent-probes/stdout.log').read_bytes())==command['stdout_sha256'] and sha((out/'independent-probes/stderr.log').read_bytes())==command['stderr_sha256']
build=json.loads((out/'BUILD-TITLE-PROBES.json').read_bytes());assert len(build['rows'])==24 and build['passed']==build['failed']==12
for a in appnames:
 rows=[r for r in build['rows'] if r['app']==a];assert len(rows)==6 and sum(r['matches'] for r in rows)==3 and all(r['matches'] for r in rows if r['currentDefault']);assert {r['title'] for r in rows if not r['matches']}=={'Price $& receipt','Literal $$ receipt',"Literal $' receipt"}
for r in build['rows']:assert r['matches']==(r['actual']==r['expected'])
cua=json.loads((out/'cua/observations.json').read_bytes())
for phase in ['before','changed','restored']:
 r=cua[phase];assert r['checked'] and not r['disabled'] and r['context']==cua['before']['context'] and r['titleChildren']==0 and r['title']==r['rawTitle']
assert cua['before']['title']==cua['restored']['title']=='LalaPay · Agent portal' and cua['changed']['title']=='Current $& <b>plain</b> title'
post=json.loads((out/'POST-RUN-IDENTITY.json').read_bytes());assert len(post['files'])==128 and post['mismatches']==0 and all(r['matches'] for r in post['files'])
(out/'BUILD-TITLE-COMMAND-OBSERVATION.json').write_text(json.dumps({'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'command':['node','reviewer-build-titles.mjs'],'cwd':str(out/'frontend'),'reported_exit_code':1,'reported_stdout':'{"cases":24,"passed":12,"failed":12}','stderr_qualification':'No separately retained raw stderr stream; this is a record of the prior tool result, not a rerun.','probe_json_sha256':sha((out/'BUILD-TITLE-PROBES.json').read_bytes())},indent=2)+'\n',encoding='utf-8')
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'records':records,'paired_appends':5,'prior_dispositions':dispositions,'source_context_units':refs,'bounded_aspects':3,'frontend_inputs':112,'frontend_deltas':list(actual.values()),'producer_runs':runs,'nineteen_identical_prototype_files':identical,'prototype_only_deltas':'Four explicit .ts imports between prototypes; final browser/server ports4996-to4320 and artifactbase4992-to4310, plus extra prototype config.','independent_commands':commands,'independent_browser':default,'runtime_probes':{'stats':raw['stats'],'tests':tests,'title_updates':20},'build_probe':{'cases':24,'passed':12,'failed':12,'current_defaults_passed':4},'supplemental_unit_input':source,'CUA':cua,'resources':'Canonical26602 exit0; runtime probes exit0; manual45035 port4701 stopped CtrlC exit1; CUA tab21 closed. Defaults released to A.','scope_limits':contract['qualifications'],'result':'CHANGES_REQUESTED','confirmed_findings':['S2B-UI-021-F01 P3','S2B-UI-021-F02 P3'],'stage_acceptance':'NOT_GRANTED','prior_semantic_review':'UNCHANGED_NOT_RERUN'}
(out/'RECORD-SOURCE-AND-EVIDENCE-VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'records':10,'source_context_units':4,'bounded_aspects':3,'frontend_inputs':112,'producer_runs':runs,'independent_browser':default,'runtime_probes':raw['stats'],'build_probe':result['build_probe'],'result':result['result']},indent=2))
