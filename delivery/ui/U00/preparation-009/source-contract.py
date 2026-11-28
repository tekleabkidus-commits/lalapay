"""Bind bounded preparation aspects to exact adopted source units; no register writes."""
from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
register=ROOT/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv'
units=list(csv.DictReader(register.open(encoding='utf-8-sig',newline='')))
old=json.loads((OUT.parent/'preparation-007/SOURCE-CONTRACT.json').read_text())
specs=[
 ('frontend/03',88,'Caller-defined typed confirmation for severe block/reversal/emergency interaction classes.','Exact action context, consequences, audit/MFA/permissions, server filtering, financial and reveal integrations remain open.'),
 ('frontend/01',52,'Existing built-in component labels extracted into typed English keys and optional caller copy pack using shared-utils translator.','Other shipped app/API/helper copy, tenant pack delivery/approval, supported-language catalog and complete localization remain open.'),
 ('frontend/10',24,'Typed variant retains native modal Cancel-first focus, trap, Escape cancellation and invoker restoration; context/challenge replacement discards local review consent.','Actual assistive-technology/device qualification and all financial keyboard journeys remain open.'),
 ('frontend/10',32,'Typed field has visible label, required marker, associated hint/invalid text; confirm has consequence description.','Owner-defined financial consequences, backend validation and other form journeys remain open.'),
 ('frontend/10',44,'Local severe variants retain full-screen mobile sheets and identical controls across three breakpoints.','Application-wide capability parity, density/orientation/embed integration and device qualification remain open.'),
 ('frontend/10',48,'Shared keyed labels support caller string expansion through the copy provider without inventing tenant languages.','Complete shipped-copy migration, approved translations and locale/timezone delivery remain open.')]
aspects=[]
for doc,line,scope,gap in specs:
 candidates=[row for row in units if row['doc_id']==doc and int(row['start_line'])<=line<=int(row['end_line'])]
 if len(candidates)!=1:raise SystemExit(f'Expected one exact source unit: {doc}:{line}')
 row=candidates[0]
 paths={a['path'] for a in old['unitAspects'] if a['docId']==doc}
 if len(paths)!=1:raise SystemExit('Missing source path')
 path=ROOT/paths.pop();actual='\n'.join(path.read_text(encoding='utf-8').splitlines()[int(row['start_line'])-1:int(row['end_line'])])
 if actual!=row['text'] or hashlib.sha256(actual.encode()).hexdigest()!=row['text_sha256']:raise SystemExit('Source text identity mismatch')
 aspects.append({'unitId':row['unit_id'],'docId':doc,'path':path.relative_to(ROOT).as_posix(),'fileSha256':sha(path),'startLine':int(row['start_line']),'endLine':int(row['end_line']),'text':actual,'textSha256':row['text_sha256'],'boundedPreparationAspect':scope,'remainingOwnedGap':gap,'wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'})
(OUT/'SOURCE-CONTRACT.json').write_text(json.dumps({'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':old['registerInputs'],'unitAspects':aspects,'status':'BOUNDED_PREPARATION_PENDING_INDEPENDENT_REVIEW'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'aspects':len(aspects),'unitIds':[a['unitId'] for a in aspects],'sha256':sha(OUT/'SOURCE-CONTRACT.json')}))
