from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-014';mp=base/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='2ac88a106e5bf2bce6e26742d41d5c3a9d98dd2769662866471b8a148e5a1ab5'
assert all(sha(base/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
old=json.loads((base/'snapshot/delivery/ui/U00/preparation-014/20260909T045804Z/INPUT-MANIFEST.json').read_text());assert all(sha(FRONT/p)==h for p,h in old.items())
proto=OUT/'prototype-20260909T051250Z';assert json.loads((proto/'RESULTS.json').read_text())['status']=='PROTOTYPE_PASS_ONLY';inputs=json.loads((proto/'INPUT-MANIFEST.json').read_text());rows=[]
for draft in sorted((OUT/'draft').rglob('*')):
 if not draft.is_file():continue
 rel=draft.relative_to(OUT/'draft');verified=proto/'inputs/frontend'/rel;assert sha(verified)==inputs[rel.as_posix()]
 if rel.as_posix()!='tests/browser/deposit-dialogs.spec.ts':assert sha(draft)==sha(verified)
 dst=FRONT/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(draft,dst);rows.append({'path':rel.as_posix(),'beforeSha256':old.get(rel.as_posix()),'afterSha256':sha(dst),'prototypeSha256':sha(verified)})
assert len(rows)==9
(OUT/'INTEGRATION.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'prototypeInputManifestSha256':sha(proto/'INPUT-MANIFEST.json'),'files':rows,'canonicalTestChanges':'Canonical port4320; added ninth exact-review case, all-new-case console/page-error assertions with test-only favicon204 route, native Tab to Cancel/viewport geometry/action screenshots in three expanded cases. No existing assertion removed. Eight other input files exactly match prototype.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':len(rows)}))
