from pathlib import Path
from datetime import datetime,timezone
import ast,csv,hashlib,json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-043';snap=out/'snapshot';prior=own/'review-042/snapshot';prep=snap/'delivery/ui/U00/preparation-043';u0=prep.parent;pb=snap/'implementation-playbook-1.0.1'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(p.read_bytes())
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def table(p,k):return {r[k]:r for r in csv.DictReader(p.open(encoding='utf-8-sig'))}
def canon(v):return sha(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
assert digest(out/'SNAPSHOT-MANIFEST.json')=='3e85afd08acf8ec6ff9265bd3c090fe7b7e9e41d6c816d8344c16daf1c0d2b07'
manifest=js(out/'SNAPSHOT-MANIFEST.json');assert len(manifest['files'])==2365;paths=set();software=[];unchanged=[]
for r in manifest['files']:
 rel=Path(r['path']);assert not rel.is_absolute() and '..' not in rel.parts and r['path'] not in paths;paths.add(r['path']);p=snap/rel;assert digest(p)==r['sha256'] and p.stat().st_size==r['bytes']
 if r['path'].startswith('frontend/'):assert digest(prior/rel)==r['sha256'];software.append(r)
 elif (prior/rel).is_file() and not r['path'].endswith(('EXECUTION.md','SESSION-HANDOFF.md')):assert (prior/rel).read_bytes()==p.read_bytes(),r['path'];unchanged.append(r['path'])
assert len(software)==158 and sum('dist' in Path(r['path']).parts for r in software)==16
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert (identity['softwareIdentitiesUnchanged'],identity['frontendInputs'],identity['builtArtifacts'],identity['softwareDelta'])==(158,142,16,0)
assert not (out/'frontend').exists() and not (out/'independent-commands').exists()
docs=table(pb/'registers/SOURCE-DOCUMENTS.csv','doc_id');units=table(pb/'registers/SOURCE-UNITS.csv','unit_id');source=js(prep/'SOURCE-READS.json');contexts=source['records'];inherited=[]
selection={'domains/27':list(range(1,50)),'domains/10':[4,19,20,25,26,27,28,29,30,31,36,51,52,53,60,61,64,65,92,94,109,110,120],'domains/11':[33,34,35,38,80,84],'frontend/05':list(range(24,32)),'api/06':[18,20],'api/01':[13],'api/08':[4,7,9,10,15,22,24,25,27,35,50],'api/09':[22,29,56],'spec/agent_payment_platform_authoritative_v4_4_Final':list(range(937,947))}
expected={u['unit_id'] for u in units.values() if int(u['unit_id'].split('U')[-1]) in selection.get(u['doc_id'],[])};assert len(contexts)==113 and len(source['inherited'])==6 and {c['unitId'] for c in contexts}==expected
for r in source['inherited']:
 assert digest(snap/r['path'])==digest(prior/r['path'])==r['sha256'];v=js(snap/r['path'])['records'];assert len(v)==r['contexts'];inherited+=v
assert len(inherited)==519 and len({c['unitId'] for c in contexts+inherited})==632
ctx={c['unitId']:c for c in contexts+inherited};sourcechecks=[]
for c in contexts+inherited:
 u=units[c['unitId']];d=docs[u['doc_id']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['docId']==u['doc_id'] and digest(p)==d['sha256']==c.get('fileSha256',c.get('sourceSha256'))
 assert c['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path'] and (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line'])) and text==u['text']==c['text'] and sha(text.encode())==u['text_sha256']==c['textSha256']
 sourcechecks.append({'unitId':c['unitId'],'docId':c['docId'],'fileSha256':digest(p),'textSha256':c['textSha256'],'status':'EXACT_FULL_REGISTERED_CONTEXT','readScope':'FULL043_READ' if c in contexts else 'INHERITED_FULL_READ_CURRENT_IDENTITY_REJOIN'})
privacy=source['planningPrivacyRules'];assert digest(snap/privacy['path'])==digest(prior/privacy['path'])==privacy['sha256'] and [r['line'] for r in privacy['lines']]==[65,67]
for r in privacy['lines']:assert read(snap/privacy['path']).splitlines()[r['line']-1]==r['text']
inputs=js(prep/'SOURCE-INPUTS.json');assert len(inputs['files'])==38 and inputs['semanticFactsAdded']==inputs['wholeUnitsAccepted']==0
for r in inputs['files']:assert digest(snap/r['path'])==r['sha256']
assert js(prep/'source.stdout.log')=={'capturedContexts':113,'inheritedContexts':519,'uniqueContexts':632,'status':'PASS_EXACT_SOURCE_IDENTITIES_ONLY'} and not (prep/'source.stderr.log').read_bytes()
assert js(prep/'author.stdout.log')=={'fields':29,'actions':12,'errors':9,'authorityQualifications':5,'status':'AUTHORED_SOURCE_ONLY_NOT_VALIDATED'} and not (prep/'author.stderr.log').read_bytes()
inventories=[js(u0/f'U0.01/{n}.json') for n in ['inventory-agent-backoffice','inventory-admin-checkout']];screens={s['id']:s for j in inventories for s in j['screens']}
assert len(screens)==172 and sum(len(s['fields']) for s in screens.values())==941 and sum(len(s['actions']) for s in screens.values())==329 and sum(len(j['gaps']) for j in inventories)==124
assert inventories[0]['roleJourneys']==[] and 'roleJourneys' not in inventories[1]
selected=[screens['UIINV-CO-'+k] for k in [f'{i:03d}' for i in range(17,27)]];originalfields={(s['id'],f['name']):f for s in selected for f in s['fields']};originalactions={(s['id'],a['name']):a for s in selected for a in s['actions']};assert len(originalfields)==29 and len(originalactions)==12
auth=js(prep/'AUTHORED-OVERLAY.json');overlay=js(prep/'FIELD-ACTION-OVERLAY.json');errors=js(prep/'ERROR-GUIDANCE.json');gaps=js(prep/'CONTRACT-GAPS.json');validation=js(prep/'VALIDATION.json')
assert digest(snap/overlay['inventoryPath'])==overlay['inventorySha256']==validation['originalInventorySha256']=='753feb04cf572f233c256ae273556d5b634bfef2c367e6dd251f1c8d29596110'
assert len(auth['fields'])==len(overlay['fields'])==29 and len(auth['actions'])==len(overlay['actions'])==12
assert {(r['screenId'],r['inventoryFieldName']) for r in auth['fields']}==set(originalfields) and {(r['screenId'],r['inventoryActionName']) for r in auth['actions']}==set(originalactions)
counts=[{'screenId':s['id'],'title':s['title'],'fields':len(s['fields']),'actions':len(s['actions'])} for s in selected];assert overlay['screens']==gaps['coveredIdentityScope']==counts
tree=ast.parse(read(prep/'author-overlay.py'));calls=[n.value for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name)];fieldcalls=[c for c in calls if c.func.id=='field'];actioncalls=[c for c in calls if c.func.id=='action'];assert len(fieldcalls)==29 and len(actioncalls)==12
for name,key in [('errors','errorGuidance'),('qualifications','authorityQualifications')]:
 node=next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets));assert ast.literal_eval(node)==auth[key]
