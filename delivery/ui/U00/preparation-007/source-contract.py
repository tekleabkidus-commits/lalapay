"""Bind the limited collection preparation aspects to exact frozen units without changing their queues."""
from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PLAY=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
unit_path=PLAY/'registers/SOURCE-UNITS.csv';doc_path=PLAY/'registers/SOURCE-DOCUMENTS.csv'
units={row['unit_id']:row for row in csv.DictReader(unit_path.open(encoding='utf-8-sig'))};docs={row['doc_id']:row for row in csv.DictReader(doc_path.open(encoding='utf-8-sig'))}
aspects={
 'SRC070-U0022':('Table virtualization as a shared presentation component.','Real server pagination/filter/sort, status maps, permission projections and remaining composites are not implemented by this component.'),
 'SRC071-U0016':('Reusable virtualized collection and row detail affordance preparation.','Assigned-deposit route, fields, status/method filters, live assignments, countdown and SLA projections remain open.'),
 'SRC072-U0042':('Virtualized staff-list presentation and local filter callback example only.','Actual server filtering, dangerous staff mutations, audited reveal, money fields and all staff-list integrations remain open.'),
 'SRC077-U0028':('Caller-retained row window and replaced-window measurement/element cleanup.','Authenticated cache namespaces, store-wide LRU policy, logout/expiry/branding purge and all real store adapters remain open.'),
 'SRC079-U0017':('44px controls, virtualized table row count/index semantics and a keyboard-accessible paged alternative.','Actual AT/device qualification, financial destructive layouts, gestures and live refresh reconciliation remain open.')}
rows=[]
for key,(scope,gap) in aspects.items():
 unit=units[key];doc=docs[unit['doc_id']];source=PLAY/'reference/baseline-2.1.0'/doc['source_path'];text='\n'.join(source.read_text(encoding='utf-8-sig').splitlines()[int(unit['start_line'])-1:int(unit['end_line'])]).strip()
 if text!=unit['text'] or hashlib.sha256(text.encode()).hexdigest()!=unit['text_sha256']:raise SystemExit('Frozen source unit mismatch: '+key)
 rows.append({'unitId':key,'docId':unit['doc_id'],'path':source.relative_to(ROOT).as_posix(),'fileSha256':sha(source),'startLine':int(unit['start_line']),'endLine':int(unit['end_line']),'text':text,'textSha256':unit['text_sha256'],'boundedPreparationAspect':scope,'remainingOwnedGap':gap,'wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'})
(OUT/'SOURCE-CONTRACT.json').write_text(json.dumps({'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in [unit_path,doc_path]],'unitAspects':rows,'otherRequirements':'Frontend10 §§2–4,7–8 keyboard, form errors, responsive parity and localization; no whole-unit/stage acceptance.'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'units':len(rows),'sourceContractSha256':sha(OUT/'SOURCE-CONTRACT.json')}))
