"""Validate additive agent inventory facts without changing any original source/queue."""
from pathlib import Path
import csv,hashlib,json,re,runpy,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1';OLD=OUT.parent/'semantic-004'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(name,data):(OUT/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
up=PB/'registers/SOURCE-UNITS.csv';dp=PB/'registers/SOURCE-DOCUMENTS.csv';qp=OUT.parent/'U0.01/source-coverage.csv';rp=PB/'ui/U00/SOURCE-READING-LIST.md'
units={r['unit_id']:r for r in rows(up)};docs={r['doc_id']:r for r in rows(dp)};queue={r['unit_id']:r for r in rows(qp)}
reading_sections=set(re.findall(r'SRC\d+-S\d+',rp.read_text(encoding='utf-8-sig')))
reading={uid for uid,u in units.items() if u['section_id'] in reading_sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))}
assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
frozen=ROOT/'supervision/requests/S2A/S2A-REQ-004/snapshot/delivery/ui/U00/semantic-004'
for name in ['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']:assert sha(OLD/name)==sha(frozen/name)
prior=json.loads((OLD/'FACT-LEDGER.json').read_text())['facts'];assert len(prior)==192
prior_queue=json.loads((OLD/'UNIT-RECONCILIATION-QUEUE.json').read_text())['units'];assert len(prior_queue)==208
facts=runpy.run_path(str(OUT/'curated-facts.py'))['FACTS'];old_named={r['unitId'] for r in prior_queue if r['manualFactIds']};assert len(old_named)==37 and not old_named.intersection(facts)
def source(uid):
 row=units[uid];doc=docs[row['doc_id']];p=PB/'reference/baseline-2.1.0'/doc['source_path'];assert sha(p)==doc['sha256']
 exact='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])]);assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
 return {'unitId':uid,'docId':row['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256']}
context=[source(uid) for uid in ['SRC071-U0004','SRC125-U0043','SRC070-U0014','SRC070-U0015','SRC070-U0016']]
ledger=[]
owners={
 'SRC071-U0014':'backend/08 authentication and E2 authority owner',
 'SRC071-U0015':'api/04 dashboard/float and domains/05 projection owners',
 'SRC071-U0016':'api/04 own deposit list and domains/07 state owners',
 'SRC071-U0017':'api/04 deposit detail and domains/07–08 command owners',
 'SRC071-U0018':'api/04 own withdrawal list and domains/10 state owner',
 'SRC071-U0019':'api/04 withdrawal detail and domains/10–11 command/reason owners',
 'SRC071-U0020':'api/04, domains/09 and E2/MFA/Files owners',
 'SRC071-U0021':'api/04 and domains/09 own-history projection owner',
 'SRC071-U0022':'api/04 and domains/04 account/approval/version owner',
 'SRC071-U0023':'api/04, domains/05, api/02 section8 and domains/20 statements; E2 Files',
 'SRC071-U0024':'api/04 and domains/31 transfer/receipt viewer-projection owner',
 'SRC071-U0025':'api/04 and domains/14 KPI/ranking projection owner',
 'SRC071-U0026':'api/04 and domains/14 tenant visibility owner',
 'SRC071-U0027':'api/04 and domains/13 presence owner',
 'SRC071-U0028':'api/04 and domains/16 Telegram linking owner',
 'SRC071-U0029':'api/04 and frontend/06 notification hierarchy owner',
 'SRC071-U0030':'api/04 and backend/08 profile/security/session owner',
 'SRC071-U0031':'api/04 tenant branding/support configuration owner',
 'SRC071-U0009':'frontend/06–08, api/04, backend/08 and lifecycle owners',
 'SRC071-U0011':'security/03 and backend AgentCapabilityGate/E2 owner'
}
for uid,items in facts.items():
 src=source(uid);assert uid in queue and src['docId']=='frontend/02'
 local_context=list(context)
 if uid=='SRC071-U0016':local_context.append(source(next(k for k,u in units.items() if u['doc_id']=='domains/07' and 'stops expiry entirely' in u['text'])))
 if uid=='SRC071-U0024':local_context.extend(source(k) for k in ['SRC071-U0065','SRC071-U0066','SRC071-U0067','SRC071-U0068'])
 if uid=='SRC071-U0023':local_context.append(source('SRC071-U0071'))
 for index,fact in enumerate(items,1):
  assert fact['anchor'] in src['text'],(uid,fact['anchor']);assert fact['facet'] and fact['requirement']
  ledger.append({'id':f'UISEM-016-{uid}-F{index:02d}',**fact,'source':src,'contextSources':local_context,'surface':'agent-portal','role':'Authorized agent capability from current lifecycle, assignment and explicit grants; no inferred child inheritance','pageRouteIsApiBinding':False,'contractOwner':owners[uid],'implementationOwner':'S2A U0 preparation, then assigned agent screen owner with owning engineering integration gates','interpretationStatus':'PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW','implementationStatus':'OPEN','implementationEvidence':[],'gap':'Current frontend supplies local component examples, not this authenticated inventory screen/route/data/action contract. Resolve the cited owner projection, permission/capability, query/command, version/error/event and applicable Files/approval details before live integration.','wholeUnitAcceptance':'NOT_CLAIMED'})
