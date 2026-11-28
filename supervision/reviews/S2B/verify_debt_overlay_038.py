from pathlib import Path
from datetime import datetime,timezone
import ast,csv,hashlib,json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-038';snap=out/'snapshot';prior=own/'review-037/snapshot';prep=snap/'delivery/ui/U00/preparation-038';u0=prep.parent;pb=snap/'implementation-playbook-1.0.1'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(read(p))
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def table(p,k):return {r[k]:r for r in csv.DictReader(p.open(encoding='utf-8-sig'))}
def canon(v):return sha(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
assert digest(out/'SNAPSHOT-MANIFEST.json')=='38e8851353db7a6dabba673b5d65096e67b629c3b483011ef708ff64f6b142e7'
manifest=js(out/'SNAPSHOT-MANIFEST.json');assert len(manifest['files'])==645;paths=set();software=[];unchanged=[]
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
assert len(contexts)==81 and len({c['unitId'] for c in contexts})==81 and len(source['inherited'])==2
assert {c['unitId'] for c in contexts}=={u['unit_id'] for u in units.values() if u['doc_id'] in ['frontend/08','frontend/09']}|{f'SRC015-U{i:04d}' for i in list(range(1,13))+[17,20,28,32,38,39,48]}
assert {d:sum(c['docId']==d for c in contexts) for d in ['frontend/08','frontend/09','api/09']}=={'frontend/08':36,'frontend/09':26,'api/09':19}
for r in source['inherited']:
 assert digest(snap/r['path'])==digest(prior/r['path'])==r['sha256'];v=js(snap/r['path'])['records'];assert len(v)==r['contexts'];inherited+=v
assert len(inherited)==222 and len({c['unitId'] for c in contexts+inherited})==303
ctx={c['unitId']:c for c in contexts+inherited};sourcechecks=[]
for c in contexts+inherited:
 u=units[c['unitId']];d=docs[u['doc_id']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['docId']==u['doc_id'] and digest(p)==d['sha256']==c.get('fileSha256',c.get('sourceSha256'))
 assert c['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path'] and (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line'])) and text==u['text']==c['text'] and sha(text.encode())==u['text_sha256']==c['textSha256']
 sourcechecks.append({'unitId':c['unitId'],'docId':c['docId'],'fileSha256':digest(p),'textSha256':c['textSha256'],'status':'EXACT_FULL_REGISTERED_CONTEXT','readScope':'FULL038_READ' if c in contexts else 'INHERITED_FULL037_OR033_READ_CURRENT_IDENTITY_REJOIN'})
privacy=source['planningPrivacyRules'];assert digest(snap/privacy['path'])==digest(prior/privacy['path'])==privacy['sha256'] and [r['line'] for r in privacy['lines']]==[65,67]
for r in privacy['lines']:assert read(snap/privacy['path']).splitlines()[r['line']-1]==r['text']
inputs=js(prep/'SOURCE-INPUTS.json');assert len(inputs['files'])==14 and inputs['semanticFactsAdded']==inputs['wholeUnitsAccepted']==0
for r in inputs['files']:assert digest(snap/r['path'])==r['sha256']
assert js(prep/'source.stdout.log')=={'newExactContexts':81,'inheritedDebt':91,'inheritedAuthority':131,'status':'PASS_EXACT_SOURCE_IDENTITIES_ONLY'} and not (prep/'source.stderr.log').read_bytes()
assert js(prep/'author.stdout.log')=={'authoredFields':46,'authoredActions':19,'errorGuidance':7,'screens':6,'status':'AUTHORED_SOURCE_OVERLAY_PENDING_VALIDATION'} and not (prep/'author.stderr.log').read_bytes()
inventories=[js(u0/f'U0.01/{n}.json') for n in ['inventory-agent-backoffice','inventory-admin-checkout']];screens={s['id']:s for j in inventories for s in j['screens']}
assert len(screens)==172 and sum(len(s['fields']) for s in screens.values())==941 and sum(len(s['actions']) for s in screens.values())==329 and sum(len(j['gaps']) for j in inventories)==124
assert inventories[0]['roleJourneys']==[] and 'roleJourneys' not in inventories[1]
selected=[screens[f'UIINV-BO-{i:03d}'] for i in range(51,57)];originalfields={(s['id'],f['name']):f for s in selected for f in s['fields']};originalactions={(s['id'],a['bindingKey']):a for s in selected for a in s['actions']};assert len(originalfields)==46 and len(originalactions)==19
auth=js(prep/'AUTHORED-OVERLAY.json');overlay=js(prep/'FIELD-ACTION-OVERLAY.json');errors=js(prep/'ERROR-GUIDANCE.json');gaps=js(prep/'CONTRACT-GAPS.json');validation=js(prep/'VALIDATION.json')
assert digest(snap/overlay['inventoryPath'])==overlay['inventorySha256']==validation['originalInventorySha256']=='ea4ede17d1ea01ea06c4851c06d3abcec060990bcd7f9222e5fcb1c4a84b478a'
assert len(auth['fields'])==len(overlay['fields'])==46 and len(auth['actions'])==len(overlay['actions'])==19
assert {(r['screenId'],r['inventoryFieldName']) for r in auth['fields']}==set(originalfields) and {(r['screenId'],r['bindingKey']) for r in auth['actions']}==set(originalactions)
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in selected];assert overlay['screens']==gaps['coveredIdentityScope']==counts
# Static argument evaluation only. No author or builder code is executed.
tree=ast.parse(read(prep/'author-overlay.py'));bindings={};fieldcalls=[];actioncalls=[]
def literal(n):
 if isinstance(n,ast.Name):return bindings[n.id]
 if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Add):return literal(n.left)+literal(n.right)
 return ast.literal_eval(n)
for n in tree.body:
 if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ['u','same','errors']:bindings[n.targets[0].id]=literal(n.value)
 if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name):
  if n.value.func.id=='field':fieldcalls.append([literal(a) for a in n.value.args])
  elif n.value.func.id=='action':actioncalls.append([literal(a) for a in n.value.args])
