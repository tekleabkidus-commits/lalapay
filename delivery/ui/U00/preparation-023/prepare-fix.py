from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-022';mp=base/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='f5862914b3d10d22f0fdd4f87f83dd14f98b1905003009ced0f87b74503b24fc'
inputs=json.loads((base/'snapshot/delivery/ui/U00/preparation-022/FRONTEND-CARRY-FORWARD.json').read_text())['frontendInputs'];assert all(sha(FRONT/p)==h for p,h in inputs.items())
rows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 p=FRONT/'apps'/app/'vite.config.ts';old=p.read_text();needle="html.replace('__LALAPAY_DOCUMENT_TITLE__',title)";assert old.count(needle)==1
 target=OUT/'draft'/p.relative_to(FRONT);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(old.replace(needle,"html.replace('__LALAPAY_DOCUMENT_TITLE__',()=>title)"),encoding='utf-8')
 rows.append({'path':p.relative_to(FRONT).as_posix(),'beforeSha256':sha(p),'draftSha256':sha(target),'change':'Replacement callback preserves literal catalog dollar tokens after HTML escaping'})
test=OUT/'draft/tests/document-title.test.ts';rows.append({'path':'tests/document-title.test.ts','beforeSha256':None,'draftSha256':sha(test),'change':'36actual-config regression cases; four apps times nine catalog fixtures'})
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'base':'S2A-REQ-022','baseManifestSha256':sha(mp),'files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'draftFiles':len(rows)}))
