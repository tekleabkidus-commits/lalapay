from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-013';mp=base/'SNAPSHOT-MANIFEST.json'
assert sha(mp)=='5a2beced0c8661c900bf801401a8d367346c774322c4c0852e2f32c21dbf3c0a'
manifest=json.loads(mp.read_text());assert all(sha(base/'snapshot'/r['path'])==r['sha256'] for r in manifest['files'])
old=json.loads((base/'snapshot/delivery/ui/U00/preparation-013/20260909T044131Z/INPUT-MANIFEST.json').read_text())
assert all(sha(FRONT/p)==h for p,h in old.items())
proto=OUT/'prototype-20260909T045620Z';assert json.loads((proto/'RESULTS.json').read_text())['status']=='PROTOTYPE_PASS_ONLY'
inputs=json.loads((proto/'INPUT-MANIFEST.json').read_text()); copied=[]
for draft in sorted((OUT/'draft').rglob('*')):
 if not draft.is_file():continue
 rel=draft.relative_to(OUT/'draft');verified=proto/'inputs/frontend'/rel;assert sha(verified)==inputs[rel.as_posix()]
 if rel.as_posix()=='tests/browser/child-copy.spec.ts':assert draft.read_text().replace('127.0.0.1:4320','127.0.0.1:4984')==verified.read_text()
 else:assert sha(draft)==sha(verified)
 dst=FRONT/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(draft,dst);copied.append({'path':rel.as_posix(),'beforeSha256':old.get(rel.as_posix()),'afterSha256':sha(dst),'prototypeSha256':sha(verified)})
assert len(copied)==8
(OUT/'INTEGRATION.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'prototypeInputManifestSha256':sha(proto/'INPUT-MANIFEST.json'),'files':copied,'onlyPrototypeDifference':'Browser test canonical port4320 versus prototype4984, no assertion changes','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':len(copied)}))
