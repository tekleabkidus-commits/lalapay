from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-016';mp=base/'SNAPSHOT-MANIFEST.json'
assert sha(mp)=='c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13'
assert all(sha(base/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
old=json.loads((ROOT/'delivery/ui/U00/preparation-015/20260909T052150Z/INPUT-MANIFEST.json').read_text())
assert len(old)==100 and all(sha(FRONT/p)==h for p,h in old.items())
proto=OUT/'prototype-20260909T054507Z';assert json.loads((proto/'RESULTS.json').read_text())['status']=='PROTOTYPE_PASS_ONLY';inputs=json.loads((proto/'INPUT-MANIFEST.json').read_text());rows=[]
copy_delta=[['This configured reason redirects the withdrawal to a new eligible agent, excluding prior assignees. Owner exhaustion rules still apply.','This configured reason redirects the withdrawal to a new eligible agent, excluding prior assignees. If permitted handovers are exhausted or no eligible replacement is available, it proceeds to cancellation.'],['The supplied withdrawal requires proof. Review is unavailable until the owner provides an admissible attachment.','The supplied withdrawal requires proof. Review is unavailable because no accepted proof attachment is available.']]
drafts=sorted(p for p in (OUT/'draft').rglob('*') if p.is_file());assert len(drafts)==7
for draft in drafts:
 rel=draft.relative_to(OUT/'draft');verified=proto/'inputs/frontend'/rel;assert sha(verified)==inputs[rel.as_posix()]
 expected=verified.read_text(encoding='utf-8')
 if rel.as_posix()=='tests/browser/withdrawal-dialogs.spec.ts':expected=expected.replace('127.0.0.1:4988','127.0.0.1:4320')
 elif rel.name=='withdrawal-copy.ts':
  for before,after in copy_delta:
   assert expected.count(before)==1;expected=expected.replace(before,after)
 assert draft.read_text(encoding='utf-8')==expected,rel
 rows.append({'path':rel.as_posix(),'beforeSha256':old.get(rel.as_posix()),'afterSha256':sha(draft),'prototypeSha256':sha(verified)})
for draft in drafts:
 dst=FRONT/draft.relative_to(OUT/'draft');dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(draft,dst)
(OUT/'INTEGRATION.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'prototypeInputManifestSha256':sha(proto/'INPUT-MANIFEST.json'),'files':rows,'postPrototypeCopyDelta':copy_delta,'canonicalTestChanges':'Port4988 to4320 only; all ten case assertions unchanged. Five other draft inputs byte-equal prototype.','status':'INTEGRATED_FULL_SUITE_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integratedFiles':len(rows),'postPrototypeCopyStrings':len(copy_delta)}))
