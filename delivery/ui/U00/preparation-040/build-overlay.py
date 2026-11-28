from pathlib import Path
import ast,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'FIELD-ACTION-OVERLAY.json').exists()
a=read(OUT/'AUTHORED-OVERLAY.json');inventoryPath=U0/'U0.01/inventory-admin-checkout.json';inv=read(inventoryPath)
screens=[s for s in inv['screens'] if s['id'] in ['UIINV-SA-035','UIINV-SA-036','UIINV-SA-037','UIINV-SA-038']];assert len(screens)==4
of={(s['id'],r['name']):r for s in screens for r in s['fields']};oa={(s['id'],r['name']):r for s in screens for r in s['actions']}
assert len(of)==57 and len(oa)==4 and len(a['fields'])==57 and len(a['actions'])==4
assert {(r['screenId'],r['inventoryFieldName']) for r in a['fields']}==set(of) and {(r['screenId'],r['inventoryActionName']) for r in a['actions']}==set(oa)
tree=ast.parse((OUT/'author-overlay.py').read_text(encoding='utf-8'));literals={}
for n in tree.body:
 if isinstance(n,ast.Assign):
  for t in n.targets:
   if isinstance(t,ast.Name) and t.id in ['definitions','actionDefinitions','screenIds','errors']:literals[t.id]=ast.literal_eval(n.value)
assert literals=={'definitions':a['fieldDefinitions'],'actionDefinitions':a['actionDefinitions'],'screenIds':a['selectedScreenIds'],'errors':a['errorGuidance']}
defs=literals['definitions'];ads=literals['actionDefinitions'];assert len(defs)==33 and set(defs)=={f['name'] for s in screens for f in s['fields']}
expectedFields=[{'screenId':s['id'],'inventoryFieldName':f['name'],'presentationMode':defs[f['name']]['mode'],'sourceConstraint':defs[f['name']]['constraint'],'sourceUnitIds':defs[f['name']]['units']} for s in screens for f in s['fields']]
expectedActions=[{'screenId':s['id'],'inventoryActionName':ads[s['id']]['name'],'sourceAuthority':ads[s['id']]['authority'],'currentPreconditions':ads[s['id']]['preconditions'],'authoritativeOutcome':ads[s['id']]['outcome'],'uncertainty':ads[s['id']]['uncertainty'],'sourceUnitIds':ads[s['id']]['units']} for s in screens]
assert expectedFields==a['fields'] and expectedActions==a['actions']
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
source=read(OUT/'SOURCE-READS.json');contexts={r['unitId']:r for r in source['records']};assert len(contexts)==52
for ref in source['inherited']:
 p=ROOT/ref['path'];assert sha(p)==ref['sha256'];contexts.update({r['unitId']:r for r in read(p)['records']})
assert len(contexts)==468
for r in contexts.values():
 u=units[r['unitId']];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and txt==r['text']==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==r['textSha256']
