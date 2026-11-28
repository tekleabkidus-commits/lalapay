"""Reconcile authored addenda facts; never mutate previous queues or ledgers."""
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
priorInputs=[];priorLedgers=[]
for number,folder,names in [('004',U0/'semantic-004',['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']),('016',U0/'preparation-016',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('019',U0/'preparation-019',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]:
 for name in names:
  p=folder/name;assert sha(p)==sha(ROOT/f'supervision/requests/S2A/S2A-REQ-{number}/snapshot'/p.relative_to(ROOT));priorInputs.append(p)
 priorLedgers+=json.loads((folder/'FACT-LEDGER.json').read_text())['facts']
assert len(priorLedgers)==439
previous=json.loads((U0/'preparation-019/CURRENT-REPRESENTATION.json').read_text())['units'];assert len(previous)==208
oldNamed={f['source']['unitId'] for f in priorLedgers};assert len(oldNamed)==81
facts=runpy.run_path(str(OUT/'curated-facts.py'))['FACTS'];assert len(facts)==12 and sum(map(len,facts.values()))==103 and not oldNamed.intersection(facts)
config=json.loads((OUT/'CONTEXT-RANGES.json').read_text())
def source(uid):
 row=units[uid];doc=docs[row['doc_id']];p=PB/'reference/baseline-2.1.0'/doc['source_path'];assert sha(p)==doc['sha256']
 exact='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])]);assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
 return {'unitId':uid,'docId':row['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256']}
def selected(ranges):return [uid for uid,u in units.items() if any(a<=int(u['start_line'])<=b for a,b in ranges.get(u['doc_id'],[]))]
owners={'cross':'frontend01/03/10, security03/13, staff route/permission and domain scenario owners','statement':'domains20, api02/05, security03, report publication/Files and historical-window owners','limit':'domains24, api05, settings-history/cap and resolution owners','debt':'domains30/06, api05, security03/13, loss-policy authority and Files/dual-control owners','transfer':'domains31/23, api05, security03/13, hierarchy/float-policy/dual-control owners'}
ledger=[];allSources={}
for uid,items in facts.items():
 src=source(uid);assert uid in {r['unitId'] for r in previous} and src['docId']=='frontend/03';groups=config['unitGroups'][str(int(uid[-4:]))]
 context=list(dict.fromkeys(selected(config['common'])+[k for g in groups for k in selected(config['groups'][g])]))
 ctx=[source(k) for k in context if k!=uid];allSources.update({s['unitId']:s for s in [src]+ctx})
 for index,fact in enumerate(items,1):
  assert fact['anchor'] in src['text'],(uid,fact['anchor']);assert fact['facet'] and fact['requirement']
  ledger.append({'id':f'UISEM-022-{uid}-F{index:02d}',**fact,'source':src,'contextSources':ctx,'surface':'backoffice','role':'Authorized tenant staff under canonical permission, tenant boundary and action-specific MFA/approval; no authority derives from this catalog','pageRouteIsApiBinding':False,'contractOwner':'; '.join(owners[g] for g in groups),'implementationOwner':'S2A source preparation then assigned backoffice UI/engineering integration owners','interpretationStatus':'PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW','implementationStatus':'OPEN','implementationEvidence':[],'gap':'Named screen/state/action/report and generated permission/owner projections, exact evidence/approval/revision/idempotency joins and required real scenarios remain incomplete. Existing local examples do not close the whole unit.','wholeUnitAcceptance':'NOT_CLAIMED'})
assert len(ledger)==103 and len({f['id'] for f in ledger})==103
combined=[]
for old in previous:
 new=[f['id'] for f in ledger if f['source']['unitId']==old['unitId']]
 combined.append({**old,'historical019Representation':old['currentRepresentation'],'new022FactIds':new,'currentRepresentation':'NAMED_FACT_ASPECTS_004_016_019_AND_OR_022' if old['unitId'] in oldNamed or new else 'NO_NAMED_FACTS_IN_004_016_019_OR_022','wholeUnitAcceptance':'NOT_CLAIMED'})
assert sum(bool(r['new022FactIds']) for r in combined)==12
save('FACT-LEDGER.json',{'schemaVersion':1,'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'103 individually authored facts across12 exact backoffice cross-cutting and addendum units only','facts':ledger,'priorFacts':439,'stageAcceptance':'NOT_GRANTED'})
save('SOURCE-READS.json',{'records':list(allSources.values()),'purpose':'Exact source/context for bounded proposed interpretations; no whole-unit acceptance'})
save('CURRENT-REPRESENTATION.json',{'historical004':{'facts':192,'namedFactUnits':37,'unitsWithoutNamedFacts':171},'historical016':{'facts':97,'newUnits':20,'combinedNamedFactUnits':57,'unitsWithoutNamedFacts':151},'historical019':{'facts':150,'newUnits':24,'combinedNamedFactUnits':81,'unitsWithoutNamedFacts':127},'new022':{'facts':103,'units':12,'review':'PENDING_B'},'combined':{'facts':542,'units':208,'namedFactUnits':93,'unitsWithoutNamedFacts':115,'wholeUnitsAcceptedByThisRecord':0},'meaning':'Representation only, not complete coverage, implemented behavior or stage acceptance; all historical ledgers/statuses preserved.','units':combined})
save('NAVIGATION-DISCREPANCY.json',{'originalUnionCount':967,'readingOnlyCount':195,'readingOnlyIds':sorted(reading-candidate),'sourceQueueSha256':sha(qp),'priorDiscrepancies':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in priorInputs if p.name=='NAVIGATION-DISCREPANCY.json'],'mutation':'NONE'})
selection=[{'unitId':uid,'inOriginal967Queue':uid in queue,'inOriginal208SurfaceInventory':True,'sectionId':units[uid]['section_id'],'primaryStage':units[uid]['primary_stage'],'candidateWorkPackages':units[uid]['candidate_work_packages'],'scope':'U0.01 source inventory including all addenda only; later-stage implementation/acceptance not scheduled by this record'} for uid in facts]
assert sum(not r['inOriginal967Queue'] for r in selection)==10
save('SUPPLEMENTAL-SURFACE-SELECTION.json',{'selectedUnits':12,'outsideOriginal967':10,'insideOriginal967':2,'units':selection,'authority':'supervision/PARALLEL-WORKSTREAMS.md authorizes complete screen/dialog/role/journey inventory including every source addendum; original208 surface units already include all12.','qualification':'208surface inventory and967reading/candidate union are distinct sets. Original967/195 discrepancy is unchanged; ten named supplemental units are not a claim of the complete set omitted from that queue. No live register/candidate allocation or later-stage acceptance changes.'})
inputs=[up,dp,qp,rp,*priorInputs,OUT/'curated-facts.py',OUT/'CONTEXT-RANGES.json',OUT/'REVIEW-LEDGER.md',Path(__file__).resolve()]+sorted({ROOT/s['path'] for s in allSources.values()})
save('VALIDATION.json',{'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY','facts':103,'newUnits':12,'priorFactsPreserved':439,'sourceContextUnits':len(allSources),'originalQueuePreserved':967,'readingOnlyDiscrepancyPreserved':195,'inputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in inputs],'limitations':['No software execution or independent semantic acceptance','No prior source/register/queue/fact status changed','No endpoint binding or whole-unit/stage acceptance']})
print(json.dumps({'facts':103,'newUnits':12,'combinedFacts':542,'combinedNamedUnits':93,'unitsWithoutNamedFacts':115,'contextUnits':len(allSources),'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}))