assert len({f['id'] for f in ledger})==len(ledger)
combined=[]
for old in prior_queue:
 new=[f['id'] for f in ledger if f['source']['unitId']==old['unitId']]
 combined.append({**old,'historical004Status':old['status'],'historical004FactIds':old['manualFactIds'],'new016FactIds':new,'currentRepresentation':'NAMED_FACT_ASPECTS_004_AND_OR_016' if old['manualFactIds'] or new else 'NO_NAMED_FACTS_IN_004_OR_016','wholeUnitAcceptance':'NOT_CLAIMED'})
named=sum(r['currentRepresentation']=='NAMED_FACT_ASPECTS_004_AND_OR_016' for r in combined)
assert len(facts)==20 and named==57
save('FACT-LEDGER.json',{'schemaVersion':1,'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'20 exact agent inventory/shell/gating source units; individually authored facts only','facts':ledger,'prior192FactLedgerSha256':sha(OLD/'FACT-LEDGER.json'),'stageAcceptance':'NOT_GRANTED'})
save('CURRENT-REPRESENTATION.json',{'historical004':{'units':208,'namedFactUnits':37,'unitsWithoutNamedFacts':171,'facts':192},'new016':{'units':len(facts),'facts':len(ledger),'review':'PENDING_B'},'combined':{'units':208,'namedFactUnits':named,'unitsWithoutNamedFacts':208-named,'facts':192+len(ledger),'wholeUnitsAcceptedByThisRecord':0},'meaning':'Named-fact representation is not complete unit coverage, implementation or owner/stage acceptance. Original004 ledgers and all implementation gaps remain unchanged.','units':combined})
save('NAVIGATION-DISCREPANCY.json',{'originalUnionCount':len(queue),'readingOnlyCount':len(reading-candidate),'readingOnlyIds':sorted(reading-candidate),'sourceQueueSha256':sha(qp),'original004DiscrepancySha256':sha(OLD/'NAVIGATION-DISCREPANCY.json'),'mutation':'NONE'})
inputs=[up,dp,qp,rp,OLD/'FACT-LEDGER.json',OLD/'UNIT-RECONCILIATION-QUEUE.json',OLD/'NAVIGATION-DISCREPANCY.json',OUT/'curated-facts.py',Path(__file__).resolve()]
inputs+=list({ROOT/f['source']['path'] for f in ledger}|{ROOT/r['path'] for f in ledger for r in f['contextSources']})
save('VALIDATION.json',{'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY','facts':len(ledger),'newUnits':len(facts),'priorFactsPreserved':192,'originalQueuePreserved':967,'readingOnlyDiscrepancyPreserved':195,'inputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in inputs],'limitations':['No software test or source-owner review implied','No original source/register/queue/fact ledger changed','No authenticated screen,endpoint,permission,whole-unit or stage acceptance']})
print(json.dumps({'facts':len(ledger),'newUnits':len(facts),'combinedNamedUnits':named,'unitsWithoutNamedFacts':208-named,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}))