for r in a['fields']+a['actions']:assert r['sourceUnitIds'] and all(u in contexts for u in r['sourceUnitIds'])
assert all(u in contexts for u in a['sharedSourceUnits'])
errors=[]
for r in a['errorGuidance']:
 txt=contexts[r['unit']]['text'];cells=[c.strip() for c in txt.strip().strip('|').split('|')];assert cells[0]==f"`{r['code']}`";errors.append({**r,'sourceRaw':txt,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':a['errorQualification']})
assert {r['code'] for r in errors}=={'FORBIDDEN','VALIDATION_FAILED','SERVICE_UNAVAILABLE'}
fields=[{**r,'originalInventoryField':of[(r['screenId'],r['inventoryFieldName'])],'sharedSourceUnits':a['sharedSourceUnits']} for r in a['fields']]
actions=[]
for r in a['actions']:
 original=oa[(r['screenId'],r['inventoryActionName'])];actions.append({**r,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':a['sharedSourceUnits']})
detail=next(r for r in actions if r['screenId']=='UIINV-SA-038');assert detail['sourceRouteRaw']=='LOCAL: metric detail' and detail['originalPermissionRaw'] is None
assert [r['originalPermissionRaw'] for r in actions[:3]]==['saas.business_metrics.view AND cross_tenant.health','saas.business_metrics.view AND cross_tenant.health','saas.commercial_metrics.view AND cross_tenant.business_metrics']
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in screens]
save('FIELD-ACTION-OVERLAY.json',{'schemaVersion':1,'inventoryPath':inventoryPath.relative_to(ROOT).as_posix(),'inventorySha256':sha(inventoryPath),'screens':counts,'fields':fields,'actions':actions,'sharedConstraints':a['sharedConstraints'],'planningPrivacyRules':source['planningPrivacyRules'],'stageAcceptance':'NOT_GRANTED'})
save('ERROR-GUIDANCE.json',{'records':errors,'uniform404Unit':'SRC015-U0011','envelopeUnit':'SRC015-U0009','qualification':a['errorQualification'],'stageAcceptance':'NOT_GRANTED'})
save('CONTRACT-GAPS.json',{'status':'OPEN_OWNER_CONTRACT_REQUIRED','originalInventoryCountsUnchanged':'172screens941fields329actions124gaps; original files byte-preserved','coveredIdentityScope':counts,'openContractDetails':a['openContractDetails'],'semanticLedger':'828facts147named/208units61structural unchanged/allOPEN; no whole roles/units accepted','stageAcceptance':'NOT_GRANTED'})
save('VALIDATION.json',{'screens':4,'fields':57,'actions':4,'errors':3,'exactIdentityCoverage':'ALL_EXISTING_IDENTITIES_IN_FOUR_SELECTED_CONCEPTS','capturedContexts':52,'inheritedContexts':416,'totalSourceContextIdentities':468,'originalInventorySha256':sha(inventoryPath),'allLiteralDefinitionsAndExpandedRecordsChecked':True,'uniqueFieldDefinitions':33,'actionDefinitions':4,'originalObjectsPreserved':True,'semanticFactsAdded':0,'wholeUnitsAccepted':0,'stageAcceptance':'NOT_GRANTED'})
lines=['# SaaS metric field and action overlay','','All57 existing fields and4 actions in SA035–038 have source annotations. Thirty-three literal field definitions expand onto the selected identities; all original objects/raw routes/permissions remain unchanged. This is not a generated DTO, effective grant, billing implementation or whole-dashboard acceptance.','','Operational and commercial reads require their distinct permission AND capability plus audited SaaSContext. Local detail retains LOCAL route/null permission. Owner-policy/audit links remain unbound unless a separately permitted real target is ratified.','']
for s in counts:
 lines+=['## '+s['screenId']+' — '+s['title'],'','| Field | Presentation | Source constraint |','| --- | --- | --- |']
 for r in fields:
  if r['screenId']==s['screenId']:lines.append('| '+r['inventoryFieldName']+' | '+r['presentationMode']+' | '+r['sourceConstraint'].replace('|','/')+' |')
 lines+=['','| Action | Authority | Preconditions | Outcome | Uncertainty |','| --- | --- | --- | --- | --- |']
 for r in actions:
  if r['screenId']==s['screenId']:lines.append('| '+' | '.join(r[k].replace('|','/') for k in ['inventoryActionName','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty'])+' |')
 lines+=['']
lines+=['## Validation and remaining contracts','','52 captured full contexts plus416 inherited contexts give468 unique exact file/text/register identities. Literal33 field definitions/four action definitions/selected screen list/three error records and all57/4 expanded records were checked. This is structural identity validation, not semantic/owner/runtime acceptance.','','Availability preserves null missing sources, visibly stale last verified values, proven complete-source zero and the separate last_activity_at null/NO_ACTIVITY case. Production classification/exclusion mapping and historic onboarding must be proven; current lifecycle is not activity. Creation R and finality C stay separate, as do invoice issuance, receipt posting and as-of recurring/outstanding measures. Commercial DEC-027 remains open. No browser financial calculations or tenant operational mutations.','','Current036 software/037 journeys/038 debt/039 funding overlays remain unchanged. No software tests/runtime/browser/ports; stable4870 untouched. Original counts,828/147/208/61 OPEN/legacy124/SEM004 and all actual DTO/source/permission/audit/Files/policy/commercial/financial/AT/device/runtime/U0 gates remain.']
(OUT/'FIELD-ACTION-MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps({'screens':4,'fields':57,'actions':4,'errors':3,'sourceContexts':468,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}))
