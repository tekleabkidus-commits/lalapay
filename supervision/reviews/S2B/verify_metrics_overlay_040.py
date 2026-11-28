from pathlib import Path
from datetime import datetime,timezone
import ast,csv,hashlib,json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-040';snap=out/'snapshot';prior=own/'review-039/snapshot';prep=snap/'delivery/ui/U00/preparation-040';u0=prep.parent;pb=snap/'implementation-playbook-1.0.1'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(read(p))
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def table(p,k):return {r[k]:r for r in csv.DictReader(p.open(encoding='utf-8-sig'))}
def canon(v):return sha(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
assert digest(out/'SNAPSHOT-MANIFEST.json')=='64014562769327eda247c8b686f8eb058b1ab3267a1e5566e9dba83c7235f64b'
manifest=js(out/'SNAPSHOT-MANIFEST.json');assert len(manifest['files'])==840;paths=set();software=[];unchanged=[]
for r in manifest['files']:
 rel=Path(r['path']);assert not rel.is_absolute() and '..' not in rel.parts and r['path'] not in paths;paths.add(r['path']);p=snap/rel;assert digest(p)==r['sha256'] and p.stat().st_size==r['bytes']
 if r['path'].startswith('frontend/'):
  assert digest(own/'review-036/snapshot'/rel)==digest(prior/rel)==r['sha256'];software.append(r)
 elif (prior/rel).is_file() and not r['path'].endswith(('EXECUTION.md','SESSION-HANDOFF.md')):
  assert (prior/rel).read_bytes()==p.read_bytes(),r['path'];unchanged.append(r['path'])
assert len(software)==156 and sum('dist' in Path(r['path']).parts for r in software)==16
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert (identity['softwareIdentitiesUnchanged'],identity['frontendInputs'],identity['builtArtifacts'],identity['softwareDelta'])==(156,140,16,0)
assert not (out/'frontend').exists() and not (out/'independent-commands').exists()
docs=table(pb/'registers/SOURCE-DOCUMENTS.csv','doc_id');units=table(pb/'registers/SOURCE-UNITS.csv','unit_id');source=js(prep/'SOURCE-READS.json');contexts=source['records'];inherited=[]
assert len(contexts)==52 and len({c['unitId'] for c in contexts})==52 and len(source['inherited'])==4
selection={'domains/20':list(range(66,88)),'frontend/04':list(range(28,39)),'api/03':[4,7,8,41],'security/03':[10,45,67,68,69],'backend/07':[23,38,40,41,42,43,44,46,60,61]}
expected={u['unit_id'] for u in units.values() if int(u['unit_id'].split('U')[-1]) in selection.get(u['doc_id'],[])};assert {c['unitId'] for c in contexts}==expected
assert {d:sum(c['docId']==d for c in contexts) for d in selection}=={'domains/20':22,'frontend/04':11,'api/03':4,'security/03':5,'backend/07':10}
for r in source['inherited']:
 assert digest(snap/r['path'])==digest(prior/r['path'])==r['sha256'];v=js(snap/r['path'])['records'];assert len(v)==r['contexts'];inherited+=v
assert len(inherited)==416 and len({c['unitId'] for c in contexts+inherited})==468
ctx={c['unitId']:c for c in contexts+inherited};sourcechecks=[]
for c in contexts+inherited:
 u=units[c['unitId']];d=docs[u['doc_id']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['docId']==u['doc_id'] and digest(p)==d['sha256']==c.get('fileSha256',c.get('sourceSha256'))
 assert c['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path'] and (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line'])) and text==u['text']==c['text'] and sha(text.encode())==u['text_sha256']==c['textSha256']
 sourcechecks.append({'unitId':c['unitId'],'docId':c['docId'],'fileSha256':digest(p),'textSha256':c['textSha256'],'status':'EXACT_FULL_REGISTERED_CONTEXT','readScope':'FULL040_READ' if c in contexts else 'INHERITED_FULL039_OR038_OR037_OR033_READ_CURRENT_IDENTITY_REJOIN'})
privacy=source['planningPrivacyRules'];assert digest(snap/privacy['path'])==digest(prior/privacy['path'])==privacy['sha256'] and [r['line'] for r in privacy['lines']]==[65,67]
for r in privacy['lines']:assert read(snap/privacy['path']).splitlines()[r['line']-1]==r['text']
inputs=js(prep/'SOURCE-INPUTS.json');assert len(inputs['files'])==27 and inputs['semanticFactsAdded']==inputs['wholeUnitsAccepted']==0
for r in inputs['files']:assert digest(snap/r['path'])==r['sha256']
assert js(prep/'source.stdout.log')=={'capturedContexts':52,'inheritedContexts':416,'uniqueContexts':468,'status':'PASS_EXACT_SOURCE_IDENTITIES_ONLY'} and not (prep/'source.stderr.log').read_bytes()
assert js(prep/'author.stdout.log')=={'fields':57,'actions':4,'uniqueFieldDefinitions':33,'errors':3,'status':'AUTHORED_SOURCE_ONLY_NOT_VALIDATED'} and not (prep/'author.stderr.log').read_bytes()
inventories=[js(u0/f'U0.01/{n}.json') for n in ['inventory-agent-backoffice','inventory-admin-checkout']];screens={s['id']:s for j in inventories for s in j['screens']}
assert len(screens)==172 and sum(len(s['fields']) for s in screens.values())==941 and sum(len(s['actions']) for s in screens.values())==329 and sum(len(j['gaps']) for j in inventories)==124
assert inventories[0]['roleJourneys']==[] and 'roleJourneys' not in inventories[1]
selected=[screens[k] for k in ['UIINV-SA-035','UIINV-SA-036','UIINV-SA-037','UIINV-SA-038']];originalfields={(s['id'],f['name']):f for s in selected for f in s['fields']};originalactions={(s['id'],a['name']):a for s in selected for a in s['actions']};assert len(originalfields)==57 and len(originalactions)==4
auth=js(prep/'AUTHORED-OVERLAY.json');overlay=js(prep/'FIELD-ACTION-OVERLAY.json');errors=js(prep/'ERROR-GUIDANCE.json');gaps=js(prep/'CONTRACT-GAPS.json');validation=js(prep/'VALIDATION.json')
assert digest(snap/overlay['inventoryPath'])==overlay['inventorySha256']==validation['originalInventorySha256']=='753feb04cf572f233c256ae273556d5b634bfef2c367e6dd251f1c8d29596110'
assert len(auth['fields'])==len(overlay['fields'])==57 and len(auth['actions'])==len(overlay['actions'])==4
assert {(r['screenId'],r['inventoryFieldName']) for r in auth['fields']}==set(originalfields) and {(r['screenId'],r['inventoryActionName']) for r in auth['actions']}==set(originalactions)
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in selected];assert overlay['screens']==gaps['coveredIdentityScope']==counts
# Reconstruct literals and expansions from immutable inventory; no producer execution.
tree=ast.parse(read(prep/'author-overlay.py'));literals={}
for n in tree.body:
 if isinstance(n,ast.Assign):
  for target in n.targets:
   if isinstance(target,ast.Name) and target.id in ['definitions','actionDefinitions','screenIds','errors']:literals[target.id]=ast.literal_eval(n.value)
assert literals=={'definitions':auth['fieldDefinitions'],'actionDefinitions':auth['actionDefinitions'],'screenIds':auth['selectedScreenIds'],'errors':auth['errorGuidance']}
defs=literals['definitions'];ads=literals['actionDefinitions'];assert len(defs)==33 and len(ads)==4 and set(defs)=={f['name'] for s in selected for f in s['fields']}
assert literals['screenIds']==[s['id'] for s in selected] and all(len(s['actions'])==1 and s['actions'][0]['name']==ads[s['id']]['name'] and 'bindingKey' not in s['actions'][0] for s in selected)
expectedfields=[{'screenId':s['id'],'inventoryFieldName':f['name'],'presentationMode':defs[f['name']]['mode'],'sourceConstraint':defs[f['name']]['constraint'],'sourceUnitIds':defs[f['name']]['units']} for s in selected for f in s['fields']]
expectedactions=[{'screenId':s['id'],'inventoryActionName':ads[s['id']]['name'],'sourceAuthority':ads[s['id']]['authority'],'currentPreconditions':ads[s['id']]['preconditions'],'authoritativeOutcome':ads[s['id']]['outcome'],'uncertainty':ads[s['id']]['uncertainty'],'sourceUnitIds':ads[s['id']]['units']} for s in selected]
assert expectedfields==auth['fields'] and expectedactions==auth['actions']
fieldchecks=[];actionchecks=[];maptext=read(prep/'FIELD-ACTION-MAP.md')
for a,r in zip(auth['fields'],overlay['fields']):
 original=originalfields[(a['screenId'],a['inventoryFieldName'])];assert r=={**a,'originalInventoryField':original,'sharedSourceUnits':auth['sharedSourceUnits']} and a['sourceUnitIds'] and all(uid in ctx for uid in a['sourceUnitIds'])
 assert '| '+a['inventoryFieldName']+' | '+a['presentationMode']+' | '+a['sourceConstraint'].replace('|','/')+' |' in maptext
 fieldchecks.append({'screenId':a['screenId'],'name':a['inventoryFieldName'],'sourceUnits':a['sourceUnitIds'],'originalObjectSha256':canon(original),'sourceMeaning':'PASS_SCOPED','dto':'UNRATIFIED'})
for a,r in zip(auth['actions'],overlay['actions']):
 original=originalactions[(a['screenId'],a['inventoryActionName'])];assert r=={**a,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':auth['sharedSourceUnits']} and a['sourceUnitIds'] and all(uid in ctx for uid in a['sourceUnitIds'])
 assert '| '+' | '.join(a[k].replace('|','/') for k in ['inventoryActionName','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty'])+' |' in maptext
 actionchecks.append({'screenId':a['screenId'],'name':a['inventoryActionName'],'sourceUnits':a['sourceUnitIds'],'originalObjectSha256':canon(original),'sourceRouteRaw':r['sourceRouteRaw'],'originalPermissionRaw':r['originalPermissionRaw'],'sourceMeaning':'PASS_SCOPED','liveBinding':'OPEN'})
assert auth['sharedSourceUnits']==['SRC015-U0009','SRC015-U0011'] and all(uid in ctx for uid in auth['sharedSourceUnits']) and overlay['planningPrivacyRules']==privacy
assert len(auth['sharedConstraints'])==2 and overlay['sharedConstraints']==auth['sharedConstraints']
assert [r['originalPermissionRaw'] for r in overlay['actions']]==['saas.business_metrics.view AND cross_tenant.health','saas.business_metrics.view AND cross_tenant.health','saas.commercial_metrics.view AND cross_tenant.business_metrics',None]
assert overlay['actions'][-1]['sourceRouteRaw']=='LOCAL: metric detail'
assert len(errors['records'])==3 and {r['code'] for r in errors['records']}=={'FORBIDDEN','VALIDATION_FAILED','SERVICE_UNAVAILABLE'}
for a,r in zip(auth['errorGuidance'],errors['records']):
 text=ctx[a['unit']]['text'];cells=[v.strip() for v in text.strip().strip('|').split('|')];assert cells[0]=='`'+a['code']+'`'
 assert r=={**a,'sourceRaw':text,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':auth['errorQualification']}
assert errors['uniform404Unit']=='SRC015-U0011' and errors['envelopeUnit']=='SRC015-U0009' and errors['qualification']==auth['errorQualification']
assert gaps['openContractDetails']==auth['openContractDetails'] and len(gaps['openContractDetails'])==6 and gaps['status']=='OPEN_OWNER_CONTRACT_REQUIRED'
assert auth['status']=='SOURCE_ONLY_PENDING_VALIDATION'
for j in [overlay,errors,gaps,validation]:assert j['stageAcceptance']=='NOT_GRANTED'
assert validation['semanticFactsAdded']==validation['wholeUnitsAccepted']==0 and validation['uniqueFieldDefinitions']==33 and validation['actionDefinitions']==4 and validation['totalSourceContextIdentities']==468 and validation['allLiteralDefinitionsAndExpandedRecordsChecked'] is True
current=js(u0/'preparation-037/CURRENT-JOURNEYS.json')['records'];baseline=js(u0/'preparation-034/role-repair/JOURNEYS.json')['records'];assert len(current)==16 and current[:12]==baseline and len({j['actor'] for j in current})==12 and sum(len(j['inventoryJoins']) for j in current)==49
assert digest(u0/'preparation-034/role-repair/JOURNEYS.json')=='012e504d09653d106c07aafe5bf4521951fad420501df5c90515622c081ac50d'
matrix=js(u0/'preparation-033/ROLE-MATRIX.json');roles=['OWN','ADM','FIN','AGM','RSK','SUP','RPT','RO'];assert matrix['roleColumns']==roles and len(matrix['rows'])==64;lines=read(snap/matrix['source']['path']).splitlines();assert digest(snap/matrix['source']['path'])==matrix['source']['sha256'];section='';parsed=[]
for n,line in enumerate(lines,1):
 if re.match(r'^#{2,3} ',line):section=line
 if line.startswith('|'):
  cells=[v.strip() for v in line[1:-1].split('|')]
  if section.startswith(('## 4.','## 12.')) and len(cells)==9 and cells[0] not in ['Family / strings','Permission'] and not re.fullmatch('[-: ]+',cells[0]):parsed.append((n,section,cells))
assert len(parsed)==64 and sum(sec.startswith('## 4.') for _,sec,_ in parsed)==57
for i,(row,(n,section,cells)) in enumerate(zip(matrix['rows'],parsed),1):
 assert row['id']==f'UIRM-033-{i:03d}' and row['section']==section and row['familyRaw']==cells[0] and row['cellsRaw']==dict(zip(roles,cells[1:]))
 assert row['source']['line']==n and row['source']['rawLine']==lines[n-1]==ctx[row['source']['unitId']]['text'] and row['implementation']=='OPEN' and row['journeyCoverage']=='OPEN_NOT_EXHAUSTIVE'
run=prep/'validation-20260909T211115Z';result=js(run/'RESULT.json');mapping=js(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==48 and result['exitCode']==0 and result['inputsUnchanged'] is True and result['status']=='PASS_SOURCE_IDENTITIES_ONLY' and digest(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and identity['sourceValidation']==result
assert len({r['path'] for r in mapping})==48 and len({r['archivePath'] for r in mapping})==48
for r in mapping:assert digest(run/r['archivePath'])==digest(snap/r['path'])==r['sha256'] and (run/r['archivePath']).stat().st_size==(snap/r['path']).stat().st_size==r['bytes']
assert len(result['outputs'])==5
for r in result['outputs']:assert digest(run/'outputs'/r['path'])==digest(prep/r['path'])==r['sha256']
for n in ['stdout','stderr']:assert digest(run/result[n])==result[n+'Sha256']
assert not (run/'stderr.log').read_bytes() and js(run/'stdout.log')=={'screens':4,'fields':57,'actions':4,'errors':3,'sourceContexts':468,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}
initial=js(prep/'DRAFT-CONTINUITY.json');prefixes=js(prep/'RECORD-PREFIXES.json');assert len(initial['records'])==len(prefixes)==10 and digest(prep/'PLAN.md')==initial['planSha256'];appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes();assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256'] and sha(data[:f['beforeBytes']])==i['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'B039' in append and '040' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base039Bytes':len(old),'initialEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values()) and identity['B040']=='PENDING'
for number,count in [('039',762)]:
 d=js(prep/f'B{number}-DISPOSITION.json');assert d['verifiedFiles']==count
 for k in ['report','manifest']:assert digest(snap/d[k+'Path'])==d[k+'Sha256']
 bm=js(snap/d['manifestPath']);assert len(bm['files'])==count
 for r in bm['files']:assert digest(own/r['path'])==r['sha256'] and (own/r['path']).stat().st_size==r['bytes']
 stdout=js(prep/f'b{number}-verification.stdout.log');assert stdout['verifiedFiles']==count and not (prep/f'b{number}-verification.stderr.log').read_bytes() and identity[f'B{number}']=='SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED' and d['stageAcceptance']=='NOT_GRANTED'
assert 'supersedes lead-pending knowledge' in read(prep/'LEAD-B039-DISPOSITION.md') and 'not yet received' in d['disposition']
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths;rep=js(u0/'preparation-029/CURRENT-REPRESENTATION.json');assert rep['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
assert len(table(u0/'U0.01/source-coverage.csv','unit_id'))==967
save('SOURCE-IDENTITY-REVIEW.json',{'newFullReads':52,'inheritedFullReads':416,'contexts':sourcechecks,'planningPrivacyRules':privacy,'rawMatrixRows':64,'rawMatrixCells':512,'scope':'Source and semantic review only; no effective grants or whole-unit acceptance'})
save('FIELD-ACTION-REVIEW.json',{'screens':counts,'fieldDefinitions':defs,'actionDefinitions':ads,'fields':fieldchecks,'actions':actionchecks,'errorGuidance':errors,'originalInventory':'172/941/329/124 preserved','sourceMeaning':'No new findings; distinct conjunctive SaaS reads/audit, production/history/exclusion completeness, onboarding vs activity, R creation vs C finality, commercial distinct bases/DEC027, null-zero-stale/NO_ACTIVITY, LOCAL and ownerlink boundaries retained','stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'sourceExtraction':'FIRST52_CAPTURED416_INHERITED_PASS','author':'ONE33_FIELD_DEFINITIONS4_ACTIONS_EXPANDED57FIELDS4ACTIONS3GUIDANCE;LITERALS_AND_EXPANSIONS_RECONSTRUCTED','builder':{'run':run.name,'inputs':48,'outputs':5,'exitCode':0,'noInputDrift':True,'start':result['start'],'end':result['end']},'softwareExecution':'NONE_SOURCE_ONLY','B039':'FIRST762ENTRY_VERIFICATION;LATER_LEAD_DISPOSITION_SEPARATE_MD'})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':840,'unchangedSoftwareIdentities':156,'softwareInputs':140,'artifacts':16,'softwareDelta':0,'unchangedPriorNonRecordFiles':len(unchanged),'screens':4,'fields':57,'actions':4,'literalFieldDefinitions':33,'catalogGuidanceRows':3,'localDetail':'LOCAL_METRIC_DETAIL_NULL_PERMISSION_REMAINS_QUALIFIED','currentRepresentativeJourneys':16,'preservedBaselineRecords':12,'actors':12,'inventoryJoins':49,'rawMatrixRows':64,'rawMatrixCells':512,'capturedSourceContexts':52,'inheritedSourceContexts':416,'totalUniqueSourceContexts':468,'sourceExtractor':'FIRST_PASS','author':'ONE_EXECUTION','builderInputs':48,'builderOutputs':5,'builderInputDrift':False,'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B039':'762sealedentriesverified;laterleadscopedacceptance separateMD supersedes initialpendingknowledge','semanticLedger':'828/147/208/61 unchanged OPEN;124legacyqueue inherited not resupplied;967/exact195/124 and SEM004attribution retained','softwareTests':'NONE_SOURCE_ONLY','runtimeResources':'NONE;4870UNTOUCHED_NOT_PROBED;S1ASCANS_SEPARATE','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
