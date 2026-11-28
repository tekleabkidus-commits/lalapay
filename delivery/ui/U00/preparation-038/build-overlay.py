from pathlib import Path
import ast,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'FIELD-ACTION-OVERLAY.json').exists()
authored=read(OUT/'AUTHORED-OVERLAY.json');inventoryPath=U0/'U0.01/inventory-agent-backoffice.json';inventory=read(inventoryPath)
screens=[s for s in inventory['screens'] if s['id'] in [f'UIINV-BO-{n:03}' for n in range(51,57)]];assert len(screens)==6
originalFields={(s['id'],i['name']):i for s in screens for i in s['fields']};originalActions={(s['id'],i['bindingKey']):i for s in screens for i in s['actions']};assert len(originalFields)==46 and len(originalActions)==19
assert len(authored['fields'])==46 and {(r['screenId'],r['inventoryFieldName']) for r in authored['fields']}==set(originalFields)
assert len(authored['actions'])==19 and {(r['screenId'],r['bindingKey']) for r in authored['actions']}==set(originalActions)
tree=ast.parse((OUT/'author-overlay.py').read_text(encoding='utf-8'));calls=[n.value for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name)]
assert sum(c.func.id=='field' for c in calls)==46 and sum(c.func.id=='action' for c in calls)==19
for name,rows,key in [('field',authored['fields'],'inventoryFieldName'),('action',authored['actions'],'bindingKey')]:
 literal=[c for c in calls if c.func.id==name];assert all(f'UIINV-BO-{ast.literal_eval(c.args[0]):03}'==r['screenId'] and ast.literal_eval(c.args[1])==r[key] for c,r in zip(literal,rows))
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
source=read(OUT/'SOURCE-READS.json');contexts={r['unitId']:r for r in source['records']};assert len(contexts)==81
for ref in source['inherited']:
 p=ROOT/ref['path'];assert sha(p)==ref['sha256'];contexts.update({r['unitId']:r for r in read(p)['records']})
assert len(contexts)==303
for r in contexts.values():
 u=units[r['unitId']];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];text='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and text==r['text']==u['text'] and hashlib.sha256(text.encode()).hexdigest()==r['textSha256']
for r in authored['fields']+authored['actions']:
 assert r['sourceUnitIds'] and all(u in contexts for u in r['sourceUnitIds'])
