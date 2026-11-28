"""Reconcile authored agent/staff facts without altering previous queues or ledgers."""
from pathlib import Path
import csv,datetime,hashlib,json,re,runpy
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(n,v):(OUT/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
up=PB/'registers/SOURCE-UNITS.csv';dp=PB/'registers/SOURCE-DOCUMENTS.csv';qp=U0/'U0.01/source-coverage.csv';rp=PB/'ui/U00/SOURCE-READING-LIST.md'
units={r['unit_id']:r for r in rows(up)};docs={r['doc_id']:r for r in rows(dp)};queue={r['unit_id']:r for r in rows(qp)}
sections=set(re.findall(r'SRC\d+-S\d+',rp.read_text(encoding='utf-8-sig')))
reading={uid for uid,u in units.items() if u['section_id'] in sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))}
assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
priorInputs=[];priorFacts=[]
for number,folder,names in [('004',U0/'semantic-004',['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']),('016',U0/'preparation-016',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('019',U0/'preparation-019',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('022',U0/'preparation-022',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('025',U0/'preparation-025',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('027',U0/'preparation-027',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('028',U0/'preparation-028',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]:
 for name in names:
  p=folder/name;assert sha(p)==sha(ROOT/f'supervision/requests/S2A/S2A-REQ-{number}/snapshot'/p.relative_to(ROOT));priorInputs.append(p)
 priorFacts+=json.loads((folder/'FACT-LEDGER.json').read_text())['facts']
assert len(priorFacts)==763
representation=json.loads((U0/'preparation-028/CURRENT-REPRESENTATION.json').read_text());previous=representation['units'];assert len(previous)==208
oldNamed={f['source']['unitId'] for f in priorFacts};assert len(oldNamed)==140
facts=runpy.run_path(str(OUT/'curated-facts.py'))['FACTS'];assert len(facts)==7 and sum(map(len,facts.values()))==65 and not oldNamed.intersection(facts)
config=json.loads((OUT/'CONTEXT-RANGES.json').read_text())
audit=json.loads((U0/'preparation-028/REMAINDER-AUDIT.json').read_text())
assert audit['facts']==689 and audit['namedUnits']==128 and len(audit['records'])==80
assert all(sha(ROOT/i['path'])==i['sha256'] for i in audit['inputs'])
assert audit['proposedCounts']=={'SOURCE_METADATA':4,'HEADING':47,'SUBSTANTIVE_PENDING':19,'SEPARATOR':4,'TABLE_HEADER_OR_SEPARATOR':4,'STRUCTURAL_LABEL':2}
assert set(facts)<={r['unitId'] for r in audit['records'] if r['proposedClassification']=='SUBSTANTIVE_PENDING'}
assert all(r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['implementationStatus']=='OPEN' and r['classificationReview']=='PENDING_B' for r in audit['records'])

def source(uid):
 row=units[uid];doc=docs[row['doc_id']];p=PB/'reference/baseline-2.1.0'/doc['source_path'];assert sha(p)==doc['sha256']
 exact='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])]);assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
 return {'unitId':uid,'docId':row['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256']}
def selected(ranges):return [uid for uid,u in units.items() if any(a<=int(u['start_line'])<=b for a,b in ranges.get(u['doc_id'],[]))]
owners={'transfer':'domains31 transfer policy/eligibility/preview/privacy/lifecycle/receipt/correction; api04/backend03 actual DTO/binding and frontend08 intent owners','limits':'domains24 per-limit consumption/release/admitted historical window and api09 guard payload owners','statement':'domains20 publication/revision/availability and api02 provider-lineage semantics; agent own-account API/permission/basis binding remains OPEN','general':'frontend02 source-required acceptance scenarios with actual Auth/Files/financial/runtime owners'}
ledger=[];allSources={}
for uid,items in facts.items():
 src=source(uid);assert uid in {r['unitId'] for r in previous} and src['docId'] in ['frontend/02','frontend/03'];groups=config['unitGroups'][uid]
 context=list(dict.fromkeys(selected(config['common'])+[k for g in groups for k in selected(config['groups'][g])]))
 ctx=[source(k) for k in context if k!=uid];allSources.update({s['unitId']:s for s in [src]+ctx})
 for index,fact in enumerate(items,1):
  assert fact['anchor'] in src['text'],(uid,fact['anchor']);assert fact['facet'] and fact['requirement']
  ledger.append({'id':f'UISEM-029-{uid}-F{index:02d}',**fact,'source':src,'contextSources':ctx,'surface':'agent-portal' if src['docId']=='frontend/02' else 'tenant-backoffice','role':'Authenticated agent with current assignment/lifecycle/allowance and feature guards' if src['docId']=='frontend/02' else 'Authenticated tenant staff within current canonical permissions and tenant scope','pageRouteIsApiBinding':False,'contractOwner':'; '.join(owners[g] for g in groups),'implementationOwner':'S2A source preparation then assigned agent/backoffice UI/engineering integration owners','interpretationStatus':'PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW','implementationStatus':'OPEN','implementationEvidence':[],'gap':'Named page/field/action, exact generated permissions/DTO/routes and secure evidence/session/capability/audit joins remain incomplete. Existing local examples do not close the source unit or required actual scenarios.','wholeUnitAcceptance':'NOT_CLAIMED'})
assert len(ledger)==65 and len({f['id'] for f in ledger})==65
combined=[]
for old in previous:
 new=[f['id'] for f in ledger if f['source']['unitId']==old['unitId']]
 combined.append({**old,'historical028Representation':old['currentRepresentation'],'new029FactIds':new,'currentRepresentation':'NAMED_FACT_ASPECTS_004_016_019_022_025_027_028_AND_OR_029' if old['unitId'] in oldNamed or new else 'NO_NAMED_FACTS_IN_004_016_019_022_025_027_028_OR_029','wholeUnitAcceptance':'NOT_CLAIMED'})
assert sum(bool(r['new029FactIds']) for r in combined)==7
save('FACT-LEDGER.json',{'schemaVersion':1,'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'65 individually authored facts across7 remaining substantive agent addendum units only','facts':ledger,'priorFacts':763,'stageAcceptance':'NOT_GRANTED'})
save('SOURCE-READS.json',{'records':list(allSources.values()),'purpose':'Exact source/context for bounded proposed interpretations; no whole-unit acceptance'})
save('CURRENT-REPRESENTATION.json',{**{k:v for k,v in representation.items() if k not in ['combined','units','meaning']},'historical028Combined':representation['combined'],'new029':{'facts':65,'units':7,'review':'PENDING_B'},'combined':{'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0},'meaning':'Representation only, not complete coverage, implemented behavior or stage acceptance; historical pending labels retain their original checkpoint-time meaning. B022 and any later scoped review dispositions remain separately recorded and all implementation statuses remain OPEN. Unnamed structural units are not a missing-screen count.','units':combined})
save('NAVIGATION-DISCREPANCY.json',{'originalUnionCount':967,'readingOnlyCount':195,'readingOnlyIds':sorted(reading-candidate),'sourceQueueSha256':sha(qp),'priorDiscrepancies':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in priorInputs if p.name=='NAVIGATION-DISCREPANCY.json'],'mutation':'NONE'})
selection=[{'unitId':uid,'inOriginal967Queue':uid in queue,'inOriginal208SurfaceInventory':True,'sectionId':units[uid]['section_id'],'primaryStage':units[uid]['primary_stage'],'candidateWorkPackages':units[uid]['candidate_work_packages'],'scope':'U0.01 complete source inventory including addenda only; later-stage implementation/acceptance not scheduled by this record'} for uid in facts]
assert sum(not r['inOriginal967Queue'] for r in selection)==7
save('SUPPLEMENTAL-SURFACE-SELECTION.json',{'selectedUnits':7,'outsideOriginal967':7,'insideOriginal967':0,'units':selection,'authority':'supervision/PARALLEL-WORKSTREAMS.md authorizes complete screen/dialog/role/journey inventory including every source addendum; original208surface units contain all7.','qualification':'Original967/195 remains unchanged. All seven selected units lie outside967 but inside208; this selection does not establish the full set of other omitted obligations. No source/register/candidate allocation or later-stage acceptance changes.'})
inputs=[up,dp,qp,rp,*priorInputs,OUT/'curated-facts.py',OUT/'CONTEXT-RANGES.json',OUT/'REVIEW-LEDGER.md',U0/'preparation-028/REMAINDER-AUDIT.json',U0/'preparation-028/audit-remainder.py',Path(__file__).resolve()]+sorted({ROOT/s['path'] for s in allSources.values()})
save('VALIDATION.json',{'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY','facts':65,'newUnits':7,'priorFactsPreserved':763,'sourceContextUnits':len(allSources),'originalQueuePreserved':967,'readingOnlyDiscrepancyPreserved':195,'inputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in inputs],'limitations':['No software execution or independent semantic acceptance','No prior source/register/queue/fact status changed','No endpoint binding or whole-unit/stage acceptance']})
print(json.dumps({'facts':65,'newUnits':7,'combinedFacts':828,'combinedNamedUnits':147,'unitsWithoutNamedFacts':61,'contextUnits':len(allSources),'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}))
