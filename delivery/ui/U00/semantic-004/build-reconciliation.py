"""Validate and publish the bounded manual semantic ledger without rewriting source/navigation."""
from pathlib import Path
import collections,csv,datetime,hashlib,json,re,runpy

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
PLAYBOOK=ROOT/'implementation-playbook-1.0.1'
BASELINE=PLAYBOOK/'reference/baseline-2.1.0'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read_csv(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(name,data):(OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
unit_path=PLAYBOOK/'registers/SOURCE-UNITS.csv'
doc_path=PLAYBOOK/'registers/SOURCE-DOCUMENTS.csv'
reading_path=PLAYBOOK/'ui/U00/SOURCE-READING-LIST.md'
queue_path=ROOT/'delivery/ui/U00/U0.01/source-coverage.csv'
units={x['unit_id']:x for x in read_csv(unit_path)}
docs={x['doc_id']:x for x in read_csv(doc_path)}
queue={x['unit_id']:x for x in read_csv(queue_path)}
reading_sections=set(re.findall(r'SRC\d+-S\d+',reading_path.read_text(encoding='utf-8-sig')))
by_reading={k for k,u in units.items() if u['section_id'] in reading_sections}
by_candidate={k for k,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))}
facts=runpy.run_path(str(OUT/'curated-facts.py'))['FACTS']
errors=[]
if by_reading|by_candidate != set(queue):errors.append({'type':'ORIGINAL_SELECTION_MISMATCH','detail':'Union of original reading/candidate selection differs from unchanged U0 queue'})
input_paths=[unit_path,doc_path,reading_path,queue_path,OUT/'curated-facts.py',Path(__file__).resolve()]
inventory_paths=[ROOT/'delivery/ui/U00/U0.01'/name for name in ['inventory-agent-backoffice.json','inventory-admin-checkout.json']]
input_paths.extend(inventory_paths)
screens=[]
for p in inventory_paths:
 for i,screen in enumerate(json.loads(p.read_text(encoding='utf-8'))['screens']):screens.append((p,i,screen))
source_cache={}
def source(identity):
 u=units[identity];d=docs[u['doc_id']];p=BASELINE/d['source_path']
 if p not in source_cache:
  input_paths.append(p);source_cache[p]=p.read_text(encoding='utf-8-sig').splitlines()
  if digest(p)!=d['sha256']:errors.append({'type':'SOURCE_DOCUMENT_HASH','path':str(p)})
 text='\n'.join(source_cache[p][int(u['start_line'])-1:int(u['end_line'])]).strip()
 if text!=u['text'] or hashlib.sha256(text.encode('utf-8')).hexdigest()!=u['text_sha256']:errors.append({'type':'SOURCE_UNIT_IDENTITY','unit':identity})
 return {'unitId':identity,'docId':u['doc_id'],'docVersion':d['source_version'],'path':p.relative_to(ROOT).as_posix(),'lineStart':int(u['start_line']),'lineEnd':int(u['end_line']),'textSha256':u['text_sha256'],'text':text}