fieldchecks=[];actionchecks=[];maptext=read(prep/'FIELD-ACTION-MAP.md')
for a,r,call in zip(auth['fields'],overlay['fields'],fieldcalls):
 assert not call.keywords and len(call.args)==5 and dict(zip(['screenId','inventoryFieldName','presentationMode','sourceConstraint','sourceUnitIds'],[ast.literal_eval(x) for x in call.args]))==a
 original=originalfields[(a['screenId'],a['inventoryFieldName'])];assert r=={**a,'originalInventoryField':original,'sharedSourceUnits':auth['sharedSourceUnits']} and a['sourceUnitIds'] and all(uid in ctx for uid in a['sourceUnitIds'])
 assert '| '+a['inventoryFieldName']+' | '+a['presentationMode']+' | '+a['sourceConstraint'].replace('|','/')+' |' in maptext;fieldchecks.append({'screenId':a['screenId'],'name':a['inventoryFieldName'],'sourceUnits':a['sourceUnitIds'],'originalObjectSha256':canon(original),'sourceMeaning':'PASS_SCOPED','dto':'UNRATIFIED'})
for a,r,call in zip(auth['actions'],overlay['actions'],actioncalls):
 assert not call.keywords and len(call.args)==7 and dict(zip(['screenId','inventoryActionName','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty','sourceUnitIds'],[ast.literal_eval(x) for x in call.args]))==a
 original=originalactions[(a['screenId'],a['inventoryActionName'])];assert r=={**a,'originalInventoryAction':original,'sourceRouteRaw':original.get('route'),'originalPermissionRaw':original.get('permission'),'sharedSourceUnits':auth['sharedSourceUnits']} and a['sourceUnitIds'] and all(uid in ctx for uid in a['sourceUnitIds'])
 assert '| '+' | '.join(a[k].replace('|','/') for k in ['inventoryActionName','sourceAuthority','currentPreconditions','authoritativeOutcome','uncertainty'])+' |' in maptext;actionchecks.append({'screenId':a['screenId'],'name':a['inventoryActionName'],'sourceUnits':a['sourceUnitIds'],'originalObjectSha256':canon(original),'sourceRouteRaw':r['sourceRouteRaw'],'originalPermissionRaw':r['originalPermissionRaw'],'sourceMeaning':'PASS_SCOPED','liveBinding':'OPEN'})