assert all(u in contexts for u in authored['sharedSourceUnits']) and authored['sourceRequiredReceiptDetails']['unit'] in contexts
errors=[]
for r in authored['errorGuidance']:
 text=contexts[r['unit']]['text'];cells=[c.strip() for c in text.strip().strip('|').split('|')];assert cells[0]==f"`{r['code']}`";errors.append({**r,'sourceRaw':text,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':authored['errorQualification']})
assert len(errors)==7 and {r['code'] for r in errors}=={'INVALID_STATE_TRANSITION','STALE_RESOURCE_VERSION','IDEMPOTENCY_PAYLOAD_MISMATCH','DUAL_APPROVAL_REQUIRED','FORBIDDEN','MFA_REAUTH_REQUIRED','VALIDATION_FAILED'}
fieldRows=[];actionRows=[]
for r in authored['fields']:
 original=originalFields[(r['screenId'],r['inventoryFieldName'])];fieldRows.append({**r,'originalInventoryField':original,'sharedSourceUnits':authored['sharedSourceUnits']})
for r in authored['actions']:
 original=originalActions[(r['screenId'],r['bindingKey'])];actionRows.append({**r,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':authored['sharedSourceUnits']})
assert next(r for r in actionRows if r['bindingKey']=='open-debt-proposal')['sourceRouteRaw'] is None
assert 'ratify' in next(r for r in actionRows if r['bindingKey']=='debt-policy-read')['originalPermissionRaw']
for r in fieldRows:
 if r['inventoryFieldName'] in ['sealed payload PRIVATE','current version']:assert r['presentationMode']=='PRIVATE_COMMAND_METADATA_NOT_RENDERED'
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in screens]
gaps={'status':'OPEN_OWNER_CONTRACT_REQUIRED','originalInventoryCountsUnchanged':'172screens941fields329actions124gaps; original files byte-preserved','coveredIdentityScope':counts,'openContractDetails':['Exact generated DTO properties/types/nullability, route methods/parameters and allowed-action projections remain unratified. A source concept does not generate a binding.','Open proposal retains null source route and incomplete per-affordance projection; policy collection read versus case policy metadata read remains separately qualified.','The six existing concepts contain aggregate fields; additional receipt details are enumerated from owner text but are not newly numbered original inventory fields or an exhaustive wire schema.','Current tenant/session/role/boundary/MFA/dual/Files/policy/recipient/evidence/state/hash/version/idempotency enforcement belongs to the backend.','Seven owner error codes are joined to the catalog, not declared exhaustive or emitted by every action. API loss/unknown outcome/current-scope changes require owner reconciliation; no new errors or automatic replay.','All UI design/keyboard/AT/device/locale and production interaction checks remain unexecuted for this source-only overlay; software036 remains unchanged.'],'semanticLedger':'828facts147named/208units61structural unchanged/allOPEN; no whole roles/units accepted','stageAcceptance':'NOT_GRANTED'}
save('FIELD-ACTION-OVERLAY.json',{'schemaVersion':1,'inventoryPath':inventoryPath.relative_to(ROOT).as_posix(),'inventorySha256':sha(inventoryPath),'screens':counts,'fields':fieldRows,'actions':actionRows,'sourceRequiredReceiptDetails':authored['sourceRequiredReceiptDetails'],'planningPrivacyRules':source['planningPrivacyRules'],'stageAcceptance':'NOT_GRANTED'})
save('ERROR-GUIDANCE.json',{'records':errors,'uniform404Unit':'SRC015-U0011','envelopeUnit':'SRC015-U0009','qualification':authored['errorQualification'],'stageAcceptance':'NOT_GRANTED'})
save('CONTRACT-GAPS.json',gaps)
save('VALIDATION.json',{'screens':6,'fields':46,'actions':19,'errors':7,'exactIdentityCoverage':'ALL_EXISTING_IDENTITIES_IN_SIX_SELECTED_CONCEPTS','newExactContexts':81,'inheritedContexts':222,'totalSourceContextIdentities':303,'originalInventorySha256':sha(inventoryPath),'literalAuthorFieldCalls':46,'literalAuthorActionCalls':19,'originalObjectsPreserved':True,'privateMetadataFields':2,'sourceRequiredReceiptConcepts':len(authored['sourceRequiredReceiptDetails']['concepts']),'semanticFactsAdded':0,'wholeUnitsAccepted':0,'stageAcceptance':'NOT_GRANTED'})
lines=['# Debt-workbench field and action overlay','','All46 existing field identities and19 action identities in six inventory concepts have source annotations. This is not a generated wire schema, effective permission map or full-workbench acceptance. Original inventory records remain included verbatim as JSON values and their source file stays byte-exact.','','Two contract details remain explicit: opening a proposal has no mutation route, and policy collection/configuration read is distinct from policy metadata in a permitted case read. No inferred binding closes either gap.','']
for s in counts:
 lines += ['## '+s['screenId']+' — '+s['title'],'','| Field | Presentation | Source constraint |','| --- | --- | --- |']
 for r in fieldRows:
  if r['screenId']==s['screenId']:lines.append('| '+r['inventoryFieldName'].replace('|','/')+' | '+r['presentationMode']+' | '+r['sourceConstraint'].replace('|','/')+' |')
 lines += ['','| Action | Source authority | Authoritative outcome |','| --- | --- | --- |']
 for r in actionRows:
  if r['screenId']==s['screenId']:lines.append('| '+r['originalInventoryAction']['name']+' | '+r['sourceAuthority'].replace('|','/')+' | '+r['authoritativeOutcome'].replace('|','/')+' |')
 lines += ['']
lines+=['## Verification and limits','','Exact source/identity checks cover81 newly read contexts plus222 inherited contexts,303 unique identities. All original field/action objects and raw compound routes/permissions are retained. Source-only structural joins do not prove semantic correctness or a backend contract. ERROR-GUIDANCE preserves seven catalog rows; CONTRACT-GAPS retains current authority, API/Files/policy/privacy and runtime gaps.','', 'No frontend/dependency/runtime changes or software tests for these annotations. Current036 software and037 journeys are unchanged. Original source2.1.0/adopted1.0.1/82814720861/967195124/SEM004 and all real integration/AT/device/U0 gates remain.']
(OUT/'FIELD-ACTION-MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps({'screens':6,'fields':46,'actions':19,'errors':7,'sourceContexts':303,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}))