owners={
 'frontend/02':{'surface':'agent-portal','role':'Agent capability from lifecycle, assignment and explicit grants; no implicit sub-agent inheritance','implementationOwner':'S2A U0.02 fixture preparation, then assigned agent-screen owner','contractOwner':'api/04 and domains/07,08,10,11; E2/financial owners for runtime joins','missing':'No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.'},
 'frontend/03':{'surface':'backoffice','role':'Tenant staff with exact action permission; distinct maker/checker where specified','implementationOwner':'S2A U0.02 fixture preparation, then assigned staff-screen owner','contractOwner':'api/05, domains/07,10 and security/03; E2/financial owners for runtime joins','missing':'No frozen-case exit trio, bound approval payload/inbox or resolve-on-behalf workflow exists. The debt-writeoff example does not implement these distinct actions.'},
 'frontend/04':{'surface':'saas-admin','role':'SaaS staff with the named SaaS permission and SaaSContext capability; no tenant operations','implementationOwner':'S2A U0.02 display fixtures, then assigned SaaS performance-screen owner','contractOwner':'api/03 and domains/20; approved commercial source/policy owners','missing':'Only generic availability examples exist. No real operational/commercial metric-card catalog, source reconciliation, cross-tenant projection or production-history filter is implemented.'},
 'frontend/05':{'surface':'iframe-checkout','role':'Player-visible projection bound to the authenticated checkout session; parent and public ref confer no authority','implementationOwner':'S2A U0.02 safe state fixtures, then assigned checkout-screen owner','contractOwner':'api/06 and domains/18,07,08,10,27; E2/financial owners for runtime joins','missing':'The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.'}
}
def context_refs(doc):
 prefix={'frontend/02':'SRC071','frontend/03':'SRC072','frontend/04':'SRC073','frontend/05':'SRC074'}[doc]
 refs=[source(prefix+'-U0004')]
 if doc=='frontend/02':refs.append(source('SRC125-U0043'))
 if doc=='frontend/03':refs.extend([source('SRC125-U0039'),source('SRC125-U0041')])
 if doc=='frontend/04':refs.append(source('SRC073-U0009'))
 if doc=='frontend/05':refs.extend([source('SRC056-U0004'),source('SRC056-U0009'),source('SRC056-U0010')])
 return refs

def code_ref(path,needle):
 p=ROOT/path;input_paths.append(p);lines=p.read_text(encoding='utf-8').splitlines()
 matching=[i for i,line in enumerate(lines,1) if needle in line]
 if len(matching)!=1:errors.append({'type':'EXAMPLE_ANCHOR_NOT_UNIQUE','path':path,'needle':needle,'lines':matching})
 return {'path':path,'sha256':digest(p),'line':matching[0] if matching else None,'exactAnchor':needle}

# Only fact-specific, fixed synthetic examples are linked. No file-wide implementation coverage.
exact_example=code_ref('frontend/apps/agent-portal/src/main.tsx','reviewedContextId="fixture-deposit-01-preview-1"')
metric_example=code_ref('frontend/apps/saas-admin/src/main.tsx','<section id="availability">')
expired_example=code_ref('frontend/apps/iframe-checkout/src/main.tsx','Return to the site to start a fresh authorized session.')
source08_money=next(k for k,u in units.items() if u['doc_id']=='frontend/08' and 'client never performs monetary arithmetic' in u['text'])
money_ref=source(source08_money)