qual=auth['authorityQualifications'];assert len(qual)==5 and qual==overlay['authorityQualifications']==gaps['authorityQualifications']
assert {r['id'] for r in qual}=={'DRAFT_REVIEW_VERSUS_STORED_DESTINATION','PLAYER_WINDOW_VERSUS_PROJECTED_PROCESSING','IMMUTABILITY_COPY_IS_NOT_UNCONDITIONAL_CANCELLATION','PENDING_IS_NOT_RETURNED_FUNDS','CAPS_THROTTLES_AND_DEFAULTS'}
for r in qual:assert all(u in ctx for u in r['sourceUnits']) and '- '+r['id']+': '+r['meaning']+' Source: '+', '.join(r['sourceUnits'])+'.' in maptext
assert auth['sharedSourceUnits']==['SRC015-U0009','SRC015-U0011'] and all(uid in ctx for uid in auth['sharedSourceUnits']) and overlay['planningPrivacyRules']==privacy
assert len(auth['sharedConstraints'])==2 and overlay['sharedConstraints']==auth['sharedConstraints']
local=[r for r in overlay['actions'] if isinstance(r['sourceRouteRaw'],str) and r['sourceRouteRaw'].startswith('LOCAL:')];assert len(local)==2 and all(r['originalPermissionRaw'] is None for r in local)
nullRoutes=[r for r in overlay['actions'] if r['sourceRouteRaw'] is None];assert {(r['screenId'],r['inventoryActionName']) for r in nullRoutes}=={('UIINV-CO-021','Retry new request'),('UIINV-CO-026','Start corrected new withdrawal')}
assert len(errors['records'])==9 and {r['code'] for r in errors['records']}=={'SESSION_INVALID','INVALID_STATE_TRANSITION','LIMIT_EXCEEDED','FEATURE_DISABLED','VALIDATION_FAILED','PROVIDER_UNAVAILABLE','PROCESSING_IN_PROGRESS','IDEMPOTENCY_PAYLOAD_MISMATCH','STALE_RESOURCE_VERSION'}
for a,r in zip(auth['errorGuidance'],errors['records']):
 text=ctx[a['unit']]['text'];cells=[v.strip() for v in text.strip().strip('|').split('|')];assert cells[0]=='`'+a['code']+'`';assert r=={**a,'sourceRaw':text,'httpStatusRaw':cells[1],'retryabilityRaw':cells[2],'qualification':auth['errorQualification']}
