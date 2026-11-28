from pathlib import Path
import ast,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'FIELD-ACTION-OVERLAY.json').exists()
a=read(OUT/'AUTHORED-OVERLAY.json');inventoryPath=U0/'U0.01/inventory-admin-checkout.json';inv=read(inventoryPath)
ids=['UIINV-CO-001','UIINV-CO-002','UIINV-CO-027','UIINV-CO-028','UIINV-CO-029','UIINV-CO-030']
screens=[s for s in inv['screens'] if s['id'] in ids];assert len(screens)==6
of={(s['id'],r['name']):r for s in screens for r in s['fields']};oa={(s['id'],r['name']):r for s in screens for r in s['actions']}
assert len(of)==18 and len(oa)==7 and len(a['fields'])==18 and len(a['actions'])==7
assert {(r['screenId'],r['inventoryFieldName']) for r in a['fields']}==set(of) and {(r['screenId'],r['inventoryActionName']) for r in a['actions']}==set(oa)
tree=ast.parse((OUT/'author-overlay.py').read_text(encoding='utf-8'));calls=[n.value for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name)]
for name,rows,keys in [('field',a['fields'],['screenId','inventoryFieldName','presentationMode','sourceConstraint','sourceUnitIds']),('action',a['actions'],['screenId','inventoryActionName','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty','sourceUnitIds'])]:
 literal=[c for c in calls if c.func.id==name];assert len(literal)==len(rows)
 for c,r in zip(literal,rows):assert not c.keywords and len(c.args)==len(keys) and dict(zip(keys,[ast.literal_eval(v) for v in c.args]))==r
for name,key in [('errors','errorGuidance'),('qualifications','authorityQualifications')]:
 literal=next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets));assert ast.literal_eval(literal)==a[key]
assert len(a['authorityQualifications'])==3
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
source=read(OUT/'SOURCE-READS.json');contexts={r['unitId']:r for r in source['records']};assert len(contexts)==51
for ref in source['inherited']:
 p=ROOT/ref['path'];assert sha(p)==ref['sha256']
 for r in read(p)['records']:
  assert r['unitId'] not in contexts
  contexts[r['unitId']]=r
assert len(contexts)==519
for r in contexts.values():
 u=units[r['unitId']];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and txt==r['text']==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==r['textSha256']