ledger=[]
for uid,items in facts.items():
 u=units[uid];ref=source(uid);owner=owners[u['doc_id']]
 related=[]
 for inventory_path,index,screen in screens:
  if any(Path(r['path']).name==Path(ref['path']).name and r['lineStart']<=ref['lineEnd'] and r['lineEnd']>=ref['lineStart'] for r in screen.get('sourceRefs',[])):
   related.append({'id':screen['id'],'inventoryPath':inventory_path.relative_to(ROOT).as_posix(),'jsonPointer':f'/screens/{index}','relationship':'SOURCE_RANGE_OVERLAP_NAVIGATION_ONLY_NOT_SEMANTIC_PROOF'})
 for index,fact in enumerate(items,1):
  if fact['anchor'] not in ref['text']:errors.append({'type':'FACT_ANCHOR_NOT_IN_UNIT','unit':uid,'anchor':fact['anchor']})
  identity=f'UISEM-004-{uid}-F{index:02d}'
  disposition='OWNED_IMPLEMENTATION_GAP';examples=[];limits=owner['missing'];override=[]
  if uid=='SRC071-U0037' and fact['facet'] in ('field','action'):
   disposition='PARTIAL_STATIC_EXAMPLE';examples=[exact_example]
   limits='The fixed 1000.00 ETB/player-mask/method/affirmation dialog demonstrates this display or interaction only. No PAYMENT_SUBMITTED gate, assignee projection, current preview or financial submission is bound. Existing keyboard tests do not prove the business workflow.'
  if uid=='SRC073-U0035' and fact['anchor'] in ('NOT_CONFIGURED','STALE','AVAILABLE with a true zero'):
   disposition='PARTIAL_STATIC_EXAMPLE';examples=[metric_example]
   limits='Generic metric examples supply these availability modes. They do not reconcile a real metric, full envelope, exact timestamp, capability or trusted source. UNAVAILABLE diagnostic correlation has no matching card example.'
  if uid=='SRC074-U0033' and fact['facet']=='authority':
   disposition='OWNER_PRECEDENCE_RECONCILED_PARTIAL_EXAMPLE';examples=[expired_example];override=[source('SRC056-U0009')]
   limits='domains/18 explicitly fixes the interpretation: after session end-of-life use a fresh session or tenant UI. The shell uses that safe instruction but has no authenticated status/resume adapter. The conflicting frontend/05 phrase is retained unchanged as source history.'
  if uid=='SRC071-U0038' and fact['facet'] in ('field','consequence'):override.append(money_ref)
  ledger.append({'id':identity,**fact,'source':ref,'contextSources':context_refs(u['doc_id']),'authorityOrInterpretationSources':override,'surface':owner['surface'],'roleScope':owner['role'],'relatedInventoryEntries':related,'originalSelection':{'inU0ReadingList':uid in by_reading,'inU0CandidateWork':uid in by_candidate,'in967UnitQueue':uid in queue,'primaryStage':u['primary_stage'],'candidateWorkPackages':u['candidate_work_packages'],'mappingBasis':u['mapping_basis'],'reviewStatus':u['review_status'],'originalQueueDisposition':queue.get(uid,{}).get('structural_disposition')},'implementationDisposition':disposition,'specificExistingExample':examples,'limitation':limits,'gap':{'id':identity+'-GAP','implementationOwner':owner['implementationOwner'],'contractOwner':owner['contractOwner'],'localClosure':f'Implement and review a source-backed synthetic example/scenario specifically demonstrating: {fact["requirement"]}','integrationClosure':'Bind the owning generated projection/permission/state contract and run its relevant refusal/privacy/finality scenario against a reviewed backend. This ledger supplies no endpoint or policy not stated by an owner.','status':'OPEN'},'verification':'ANCHOR_AND_IDENTITY_VERIFIED_ONLY; no new browser or runtime check','semanticReview':'PROPOSED_RECONCILIATION_PENDING_S2B; not complete source-unit or stage acceptance'})

scope_units=[u for u in units.values() if u['doc_id'] in owners]
coverage=[]
for u in scope_units:
 uid=u['unit_id'];ref=source(uid)
 coverage.append({'unitId':uid,'sourcePath':ref['path'],'startLine':ref['lineStart'],'endLine':ref['lineEnd'],'textSha256':ref['textSha256'],'manualFactIds':[f['id'] for f in ledger if f['source']['unitId']==uid],'status':'BOUNDED_MANUAL_FACTS_PROPOSED; clause completeness requires B review' if uid in facts else 'NOT_RECONCILED_IN_THIS_CHECKPOINT','inReadingList':uid in by_reading,'inCandidateWork':uid in by_candidate,'inOriginal967Queue':uid in queue,'originalPrimaryStage':u['primary_stage'],'originalCandidateWorkPackages':u['candidate_work_packages'],'originalMappingBasis':u['mapping_basis'],'originalReviewStatus':u['review_status'],'originalQueueDisposition':queue.get(uid,{}).get('structural_disposition'),'sourceText':u['text']})

