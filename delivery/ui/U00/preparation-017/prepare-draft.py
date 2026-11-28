from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-016';mp=base/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='c90f1f02c60a9970e750b0f73a886a4f3c29651840cbb3e21584a4992bd27b13'
assert all(sha(base/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
edits={
 'apps/agent-portal/src/App.tsx':[
 ("import {DepositExamples}","import {WithdrawalExamples} from './WithdrawalExamples';\nimport {withdrawalCopy} from './withdrawal-copy';\nimport type {WithdrawalReviewFixture} from './withdrawal-fixtures';\nimport {DepositExamples}"),
 ('depositCopyPack,depositFixture}:','depositCopyPack,depositFixture,withdrawalCopyPack,withdrawalFixture}:'),
 ('depositFixture?:DepositReviewFixture}', 'depositFixture?:DepositReviewFixture;withdrawalCopyPack?:Partial<Record<keyof typeof withdrawalCopy,string>>;withdrawalFixture?:WithdrawalReviewFixture}'),
 ('<DepositExamples copyPack={depositCopyPack} fixture={depositFixture} problemCopy={problemCopy}/></AppFrame>','<DepositExamples copyPack={depositCopyPack} fixture={depositFixture} problemCopy={problemCopy}/><WithdrawalExamples copyPack={withdrawalCopyPack} fixture={withdrawalFixture} problemCopy={problemCopy}/></AppFrame>')],
 'tests/harness/dialog/main.tsx':[
 ("import {DepositHarness}","import {WithdrawalHarness} from './WithdrawalHarness';\nimport {DepositHarness}"),
 (".render(new URLSearchParams(location.search).has('deposit')?", ".render(new URLSearchParams(location.search).has('withdrawal')?<React.StrictMode><WithdrawalHarness/></React.StrictMode>:new URLSearchParams(location.search).has('deposit')?")]
}
rows=[]
for rel,changes in edits.items():
 src=ROOT/'frontend'/rel;text=src.read_text(encoding='utf-8')
 for old,new in changes:assert text.count(old)==1,(rel,old);text=text.replace(old,new)
 dst=OUT/'draft'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(text,encoding='utf-8');rows.append({'source':'frontend/'+rel,'beforeSha256':sha(src),'draft':dst.relative_to(OUT).as_posix(),'draftSha256':sha(dst)})
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'existingDraftFiles':len(rows),'base':'REQ016 identical015 frontend'}))
