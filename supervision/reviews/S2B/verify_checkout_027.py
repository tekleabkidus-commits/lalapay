from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,ast,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-027';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-027';prior=own/'retest-026/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_bytes())
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')};queue={r['unit_id']:r for r in rows(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
ledger=read(folder/'FACT-LEDGER.json');facts=ledger['facts'];assert len(facts)==len({f['id'] for f in facts})==53 and ledger['stageAcceptance']=='NOT_GRANTED' and ledger['priorFacts']==636
legacy=[]
for rel in ['delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv','implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md']:
 data=(snap/rel).read_bytes();assert data==(own/'review-004/snapshot'/rel).read_bytes();legacy.append({'path':rel,'equal_REQ004':True,'sha256':sha(data)})
for number in ['016','019','022','025']:
 for name in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=Path('delivery/ui/U00/preparation-'+number)/name;data=(snap/rel).read_bytes();assert data==(own/('review-'+number)/'snapshot'/rel).read_bytes();legacy.append({'path':rel.as_posix(),'equal_prior':number,'sha256':sha(data)})
reading_sections=set(re.findall(r'SRC\d+-S\d+',(snap/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')));reading={uid for uid,u in units.items() if u['section_id'] in reading_sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))};assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
nav=read(folder/'NAVIGATION-DISCREPANCY.json');assert nav['originalUnionCount']==967 and nav['readingOnlyCount']==195 and nav['readingOnlyIds']==sorted(reading-candidate) and nav['sourceQueueSha256']==sha((snap/'delivery/ui/U00/U0.01/source-coverage.csv').read_bytes()) and nav['mutation']=='NONE'
for r in nav['priorDiscrepancies']:assert sha((snap/r['path']).read_bytes())==r['sha256']
previous=read(snap/'delivery/ui/U00/preparation-025/CURRENT-REPRESENTATION.json')['units'];surface={r['unitId'] for r in previous};assert len(surface)==208
refs={};group={}
for f in facts:
 assert f['source']['unitId'] in surface and f['source']['docId']=='frontend/05' and f['anchor'] in f['source']['text'];assert f['surface']=='iframe-checkout' and f['pageRouteIsApiBinding'] is False and f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' and f['interpretationStatus']=='PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW' and all(f[k] for k in ['role','contractOwner','implementationOwner','gap']);group.setdefault(f['source']['unitId'],[]).append(f['id'])
 for r in [f['source'],*f['contextSources']]:
  if r['unitId'] in refs:assert refs[r['unitId']]==r
  refs[r['unitId']]=r
for r in refs.values():
 u=units[r['unitId']];d=docs[r['docId']];data=(snap/r['path']).read_bytes();text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==d['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];assert r['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
assert len(refs)==168 and set(group)=={f'SRC074-U{i:04d}' for i in [4,7,9,11,12,13,14,15,20,21,22,24,35,37,39]}
assert {r['unitId']:r for r in read(folder/'SOURCE-READS.json')['records']}==refs
authored=[]
for node in ast.parse((folder/'curated-facts.py').read_text(encoding='utf-8')).body:
 if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='unit':
  uid=ast.literal_eval(node.value.args[0]);lines=ast.literal_eval(node.value.args[1]).strip().splitlines()
  for i,line in enumerate(lines,1):
   facet,anchor,requirement=line.split('|',2);authored.append({'id':f'UISEM-027-{uid}-F{i:02d}','facet':facet,'anchor':anchor,'requirement':requirement})
assert authored==[{k:f[k] for k in ['id','facet','anchor','requirement']} for f in facts]
oldkeys=['historical004FactIds','new016FactIds','new019FactIds','new022FactIds','new025FactIds'];old_named={r['unitId'] for r in previous if any(r[k] for k in oldkeys)};assert len(old_named)==113 and not old_named.intersection(group) and len(set(group)|old_named)==128
representation=read(folder/'CURRENT-REPRESENTATION.json');current={r['unitId']:r for r in representation['units']};assert set(current)==surface=={uid for uid,u in units.items() if u['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']}
for r in previous:
 c=current[r['unitId']];assert all(c[k]==v for k,v in r.items() if k!='currentRepresentation') and c['historical025Representation']==r['currentRepresentation'] and c['new027FactIds']==group.get(r['unitId'],[]) and c['wholeUnitAcceptance']=='NOT_CLAIMED';named=bool(any(r[k] for k in oldkeys) or c['new027FactIds']);assert c['currentRepresentation']==('NAMED_FACT_ASPECTS_004_016_019_022_025_AND_OR_027' if named else 'NO_NAMED_FACTS_IN_004_016_019_022_025_OR_027')
priorrep=read(snap/'delivery/ui/U00/preparation-025/CURRENT-REPRESENTATION.json')
for k in ['historical004','historical016','historical019','new022','historical022Combined','new025']:assert representation[k]==priorrep[k]
assert representation['historical025Combined']==priorrep['combined'] and representation['new027']=={'facts':53,'units':15,'review':'PENDING_B'} and representation['combined']=={'facts':689,'units':208,'namedFactUnits':128,'unitsWithoutNamedFacts':80,'wholeUnitsAcceptedByThisRecord':0}
selection=read(folder/'SUPPLEMENTAL-SURFACE-SELECTION.json');assert selection['selectedUnits']==15 and selection['outsideOriginal967']==0 and selection['insideOriginal967']==15 and {r['unitId'] for r in selection['units']}==set(group)
for r in selection['units']:
 u=units[r['unitId']];assert r['inOriginal967Queue'] and r['unitId'] in queue and r['inOriginal208SurfaceInventory'] and r['unitId'] in surface and r['primaryStage']==u['primary_stage'] and r['candidateWorkPackages']==u['candidate_work_packages'] and r['sectionId']==u['section_id']
validation=read(folder/'VALIDATION.json');assert len(validation['inputs'])==34
for r in validation['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run=folder/'validation-20260909T085613Z';record=read(run/'RESULT.json');assert record['exitCode']==0 and record['scriptUnchanged'] and record['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and record['inputArchiveMapSha256']==sha((run/'INPUT-ARCHIVE-MAP.json').read_bytes());inputs=read(run/'INPUT-MANIFEST.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(inputs)==len(mapping)==35 and inputs==[{k:r[k] for k in ['path','sha256']} for r in mapping]
for r in mapping:assert sha((run/r['archivePath']).read_bytes())==r['sha256']==sha((snap/r['path']).read_bytes())
assert next(r for r in mapping if r['path']=='delivery/ui/U00/preparation-027/build-reconciliation.py')['sha256']==record['scriptSha256']
for filename,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256')]:assert sha((run/filename).read_bytes())==record[key]
for r in record['outputs']:assert sha((run/'outputs'/r['path']).read_bytes())==r['sha256'] and (run/'outputs'/r['path']).read_bytes()==(folder/r['path']).read_bytes()
assert read(run/'stdout.log')=={'facts':53,'newUnits':15,'combinedFacts':689,'combinedNamedUnits':128,'unitsWithoutNamedFacts':80,'contextUnits':168,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'} and len(record['outputs'])==6 and (run/'stderr.log').read_bytes()==b''
carry=read(folder/'FRONTEND-CARRY-FORWARD.json');assert carry['baseManifestSha256']==sha((own/'retest-026/SNAPSHOT-MANIFEST.json').read_bytes()) and carry['newSoftwareChecks']=='NONE' and carry['inputs']==119 and carry['builtArtifacts']==16 and len(carry['identities'])==135
for r in carry['identities']:assert sha((snap/r['path']).read_bytes())==r['sha256'] and (snap/r['path']).read_bytes()==(prior/r['path']).read_bytes()
identity=read(folder/'CHECKPOINT-IDENTITY.json');assert not identity['softwareChanged'] and identity['B026']=='REPAIR_RETEST_PENDING' and identity['stageAcceptance']=='NOT_GRANTED' and identity['baseManifestSha256']==carry['baseManifestSha256']
pack=read(folder/'PACKAGING-PREFLIGHT.json');assert sha((snap/pack['sourceCatalog']).read_bytes())==pack['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and pack['shortArchiveInputs']==35
prefix=read(folder/'RECORD-PREFIXES.json');records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256'] and data.startswith(before);block=data[len(before):];pair.append(block)
  for required in ['53','15','689','128','80','636','113','95','542','115','439','127','967','195','124','implementation status is OPEN','B026independent retest is pending','agent-attribution erratum','NOT_GRANTED','all good','without assumed inspected','085613Z','Capture-authoring qualification']:assert required.encode() in block,(rel,required)
  assert block.count(b'## REQ027 ')==1;records.append({'path':rel.as_posix(),'REQ026_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
d=read(folder/'B025-DISPOSITION.json');assert d['verifiedFiles']==302
for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256'),('factReviewPath','factReviewSha256')]:assert sha((root/d[p]).read_bytes())==d[h]
m=read(root/d['manifestPath']);assert len(m['files'])==302
for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
assert len(rows(root/d['factReviewPath']))==94
preparation=read(folder/'CAPTURE-PREPARATION.json');base=own/'review-025/snapshot/delivery/ui/U00/preparation-025/capture-checkpoint.py';assert sha(base.read_bytes())==preparation['baseScriptSha256'] and sha((folder/'capture-checkpoint.py').read_bytes())==preparation['preparedScriptSha256']
pairs=ast.literal_eval(next(n for n in ast.parse((folder/'prepare-capture.py').read_text(encoding='utf-8')).body if isinstance(n,ast.For)).iter);assert len(pairs)==len(preparation['replacements'])==18;text=base.read_text(encoding='utf-8')
for (a,b),r in zip(pairs,preparation['replacements']):assert r=={'old':a,'new':b,'occurrences':text.count(a)};text=text.replace(a,b)
# Semantic conclusions below follow the completed reading of53 facts and168 full context units.
notes={
4:'Domains18 overrides experience shorthand for trust. Session row/token is authority; origin, public ref, browser input and parent message are not. Separate small bundle and session polling are qualitative/owned; no numeric budget or cadence invented.',
7:'Player checkout remains separate from staff/history/dispute work. Reload resilience renders authenticated current state and cannot manufacture money/status.',
9:'Brand/theme/language/support/method/amount derive from session APIs. Public ref is for quoting only. Exact decimal strings, keyed copy, current-state resume and owner cadence apply; V1 iframe has no broadcast channel.',
11:'Flow arrows enumerate source-dependent screens, not a browser authoritative state machine or compulsory replay. Proof remains optional, submitted deposits never auto-expire/reroute, and owner projection distinguishes outcomes.',
12:'Session-store failure fails closed. Invalid/expired/revoked tokens do not leave a public live transaction. Status after end-of-life requires fresh session or tenant UI. Return-to-site close uses a known matched exact origin only; invalid session does not justify wildcard trust.',
13:'Server session allowlist and maintenance flags govern methods. Browser preferences/parent hints cannot extend eligibility or bypass capability/entry checks.',
14:'Policy/method/cap bounds are server-owned. Preserve decimal strings, currency, labels and safe catalog/window guidance; reject/count contradictions instead of correcting toward browser claims.',
15:'Assignment is authoritative. NO_AGENT_AVAILABLE has no V1 queue/waitlist; ODR50.6 governs retry guidance. A new business request requires a fresh server-created session, never reuse of consumed one-session-one-transaction authority.',
20:'PNF remains terminal. Support quoting grants no command authority. Late cash can follow separately authorized agent-verified manual recovery while preserving the original terminal record.',
21:'Server CAS/projection decides expiry versus submission. Late cash requires real agent receipt verification and eligible linked manual deposit; staff cannot create it on behalf of an agent in V1. Linkage requires same tenant/player and EXPIRED/PNF, with optional/mandatory linkage per tenant configuration. Domain09 defines policy-mediated reference supersede with fraud signal as its default; this inventory neither creates nor silently removes that policy. New request uses fresh session.',
22:'Provider readiness and catalog codes govern safe errors. Correlations are support identifiers, not tokens or private financial/investigation payloads; no automatic retry/success is implied.',
24:'Withdrawal screens render owner-projected hold/assignment/processing/terminal state. Destination confirmation is explicit; release finality precedes funds-returned claims. Frozen/recovery remain generic Processing under existing004 obligations.',
35:'Matched exact targetOrigin only; ready declares protocol version, resize carries height, state coarse player enum, close permitted reason. No sensitive amounts/PII or inbound commands/state. Iframe has no SW and does not inherit agent presence/PWA/sync. Actual WebView/keyboard quirks are frontend07 section7 despite the frontend05 section5 pointer; focus,44px targets and content parity remain required.',
37:'Both-direction terminal/resume/duplicate/no-agent/customized/generic-Processing/destination/protocol/data/localization cases are required future evidence. No guessed bundle limit, untested origin/cancel/session/Files/AT/device/locale/deployed acceptance, or inference from screen names.',
39:'Domains18 owns trust and api06 owns exact generated session/projection contracts. Domain and frontend dependencies do not grant runtime authority or close authenticated E2/Files and applicable later integration gates.'}
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as stream:
 fields=['fact_id','unit_id','source_doc','line_start','facet','anchor','requirement','semantic_disposition','confidence','scope','qualification','implementation_status','contract_owner'];writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
 for f in facts:
  uid=f['source']['unitId'];writer.writerow({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['startLine'],'facet':f['facet'],'anchor':f['anchor'],'requirement':f['requirement'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; agent source/text review; not whole-unit, implementation or owner acceptance','qualification':notes[int(uid.split('-U')[1])],'implementation_status':'OPEN','contract_owner':f['contractOwner']})
(out/'READ-FACTS.txt').write_text('\n\n'.join(f['id']+'\n'+f['facet']+' | '+f['anchor']+'\n'+f['requirement']+'\n'+f['role']+'\nOwner: '+f['contractOwner']+'\nContext: '+', '.join(r['unitId'] for r in f['contextSources']) for f in facts)+'\n',encoding='utf-8')
(out/'READ-SOURCE-CONTEXT.txt').write_text('\n\n'.join(r['unitId']+' '+r['docId']+' '+str(r['startLine'])+'-'+str(r['endLine'])+'\n'+r['text'] for r in refs.values())+'\n',encoding='utf-8')
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':287,'new_named_facts':53,'new_named_units':15,'distinct_source_context_refs':168,'literal_authoring_rows_reproduced_without_executing_producer':53,'source_context_identities':list(refs.values()),'legacy_byte_identity':legacy,'union_count':967,'reading_only_count':195,'source_surface_units':208,'prior_named_facts':636,'prior_named_units':113,'combined_named_facts':689,'combined_named_units':128,'units_without_named_facts':80,'selected_units_outside_original967':0,'whole_unit_acceptance':'NOT_CLAIMED','new_implementation_statuses':{'OPEN':53},'records':records,'paired_appends':5,'producer_validation':{'run':run.name,'record':record,'exact_inputs':35,'outputs':6,'mapped_bytes_verified':True},'B025_disposition':d,'capture_preparation':preparation,'producer_scripts_executed_by_B':False,'software_tests':'NOT_RERUN_UNCHANGED_135_INPUTS_AND_ARTIFACTS','B026_pending_at_capture':'TRUTHFUL; later final026 scoped closure is separate and unchanged','agent_semantic_disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','new_named_facts','new_named_units','distinct_source_context_refs','union_count','reading_only_count','combined_named_facts','combined_named_units','units_without_named_facts','new_implementation_statuses','paired_appends','agent_semantic_disposition']},indent=2))