save('FACT-LEDGER.json',{'schemaVersion':1,'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Bounded confirmation/privacy/state semantic reconciliation across frontend02–05, not whole files','facts':ledger})
human=['# Bounded semantic reconciliation: confirmation, privacy and state','',
 'This manual proposal reconciles 37 source units. It is not complete coverage of those units or the four source files until independent semantic review. Original selections, source text, versions/hashes, context authority and fact-specific owned gaps are in FACT-LEDGER.json. The 171 other units (including structural/reference units) remain explicitly unreviewed in this checkpoint. No queue, inventory or frozen source is rewritten.','',
 'The only implementation references below are eight fact-specific static examples. They remain partial: no authenticated financial workflow, live SaaS metric or checkout session adapter is implied. All facts have an open local/integration closure obligation.','']
for uid in facts:
 matching=[f for f in ledger if f['source']['unitId']==uid];ref=matching[0]['source'];selection=matching[0]['originalSelection']
 human.extend([f"## {uid} — {ref['docId']}:{ref['lineStart']}",'',f"[Exact owner source]({(ROOT/ref['path']).as_posix()}:{ref['lineStart']}); reading-list={selection['inU0ReadingList']}; U0-candidate={selection['inU0CandidateWork']}; original 967-unit queue={selection['in967UnitQueue']}. Original primary/candidates remain {selection['primaryStage']} / {selection['candidateWorkPackages']}.",'','| Fact | Facet | Required behavior | Actual disposition |','|---|---|---|---|'])
 for f in matching:
  human.append('| '+ ' | '.join([f['id'],f['facet'],f['requirement'].replace('|',' / '),f['implementationDisposition']])+ ' |')
 human.extend(['',matching[0]['limitation'],''])
(OUT/'REVIEW-LEDGER.md').write_text('\n'.join(human)+'\n',encoding='utf-8')
save('UNIT-RECONCILIATION-QUEUE.json',{'units':coverage,'originalQueueSha256':digest(queue_path),'originalQueueRewritten':False})
save('NAVIGATION-DISCREPANCY.json',{'readingListPath':reading_path.relative_to(ROOT).as_posix(),'readingListSha256':digest(reading_path),'sourceUnitsSha256':digest(unit_path),'globalOnlyReading':sorted(by_reading-by_candidate),'globalOnlyCandidate':sorted(by_candidate-by_reading),'fourSurfaceUnitsOutside967Queue':[x['unitId'] for x in coverage if not x['inOriginal967Queue']],'note':'Original source-reading selections and candidate assignments are preserved; extra facts are authorized preparation, not a planning-register reassignment.'})
input_paths.append(OUT/'BUILD-FAILURE-001.txt')
inputs=[{'path':p.relative_to(ROOT).as_posix(),'sha256':digest(p)} for p in sorted(set(input_paths))]
result={'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':'python delivery/ui/U00/semantic-004/build-reconciliation.py','status':'PASS_IDENTITY_AND_ANCHORS_ONLY' if not errors else 'FAIL','errors':errors,'selectedUnits':len(facts),'factCount':len(ledger),'byFacet':dict(collections.Counter(f['facet'] for f in ledger)),'byDisposition':dict(collections.Counter(f['implementationDisposition'] for f in ledger)),'fourSurfaceSourceUnits':len(coverage),'remainingUnreconciledUnits':sum(x['status']=='NOT_RECONCILED_IN_THIS_CHECKPOINT' for x in coverage),'inputManifest':inputs,'outputs':[{'path':name,'sha256':digest(OUT/name)} for name in ['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']],'preservedDiscoveryFailures':['Initial terminal UTF-8 text print hit Windows cp1252 for an arrow; source files were not changed. Subsequent output used escaped JSON.','Initial manual anchor validation found one source anchor with Markdown backticks between [from,to) and its suffix. Narrowed the anchor to exact [from,to); the requirement is unchanged.'],'limitations':['All product integration gaps remain open','Facts/anchors and hashes do not prove semantic completeness','The 967-unit queue and 172-screen inventories remain unchanged','No application source, generated artifacts, dependency or browser test was changed or rerun for this checkpoint']}
save('VALIDATION.json',result)
print(json.dumps({k:v for k,v in result.items() if k not in ('inputManifest','outputs')},ensure_ascii=True))
if errors:raise SystemExit(1)
