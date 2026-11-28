from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for rel in ['apps/backoffice/src/App.tsx','tests/harness/dialog/main.tsx','tests/browser/withdrawal-dialogs.spec.ts']:
 p=FRONT/rel;body=p.read_text()
 if rel.endswith('App.tsx'):
  body="import {FrozenReviewExamples} from './FrozenReviewExamples';\nimport {frozenCopy} from './frozen-copy';\nimport type {FrozenReviewFixture} from './frozen-fixtures';\n"+body
  before='export function App({copyPack={},confirmationCopyPack}:{copyPack?:Partial<Record<keyof typeof appCopy,string>>;confirmationCopyPack?:Partial<Record<keyof typeof confirmationCopy,string>>})'
  after='export function App({copyPack={},confirmationCopyPack,frozenCopyPack,frozenFixture}:{copyPack?:Partial<Record<keyof typeof appCopy,string>>;confirmationCopyPack?:Partial<Record<keyof typeof confirmationCopy,string>>;frozenCopyPack?:Partial<Record<keyof typeof frozenCopy,string>>;frozenFixture?:FrozenReviewFixture})'
  assert body.count(before)==1;body=body.replace(before,after);before='<ConfirmationExamples copyPack={confirmationCopyPack}/>';assert body.count(before)==1;body=body.replace(before,before+'<FrozenReviewExamples copyPack={frozenCopyPack} fixture={frozenFixture}/>')
 elif rel.endswith('main.tsx'):
  body="import {FrozenHarness} from './FrozenHarness';\n"+body;before=".render(new URLSearchParams(location.search).has('withdrawal')";assert body.count(before)==1;body=body.replace(before,".render(new URLSearchParams(location.search).has('frozen')?<React.StrictMode><FrozenHarness/></React.StrictMode>:new URLSearchParams(location.search).has('withdrawal')")
 else:
  before="detail:{copy:undefined}";assert body.count(before)==1;body=body.replace(before,"detail:{copy:{}}")
 dst=OUT/'draft'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(body,encoding='utf-8');rows.append({'source':p.relative_to(ROOT).as_posix(),'draft':dst.relative_to(OUT).as_posix(),'beforeSha256':sha(p),'draftSha256':sha(dst)})
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'files':rows,'withdrawalTestQualification':'Prior018 copy:undefined event was no-op. copy:{} removes actual overrides in this successor; earlier method change/revert and equal/unrelated assertions unchanged.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'changedDraftFiles':len(rows)}))
