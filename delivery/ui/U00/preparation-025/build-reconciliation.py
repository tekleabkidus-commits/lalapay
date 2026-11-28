"""Reconcile authored SaaS facts without altering previous queues or ledgers."""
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
for number,folder,names in [('004',U0/'semantic-004',['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']),('016',U0/'preparation-016',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('019',U0/'preparation-019',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('022',U0/'preparation-022',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]:
 for name in names:
  p=folder/name;assert sha(p)==sha(ROOT/f'supervision/requests/S2A/S2A-REQ-{number}/snapshot'/p.relative_to(ROOT));priorInputs.append(p)
 priorFacts+=json.loads((folder/'FACT-LEDGER.json').read_text())['facts']
assert len(priorFacts)==542
representation=json.loads((U0/'preparation-022/CURRENT-REPRESENTATION.json').read_text());previous=representation['units'];assert len(previous)==208
oldNamed={f['source']['unitId'] for f in priorFacts};assert len(oldNamed)==93
facts=runpy.run_path(str(OUT/'curated-facts.py'))['FACTS'];assert len(facts)==20 and sum(map(len,facts.values()))==94 and not oldNamed.intersection(facts)
config=json.loads((OUT/'CONTEXT-RANGES.json').read_text())
def source(uid):
 row=units[uid];doc=docs[row['doc_id']];p=PB/'reference/baseline-2.1.0'/doc['source_path'];assert sha(p)==doc['sha256']
 exact='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])]);assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
 return {'unitId':uid,'docId':row['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256']}
def selected(ranges):return [uid for uid,u in units.items() if any(a<=int(u['start_line'])<=b for a,b in ranges.get(u['doc_id'],[]))]
owners={'general':'frontend04/01/06/08/09/10, api03, security03 and SaaS route/DTO/permission owners','tenant':'domains06/11/30, api03, seeding/offboarding/approved recourse and retention owners','iframe':'api03, technical iframe origin/session/capability policy owners','method':'api03, platform method-catalog and tenant-adoption owners','provider':'domains19, qa08, api03/security03 per-action capability permission, certification and KMS-reference owners','reason':'domains11 including all addenda, api03, protected-template versus permitted tenant relabeling owners','identity':'backend08, api03/security03, SaaS identity/session/MFA/impersonation owners','health':'backend07, domains20, api03/security03, aggregate health/config/audit owners','emergency':'domains23, api03/security03, incident policy and independent approval owners','feature':'domains28, api03/security03, feature-boundary/effective-projection owners','business':'domains20, api03/security03/backend07, DEC-027 pricing/trusted commercial-source and qualification owners'}
ledger=[];allSources={}
for uid,items in facts.items():
 src=source(uid);assert uid in {r['unitId'] for r in previous} and src['docId']=='frontend/04';groups=config['unitGroups'][str(int(uid[-4:]))]
 context=list(dict.fromkeys(selected(config['common'])+[k for g in groups for k in selected(config['groups'][g])]))
 ctx=[source(k) for k in context if k!=uid];allSources.update({s['unitId']:s for s in [src]+ctx})
 for index,fact in enumerate(items,1):
  assert fact['anchor'] in src['text'],(uid,fact['anchor']);assert fact['facet'] and fact['requirement']
  ledger.append({'id':f'UISEM-025-{uid}-F{index:02d}',**fact,'source':src,'contextSources':ctx,'surface':'saas-admin','role':'Authorized SaaS realm operator with canonical action permission and any required audited cross-tenant capability; no authority derives from this inventory','pageRouteIsApiBinding':False,'contractOwner':'; '.join(owners[g] for g in groups),'implementationOwner':'S2A source preparation then assigned SaaS UI/engineering integration owners','interpretationStatus':'PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW','implementationStatus':'OPEN','implementationEvidence':[],'gap':'Named page/field/action, exact generated permissions/DTO/routes and secure evidence/session/capability/audit joins remain incomplete. Existing local examples do not close the source unit or required actual scenarios.','wholeUnitAcceptance':'NOT_CLAIMED'})
assert len(ledger)==94 and len({f['id'] for f in ledger})==94
combined=[]
for old in previous:
 new=[f['id'] for f in ledger if f['source']['unitId']==old['unitId']]
 combined.append({**old,'historical022Representation':old['currentRepresentation'],'new025FactIds':new,'currentRepresentation':'NAMED_FACT_ASPECTS_004_016_019_022_AND_OR_025' if old['unitId'] in oldNamed or new else 'NO_NAMED_FACTS_IN_004_016_019_022_OR_025','wholeUnitAcceptance':'NOT_CLAIMED'})
assert sum(bool(r['new025FactIds']) for r in combined)==20
save('FACT-LEDGER.json',{'schemaVersion':1,'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'94 individually authored facts across20 exact SaaS catalog and addendum units only','facts':ledger,'priorFacts':542,'stageAcceptance':'NOT_GRANTED'})
save('SOURCE-READS.json',{'records':list(allSources.values()),'purpose':'Exact source/context for bounded proposed interpretations; no whole-unit acceptance'})
save('CURRENT-REPRESENTATION.json',{**{k:v for k,v in representation.items() if k not in ['combined','units','meaning']},'historical022Combined':representation['combined'],'new025':{'facts':94,'units':20,'review':'PENDING_B'},'combined':{'facts':636,'units':208,'namedFactUnits':113,'unitsWithoutNamedFacts':95,'wholeUnitsAcceptedByThisRecord':0},'meaning':'Representation only, not complete coverage, implemented behavior or stage acceptance; historical pending labels retain their original checkpoint-time meaning. B022 is now separately scoped-reviewed and all implementation statuses remain OPEN. Unnamed structural units are not a missing-screen count.','units':combined})
save('NAVIGATION-DISCREPANCY.json',{'originalUnionCount':967,'readingOnlyCount':195,'readingOnlyIds':sorted(reading-candidate),'sourceQueueSha256':sha(qp),'priorDiscrepancies':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in priorInputs if p.name=='NAVIGATION-DISCREPANCY.json'],'mutation':'NONE'})
selection=[{'unitId':uid,'inOriginal967Queue':uid in queue,'inOriginal208SurfaceInventory':True,'sectionId':units[uid]['section_id'],'primaryStage':units[uid]['primary_stage'],'candidateWorkPackages':units[uid]['candidate_work_packages'],'scope':'U0.01 complete source inventory including addenda only; later-stage implementation/acceptance not scheduled by this record'} for uid in facts]
assert sum(not r['inOriginal967Queue'] for r in selection)==3
save('SUPPLEMENTAL-SURFACE-SELECTION.json',{'selectedUnits':20,'outsideOriginal967':3,'insideOriginal967':17,'units':selection,'authority':'supervision/PARALLEL-WORKSTREAMS.md authorizes complete screen/dialog/role/journey inventory including every source addendum; original208surface units contain all20.','qualification':'Original967/195 remains unchanged. Three newly named supplemental units are not the total omitted queue obligations. No source/register/candidate allocation or later-stage acceptance changes.'})
inputs=[up,dp,qp,rp,*priorInputs,OUT/'curated-facts.py',OUT/'CONTEXT-RANGES.json',OUT/'REVIEW-LEDGER.md',Path(__file__).resolve()]+sorted({ROOT/s['path'] for s in allSources.values()})
save('VALIDATION.json',{'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY','facts':94,'newUnits':20,'priorFactsPreserved':542,'sourceContextUnits':len(allSources),'originalQueuePreserved':967,'readingOnlyDiscrepancyPreserved':195,'inputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in inputs],'limitations':['No software execution or independent semantic acceptance','No prior source/register/queue/fact status changed','No endpoint binding or whole-unit/stage acceptance']})
print(json.dumps({'facts':94,'newUnits':20,'combinedFacts':636,'combinedNamedUnits':113,'unitsWithoutNamedFacts':95,'contextUnits':len(allSources),'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}))
