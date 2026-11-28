from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,ast
own=Path(__file__).resolve().parent;out=own/'review-019';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-019';old=snap/'delivery/ui/U00/semantic-004';six=snap/'delivery/ui/U00/preparation-016';prior=own/'retest-018/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')};queue={r['unit_id']:r for r in rows(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
ledger=json.loads((folder/'FACT-LEDGER.json').read_bytes());facts=ledger['facts'];assert len(facts)==150 and len({f['id'] for f in facts})==150 and ledger['stageAcceptance']=='NOT_GRANTED'
old_facts=json.loads((old/'FACT-LEDGER.json').read_bytes())['facts'];extra=json.loads((six/'FACT-LEDGER.json').read_bytes())['facts'];old_units=json.loads((old/'UNIT-RECONCILIATION-QUEUE.json').read_bytes())['units'];previous=json.loads((six/'CURRENT-REPRESENTATION.json').read_bytes())['units'];assert len(old_facts)==192 and len(extra)==97 and len(old_units)==len(previous)==208
legacy=[]
for rel in ['delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv','implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md']:
 data=(snap/rel).read_bytes();assert data==(own/'review-004/snapshot'/rel).read_bytes();legacy.append({'path':rel,'equal_REQ004':True,'sha256':sha(data)})
for name in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
 rel=Path('delivery/ui/U00/preparation-016')/name;data=(snap/rel).read_bytes();assert data==(own/'review-016/snapshot'/rel).read_bytes();legacy.append({'path':rel.as_posix(),'equal_REQ016':True,'sha256':sha(data)})
