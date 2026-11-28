from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1];original=Path('C:/Users/Kidus/AppData/Local/Temp/lalapay-e004-lint-7afcd156b9414ff6930452a96c504bbf')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=json.loads((original/'ARTIFACT-HASHES.json').read_text(encoding='utf-8'))
assert all(sha(original/p)==h for p,h in rows.items())
data={'source_proposal':str(original),'all_original_members_preserved':len(rows),'original_hashes':rows,'integrated_location':'application/tooling/migrations','root_changes':['Exact filename-phase capture','No unproven new-table label shortcut','Empty-phase rejection','Metadata duplicate/object and member completeness checks','Conservative expression-call rejection','Five additional regression methods and27 total','Explicit current scope/source/gates'],'source_release':'2.1.0','candidate3.0.0':'NOT_ADOPTED','runtime':'NOT_RUN/BLOCKED','note':'Original proposal22 tests and first CRLF failure/repair remain historical; root27 tests are separately recorded.'}
(ROOT/'application/tooling/migrations/provenance.json').write_bytes((json.dumps(data,indent=2)+'\n').encode());print('Original proposal preserved:',len(rows))
