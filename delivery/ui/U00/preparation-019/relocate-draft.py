from pathlib import Path
import hashlib,json,shutil
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
history=OUT/'pre-relocation-018';assert not history.exists();history.mkdir()
names=['PLAN.md','curated-facts.py','build-reconciliation.py','run-validation.py','FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json','VALIDATION.json','PROTECTED-REASON-ERRATUM.md','SOURCE-IDENTITY-ERRATUM.json'];rows=[]
for name in names:
 src=OUT/name;dst=history/name;shutil.copyfile(src,dst);rows.append({'originalPath':f'delivery/ui/U00/preparation-018/{name}','preservedPath':dst.relative_to(ROOT).as_posix(),'sha256':sha(dst)})
result=json.loads((OUT/'validation-20260909T060823Z/RESULT.json').read_text());assert sha(history/'build-reconciliation.py')==result['scriptSha256'] and sha(history/'VALIDATION.json')==result['validationSha256']
(OUT/'RELOCATION-IDENTITY.json').write_text(json.dumps({'originalScope':'Unfrozen018150-fact draft','currentScope':'Unfrozen019source preparation;018nowreserved forB017repair','originalValidation':'validation-20260909T060823Z','originalValidationExitCode':result['exitCode'],'preservedFiles':rows,'qualification':'Historical paths retain original018names. Mapped archive copies retain exact bytes; no frozen request or B report moved.'},indent=2)+'\n',encoding='utf-8')
p=OUT/'build-reconciliation.py';p.write_text(p.read_text().replace('UISEM-018-','UISEM-019-').replace('new018','new019').replace('OR_018','OR_019').replace("'new018FactIds'","'new019FactIds'"),encoding='utf-8')
p=OUT/'PLAN.md';p.write_text(p.read_text().replace('This018 work','This019 work').replace('after017','after018repair').replace('Carry all105 frontend inputs and16 artifacts forward exactly from017','Carry all105 frontend inputs and16 artifacts forward exactly from the forthcoming018repair').replace('then send the exact packet to B after017','then send the exact packet to B after018repair'),encoding='utf-8')
print(json.dumps({'preservedFiles':len(rows),'status':'OLD_VALIDATION_PRESERVED_NEW019_VALIDATION_REQUIRED'}))