assert len(fieldcalls)==46 and len(actioncalls)==19 and bindings['errors']==auth['errorGuidance']
fieldchecks=[];actionchecks=[];maptext=read(prep/'FIELD-ACTION-MAP.md')
for a,r,args in zip(auth['fields'],overlay['fields'],fieldcalls):
 expected=dict(zip(['screenId','inventoryFieldName','presentationMode','sourceProjectionConcept','sourceConstraint','sourceUnitIds'],[f'UIINV-BO-{args[0]:03d}',*args[1:]]));assert all(a[k]==v for k,v in expected.items()) and len(args)==6
 original=originalfields[(a['screenId'],a['inventoryFieldName'])];assert r=={**a,'originalInventoryField':original,'sharedSourceUnits':auth['sharedSourceUnits']}
 assert a['wireFieldTypeNullability']=='UNRATIFIED; source concept names do not define JSON properties' and a['sourceUnitIds'] and all(uid in ctx for uid in a['sourceUnitIds'])
 assert a['authority']=='Current tenant/resource/read scope; sensitive evidence requires separate Files permission' and a['privacy']=='Private command metadata is never product copy; permitted data is escaped text with no sensitive URL/title/history/log/telemetry/storage persistence and default print masking'
 assert '| '+a['inventoryFieldName'].replace('|','/')+' | '+a['presentationMode']+' | '+a['sourceConstraint'].replace('|','/')+' |' in maptext
 fieldchecks.append({'screenId':a['screenId'],'name':a['inventoryFieldName'],'sourceUnits':a['sourceUnitIds'],'originalObjectSha256':canon(original),'sourceMeaning':'PASS_SCOPED','dto':'UNRATIFIED'})