assert errors['uniform404Unit']=='SRC015-U0011' and errors['envelopeUnit']=='SRC015-U0009' and errors['qualification']==auth['errorQualification']
assert gaps['openContractDetails']==auth['openContractDetails'] and len(gaps['openContractDetails'])==6 and gaps['status']=='OPEN_OWNER_CONTRACT_REQUIRED' and auth['status']=='SOURCE_ONLY_PENDING_VALIDATION'
for j in [overlay,errors,gaps,validation]:assert j['stageAcceptance']=='NOT_GRANTED'
assert validation['semanticFactsAdded']==validation['wholeUnitsAccepted']==0 and validation['totalSourceContextIdentities']==632 and validation['allLiteralDefinitionsAndExpandedRecordsChecked'] is True and validation['localNullPermissionActions']==2 and validation['nullRouteNewRequestActions']==2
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
run=prep/'validation-20260910T150214Z';result=js(run/'RESULT.json');mapping=js(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==66 and result['exitCode']==0 and result['inputsUnchanged'] is True and result['status']=='PASS_SOURCE_IDENTITIES_ONLY' and digest(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and identity['sourceValidation']==result
assert len({r['path'] for r in mapping})==66 and len({r['archivePath'] for r in mapping})==66
for r in mapping:assert digest(run/r['archivePath'])==digest(snap/r['path'])==r['sha256'] and (run/r['archivePath']).stat().st_size==(snap/r['path']).stat().st_size==r['bytes']
assert len(result['outputs'])==5
for r in result['outputs']:assert digest(run/'outputs'/r['path'])==digest(prep/r['path'])==r['sha256']
for n in ['stdout','stderr']:assert digest(run/result[n])==result[n+'Sha256']
assert not (run/'stderr.log').read_bytes() and js(run/'stdout.log')=={'screens':10,'fields':29,'actions':12,'errors':9,'authorityQualifications':5,'sourceContexts':632,'outputs':5,'status':'PASS_SOURCE_IDENTITIES_AND_STRUCTURE_ONLY'}
initial=js(prep/'DRAFT-CONTINUITY.json');prefixes=js(prep/'RECORD-PREFIXES.json');assert len(initial['records'])==len(prefixes)==10 and digest(prep/'PLAN.md')==initial['planSha256'];appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes();assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256'] and sha(data[:f['beforeBytes']])==i['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'B041' in append and 'pending' in append.lower()
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base042Bytes':len(old),'initialEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values()) and identity['B042']==identity['B043']=='PENDING' and identity['B041']=='INTERIM_253_PASS_1_UNRESOLVED_TIMEOUT_PLUS_SEPARATE_1_PASS_SEAL_PENDING'
assert identity['createdAt']<js(own/'FINAL-EVIDENCE-VERIFICATION-UI041.json')['created_at_utc']
assert identity['createdAt']<js(own/'FINAL-EVIDENCE-VERIFICATION-SRC042.json')['created_at_utc']
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths;rep=js(u0/'preparation-029/CURRENT-REPRESENTATION.json');assert rep['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0};assert len(table(u0/'U0.01/source-coverage.csv','unit_id'))==967

source_tree=ast.parse(read(prep/'read-sources.py'));inherited_literal=next(ast.literal_eval(n.value) for n in source_tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='inheritedIds' for t in n.targets));assert len(inherited_literal)==519 and set(inherited_literal)=={c['unitId'] for c in inherited}
save('SOURCE-IDENTITY-REVIEW.json',{'newFullReads':113,'inheritedFullReads':519,'contexts':sourcechecks,'planningPrivacyRules':privacy,'rawMatrixRows':64,'rawMatrixCells':512,'scope':'Source and semantic review only; no effective grants or whole-unit acceptance'})
save('FIELD-ACTION-REVIEW.json',{'screens':counts,'fields':fieldchecks,'actions':actionchecks,'authorityQualifications':qual,'errorGuidance':errors,'originalInventory':'172/941/329/124 preserved','sourceMeaning':'No new findings; permitted pre-create review not stored unmask authority, immutable destination, proven hold before routing, strict player cancel boolean/window/versions, pending release not returned funds, protected causes, separate cap/throttle and idempotency guards, fresh new session/null routes, inherited042 trust retained','stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'sourceExtraction':'FIRST113_CAPTURED519_INHERITED_PASS','author':'ONE29FIELD12ACTION_CALLS9ERRORS5QUALIFICATIONS_LITERALS_AND_EXPANSIONS_RECONSTRUCTED','builder':{'run':run.name,'inputs':66,'outputs':5,'exitCode':0,'noInputDrift':True,'start':result['start'],'end':result['end']},'readHistory':'Producer two broad discovery truncations followed by full bounded reads. B combined author/source display truncated; remaining author rows read bounded, source113 contexts already fully read; producer script differences read against fully read042. No source/writer reruns.','softwareExecution':'NONE_SOURCE_ONLY','B041':'INTERIM_AT043_CAPTURE; sealed later, separate disposition required','B042':'PENDING_AT043_CAPTURE; sealed later'})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':2365,'unchangedSoftwareIdentities':158,'softwareInputs':142,'artifacts':16,'softwareDelta':0,'unchangedPriorNonRecordFiles':len(unchanged),'screens':10,'fields':29,'actions':12,'literalCalls':41,'catalogGuidanceRows':9,'authorityQualifications':5,'localNullPermissions':2,'nullRouteNewRequestActions':2,'currentRepresentativeJourneys':16,'preservedBaselineRecords':12,'actors':12,'inventoryJoins':49,'rawMatrixRows':64,'rawMatrixCells':512,'capturedSourceContexts':113,'inheritedSourceContexts':519,'totalUniqueSourceContexts':632,'sourceExtractor':'FIRST_PASS','author':'ONE_EXECUTION','builderInputs':66,'builderOutputs':5,'builderInputDrift':False,'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B041':'Interim253PASS1timeout/zero-selection/separate1PASS; later qualified seal preserved separately','B042':'Pending at043 capture, later seal separate','semanticLedger':'828/147/208/61 unchanged OPEN;124legacyqueue inherited not resupplied;967/exact195/124 and SEM004 attribution retained','softwareTests':'NONE_SOURCE_ONLY','runtimeResources':'NONE;4870UNTOUCHED_NOT_PROBED;S1ASCANS_SEPARATE','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