assert ledger['prior192FactLedgerSha256']==sha((old/'FACT-LEDGER.json').read_bytes()) and ledger['prior97FactLedgerSha256']==sha((six/'FACT-LEDGER.json').read_bytes())
reading_sections=set(re.findall(r'SRC\d+-S\d+',(snap/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')))
reading={uid for uid,u in units.items() if u['section_id'] in reading_sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))};assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
nav=json.loads((folder/'NAVIGATION-DISCREPANCY.json').read_bytes());assert nav['originalUnionCount']==967 and nav['readingOnlyCount']==195 and nav['readingOnlyIds']==sorted(reading-candidate) and nav['sourceQueueSha256']==sha((snap/'delivery/ui/U00/U0.01/source-coverage.csv').read_bytes()) and nav['original004DiscrepancySha256']==sha((old/'NAVIGATION-DISCREPANCY.json').read_bytes()) and nav['prior016DiscrepancySha256']==sha((six/'NAVIGATION-DISCREPANCY.json').read_bytes()) and nav['mutation']=='NONE'
refs={};group={}
for f in facts:
 assert f['source']['unitId'] in queue and f['source']['docId']=='frontend/03' and f['anchor'] in f['source']['text'];assert f['surface']=='backoffice' and f['pageRouteIsApiBinding'] is False and f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' and f['interpretationStatus']=='PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW' and all(f[k] for k in ['role','contractOwner','implementationOwner','gap']);group.setdefault(f['source']['unitId'],[]).append(f['id'])
 for r in [f['source'],*f['contextSources']]:
  if r['unitId'] in refs:assert refs[r['unitId']]==r
  refs[r['unitId']]=r
for r in refs.values():
 u=units[r['unitId']];d=docs[r['docId']];data=(snap/r['path']).read_bytes();text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==d['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];assert r['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
assert len(refs)==134 and set(group)=={'SRC072-U0004','SRC072-U0009',*(f'SRC072-U{i:04d}' for i in range(12,34))}
curated=ast.parse((folder/'curated-facts.py').read_text(encoding='utf-8'));authored=[]
for node in curated.body:
 if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='unit':
  uid=ast.literal_eval(node.value.args[0]);lines=ast.literal_eval(node.value.args[1]).strip().splitlines()
  for i,line in enumerate(lines,1):
   facet,anchor,requirement=line.split('|',2);authored.append({'id':f'UISEM-019-{uid}-F{i:02d}','facet':facet,'anchor':anchor,'requirement':requirement})
assert authored==[{k:f[k] for k in ['id','facet','anchor','requirement']} for f in facts]
old_named={r['unitId'] for r in previous if r['historical004FactIds'] or r['new016FactIds']};assert len(old_named)==57 and not old_named.intersection(group) and len(set(group)|old_named)==81
representation=json.loads((folder/'CURRENT-REPRESENTATION.json').read_bytes());current={r['unitId']:r for r in representation['units']};assert set(current)=={uid for uid,u in units.items() if u['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']};assert len(current)==208
for r in previous:
 c=current[r['unitId']];assert all(c[k]==v for k,v in r.items() if k!='currentRepresentation') and c['historical016Representation']==r['currentRepresentation'] and c['new019FactIds']==group.get(r['unitId'],[]) and c['wholeUnitAcceptance']=='NOT_CLAIMED';named=bool(r['historical004FactIds'] or r['new016FactIds'] or c['new019FactIds']);assert c['currentRepresentation']==('NAMED_FACT_ASPECTS_004_016_AND_OR_019' if named else 'NO_NAMED_FACTS_IN_004_016_OR_019')
assert representation['historical004']=={'units':208,'namedFactUnits':37,'unitsWithoutNamedFacts':171,'facts':192} and representation['historical016']=={'newUnits':20,'newFacts':97,'combinedNamedFactUnits':57,'unitsWithoutNamedFacts':151} and representation['new019']=={'units':24,'facts':150,'review':'PENDING_B'} and representation['combined']=={'units':208,'namedFactUnits':81,'unitsWithoutNamedFacts':127,'facts':439,'wholeUnitsAcceptedByThisRecord':0}
validation=json.loads((folder/'VALIDATION.json').read_bytes())
for r in validation['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
relocation=json.loads((folder/'RELOCATION-IDENTITY.json').read_bytes());assert len(relocation['preservedFiles'])==10
mapping={r['originalPath']:r['preservedPath'] for r in relocation['preservedFiles']}
for r in relocation['preservedFiles']:assert sha((snap/r['preservedPath']).read_bytes())==r['sha256']
archive=folder/'pre-relocation-018';original_validation=json.loads((archive/'VALIDATION.json').read_bytes())
for r in original_validation['inputs']:assert sha((snap/mapping.get(r['path'],r['path'])).read_bytes())==r['sha256'],r['path']
assert (folder/'RELOCATION-IDENTITY.json').read_bytes()==(prior/'delivery/ui/U00/preparation-019/RELOCATION-IDENTITY.json').read_bytes()
runs=[]
for stamp in ['060823','061547','062041']:
 run=folder/f'validation-20260909T{stamp}Z';record=json.loads((run/'RESULT.json').read_bytes());assert record['exitCode']==0 and record['scriptUnchanged']
 for filename,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256')]:assert sha((run/filename).read_bytes())==record[key]
 assert json.loads((run/'stdout.log').read_bytes())=={'facts':150,'newUnits':24,'combinedNamedUnits':81,'unitsWithoutNamedFacts':127,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}
 if stamp!='061547':
  exact=archive if stamp=='060823' else folder;assert record['scriptSha256']==sha((exact/'build-reconciliation.py').read_bytes()) and record['validationSha256']==sha((exact/'VALIDATION.json').read_bytes())
 runs.append({'run':run.name,'record':record,'exact_script_and_validation_verified':stamp!='061547','qualification':'Retained raw historical streams and reported digests only; intermediate script/validation bytes absent from packet.' if stamp=='061547' else 'Exact script and declared input manifest matched without executing producer.'})
carry=json.loads((folder/'FRONTEND-CARRY-FORWARD.json').read_bytes());assert carry['manifestSha256']==sha((own/'retest-018/SNAPSHOT-MANIFEST.json').read_bytes()) and not carry['frontendDelta'] and carry['newSoftwareTests']=='NONE' and len(carry['frontendInputs'])==105 and len(carry['builtArtifacts'])==16
for rel,digest in carry['frontendInputs'].items():assert sha((snap/'frontend'/rel).read_bytes())==digest and (snap/'frontend'/rel).read_bytes()==(prior/'frontend'/rel).read_bytes()
for r in carry['builtArtifacts']:assert sha((snap/r['path']).read_bytes())==r['sha256'] and (snap/r['path']).read_bytes()==(prior/r['path']).read_bytes()
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert not identity['frontendDelta'] and identity['B018Retest']=='PENDING' and identity['stageAcceptance']=='NOT_GRANTED' and identity['baseManifestSha256']==carry['manifestSha256']
prefix=json.loads((folder/'RECORD-PREFIXES.json').read_bytes());records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256'] and data.startswith(before);block=data[len(before):];pair.append(block)
  for required in [b'150',b'24',b'439',b'81',b'127',b'967',b'195',b'124',b'OPEN',b'B018 independent retest is pending',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ018_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
# These notes express the completed independent agent reading; hash/anchor checks alone do not establish semantics.
notes={
4:'Policy owns command authority; PermissionGate only renders. Security03 group shorthand resolves through security13 canonical catalog/extension strings; tenant and SaaS realms stay separate.',
9:'Header/search/navigation are scoped projections; actual freshness and inherited staff reconciliation are required. Navigation is neither a route binding nor authorization.',
12:'Dashboard shows supplied KPI/health data and navigational jump-ins only; no local financial derivation or new mutation follows.',
13:'Submitted deposits never auto-expire or resolve on SLA breach. Confirm/custom requires evidence, MFA and dual control and debits agent float. PNF single approval retains domains07 evidence requirement alongside frontend03 evidence-encouraged wording; no optional-evidence backend contract is inferred.',
14:'Manual records remain structurally separate; read/report navigation and supersede filtering do not establish a staff creation route.',
15:'Historical assignments/reasons and destination masking remain intact. PROCESSING cancel needs the unpaid guard; manual freeze is PROCESSING-only, post-payout work runbook-bound. Version fields do not license exposing private command tokens.',
16:'Exactly three financial exits coexist with required evidence, notes, reading and navigation. Independent maker/checker, exact payload, mandatory evidence/reason and provider finality/release remain controlling.',
17:'Recovered and written-off amounts remain distinct. Evaluation uses existing AVAILABLE/full FIFO without synthetic credit. Release-risk-freeze is a separate permissioned decision and zero-outstanding check, never automatic.',
18:'Lifecycle transitions and monetary figures remain owner projections; dangerous framing and reason dialogs apply. Roster visibility does not grant session revocation, grants or cross-agent data access.',
19:'Separate per-type ledger operations retain owner fields, MFA and configured thresholds/dual approval. No arbitrary ledger editing or browser threshold decision is accepted.',
20:'Approval permission, queue aging and ceiling view are bounded aspects; the view row creates no ceiling-edit permission.',
21:'Protected action locks include section7 and addenda. Exact destination codes remain corrected by018. Label edits may bump version; pure sort changes are ordering only. Text customization never unlocks actions.',
22:'Policy values, versions and history are supplied. Stale conflicts refetch/review and do not replay old commands; run-now and override/remove permissions stay distinct.',
23:'Signal/flag/rule/cherry-picking screens follow owner transitions and permission boundaries; inventory wording does not authorize new fraud verdicts or raw rule semantics.',
24:'Creation/finality amount/date bases, currencies and sources stay separate. Statements pin historical windows and revisions, preserve old artifacts and distinguish final-empty from unavailable. Corrections never perform wallet operations; reports.<id> is a catalog placeholder.',
25:'Reference/player search and immutable timeline stay within authorized scope; lookup does not grant sensitive expansion.',
26:'Before/after audit views and filters are read projections. Export needs its actual catalog permission and artifact contract; no new permission is invented.',
27:'Boundary intersection, deny-wins, no-self edit rules and independent dual holders remain server-enforced. Dangerous grants need current MFA; no tenant UI boundary editing.',
28:'Only catalog/effective-feature keys render. Dependency/boundary locks and decimal-string configuration remain owner data. OFF gates new entry while applicable in-flight work continues; version conflict requires current review.',
29:'Float-control windows and twelve entry types follow owners. Memo values never net into balances; coverage/as-of values are supplied and masked export remains dangerous-class gated.',
30:'Cash-outs always dual under frozen interim D-50.9/DEC-022; reviewer cannot approve. Applicable proofless requests need no fabricated file, supplied proof uses admitted AVAILABLE/scanned authoritative digest, with no OCR truth. These scan rules are funding-scoped. Approval cannot show executed balance impact before EXECUTED; OFF need not strand existing reviews.',
31:'Recredit verdict uses the existing dual/MFA/evidence owner flow; no-recredit records its case/lifecycle outcome. The workbench exposes no direct ledger control.',
32:'Tenant scopes exclude platform-only rail. Cancellation emergency only cancels held/assigned, freezes PROCESSING and excludes frozen/claimed/resolving/exception families; mandatory reason, impact preview and server allowlists remain controlling.',
33:'Tenant-visible health gauges and thresholds come from owning projections; catalog fields imply no platform-wide access or invented policy thresholds.'}
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as stream:
 fields=['fact_id','unit_id','source_doc','line_start','facet','anchor','requirement','semantic_disposition','confidence','scope','qualification','implementation_status','contract_owner'];writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
 for f in facts:
  uid=f['source']['unitId'];writer.writerow({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['startLine'],'facet':f['facet'],'anchor':f['anchor'],'requirement':f['requirement'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; agent source/text review; not whole-unit, implementation or owner acceptance','qualification':notes[int(uid.split('-U')[1])],'implementation_status':'OPEN','contract_owner':f['contractOwner']})
(out/'READ-FACTS.txt').write_text('\n\n'.join(f['id']+'\n'+f['facet']+' | '+f['anchor']+'\n'+f['requirement']+'\n'+f['role']+'\nOwner: '+f['contractOwner']+'\nContext: '+', '.join(r['unitId'] for r in f['contextSources']) for f in facts)+'\n',encoding='utf-8')
(out/'READ-SOURCE-CONTEXT.txt').write_text('\n\n'.join(r['unitId']+' '+r['docId']+' '+str(r['startLine'])+'-'+str(r['endLine'])+'\n'+r['text'] for r in refs.values())+'\n',encoding='utf-8')
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':207,'new_named_facts':150,'new_named_units':24,'distinct_source_context_refs':134,'literal_authoring_rows_reproduced_without_executing_producer':150,'source_context_identities':list(refs.values()),'legacy_byte_identity':legacy,'union_count':967,'reading_only_count':195,'source_surface_units':208,'prior_named_facts':289,'prior_named_units':57,'combined_named_facts':439,'combined_named_units':81,'units_without_named_facts':127,'whole_unit_acceptance':'NOT_CLAIMED','new_implementation_statuses':{'OPEN':150},'records':records,'paired_appends':5,'producer_validations':runs,'relocation_archive_files':10,'producer_scripts_executed_by_B':False,'software_tests':'NOT_RERUN_UNCHANGED_121_INPUTS_AND_ARTIFACTS','B018_pending_at_capture':'TRUTHFUL_PRIOR_TO_FINAL_B018; now closed independently by UI018','agent_semantic_disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','new_named_facts','new_named_units','distinct_source_context_refs','union_count','reading_only_count','combined_named_facts','combined_named_units','units_without_named_facts','new_implementation_statuses','paired_appends','agent_semantic_disposition']},indent=2))
