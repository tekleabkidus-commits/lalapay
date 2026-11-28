"""Join four authored paths to exact source identities and preserve corrected baseline records."""
from pathlib import Path
import ast,copy,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def canonical(d):return hashlib.sha256(json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def save(n,d):(OUT/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (OUT/'CURRENT-JOURNEYS.json').exists()
original=U0/'preparation-034/role-repair/JOURNEYS.json';assert sha(original)=='012e504d09653d106c07aafe5bf4521951fad420501df5c90515622c081ac50d';old=read(original)['records'];assert len(old)==12
player=next(r for r in old if r['actor']=='PLAYER');assert 'accepted submission stops payment-window expiry' in player['steps'][3].lower()
authored=read(OUT/'AUTHORED-SUPPLEMENT.json')['records'];assert len(authored)==4 and [r['actor'] for r in authored]==['OWN','FIN','RSK','RPT'] and len({r['id'] for r in old+authored})==16
calls=[n for n in ast.parse((OUT/'author-supplement.py').read_text(encoding='utf-8')).body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='add'];assert len(calls)==4
argkeys=['actor','title','inventoryIds','sourceUnitIds','matrixFamilyNeedles','steps','refusal','ambiguousResult','finality','remainingJourneyBranches']
for call,r in zip(calls,authored):
 assert len(call.value.args)==len(argkeys) and all(ast.literal_eval(arg)==r[key] for arg,key in zip(call.value.args,argkeys))
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
newreads=read(OUT/'SOURCE-READS.json')['records'];authority=read(OUT/'INHERITED-AUTHORITY.json');assert len(newreads)==91 and len(authority['records'])==131
prior=read(U0/'preparation-033/SOURCE-READS.json')['contexts'];assert sha(ROOT/authority['sourcePath'])==authority['sourceSha256']
contexts={r['unitId']:r for r in prior+newreads+authority['records']}
for r in newreads+authority['records']:
 u=units[r['unitId']];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];txt='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert sha(p)==d['sha256'] and txt==r['text']==u['text'] and hashlib.sha256(txt.encode()).hexdigest()==r['textSha256']==u['text_sha256']
matrix=read(U0/'preparation-033/ROLE-MATRIX.json');rows=matrix['rows'];roles=matrix['roleColumns'];assert len(rows)==64 and len(roles)==8 and sum(len(r['cellsRaw']) for r in rows)==512
for r in rows:
 ctx=contexts[r['source']['unitId']];assert r['source']['rawLine']==ctx['text']
 cells=[c.strip() for c in ctx['text'].strip().strip('|').split('|')];assert cells[0]==r['familyRaw'] and dict(zip(roles,cells[1:]))==r['cellsRaw']
inventory=read(U0/'U0.01/inventory-agent-backoffice.json');screens={s['id']:s for s in inventory['screens']}
enriched=[]
for r in authored:
 q=copy.deepcopy(r);q['inventoryJoins']=[];q['matrixJoins']=[]
 for iid in r['inventoryIds']:
  s=screens[iid];assert iid.startswith('UIINV-BO-');q['inventoryJoins'].append({'id':iid,'title':s['title'],'surface':'backoffice','meaning':'Existing source-concept inventory; no generated DTO/route ratification'})
 for permission in r['matrixFamilyNeedles']:
  matching=[x for x in rows if x['familyRaw']==f'`{permission}`'];assert len(matching)==1
  row=matching[0];cell=row['cellsRaw'][r['actor']];assert cell in ['✓','D']
  q['matrixJoins'].append({'needle':permission,'matrixRowId':row['id'],'roleCellRaw':cell,'sourceUnitId':row['source']['unitId'],'meaning':'Exact raw extension-template cell, not an effective grant; all baseline qualifiers retained'})
 for uid in q['sourceUnitIds']:assert uid in contexts and uid in units
 q['sourceJoinVerification']='PASS_EXACT_TEXT_AND_IDENTITIES_ONLY';q['commonAuthoritySourceUnits']=[r['unitId'] for r in authority['records']]
 q['contractOwner']='api/05 backoffice, domains/30 and security/03 current authority; Files and each separate action retain their own gates'
 q['contractGap']='Exact generated field/type/nullability, all state/action/error/pagination and permission/Files/audit bindings remain OPEN. Source paths are not live implementations.'
 enriched.append(q)
current=copy.deepcopy(old)+enriched;assert current[:12]==old
baselineHashes=[{'id':r['id'],'canonicalRecordSha256':canonical(r),'unchanged':canonical(r)==canonical(current[i])} for i,r in enumerate(old)]
gapbase=read(U0/'preparation-033/COVERAGE-GAPS.json');coverage=[]
for previous in gapbase['roleCoverage']:
 if previous['actor'] not in roles:continue
 actor=previous['actor'];relevant=[j for j in current if j['actor']==actor];oldrows=set(previous['mentionedMatrixRows']);nowrows={m['matrixRowId'] for j in relevant for m in j['matrixJoins']}
 assert oldrows<=nowrows
 eligible={r['id'] for r in rows if r['cellsRaw'][actor]!='—'}
 coverage.append({'actor':actor,'journeyIds':[j['id'] for j in relevant],'previousMentionedRows':sorted(oldrows),'mentionedRows':sorted(nowrows),'newlyMentionedRows':sorted(nowrows-oldrows),'otherNonAbsentRawCellRows':sorted(eligible-nowrows),'previousOtherRowCount':len(previous['allOtherNonAbsentRawCellRows']),'currentOtherRowCount':len(eligible-nowrows),'meaning':'Row mentions only; counts are not effective permissions, missing screens or completed families. Every unrepresented field/action/status/refusal/uncertainty/return branch remains OPEN.'})
assert sum(len(r['newlyMentionedRows']) for r in coverage)==8 and len({m['matrixRowId'] for j in enriched for m in j['matrixJoins']})==5
assert {r['actor']:r['currentOtherRowCount'] for r in coverage}=={'OWN':61,'ADM':23,'FIN':25,'AGM':27,'RSK':35,'SUP':20,'RPT':18,'RO':8}
checks={'newJourneys':4,'currentJourneys':16,'actors':12,'newInventoryJoins':sum(len(j['inventoryJoins']) for j in enriched),'currentInventoryJoins':sum(len(j['inventoryJoins']) for j in current),'newActorRowMentions':8,'distinctNewMatrixRows':5,'newExactContexts':91,'inheritedSecurity13Contexts':131,'rawMatrixRows':64,'rawMatrixCells':512,'unchangedBaselineRecords':baselineHashes,'originalBaselinePath':original.relative_to(ROOT).as_posix(),'originalBaselineSha256':sha(original),'preservationMeaning':'Original corrected034 file retained byte-exact. Composite first12 records retain exact structural values and canonical JSON hashes, not a claim that the composite whole file has unchanged bytes. Initial plan byte-equivalent record shorthand is qualified by this explicit structural/canonical check.','semanticFactsAdded':0,'wholeRolesCovered':0,'wholeUnitsAccepted':0,'stageAcceptance':'NOT_GRANTED'}
assert checks['newInventoryJoins']==10 and checks['currentInventoryJoins']==49
save('JOURNEY-SUPPLEMENT.json',{'schemaVersion':1,'records':enriched,'stageAcceptance':'NOT_GRANTED'})
save('CURRENT-JOURNEYS.json',{'schemaVersion':1,'baseline':'Corrected034 twelve, retained structurally unchanged','records':current,'stageAcceptance':'NOT_GRANTED'})
save('COVERAGE-DELTA.json',{'schemaVersion':1,'baselineGapPath':'delivery/ui/U00/preparation-033/COVERAGE-GAPS.json','baselineGapSha256':sha(U0/'preparation-033/COVERAGE-GAPS.json'),'currentRepresentativeJourneys':16,'roleCoverage':coverage,'nonTenantActors':'AGT/SUB/SAAS/PLAYER retain corrected baseline journeys and all separate remaining branches; tenant matrix inapplicable','remainingMeaning':'Original gap list is historical and retained unchanged. These additional paths provide only bounded actor-row mentions, never close a whole family or remove field/action/role gates. OWN case/recovery, FIN receipt, RSK case and further RPT branches remain explicit in the supplement.','stageAcceptance':'NOT_GRANTED'})
save('VALIDATION.json',checks)
lines=['# Debt-workbench role journey supplement','','Four source-only paths extend the corrected twelve to sixteen, across the same twelve actors. Ten new inventory joins produce49 total; eight new actor/row mentions cover five raw extension rows. No role or workbench family is complete.','','| Actor | Additional journey | Raw rows mentioned | Other non-absent raw rows still unmapped |','| --- | --- | --- | ---: |']
for j in enriched:
 c=next(c for c in coverage if c['actor']==j['actor']);lines.append(f"| {j['actor']} | {j['title']} | {', '.join(m['matrixRowId'] for m in j['matrixJoins'])} | {c['currentOtherRowCount']} |")
lines+=['','Counts describe raw matrix mentions, not effective grants or missing screens. The policy path does not authorize another party liability; FIN debt permissions do not grant ledger.reverse or risk release. External receipt creation/recording requires two distinct eligible approvers, while the separately authorized current-version dispute annotation requires no new dual approval. RPT view grants no mutation or unrestricted Files read.','', 'Source extraction first failed because the inherited033 archive uses contexts, not records. The original script/raw are preserved; only that lookup was corrected, and the second source extraction verified91 new exact contexts plus131 inherited security13 contexts. Full domains30 and the29 other contexts were read in bounded output. Source checks are identity/structural joins; independent semantic review remains required.','', 'Corrected034 PLAYER record stays intact with the other eleven original records. The original corrected file remains byte-exact; the composite uses exact structural equality and canonical per-record hashes. Historical033 matrix/roster/gaps and earlier records remain unchanged. DEC-016/interim-versus-proposal, boundary/DENY/no-self/SoD/distinct-holder and optional-policy conditions remain source-owned.','', 'No frontend/runtime change or software tests for prose. All source/route/DTO/permission/policy/Files/financial/report/AT/device/locale/deployed and U0 gates remain OPEN;828/147/208/61 and original967/exact195/124/SEM004 attribution remain.']
(OUT/'ROLE-JOURNEY-MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in checks.items() if k not in ['unchangedBaselineRecords','preservationMeaning']}))