for a,r,args in zip(auth['actions'],overlay['actions'],actioncalls):
 expected=dict(zip(['screenId','bindingKey','sourceAuthority','sourcePreconditions','authoritativeOutcome','uncertainResponse','sourceUnitIds'],[f'UIINV-BO-{args[0]:03d}',*args[1:]]));assert all(a[k]==v for k,v in expected.items()) and len(args)==7
 original=originalactions[(a['screenId'],a['bindingKey'])];assert r=={**a,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':auth['sharedSourceUnits']}
 assert a['liveBinding']=='OPEN_OWNER_CONTRACT_REQUIRED; no route, permission or financial execution is generated' and a['sourceUnitIds'] and all(uid in ctx for uid in a['sourceUnitIds'])
 assert '| '+original['name']+' | '+a['sourceAuthority'].replace('|','/')+' | '+a['authoritativeOutcome'].replace('|','/')+' |' in maptext
 actionchecks.append({'screenId':a['screenId'],'bindingKey':a['bindingKey'],'sourceUnits':a['sourceUnitIds'],'originalObjectSha256':canon(original),'sourceRouteRaw':r['sourceRouteRaw'],'originalPermissionRaw':r['originalPermissionRaw'],'sourceMeaning':'PASS_SCOPED','liveBinding':'OPEN'})
assert len(auth['sharedSourceUnits'])==19 and all(uid in ctx for uid in auth['sharedSourceUnits']) and overlay['planningPrivacyRules']==privacy
private=[r for r in overlay['fields'] if r['presentationMode']=='PRIVATE_COMMAND_METADATA_NOT_RENDERED'];assert [(r['screenId'],r['inventoryFieldName']) for r in private]==[('UIINV-BO-052','sealed payload PRIVATE'),('UIINV-BO-056','current version')]
byaction={r['bindingKey']:r for r in overlay['actions']};assert byaction['open-debt-proposal']['sourceRouteRaw'] is None and byaction['open-debt-proposal']['sourceAuthority'].startswith('OPEN_AFFORDANCE_MAPPING:')
assert 'ratify' in byaction['debt-policy-read']['originalPermissionRaw'] and 'case policy metadata' in byaction['debt-policy-read']['sourceAuthority'] and 'no NEW dual approval' in byaction['recovery-dispute']['sourceAuthority']
assert overlay['sourceRequiredReceiptDetails']==auth['sourceRequiredReceiptDetails'] and auth['sourceRequiredReceiptDetails']['unit']=='SRC068-U0055' and len(auth['sourceRequiredReceiptDetails']['concepts'])==8
assert len(errors['records'])==7 and len(set(r['code'] for r in errors['records']))==7
for a,r in zip(auth['errorGuidance'],errors['records']):
 text=ctx[a['unit']]['text'];cells=[v.strip() for v in text.strip().strip('|').split('|')];assert cells[0]=='`'+a['code']+'`'
 assert r=={**a,'sourceRaw':text,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':auth['errorQualification']} and '`'+a['code']+'`' in ctx['SRC068-U0061']['text']
assert errors['uniform404Unit']=='SRC015-U0011' and errors['envelopeUnit']=='SRC015-U0009' and errors['qualification']==auth['errorQualification']
assert len(gaps['openContractDetails'])==6 and gaps['status']=='OPEN_OWNER_CONTRACT_REQUIRED'
for j in [auth,overlay,errors,gaps,validation]:assert j['stageAcceptance']=='NOT_GRANTED'
assert validation['semanticFactsAdded']==validation['wholeUnitsAccepted']==0 and validation['privateMetadataFields']==2 and validation['sourceRequiredReceiptConcepts']==8 and validation['totalSourceContextIdentities']==303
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
run=prep/'validation-20260909T203918Z';result=js(run/'RESULT.json');mapping=js(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==34 and result['exitCode']==0 and result['inputsUnchanged'] is True and result['status']=='PASS_SOURCE_IDENTITIES_ONLY' and digest(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and identity['sourceValidation']==result
assert len({r['path'] for r in mapping})==34 and len({r['archivePath'] for r in mapping})==34
for r in mapping:assert digest(run/r['archivePath'])==digest(snap/r['path'])==r['sha256'] and (run/r['archivePath']).stat().st_size==(snap/r['path']).stat().st_size==r['bytes']
assert len(result['outputs'])==5
for r in result['outputs']:assert digest(run/'outputs'/r['path'])==digest(prep/r['path'])==r['sha256']
for n in ['stdout','stderr']:assert digest(run/result[n])==result[n+'Sha256']
assert not (run/'stderr.log').read_bytes() and js(run/'stdout.log')=={'screens':6,'fields':46,'actions':19,'errors':7,'sourceContexts':303,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}
initial=js(prep/'DRAFT-CONTINUITY.json');prefixes=js(prep/'RECORD-PREFIXES.json');assert len(initial['records'])==len(prefixes)==10 and digest(prep/'PLAN.md')==initial['planSha256'];appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes();assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256'] and sha(data[:f['beforeBytes']])==i['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'B036' in append and 'B037' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base037Bytes':len(old),'initialEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values()) and identity['B037']=='PENDING_INDEPENDENT_SOURCE_REVIEW' and not (prep/'B037-DISPOSITION.json').exists()
d=js(prep/'B036-DISPOSITION.json');assert d['verifiedFiles']==1613
for k in ['report','manifest']:assert digest(snap/d[k+'Path'])==d[k+'Sha256']
bm=js(snap/d['manifestPath']);assert len(bm['files'])==1613
for r in bm['files']:assert digest(own/r['path'])==r['sha256'] and (own/r['path']).stat().st_size==r['bytes']
assert js(prep/'b036-verification.stdout.log')=={'verifiedFiles':1613,'disposition':d['disposition']} and not (prep/'b036-verification.stderr.log').read_bytes() and identity['B036']=='SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED' and d['stageAcceptance']=='NOT_GRANTED'
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths;rep=js(u0/'preparation-029/CURRENT-REPRESENTATION.json');assert rep['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
assert len(table(u0/'U0.01/source-coverage.csv','unit_id'))==967
save('SOURCE-IDENTITY-REVIEW.json',{'newFullReads':81,'inheritedFullReads':222,'contexts':sourcechecks,'planningPrivacyRules':privacy,'rawMatrixRows':64,'rawMatrixCells':512,'scope':'Source and semantic review only; no effective grants or whole-unit acceptance'})
save('FIELD-ACTION-REVIEW.json',{'screens':counts,'fields':fieldchecks,'actions':actionchecks,'errorGuidance':errors,'sourceRequiredReceiptDetails':auth['sourceRequiredReceiptDetails'],'originalInventory':'172/941/329/124 preserved','sourceMeaning':'No new findings; source-owned full amount/consent/dual/current-authority/refusal/retry/evaluation/receipt-dispute/private-metadata boundaries retained','stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'sourceExtraction':'FIRST81_NEW222_INHERITED_PASS','author':'ONE46_FIELD19_ACTION7_GUIDANCE_OUTPUT;ALL_ARGUMENTS_STATICALLY_RECONSTRUCTED','builder':{'run':run.name,'inputs':34,'outputs':5,'exitCode':0,'noInputDrift':True,'start':result['start'],'end':result['end']},'softwareExecution':'NONE_SOURCE_ONLY'})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':645,'unchangedSoftwareIdentities':156,'softwareInputs':140,'artifacts':16,'softwareDelta':0,'unchangedPriorNonRecordFiles':len(unchanged),'screens':6,'fields':46,'actions':19,'catalogGuidanceRows':7,'privateMetadataConcepts':2,'sourceRequiredAggregateReceiptDetails':8,'currentRepresentativeJourneys':16,'preservedBaselineRecords':12,'actors':12,'inventoryJoins':49,'rawMatrixRows':64,'rawMatrixCells':512,'newSourceContexts':81,'inheritedSourceContexts':222,'totalUniqueSourceContexts':303,'sourceExtractor':'FIRST_PASS','author':'ONE_EXECUTION','builderInputs':34,'builderOutputs':5,'builderInputDrift':False,'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B036':'1613sealedentriesverified; leadscopedacceptance carried','B037Pending':'Model knowledge historical;037sealed result delivered separately after038capture; next normal append carries verified final result','semanticLedger':'828/147/208/61 unchanged OPEN;124legacyqueue inherited not resupplied;967/exact195/124 and SEM004attribution retained','softwareTests':'NONE_SOURCE_ONLY','runtimeResources':'NONE;4870UNTOUCHED_NOT_PROBED','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
