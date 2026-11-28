"""Carry024 on-behalf sources and add exact consent/intent owner units."""
from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1';PREV=OUT.parent/'preparation-024'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):(OUT/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
old=json.loads((PREV/'SOURCE-CONTRACT.json').read_text());reads=json.loads((PREV/'SOURCE-READS.json').read_text())['records']
assert len(reads)==89 and len(old['unitAspects'])==17
for name in ['SOURCE-CONTRACT.json','SOURCE-READS.json']:assert sha(PREV/name)==sha(ROOT/'supervision/requests/S2A/S2A-REQ-024/snapshot'/((PREV/name).relative_to(ROOT)))
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))};docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
aspects={'SRC077-U0023':'Unchanged-intent/MFA replay versus changed review intent remain distinct; copy that changes the reviewed action requires fresh consent, without creating real API intent or idempotency here.','SRC077-U0026':'The current confirmation stage must describe the action being affirmed; local semantic completion does not become authoritative financial success.','SRC078-U0018':'The actual displayed action/approval titles, confirm label and immutable-audit notice join the reviewed context; changes and default restoration clear consent/focusCancel while preserving drafts. Same or irrelevant copy preserves editor focus and consent.'}
for uid,aspect in aspects.items():
 u=units[uid];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];assert sha(p)==d['sha256'];text='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert text==u['text'] and hashlib.sha256(text.encode()).hexdigest()==u['text_sha256']
 row={'unitId':uid,'docId':u['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(u['start_line']),'endLine':int(u['end_line']),'text':text,'textSha256':u['text_sha256']};assert uid not in {r['unitId'] for r in reads};reads.append(row)
 old['unitAspects'].append({**row,'boundedPreparationAspect':aspect,'remainingOwnedGap':'Generated authenticated intent/approval/MFA/evidence/provider/financial joins and actual AT/locale/deployed checks remain OPEN. No whole-unit or stage acceptance.','wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'})
assert len(reads)==92 and len(old['unitAspects'])==20 and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
old['status']='NARROW_CONSENT_REPAIR_WITH_024_CONTEXT';old['qualifications'].append('B024 seven displayed title defects are repaired locally; confirmation label/audit notice receive the same material-context treatment. Independent026 closure remains separate. No finance/domain/permission/evidence policy change.')
save('SOURCE-READS.json',{'records':reads,'boundary':'02489contexts plus3 exact consent/intent units; no semantic ledger or whole-unit acceptance'})
save('SOURCE-CONTRACT.json',old);save('SOURCE-BASIS.json',{'base':'S2A-REQ-024','baseSourceContractSha256':sha(PREV/'SOURCE-CONTRACT.json'),'baseSourceReadsSha256':sha(PREV/'SOURCE-READS.json'),'addedUnits':list(aspects),'totalContextUnits':92,'boundedAspects':20,'semanticInventory':'025636facts113/208units95unnamed, unchanged/allimplementationOPEN'})
print(json.dumps({'status':'PASS_EXACT_SOURCE_CONTEXT_ONLY','contextUnits':92,'boundedAspects':20}))
