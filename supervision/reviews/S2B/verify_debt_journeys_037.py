from pathlib import Path
from datetime import datetime,timezone
import ast,csv,hashlib,json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;out=own/'review-037';snap=out/'snapshot';prior=own/'review-036/snapshot';prep=snap/'delivery/ui/U00/preparation-037';u0=prep.parent;pb=snap/'implementation-playbook-1.0.1'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def read(p):return p.read_text(encoding='utf-8')
def js(p):return json.loads(read(p))
def save(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def canon(j):return sha(json.dumps(j,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
def table(p,k):return {r[k]:r for r in csv.DictReader(p.open(encoding='utf-8-sig'))}
assert digest(out/'SNAPSHOT-MANIFEST.json')=='f218c46f64d10dca7772624b556052c25592c9ab9815e9c5a691e64c1ca7264f'
manifest=js(out/'SNAPSHOT-MANIFEST.json');assert len(manifest['files'])==566;paths=set();software=[];unchanged=[]
for r in manifest['files']:
 rel=Path(r['path']);assert not rel.is_absolute() and '..' not in rel.parts and r['path'] not in paths;paths.add(r['path']);p=snap/rel;assert digest(p)==r['sha256'] and p.stat().st_size==r['bytes']
 if r['path'].startswith('frontend/'):assert digest(prior/rel)==r['sha256'];software.append(r)
 elif (prior/rel).is_file() and not r['path'].endswith(('EXECUTION.md','SESSION-HANDOFF.md')):assert (prior/rel).read_bytes()==p.read_bytes(),r['path'];unchanged.append(r['path'])
assert len(software)==156 and sum('dist' in Path(r['path']).parts for r in software)==16
identity=js(prep/'CHECKPOINT-IDENTITY.json');assert (identity['softwareIdentitiesUnchanged'],identity['frontendInputs'],identity['builtArtifacts'],identity['softwareDelta'])==(156,140,16,0)
assert not (out/'frontend').exists() and not (out/'independent-commands').exists()
docs=table(pb/'registers/SOURCE-DOCUMENTS.csv','doc_id');units=table(pb/'registers/SOURCE-UNITS.csv','unit_id');contexts=js(prep/'SOURCE-READS.json')['records'];authority=js(prep/'INHERITED-AUTHORITY.json');inherited=authority['records'];oldctx=js(u0/'preparation-033/SOURCE-READS.json')['contexts']
assert len(contexts)==91 and len(inherited)==131 and len({c['unitId'] for c in contexts})==91
assert {c['unitId'] for c in contexts if c['docId']=='domains/30'}=={u['unit_id'] for u in units.values() if u['doc_id']=='domains/30'} and sum(c['docId']=='domains/30' for c in contexts)==62
assert inherited==[c for c in oldctx if c['unitId'].startswith('SRC135-')] and digest(snap/authority['sourcePath'])==authority['sourceSha256']
assert {c['unitId'] for c in inherited}=={u['unit_id'] for u in units.values() if u['doc_id']=='security/13'}
ctx={c['unitId']:c for c in contexts+inherited};sourcechecks=[]
for c in contexts+inherited:
 u=units[c['unitId']];d=docs[u['doc_id']];p=snap/c['path'];text='\n'.join(read(p).splitlines()[c['startLine']-1:c['endLine']]);assert c['docId']==u['doc_id'] and digest(p)==d['sha256']==c.get('fileSha256',c.get('sourceSha256'))
 assert c['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path'] and (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line'])) and text==u['text']==c['text'] and sha(text.encode())==u['text_sha256']==c['textSha256']
 sourcechecks.append({'unitId':c['unitId'],'docId':c['docId'],'fileSha256':digest(p),'textSha256':c['textSha256'],'status':'EXACT_FULL_REGISTERED_CONTEXT','readScope':'INHERITED_FULL033_READ_CURRENT_IDENTITY_REJOIN' if c in inherited else 'FULL037_READ'})
inputs=js(prep/'SOURCE-INPUTS.json');assert len(inputs['files'])==9 and inputs['semanticFactsAdded']==inputs['wholeUnitsAccepted']==0
for r in inputs['files']:assert digest(snap/r['path'])==r['sha256']
oldscript=(prep/'read-sources-attempt01.py').read_bytes();newscript=(prep/'read-sources.py').read_bytes();assert oldscript.count(b"pd['records']")==1 and oldscript.replace(b"pd['records']",b"pd['contexts']")==newscript
assert oldscript.count(b'\r\n')==newscript.count(b'\r\n')==0 and oldscript.count(b'\n')==newscript.count(b'\n')==22
assert not (prep/'source.stdout.log').read_bytes() and "KeyError: 'records'" in read(prep/'source.stderr.log') and not (prep/'source-attempt02.stderr.log').read_bytes()
assert js(prep/'source-attempt02.stdout.log')=={'newExactContexts':91,'inheritedSecurity13':131,'fullDomains30':62,'status':'PASS_EXACT_TEXT_AND_HASHES_ONLY'}
tree=ast.parse(read(prep/'read-sources-attempt01.py'));assert next(n.lineno for n in ast.walk(tree) if isinstance(n,ast.Subscript) and isinstance(n.value,ast.Name) and n.value.id=='pd')<min(n.lineno for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='save')
matrix=js(u0/'preparation-033/ROLE-MATRIX.json');roles=['OWN','ADM','FIN','AGM','RSK','SUP','RPT','RO'];assert matrix['roleColumns']==roles and len(matrix['rows'])==64
lines=read(snap/matrix['source']['path']).splitlines();assert digest(snap/matrix['source']['path'])==matrix['source']['sha256'];section='';parsed=[]
for n,line in enumerate(lines,1):
 if re.match(r'^#{2,3} ',line):section=line
 if line.startswith('|'):
  cells=[v.strip() for v in line[1:-1].split('|')]
  if section.startswith(('## 4.','## 12.')) and len(cells)==9 and cells[0] not in ['Family / strings','Permission'] and not re.fullmatch('[-: ]+',cells[0]):parsed.append((n,section,cells))
assert len(parsed)==64 and sum(sec.startswith('## 4.') for _,sec,_ in parsed)==57
cellchecks=[]
for i,(row,(n,section,cells)) in enumerate(zip(matrix['rows'],parsed),1):
 assert row['id']==f'UIRM-033-{i:03d}' and row['section']==section and row['familyRaw']==cells[0] and row['cellsRaw']==dict(zip(roles,cells[1:]))
 source=row['source'];assert source['line']==n and source['rawLine']==lines[n-1]==ctx[source['unitId']]['text'] and source['sourceSha256']==matrix['source']['sha256'] and row['implementation']=='OPEN' and row['journeyCoverage']=='OPEN_NOT_EXHAUSTIVE'
 for actor,raw in row['cellsRaw'].items():cellchecks.append({'row':row['id'],'actor':actor,'raw':raw,'meaning':'NOT_EFFECTIVE_PERMISSION'})
assert len(cellchecks)==512
inventories=[js(u0/f'U0.01/{n}.json') for n in ['inventory-agent-backoffice','inventory-admin-checkout']];screens={s['id']:s for j in inventories for s in j['screens']};assert len(screens)==172 and sum(len(s['fields']) for s in screens.values())==941 and sum(len(s['actions']) for s in screens.values())==329 and sum(len(j['gaps']) for j in inventories)==124
assert inventories[0]['roleJourneys']==[] and 'roleJourneys' not in inventories[1]
baselinefile=u0/'preparation-034/role-repair/JOURNEYS.json';assert digest(baselinefile)=='012e504d09653d106c07aafe5bf4521951fad420501df5c90515622c081ac50d';baseline=js(baselinefile)['records'];authored=js(prep/'AUTHORED-SUPPLEMENT.json')['records'];supplement=js(prep/'JOURNEY-SUPPLEMENT.json')['records'];current=js(prep/'CURRENT-JOURNEYS.json')['records'];validation=js(prep/'VALIDATION.json')
assert len(baseline)==12 and len(authored)==len(supplement)==4 and len(current)==16 and current[:12]==baseline and current[12:]==supplement and len({j['id'] for j in current})==16 and len({j['actor'] for j in current})==12
assert [j['actor'] for j in authored]==['OWN','FIN','RSK','RPT']
for r,h in zip(baseline,validation['unchangedBaselineRecords']):assert h=={'id':r['id'],'canonicalRecordSha256':canon(r),'unchanged':True}
assert validation['originalBaselinePath']==baselinefile.relative_to(snap).as_posix() and validation['originalBaselineSha256']==digest(baselinefile)
author_tree=ast.parse(read(prep/'author-supplement.py'));calls=[n.value for n in author_tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='add'];assert len(calls)==4
keys=['actor','title','inventoryIds','sourceUnitIds','matrixFamilyNeedles','steps','refusal','ambiguousResult','finality','remainingJourneyBranches'];journeychecks=[]
for a,j,call in zip(authored,supplement,calls):
 assert len(call.args)==10 and dict(zip(keys,[ast.literal_eval(x) for x in call.args]))=={k:a[k] for k in keys} and all(j[k]==v for k,v in a.items())
 assert a['id']==f"UIJ-037-{a['actor']}-01" and a['coverage']=='REPRESENTATIVE_ADDITION_NOT_EXHAUSTIVE' and a['implementation']=='OPEN' and a['integration']==a['enablement']=='NOT_GRANTED' and a['routeAndDtoBinding']=='SOURCE_CONCEPTS_ONLY_OWNER_CONTRACT_REQUIRED'
 assert a['verification']=='SOURCE_ONLY_PENDING_VALIDATION' and j['sourceJoinVerification']=='PASS_EXACT_TEXT_AND_IDENTITIES_ONLY' and set(j['commonAuthoritySourceUnits'])=={c['unitId'] for c in inherited} and all(uid in ctx for uid in j['sourceUnitIds'])
 assert [r['id'] for r in j['inventoryJoins']]==j['inventoryIds'] and [r['needle'] for r in j['matrixJoins']]==j['matrixFamilyNeedles'] and len(j['remainingJourneyBranches'])==2
 for row in j['inventoryJoins']:assert row['id'].startswith('UIINV-BO-') and row['title']==screens[row['id']]['title'] and row['surface']==screens[row['id']]['surface']=='backoffice'
 for row in j['matrixJoins']:
  matches=[r for r in matrix['rows'] if r['familyRaw']=='`'+row['needle']+'`'];assert len(matches)==1;r=matches[0];assert row['matrixRowId']==r['id'] and row['roleCellRaw']==r['cellsRaw'][j['actor']] in ['✓','D'] and row['sourceUnitId']==r['source']['unitId']
 journeychecks.append({'id':j['id'],'actor':j['actor'],'inventoryIds':j['inventoryIds'],'sourceUnits':j['sourceUnitIds'],'rawRows':[r['matrixRowId'] for r in j['matrixJoins']],'meaningReview':'PASS_SCOPED','wholeRole':'OPEN'})
assert js(prep/'author.stdout.log')=={'authoredJourneys':4,'actors':['OWN','FIN','RSK','RPT'],'status':'AUTHORED_PENDING_VALIDATION'} and not (prep/'author.stderr.log').read_bytes()
gapbase=js(u0/'preparation-033/COVERAGE-GAPS.json');coverage=js(prep/'COVERAGE-DELTA.json');assert digest(snap/coverage['baselineGapPath'])==coverage['baselineGapSha256'] and len(coverage['roleCoverage'])==8
for c in coverage['roleCoverage']:
 actor=c['actor'];old=next(r for r in gapbase['roleCoverage'] if r['actor']==actor);allrows={r['id'] for r in matrix['rows'] if r['cellsRaw'][actor]!='—'};relevant=[j for j in current if j['actor']==actor];now={r['matrixRowId'] for j in relevant for r in j['matrixJoins']};before=set(old['mentionedMatrixRows'])
 assert c['journeyIds']==[j['id'] for j in relevant] and c['previousMentionedRows']==sorted(before) and c['mentionedRows']==sorted(now) and c['newlyMentionedRows']==sorted(now-before) and c['otherNonAbsentRawCellRows']==sorted(allrows-now) and c['currentOtherRowCount']==len(allrows-now) and c['previousOtherRowCount']==len(old['allOtherNonAbsentRawCellRows'])
assert {c['actor']:c['currentOtherRowCount'] for c in coverage['roleCoverage']}=={'OWN':61,'ADM':23,'FIN':25,'AGM':27,'RSK':35,'SUP':20,'RPT':18,'RO':8} and sum(len(c['newlyMentionedRows']) for c in coverage['roleCoverage'])==8
assert len({r['matrixRowId'] for j in supplement for r in j['matrixJoins']})==5 and sum(len(j['inventoryJoins']) for j in supplement)==10 and sum(len(j['inventoryJoins']) for j in current)==49
assert validation['semanticFactsAdded']==validation['wholeRolesCovered']==validation['wholeUnitsAccepted']==0 and validation['stageAcceptance']=='NOT_GRANTED'
for j in [js(prep/n) for n in ['CURRENT-JOURNEYS.json','JOURNEY-SUPPLEMENT.json','COVERAGE-DELTA.json']]:assert j['stageAcceptance']=='NOT_GRANTED'
run=prep/'validation-20260909T202219Z';result=js(run/'RESULT.json');mapping=js(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==36 and result['exitCode']==0 and result['inputsUnchanged'] is True and result['status']=='PASS_SOURCE_IDENTITIES_ONLY' and digest(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256']
for r in mapping:assert digest(run/r['archivePath'])==digest(snap/r['path'])==r['sha256'] and (run/r['archivePath']).stat().st_size==r['bytes']
assert len(result['outputs'])==5
for r in result['outputs']:assert digest(run/'outputs'/r['path'])==digest(prep/r['path'])==r['sha256']
for n in ['stdout','stderr']:assert digest(run/result[n])==result[n+'Sha256']
assert not (run/'stderr.log').read_bytes()
for n in ['PROMPT.md','README.md']:
 p=Path('implementation-playbook-1.0.1/ui/U00/U0.01')/n;assert digest(snap/p)==digest(prior/p)
initial=js(prep/'DRAFT-CONTINUITY.json');prefixes=js(prep/'RECORD-PREFIXES.json');assert len(initial['records'])==len(prefixes)==10 and digest(prep/'PLAN.md')==initial['planSha256'];appends={};recordchecks=[]
for i in initial['records']:
 p=i['path'];f=prefixes[p];data=(snap/p).read_bytes();old=(prior/p).read_bytes();assert data.startswith(old) and len(old)==i['beforeBytes'] and sha(old)==i['beforeSha256'] and sha(data[:f['beforeBytes']])==i['sha256']==f['beforeSha256']
 append=data[f['beforeBytes']:].decode('utf-8');assert read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n') in append and 'B036' in append and '037' in append
 scope=Path(p).parent.as_posix().split('/ui/U00')[1];appends.setdefault(scope,[]).append(append);recordchecks.append({'path':p,'base036Bytes':len(old),'initialEndBytes':f['beforeBytes'],'allPrefixes':'PASS'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values()) and identity['B036']=='PENDING_INDEPENDENT_REVIEW' and not (prep/'B036-DISPOSITION.json').exists()
d=js(prep/'B035-DISPOSITION.json');assert d['verifiedFiles']==1455
for k in ['report','manifest']:assert digest(snap/d[k+'Path'])==d[k+'Sha256']
bm=js(snap/d['manifestPath']);assert len(bm['files'])==1455
for r in bm['files']:assert digest(own/r['path'])==r['sha256']
assert js(prep/'LEAD-B035-DISPOSITION.json')['stageAcceptance']=='NOT_GRANTED' and identity['B035']=='SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED'
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths;rep=js(u0/'preparation-029/CURRENT-REPRESENTATION.json');assert rep['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
assert len(table(u0/'U0.01/source-coverage.csv','unit_id'))==967
save('SOURCE-IDENTITY-REVIEW.json',{'newFullReads':91,'inheritedFullSecurity13Reads':131,'contexts':sourcechecks,'rawCells':cellchecks,'scope':'Source and semantic review only; no effective grants or whole-unit acceptance'})
save('JOURNEY-REVIEW.json',{'journeys':journeychecks,'preservedBaseline':validation['unchangedBaselineRecords'],'coverage':coverage['roleCoverage'],'sourceMeaning':'No new findings; source-owned policy/dual/full amount/refusal/race/retry/receipt-dispute/read boundaries retained','stageAcceptance':'NOT_GRANTED'})
save('PRODUCER-HISTORY-REVIEW.json',{'sourceAttempt01':'FAILED_INHERITED_KEY_RECORDS_BEFORE_OUTPUTS','sourceAttempt02':'PASS91_NEW131_INHERITED','repair':'ONE_LITERAL_pd[records]_TO_pd[contexts];22LFretained','author':'ONE_FOUR_RECORD_OUTPUT','builder':{'run':run.name,'inputs':36,'outputs':5,'exitCode':0,'noInputDrift':True,'end':result['end']},'softwareExecution':'NONE_SOURCE_ONLY'})
save('RECORD-CONTINUITY-REVIEW.json',recordchecks)
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','newFindings':[],'snapshotFiles':566,'unchangedSoftwareIdentities':156,'softwareInputs':140,'artifacts':16,'softwareDelta':0,'unchangedPriorNonRecordFiles':len(unchanged),'newJourneys':4,'currentRepresentativeJourneys':16,'preservedBaselineRecords':12,'actors':12,'inventoryJoins':49,'newInventoryJoins':10,'newActorRawRowMentions':8,'distinctNewRawRows':5,'rawMatrixRows':64,'rawMatrixCells':512,'newSourceContexts':91,'inheritedSecurity13Contexts':131,'sourceExtractor':'attempt01 keyerror beforeoutputs; one literal lookup correction02PASS','builderInputs':36,'builderOutputs':5,'builderInputDrift':False,'records':'TEN_EXACT_PREFIXES_FIVE_EQUAL_FINAL_APPEND_PAIRS','B035':'1455sealedentriesverified; leadscopedacceptance carried separately from historicalpending','B036Pending':'Model knowledge historical;036seal predated037capture but reached A after capture; next normal038append carries final verified036','semanticLedger':'828/147/208/61 unchanged OPEN;124legacyqueue inherited not resupplied;967/exact195/124 and SEM004attribution retained','softwareTests':'NONE_SOURCE_ONLY','runtimeResources':'NONE;4870UNTOUCHED_NOT_PROBED','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
