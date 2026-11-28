from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-020'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='9ba952c1007e6605cbb04f1859d122f3b8cab17f6ab73675027971ec544199b8';base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
old=json.loads((BASE/'snapshot/delivery/ui/U00/preparation-020/20260909T063544Z/INPUT-MANIFEST.json').read_text());assert len(old)==110 and all(sha(FRONT/p)==h for p,h in old.items())
proto=OUT/'prototype-20260909T065016Z';r=json.loads((proto/'RESULTS.json').read_text());assert r['status']=='PROTOTYPE_PASS_ONLY' and not r['changedInputs'] and '4 passed' in (proto/'07-stdout.log').read_text();assert (proto/'05-stderr.log').stat().st_size==0
inputs=json.loads((proto/'INPUT-MANIFEST.json').read_text());drafts=sorted(p for p in (OUT/'draft').rglob('*') if p.is_file());assert len(drafts)==20;rows=[]
for p in drafts:
 rel=p.relative_to(OUT/'draft');verified=proto/'inputs/frontend'/rel;assert sha(verified)==inputs[rel.as_posix()]
 if rel.as_posix()=='tests/browser/document-title.spec.ts':assert p.read_text()==verified.read_text().replace('127.0.0.1:4996','127.0.0.1:4320').replace('artifactPort=4992','artifactPort=4310')
 else:assert sha(p)==sha(verified)
 rows.append({'path':rel.as_posix(),'beforeSha256':old.get(rel.as_posix()),'afterSha256':sha(p),'prototypeSha256':sha(verified)})
for p in drafts:
 dst=FRONT/p.relative_to(OUT/'draft');dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
(OUT/'INTEGRATION.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'files':rows,'prototype':'065016Zall7commands/4titlecases/30units pass; buildstderr empty. Original064804Zpass with4configwarnings preserved; only four explicit.ts imports changed between prototypes.','canonicalDifferences':'Only harness4996to4320 and artifactbase4992to4310 in one new browser spec;19otherfiles byte-identical to final prototype.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':20,'expectedFrontendInputs':112,'expectedBrowserCases':126}))
