from pathlib import Path
import ast,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'FIELD-ACTION-OVERLAY.json').exists()
a=read(OUT/'AUTHORED-OVERLAY.json');inventoryPath=U0/'U0.01/inventory-agent-backoffice.json';inv=read(inventoryPath)
screens=[s for s in inv['screens'] if s['id'] in ['UIINV-AG-028','UIINV-AG-029','UIINV-BO-019']];assert len(screens)==3
originalFields={(s['id'],r['name']):r for s in screens for r in s['fields']};originalActions={(s['id'],r['bindingKey']):r for s in screens for r in s['actions']}
assert len(originalFields)==22 and len(originalActions)==8
assert len(a['fields'])==22 and {(r['screenId'],r['inventoryFieldName']) for r in a['fields']}==set(originalFields)
assert len(a['actions'])==8 and {(r['screenId'],r['bindingKey']) for r in a['actions']}==set(originalActions)
tree=ast.parse((OUT/'author-overlay.py').read_text(encoding='utf-8'));calls=[n.value for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name)]
for name,rows,keys in [('field',a['fields'],['screenId','inventoryFieldName','presentationMode','sourceConstraint','sourceUnitIds']),('action',a['actions'],['screenId','bindingKey','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty','sourceUnitIds'])]:
 literal=[c for c in calls if c.func.id==name];assert len(literal)==len(rows)
 for c,r in zip(literal,rows):assert not c.keywords and len(c.args)==len(keys) and dict(zip(keys,[ast.literal_eval(v) for v in c.args]))==r
errorLiteral=next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='errors' for t in n.targets));assert ast.literal_eval(errorLiteral)==a['errorGuidance']
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
source=read(OUT/'SOURCE-READS.json');contexts={r['unitId']:r for r in source['records']};assert len(contexts)==113
for ref in source['inherited']:
 p=ROOT/ref['path'];assert sha(p)==ref['sha256'];contexts.update({r['unitId']:r for r in read(p)['records']})
assert len(contexts)==416
for r in contexts.values():
 u=units[r['unitId']];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and txt==r['text']==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==r['textSha256']
for r in a['fields']+a['actions']:assert r['sourceUnitIds'] and all(u in contexts for u in r['sourceUnitIds'])
assert all(u in contexts for u in a['sharedSourceUnits'])
errors=[]
for r in a['errorGuidance']:
 txt=contexts[r['unit']]['text'];cells=[c.strip() for c in txt.strip().strip('|').split('|')];assert cells[0]==f"`{r['code']}`";errors.append({**r,'sourceRaw':txt,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':a['errorQualification']})
assert len(errors)==11 and len({r['code'] for r in errors})==11
fields=[{**r,'originalInventoryField':originalFields[(r['screenId'],r['inventoryFieldName'])],'sharedSourceUnits':a['sharedSourceUnits']} for r in a['fields']]
actions=[]
for r in a['actions']:
 original=originalActions[(r['screenId'],r['bindingKey'])];actions.append({**r,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':a['sharedSourceUnits']})
proof=next(r for r in actions if r['bindingKey']=='funding-proof');assert proof['sourceRouteRaw'] is None and proof['originalPermissionRaw'].startswith('CONTRACT_REQUIRED')
private=[r for r in fields if r['presentationMode']=='PRIVATE_COMMAND_METADATA_NOT_RENDERED'];assert {r['inventoryFieldName'] for r in private}=={'proof_upload_id PRIVATE','persisted digest PRIVATE'}
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in screens]
save('FIELD-ACTION-OVERLAY.json',{'schemaVersion':1,'inventoryPath':inventoryPath.relative_to(ROOT).as_posix(),'inventorySha256':sha(inventoryPath),'screens':counts,'fields':fields,'actions':actions,'sharedConstraints':a['sharedConstraints'],'planningPrivacyRules':source['planningPrivacyRules'],'stageAcceptance':'NOT_GRANTED'})
save('ERROR-GUIDANCE.json',{'records':errors,'uniform404Unit':'SRC015-U0011','envelopeUnit':'SRC015-U0009','qualification':a['errorQualification'],'stageAcceptance':'NOT_GRANTED'})
save('CONTRACT-GAPS.json',{'status':'OPEN_OWNER_CONTRACT_REQUIRED','originalInventoryCountsUnchanged':'172screens941fields329actions124gaps; original files byte-preserved','coveredIdentityScope':counts,'openContractDetails':a['openContractDetails'],'semanticLedger':'828facts147named/208units61structural unchanged/allOPEN; no whole roles/units accepted','stageAcceptance':'NOT_GRANTED'})
save('VALIDATION.json',{'screens':3,'fields':22,'actions':8,'errors':11,'exactIdentityCoverage':'ALL_EXISTING_IDENTITIES_IN_THREE_SELECTED_CONCEPTS','capturedContexts':113,'inheritedContexts':303,'totalSourceContextIdentities':416,'originalInventorySha256':sha(inventoryPath),'allLiteralAuthorArgumentsChecked':True,'literalAuthorFieldCalls':22,'literalAuthorActionCalls':8,'originalObjectsPreserved':True,'privateMetadataFields':2,'semanticFactsAdded':0,'wholeUnitsAccepted':0,'stageAcceptance':'NOT_GRANTED'})
lines=['# Funding field and action overlay','','All22 existing fields and8 actions in three inventory concepts have source annotations. Original objects and raw compact routes/permissions remain unchanged. This is not a generated DTO, effective permission grant, complete journey or integration acceptance.','','Proof-view route and exact permission remain unratified; the original null route is preserved. Two private upload/digest fields are not product copy. Submission needs completed attached upload and authoritative digest; scan gates finance review and serve. Configured proofless submission seals canonical null.','']
for s in counts:
 lines+=['## '+s['screenId']+' — '+s['title'],'','| Field | Presentation | Source constraint |','| --- | --- | --- |']
 for r in fields:
  if r['screenId']==s['screenId']:lines.append('| '+r['inventoryFieldName']+' | '+r['presentationMode']+' | '+r['sourceConstraint'].replace('|','/')+' |')
 lines+=['','| Action | Source authority | Current preconditions | Authoritative outcome | Uncertainty |','| --- | --- | --- | --- | --- |']
 for r in actions:
  if r['screenId']==s['screenId']:lines.append('| '+' | '.join(r[k].replace('|','/') for k in ['bindingKey','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty'])+' |')
 lines+=['']
lines+=['## Validation and remaining contracts','','113 captured full contexts plus303 inherited contexts have416 unique exact file/text/register identities. All30 literal author calls were reconstructed argument by argument; eleven selected error records retain exact catalog rows. These structural checks do not prove source semantics, live authorization or financial execution.','','Feature OFF blocks new entry; existing finance review/approval continues under current guards. Dual pending is not EXECUTED; failed execution remains retryable/rejectable under owner rules. Cash-out wizard AVAILABLE is advisory, while execution checks locked server truth. No browser financial arithmetic, Files binding, synthetic success, staff-topup workflow or new API route is supplied.','','Current036 software/037 sixteen journeys/038 debt overlay remain unchanged. No software tests, runtime copy or port activity. Original172/941/329/124,967/exact195 and828/147/208/61 OPEN, SEM004 erratum and all actual owner/DTO/Files/policy/financial/AT/device/runtime/U0 gates remain.']
(OUT/'FIELD-ACTION-MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps({'screens':3,'fields':22,'actions':8,'errors':11,'sourceContexts':416,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}))