for r in a['fields']+a['actions']:assert r['sourceUnitIds'] and all(u in contexts for u in r['sourceUnitIds'])
for r in a['authorityQualifications']:assert r['sourceUnits'] and all(u in contexts for u in r['sourceUnits'])
assert all(u in contexts for u in a['sharedSourceUnits'])
errors=[]
for r in a['errorGuidance']:
 txt=contexts[r['unit']]['text'];cells=[c.strip() for c in txt.strip().strip('|').split('|')];assert cells[0]==f"`{r['code']}`";errors.append({**r,'sourceRaw':txt,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':a['errorQualification']})
assert {r['code'] for r in errors}=={'SESSION_INVALID','INVALID_STATE_TRANSITION','VALIDATION_FAILED','SERVICE_UNAVAILABLE'}
fields=[{**r,'originalInventoryField':of[(r['screenId'],r['inventoryFieldName'])],'sharedSourceUnits':a['sharedSourceUnits']} for r in a['fields']]
actions=[]
for r in a['actions']:
 original=oa[(r['screenId'],r['inventoryActionName'])];actions.append({**r,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':a['sharedSourceUnits']})
assert not next(s for s in screens if s['id']=='UIINV-CO-029')['actions']
local=[r for r in actions if r['sourceRouteRaw'].startswith('LOCAL:')];assert len(local)==3 and all(r['originalPermissionRaw'] is None for r in local)
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in screens]
save('FIELD-ACTION-OVERLAY.json',{'schemaVersion':1,'inventoryPath':inventoryPath.relative_to(ROOT).as_posix(),'inventorySha256':sha(inventoryPath),'screens':counts,'fields':fields,'actions':actions,'authorityQualifications':a['authorityQualifications'],'sharedConstraints':a['sharedConstraints'],'planningPrivacyRules':source['planningPrivacyRules'],'stageAcceptance':'NOT_GRANTED'})
save('ERROR-GUIDANCE.json',{'records':errors,'uniform404Unit':'SRC015-U0011','envelopeUnit':'SRC015-U0009','qualification':a['errorQualification'],'stageAcceptance':'NOT_GRANTED'})
save('CONTRACT-GAPS.json',{'status':'OPEN_OWNER_CONTRACT_REQUIRED','originalInventoryCountsUnchanged':'172 screens / 941 fields / 329 actions / 124 gaps; original files byte-preserved','coveredIdentityScope':counts,'authorityQualifications':a['authorityQualifications'],'openContractDetails':a['openContractDetails'],'semanticLedger':'828 facts / 147 named of 208 units / 61 structural unchanged, all OPEN; no whole roles or units accepted','stageAcceptance':'NOT_GRANTED'})
save('VALIDATION.json',{'screens':6,'fields':18,'actions':7,'errors':4,'authorityQualifications':3,'exactIdentityCoverage':'ALL_EXISTING_IDENTITIES_IN_SIX_SELECTED_CONCEPTS','capturedContexts':51,'inheritedContexts':468,'totalSourceContextIdentities':519,'originalInventorySha256':sha(inventoryPath),'allLiteralDefinitionsAndExpandedRecordsChecked':True,'originalObjectsPreserved':True,'localNullPermissionActions':3,'zeroActionConcepts':['UIINV-CO-029'],'semanticFactsAdded':0,'wholeUnitsAccepted':0,'stageAcceptance':'NOT_GRANTED'})
lines=['# Checkout session, support, resume and embedding overlay','','All 18 existing fields and 7 actions in CO001/002/027–030 have source annotations. Original objects, routes and permissions remain unchanged; CO029 retains zero actions and three LOCAL actions retain null permission. These annotations do not implement a session, communication channel or financial command.','','## Authority qualifications','']
for r in a['authorityQualifications']:lines+=['- '+r['id']+': '+r['meaning']+' Source: '+', '.join(r['sourceUnits'])+'.']
for s in counts:
 lines+=['','## '+s['screenId']+' — '+s['title'],'','| Field | Presentation | Source constraint |','| --- | --- | --- |']
 for r in fields:
  if r['screenId']==s['screenId']:lines.append('| '+' | '.join(r[k].replace('|','/') for k in ['inventoryFieldName','presentationMode','sourceConstraint'])+' |')
 lines+=['','| Action | Authority | Preconditions | Outcome | Uncertainty |','| --- | --- | --- | --- | --- |']
 for r in actions:
  if r['screenId']==s['screenId']:lines.append('| '+' | '.join(r[k].replace('|','/') for k in ['inventoryActionName','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty'])+' |')
 if not s['actions']:lines+=['','No original action; none added.']
lines+=['','## Validation and remaining contracts','','51 captured contexts plus 468 inherited contexts give 519 unique exact file/text/register identities. All 25 literal field/action calls, four catalog guidance records and three authority qualifications were reconstructed. This establishes source identity and structure, not owner agreement or runtime acceptance.','','Session row and current transaction supply authority. A consumed session supports its bound status view only until session end-of-life; later reads require a fresh session or tenant UI. Payment-window expiry and session end-of-life differ. Safe support reachability grants no new API authorization. Parent messaging is limited to the reviewed height/coarse-state/close protocol with exact matched origin; version wire member, safe failed-bootstrap return context and real CSP/tenant policy remain open.','','Current 041 software and 037–040 source overlays remain unchanged. No software tests, runtime, browser or ports; stable 4870 untouched. Original inventory and all Auth/DTO/source/Files/policy/financial/provider/audit/AT/device/locale/runtime/U0 gates remain OPEN. No new semantic facts or whole units accepted.']
(OUT/'FIELD-ACTION-MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps({'screens':6,'fields':18,'actions':7,'errors':4,'authorityQualifications':3,'sourceContexts':519,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}))
