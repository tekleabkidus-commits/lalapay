"""Validate additive backoffice catalog facts without changing frozen source or prior records."""
from pathlib import Path
import csv,hashlib,json,re,runpy,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1';U0=OUT.parent;OLD=U0/'semantic-004';SIXTEEN=U0/'preparation-016'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(name,data):(OUT/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
up=PB/'registers/SOURCE-UNITS.csv';dp=PB/'registers/SOURCE-DOCUMENTS.csv';qp=U0/'U0.01/source-coverage.csv';rp=PB/'ui/U00/SOURCE-READING-LIST.md'
units={r['unit_id']:r for r in rows(up)};docs={r['doc_id']:r for r in rows(dp)};queue={r['unit_id']:r for r in rows(qp)}
reading_sections=set(re.findall(r'SRC\d+-S\d+',rp.read_text(encoding='utf-8-sig')))
reading={uid for uid,u in units.items() if u['section_id'] in reading_sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))}
assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
for number,folder,names in [('004',OLD,['FACT-LEDGER.json','UNIT-RECONCILIATION-QUEUE.json','NAVIGATION-DISCREPANCY.json']),('016',SIXTEEN,['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]:
 for name in names:assert sha(folder/name)==sha(ROOT/f'supervision/requests/S2A/S2A-REQ-{number}/snapshot'/folder.relative_to(ROOT)/name)
prior=json.loads((OLD/'FACT-LEDGER.json').read_text())['facts'];extra=json.loads((SIXTEEN/'FACT-LEDGER.json').read_text())['facts'];assert len(prior)==192 and len(extra)==97
previous=json.loads((SIXTEEN/'CURRENT-REPRESENTATION.json').read_text())['units'];assert len(previous)==208
old_named={r['unitId'] for r in previous if r['historical004FactIds'] or r['new016FactIds']};assert len(old_named)==57
facts=runpy.run_path(str(OUT/'curated-facts.py'))['FACTS'];assert len(facts)==24 and not old_named.intersection(facts)
def source(uid):
 row=units[uid];doc=docs[row['doc_id']];p=PB/'reference/baseline-2.1.0'/doc['source_path'];assert sha(p)==doc['sha256']
 exact='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])]);assert exact==row['text'] and hashlib.sha256(exact.encode()).hexdigest()==row['text_sha256']
 return {'unitId':uid,'docId':row['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':exact,'textSha256':row['text_sha256']}
def select(doc,start,end):return [k for k,u in units.items() if u['doc_id']==doc and start<=int(u['start_line'])<=end]
common=['SRC072-U0004','SRC070-U0014','SRC070-U0015','SRC070-U0016','SRC072-U0042','SRC125-U0012']+select('security/03',26,39)+select('security/03',62,83)+select('api/05',13,24)
context={
'SRC072-U0013':['SRC045-U0033','SRC045-U0039','SRC045-U0048','SRC045-U0053','SRC045-U0054','SRC045-U0055','SRC045-U0057','SRC072-U0040','SRC011-U0016'],
'SRC072-U0015':['SRC048-U0073','SRC048-U0074']+select('api/05',34,34),
'SRC072-U0016':['SRC072-U0035','SRC072-U0036','SRC072-U0037','SRC072-U0038']+select('domains/10',160,180),
'SRC072-U0017':['SRC072-U0052','SRC072-U0053','SRC072-U0054','SRC011-U0015','SRC011-U0046','SRC011-U0062'],
'SRC072-U0019':select('api/05',31,31),
'SRC072-U0021':select('domains/11',31,46)+select('domains/11',69,80)+select('domains/11',152,164),
'SRC072-U0024':['SRC072-U0048','SRC072-U0049','SRC011-U0066'],
'SRC072-U0027':select('security/03',64,75),
'SRC072-U0028':['SRC067-U0047'],
'SRC072-U0029':['SRC072-U0048','SRC072-U0049'],
'SRC072-U0030':['SRC067-U0021','SRC067-U0030','SRC067-U0031','SRC067-U0069','SRC067-U0073','SRC067-U0074']+select('domains/29',73,75)+select('api/05',43,43),
'SRC072-U0031':select('api/05',46,46),
'SRC072-U0032':['SRC061-U0023']+select('api/05',40,40)
}
owners={4:'security/03, frontend/01/06/08 and server Policy owners',9:'frontend/06/08, api/05 and staff-scope projection owners',12:'api/05 dashboard/health projection owners',13:'api/05, domains/07–08, security/03 and Files/dual-control owners',14:'api/05 and domains/09 structural/report projection owners',15:'api/05, domains/10–11, security/03 and staff exception owners',16:'domains/10 section8, api/05 dual-control and Files/evidence owners',17:'domains/06/30, api/05 and lifecycle/recovery owners',18:'domains/02–05, api/05 and lifecycle/agent-detail owners',19:'domains/05–06, api/05, security/03 and configured dual-control owners',20:'domains/04, api/05 and payment-account approval/ceiling owners',21:'domains/11, api/05, security/03 and protected catalog owners',22:'domains/12–14, api/05 and configuration/version owners',23:'domains/11/15, api/05 and fraud/security owners',24:'domains/20, api/02/03/05 and statement/Files owners',25:'api/05 and security/03 support timeline/privacy owners',26:'api/05 and security audit/export owners',27:'security/03/13, api/05 and org/dual-control owners',28:'domains/28, api/05 and feature catalog/boundary owners',29:'domains/26/20, api/05 and float-control statement/export owners',30:'domains/29, api/05, security/03/13 and funding/Files/dual-control owners',31:'domains/25, api/05 and provider-reversal/lifecycle owners',32:'domains/23, api/03/05 and emergency scope owners',33:'api/05 and tenant health projection owners'}
ledger=[]
for uid,items in facts.items():
 src=source(uid);assert uid in queue and src['docId']=='frontend/03';ctx=[source(k) for k in dict.fromkeys(common+context.get(uid,[])) if k!=uid]
 for index,fact in enumerate(items,1):
  assert fact['anchor'] in src['text'],(uid,fact['anchor']);assert fact['facet'] and fact['requirement']
  ledger.append({'id':f'UISEM-019-{uid}-F{index:02d}',**fact,'source':src,'contextSources':ctx,'surface':'backoffice','role':'Authorized tenant staff within effective grant boundary, deny-wins permissions and action-specific MFA/dual-control; no cross-realm or self-escalation authority','pageRouteIsApiBinding':False,'contractOwner':owners[int(uid[-4:])],'implementationOwner':'S2A source preparation, then assigned backoffice screen owner with engineering integration gates','interpretationStatus':'PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW','implementationStatus':'OPEN','implementationEvidence':[],'gap':'The named authenticated catalog screen, projection, permission-render matrix, query/action binding and applicable version/error/Files/dual-control integration remain incomplete. Existing local primitives and examples do not constitute this whole screen or source-unit acceptance.','wholeUnitAcceptance':'NOT_CLAIMED'})
assert len(ledger)==150 and len({f['id'] for f in ledger})==150
combined=[]
for old in previous:
 new=[f['id'] for f in ledger if f['source']['unitId']==old['unitId']]
 combined.append({**old,'historical016Representation':old['currentRepresentation'],'new019FactIds':new,'currentRepresentation':'NAMED_FACT_ASPECTS_004_016_AND_OR_019' if old['unitId'] in old_named or new else 'NO_NAMED_FACTS_IN_004_016_OR_019','wholeUnitAcceptance':'NOT_CLAIMED'})
named=sum(r['currentRepresentation']=='NAMED_FACT_ASPECTS_004_016_AND_OR_019' for r in combined);assert named==81
save('FACT-LEDGER.json',{'schemaVersion':1,'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'24 exact backoffice classification/shell/catalog units;150 individually authored facts only','facts':ledger,'prior192FactLedgerSha256':sha(OLD/'FACT-LEDGER.json'),'prior97FactLedgerSha256':sha(SIXTEEN/'FACT-LEDGER.json'),'stageAcceptance':'NOT_GRANTED'})
save('CURRENT-REPRESENTATION.json',{'historical004':{'units':208,'namedFactUnits':37,'unitsWithoutNamedFacts':171,'facts':192},'historical016':{'newUnits':20,'newFacts':97,'combinedNamedFactUnits':57,'unitsWithoutNamedFacts':151},'new019':{'units':24,'facts':150,'review':'PENDING_B'},'combined':{'units':208,'namedFactUnits':81,'unitsWithoutNamedFacts':127,'facts':439,'wholeUnitsAcceptedByThisRecord':0},'meaning':'Named-fact representation is not complete unit coverage, implementation or owner/stage acceptance. Prior004/016 ledgers and implementation statuses remain unchanged.','units':combined})
save('NAVIGATION-DISCREPANCY.json',{'originalUnionCount':len(queue),'readingOnlyCount':len(reading-candidate),'readingOnlyIds':sorted(reading-candidate),'sourceQueueSha256':sha(qp),'original004DiscrepancySha256':sha(OLD/'NAVIGATION-DISCREPANCY.json'),'prior016DiscrepancySha256':sha(SIXTEEN/'NAVIGATION-DISCREPANCY.json'),'mutation':'NONE'})
frozen17=ROOT/'supervision/requests/S2A/S2A-REQ-017';mp17=frozen17/'SNAPSHOT-MANIFEST.json';assert sha(mp17)=='bed17e3905fda9cad7ec8f2b3e9cd2647afb7d1efb2bb2e637b4742477ec71d3'
old_doc=frozen17/'snapshot/delivery/ui/U00/preparation-017/FIELD-CONTRACT.md';code=frozen17/'snapshot/frontend/apps/agent-portal/src/withdrawal-fixtures.ts'
assert 'NAME_MISMATCH and WRONG_PAYMENT_METHOD' in old_doc.read_text() or '`NAME_MISMATCH` and `WRONG_PAYMENT_METHOD`' in old_doc.read_text()
codes=['ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT','INVALID_ACCOUNT_NUMBER','ACCOUNT_NOT_FOUND'];assert "const protectedCancel=Object.freeze(['"+"','".join(codes)+"']);" in code.read_text()
code_sources=[source(k) for k,u in units.items() if u['doc_id']=='domains/11' and 73<=int(u['start_line'])<=77 and any('`'+code+'`' in u['text'] for code in codes)];assert len(code_sources)==3
save('SOURCE-IDENTITY-ERRATUM.json',{'frozen017ManifestSha256':sha(mp17),'prosePath':old_doc.relative_to(ROOT).as_posix(),'proseSha256':sha(old_doc),'correctImplementationPath':code.relative_to(ROOT).as_posix(),'correctImplementationSha256':sha(code),'correctCodes':codes,'exactSourceRows':code_sources,'correction':'delivery/ui/U00/preparation-018/PROTECTED-REASON-ERRATUM.md','softwareDelta':[],'B017Disposition':'F02_P3_CONFIRMED;018_RETEST_PENDING'})
inputs=[up,dp,qp,rp,OLD/'FACT-LEDGER.json',OLD/'UNIT-RECONCILIATION-QUEUE.json',OLD/'NAVIGATION-DISCREPANCY.json',SIXTEEN/'FACT-LEDGER.json',SIXTEEN/'CURRENT-REPRESENTATION.json',SIXTEEN/'NAVIGATION-DISCREPANCY.json',OUT/'curated-facts.py',OUT/'PROTECTED-REASON-ERRATUM.md',OUT/'REVIEW-LEDGER.md',U0/'preparation-018/PROTECTED-REASON-ERRATUM.md',U0/'preparation-018/B017-DISPOSITION.json',Path(__file__).resolve(),mp17,old_doc,code]
inputs+=list({ROOT/f['source']['path'] for f in ledger}|{ROOT/r['path'] for f in ledger for r in f['contextSources']})
save('VALIDATION.json',{'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY','facts':150,'newUnits':24,'priorFactsPreserved':289,'originalQueuePreserved':967,'readingOnlyDiscrepancyPreserved':195,'inputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in inputs],'limitations':['No software test or independent source-owner review implied','No frozen source/register/queue/prior fact ledger changed','No authenticated screen,endpoint,permission,whole-unit or stage acceptance']})
print(json.dumps({'facts':150,'newUnits':24,'combinedNamedUnits':81,'unitsWithoutNamedFacts':127,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}))
