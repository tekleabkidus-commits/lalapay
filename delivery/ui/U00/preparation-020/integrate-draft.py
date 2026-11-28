from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';BASE=ROOT/'supervision/requests/S2A/S2A-REQ-019'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='352dace066488b2bcefbeb3a7d044d7e2d759c8ee33156c444b9e8e45bad5aad'
assert all(sha(BASE/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
old=json.loads((BASE/'snapshot/delivery/ui/U00/preparation-019/FRONTEND-CARRY-FORWARD.json').read_text())['frontendInputs'];assert len(old)==105 and all(sha(FRONT/p)==h for p,h in old.items())
proto=OUT/'prototype-20260909T063258Z';r=json.loads((proto/'RESULTS.json').read_text());assert r['status']=='PROTOTYPE_PASS_ONLY' and not r['changedInputs'];assert '16 passed' in (proto/'07-stdout.log').read_text()
inputs=json.loads((proto/'INPUT-MANIFEST.json').read_text());drafts=sorted(p for p in (OUT/'draft').rglob('*') if p.is_file());assert len(drafts)==8;rows=[]
for p in drafts:
 rel=p.relative_to(OUT/'draft');verified=proto/'inputs/frontend'/rel;assert sha(verified)==inputs[rel.as_posix()]
 if rel.as_posix() in ['tests/browser/frozen-dialogs.spec.ts','tests/browser/withdrawal-dialogs.spec.ts']:assert p.read_text()==verified.read_text().replace('127.0.0.1:4991','127.0.0.1:4320')
 else:assert sha(p)==sha(verified)
 rows.append({'path':rel.as_posix(),'beforeSha256':old.get(rel.as_posix()),'afterSha256':sha(p),'prototypeSha256':sha(verified)})
for p in drafts:
 dst=FRONT/p.relative_to(OUT/'draft');dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
(OUT/'INTEGRATION.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'files':rows,'prototype':'All seven commands passed;16 browser cases =13 new frozen +2 corrected method-copy +1 unchanged claimed/frozen agent case selected by grep. Initial runner generation said15 expected; actual16 scope is disclosed here.','canonicalDifferences':'Only4991-to4320 in two browser files; six other files byte-identical to prototype. No post-prototype software change.','withdrawalTestCorrection':'copy:{} actually removes overrides, replacing018 no-op copy:undefined event. Earlier change/revert/equal/unrelated assertions unchanged.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':8,'expectedFrontendInputs':110,'expectedCanonicalBrowserCases':122}))
