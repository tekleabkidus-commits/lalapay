from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,ast,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-025';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-025';prior=own/'review-024/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_bytes())
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')};queue={r['unit_id']:r for r in rows(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
ledger=read(folder/'FACT-LEDGER.json');facts=ledger['facts'];assert len(facts)==len({f['id'] for f in facts})==94 and ledger['stageAcceptance']=='NOT_GRANTED' and ledger['priorFacts']==542
legacy=[]
for rel in ['delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv','implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md']:
 data=(snap/rel).read_bytes();assert data==(own/'review-004/snapshot'/rel).read_bytes();legacy.append({'path':rel,'equal_REQ004':True,'sha256':sha(data)})
for number in ['016','019','022']:
 for name in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=Path('delivery/ui/U00/preparation-'+number)/name;data=(snap/rel).read_bytes();assert data==(own/('review-'+number)/'snapshot'/rel).read_bytes();legacy.append({'path':rel.as_posix(),'equal_prior':number,'sha256':sha(data)})
reading_sections=set(re.findall(r'SRC\d+-S\d+',(snap/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')));reading={uid for uid,u in units.items() if u['section_id'] in reading_sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))};assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
nav=read(folder/'NAVIGATION-DISCREPANCY.json');assert nav['originalUnionCount']==967 and nav['readingOnlyCount']==195 and nav['readingOnlyIds']==sorted(reading-candidate) and nav['sourceQueueSha256']==sha((snap/'delivery/ui/U00/U0.01/source-coverage.csv').read_bytes()) and nav['mutation']=='NONE'
for r in nav['priorDiscrepancies']:assert sha((snap/r['path']).read_bytes())==r['sha256']
previous=read(snap/'delivery/ui/U00/preparation-022/CURRENT-REPRESENTATION.json')['units'];surface={r['unitId'] for r in previous};assert len(surface)==208
refs={};group={}
for f in facts:
 assert f['source']['unitId'] in surface and f['source']['docId']=='frontend/04' and f['anchor'] in f['source']['text'];assert f['surface']=='saas-admin' and f['pageRouteIsApiBinding'] is False and f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' and f['interpretationStatus']=='PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW' and all(f[k] for k in ['role','contractOwner','implementationOwner','gap']);group.setdefault(f['source']['unitId'],[]).append(f['id'])
 for r in [f['source'],*f['contextSources']]:
  if r['unitId'] in refs:assert refs[r['unitId']]==r
  refs[r['unitId']]=r
for r in refs.values():
 u=units[r['unitId']];d=docs[r['docId']];data=(snap/r['path']).read_bytes();text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==d['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];assert r['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
assert len(refs)==270 and set(group)=={f'SRC073-U{i:04d}' for i in [4,7,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,27,36,37]}
assert {r['unitId']:r for r in read(folder/'SOURCE-READS.json')['records']}==refs
curated=ast.parse((folder/'curated-facts.py').read_text(encoding='utf-8'));authored=[]
for node in curated.body:
 if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='unit':
  uid=ast.literal_eval(node.value.args[0]);lines=ast.literal_eval(node.value.args[1]).strip().splitlines()
  for i,line in enumerate(lines,1):
   facet,anchor,requirement=line.split('|',2);authored.append({'id':f'UISEM-025-{uid}-F{i:02d}','facet':facet,'anchor':anchor,'requirement':requirement})
assert authored==[{k:f[k] for k in ['id','facet','anchor','requirement']} for f in facts]
oldkeys=['historical004FactIds','new016FactIds','new019FactIds','new022FactIds'];old_named={r['unitId'] for r in previous if any(r[k] for k in oldkeys)};assert len(old_named)==93 and not old_named.intersection(group) and len(set(group)|old_named)==113
representation=read(folder/'CURRENT-REPRESENTATION.json');current={r['unitId']:r for r in representation['units']};assert set(current)==surface=={uid for uid,u in units.items() if u['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']}
for r in previous:
 c=current[r['unitId']];assert all(c[k]==v for k,v in r.items() if k!='currentRepresentation') and c['historical022Representation']==r['currentRepresentation'] and c['new025FactIds']==group.get(r['unitId'],[]) and c['wholeUnitAcceptance']=='NOT_CLAIMED';named=bool(any(r[k] for k in oldkeys) or c['new025FactIds']);assert c['currentRepresentation']==('NAMED_FACT_ASPECTS_004_016_019_022_AND_OR_025' if named else 'NO_NAMED_FACTS_IN_004_016_019_022_OR_025')
priorrep=read(snap/'delivery/ui/U00/preparation-022/CURRENT-REPRESENTATION.json')
for k in ['historical004','historical016','historical019','new022']:assert representation[k]==priorrep[k]
assert representation['historical022Combined']==priorrep['combined'] and representation['new025']=={'facts':94,'units':20,'review':'PENDING_B'} and representation['combined']=={'facts':636,'units':208,'namedFactUnits':113,'unitsWithoutNamedFacts':95,'wholeUnitsAcceptedByThisRecord':0}
selection=read(folder/'SUPPLEMENTAL-SURFACE-SELECTION.json');assert selection['selectedUnits']==20 and selection['outsideOriginal967']==3 and selection['insideOriginal967']==17 and {r['unitId'] for r in selection['units']}==set(group)
for r in selection['units']:
 u=units[r['unitId']];assert r['inOriginal967Queue']==(r['unitId'] in queue) and r['inOriginal208SurfaceInventory'] and r['unitId'] in surface and r['primaryStage']==u['primary_stage'] and r['candidateWorkPackages']==u['candidate_work_packages'] and r['sectionId']==u['section_id']
assert {r['primaryStage'] for r in selection['units'] if not r['inOriginal967Queue']}=={'U16','U14'}
validation=read(folder/'VALIDATION.json');assert len(validation['inputs'])==35
for r in validation['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run=folder/'validation-20260909T083105Z';record=read(run/'RESULT.json');assert record['exitCode']==0 and record['scriptUnchanged'] and record['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and record['inputArchiveMapSha256']==sha((run/'INPUT-ARCHIVE-MAP.json').read_bytes());inputs=read(run/'INPUT-MANIFEST.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(inputs)==len(mapping)==36 and inputs==[{k:r[k] for k in ['path','sha256']} for r in mapping]
for r in mapping:assert sha((run/r['archivePath']).read_bytes())==r['sha256']==sha((snap/r['path']).read_bytes())
assert next(r for r in mapping if r['path']=='delivery/ui/U00/preparation-025/build-reconciliation.py')['sha256']==record['scriptSha256']
for filename,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256')]:assert sha((run/filename).read_bytes())==record[key]
for r in record['outputs']:assert sha((run/'outputs'/r['path']).read_bytes())==r['sha256'] and (run/'outputs'/r['path']).read_bytes()==(folder/r['path']).read_bytes()
assert read(run/'stdout.log')=={'facts':94,'newUnits':20,'combinedFacts':636,'combinedNamedUnits':113,'unitsWithoutNamedFacts':95,'contextUnits':270,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'} and len(record['outputs'])==6 and (run/'stderr.log').read_bytes()==b''
carry=read(folder/'FRONTEND-CARRY-FORWARD.json');assert carry['baseManifestSha256']==sha((own/'review-024/SNAPSHOT-MANIFEST.json').read_bytes()) and carry['newSoftwareChecks']=='NONE' and carry['inputs']==118 and carry['builtArtifacts']==16 and len(carry['identities'])==134
for r in carry['identities']:assert sha((snap/r['path']).read_bytes())==r['sha256'] and (snap/r['path']).read_bytes()==(prior/r['path']).read_bytes()
identity=read(folder/'CHECKPOINT-IDENTITY.json');assert not identity['softwareChanged'] and identity['B024']=='PRELIMINARY_F01_OPEN_FINAL_REVIEW_PENDING' and identity['stageAcceptance']=='NOT_GRANTED' and identity['baseManifestSha256']==carry['baseManifestSha256']
pack=read(folder/'PACKAGING-PREFLIGHT.json');assert sha((snap/pack['sourceCatalog']).read_bytes())==pack['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and pack['shortArchiveInputs']==36
prefix=read(folder/'RECORD-PREFIXES.json');records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256'] and data.startswith(before);block=data[len(before):];pair.append(block)
  for required in ['94','20','636','113','95','542','115','439','127','967','195','124','implementation status OPEN','confirmed P2 consent defect','agent-attribution erratum','NOT_GRANTED','all good','without assuming specific inspected','083105Z']:assert required.encode() in block,(rel,required)
  assert block.count(b'## REQ025 ')==1;records.append({'path':rel.as_posix(),'REQ024_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
# These are the reviewer's conclusions after reading all94 requirements and270 full source/context units, not conclusions inferred from hashes or anchors.
notes={
4:'Separate SaaS trust realm, canonical permission catalog and audited actor-held capabilities remain required. Compact groups are not literal action permissions or generated route bindings.',
7:'Tenant operations remain in the backoffice through explicit audited impersonation; a SaaS capability does not create a financial command surface.',
9:'Operational permission plus health capability and commercial permission plus business capability are separate required pairs. Aggregates never imply raw detail, evidence or mutation access.',
10:'Onboarding verification includes all eight protected reasons and defaults. Exact lifecycle action permissions/DTOs remain owned. Offboarding requires approved recourse disposition or preserved unresolved obligations, never invented loss allocation or deletion. Grant-boundary replacement/diff audit differs from tenant settings.',
11:'Origins/session/method exposure are SaaS technical configuration; version conflicts require current owner refetch. KMS, session/auth and deployed isolation are not established by field names.',
12:'Method codes are immutable. Master catalog and tenant adoption have distinct authority; no arbitrary regex/schema behavior is specified by this inventory.',
13:'providers.configure versus capabilities.configure is an unresolved generated per-action mapping; no invented AND/OR permission rule. KMS pointers are not secrets. Typed capability absence fails closed, declarations must match versioned certification, production follows sandbox proof, Paydrom remains an uncertified stub.',
14:'Five legacy reasons plus three domain addenda yield eight. Unsafe destinations are CANCEL, AGENT_UNAVAILABLE_SYSTEM is REDIRECT, later protected additions are locked CANCEL with exact system/player actor restrictions. Tenant relabel/translate/description rights survive SaaS template ownership; action edits/delete/deactivate and disallowed actor selection do not.',
15:'SaaS guard/table/permissions remain separate. WebAuthn/security-key is default-required for SaaS enrollment; an enrollment badge proves no session or MFA assurance.',
16:'Risk clusters remain flags. Real server audit_ref and dedicated authorized cross-tenant reads are required. Tenant cooperation is an owner-authorized workflow, not a generic access bypass.',
17:'Explicit target/reason/server TTL, banner, exit and both audit streams are required; a countdown does not grant or extend authority. Session/MFA and expiry journeys remain future evidence.',
18:'Health read authority does not grant alert configuration. Exact config permissions remain owner inputs; health aggregates are not raw tenant access or an invented numeric score.',
19:'Platform/provider/rail widest scopes require distinct approval. Payment thresholds apply at creation, not confirmed cash, funding requests or internal transfer limits. Ordinary entry stops preserve flight; configured incidents cancel only held/assigned through normal machinery and freeze PROCESSING, excluding existing frozen/claimed/resolving/exception rows. Applicable tenant/platform/either-party stops separately gate internal normal/corrective posting; payment-only dimensions do not.',
20:'Platform grant boundary, platform feature boundary, tenant settings and effective result are separate. Excision preserves tenant rows/roles/history; live projection incorporates dependencies. Feature OFF is not a lifecycle change, financial rewrite, emergency stop or circuit breaker. api03 literal /saas/tenants feature route differs from its /saas/v1 catalog; generated binding remains unresolved.',
21:'SaaS category-specific audit access stays separate from tenant audit authority. Visible capability/actor rows are not evidence of real event persistence, filtering or retention.',
23:'Bidirectional SaaS/backoffice exclusivity must preserve separately authorized tenant adoption/settings/protected-text edits. Analytics projections do not imply raw detail. Impersonation acts in the banner-marked backoffice; no SaaS financial dispatch.',
25:'Permission/render, audit receipt, impersonation, certification, complete seeding and both-app/server route-audit scenarios are future required evidence, not passing tests or implemented pages.',
27:'api03 owns SaaS endpoints despite api05 adjacency. Exact route/DTO/error/pagination, reconciliation/state, security/accessibility and backend/Files/deployed joins remain open.',
36:'Source numbers are conditional examples. Missing/unconfigured sources use the corresponding availability/null state; collected zero requires complete receipt data. Invoice, receipts and MRR have distinct bases; one-time fees are not recurring revenue. Stopped activity is not churn, cancellation or automatic outreach.',
37:'Required fixtures cover source/basis, first ACTIVE history versus interval request activity, creation versus finality, all availability states, tax/one-time/usage exclusion from MRR, currency groups, mixed sandbox/production and retained classification mappings. Missing history yields UNAVAILABLE with coverage. No synthetic FX/revenue or financial/billing mutations. DEC-027 trusted sources/pricing and commercial activation remain separate owner gates.'}
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as stream:
 fields=['fact_id','unit_id','source_doc','line_start','facet','anchor','requirement','semantic_disposition','confidence','scope','qualification','implementation_status','contract_owner'];writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
 for f in facts:
  uid=f['source']['unitId'];writer.writerow({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['startLine'],'facet':f['facet'],'anchor':f['anchor'],'requirement':f['requirement'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; agent source/text review; not whole-unit, implementation or owner acceptance','qualification':notes[int(uid.split('-U')[1])],'implementation_status':'OPEN','contract_owner':f['contractOwner']})
(out/'READ-FACTS.txt').write_text('\n\n'.join(f['id']+'\n'+f['facet']+' | '+f['anchor']+'\n'+f['requirement']+'\n'+f['role']+'\nOwner: '+f['contractOwner']+'\nContext: '+', '.join(r['unitId'] for r in f['contextSources']) for f in facts)+'\n',encoding='utf-8')
(out/'READ-SOURCE-CONTEXT.txt').write_text('\n\n'.join(r['unitId']+' '+r['docId']+' '+str(r['startLine'])+'-'+str(r['endLine'])+'\n'+r['text'] for r in refs.values())+'\n',encoding='utf-8')
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':281,'new_named_facts':94,'new_named_units':20,'distinct_source_context_refs':270,'literal_authoring_rows_reproduced_without_executing_producer':94,'source_context_identities':list(refs.values()),'legacy_byte_identity':legacy,'union_count':967,'reading_only_count':195,'source_surface_units':208,'prior_named_facts':542,'prior_named_units':93,'combined_named_facts':636,'combined_named_units':113,'units_without_named_facts':95,'selected_units_outside_original967':3,'whole_unit_acceptance':'NOT_CLAIMED','new_implementation_statuses':{'OPEN':94},'records':records,'paired_appends':5,'producer_validation':{'run':run.name,'record':record,'exact_inputs':36,'outputs':6,'mapped_bytes_verified':True},'producer_scripts_executed_by_B':False,'software_tests':'NOT_RERUN_UNCHANGED_134_INPUTS_AND_ARTIFACTS','B024_pending_at_capture':'TRUTHFUL; final024 CHANGES_REQUESTED remains separate and unchanged','agent_semantic_disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','new_named_facts','new_named_units','distinct_source_context_refs','union_count','reading_only_count','combined_named_facts','combined_named_units','units_without_named_facts','new_implementation_statuses','paired_appends','agent_semantic_disposition']},indent=2))
