from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-022';inputs=json.loads((base/'snapshot/delivery/ui/U00/preparation-022/FRONTEND-CARRY-FORWARD.json').read_text())['frontendInputs'];assert len(inputs)==112 and all(sha(FRONT/p)==h for p,h in inputs.items())
fixed=OUT/'fixed-20260909T071742Z';result=json.loads((fixed/'RESULTS.json').read_text());assert result['status']=='PASS_TARGETED' and not result['changedInputs'] and '36 passed' in (fixed/'03-stdout.log').read_text()
rows=json.loads((OUT/'DRAFT-IDENTITY.json').read_text())['files']
for r in rows:
 p=FRONT/r['path'];draft=OUT/'draft'/r['path'];assert sha(draft)==r['draftSha256'] and sha(fixed/'inputs/frontend'/r['path'])==r['draftSha256']
 assert (not p.exists() if r['beforeSha256'] is None else sha(p)==r['beforeSha256'])
for r in rows:
 p=FRONT/r['path'];p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'draft'/r['path'],p);assert sha(p)==r['draftSha256']
(OUT/'INTEGRATION.json').write_text(json.dumps({'base':'S2A-REQ-022','fixedRegression':fixed.name,'files':rows,'allFiveFixedInputsByteIdentical':True,'baseline071646':'Test helper typecheck failed this context before app regressions; exact inputs preserved','baseline071707':'Types/boundaries pass then24fail12pass across36actual hooks','fixed071742':'Types/boundaries and36targeted tests pass','changesBeyondFiveFiles':[]},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':len(rows)}))
