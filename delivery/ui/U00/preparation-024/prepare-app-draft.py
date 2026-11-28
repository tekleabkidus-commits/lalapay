from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-023';mp=base/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='26147104b5f0496cf73846239d0708bdb3dff21c98c71949bfe9be4b82e0d02c'
inputs=json.loads((base/'snapshot/delivery/ui/U00/preparation-023/20260909T071821Z/INPUT-MANIFEST.json').read_text());assert len(inputs)==113 and all(sha(FRONT/p)==h for p,h in inputs.items())
p=FRONT/'apps/backoffice/src/App.tsx';s=p.read_text();s="import {OnBehalfExamples} from './OnBehalfExamples';\n"+s
old='frozenCopyPack,frozenFixture}:{';new='frozenCopyPack,frozenFixture,onBehalfCopyPack,onBehalfFixture,onBehalfProblemCopy}:{';assert s.count(old)==1;s=s.replace(old,new)
old='frozenFixture?:FrozenReviewFixture})';new="frozenFixture?:FrozenReviewFixture;onBehalfCopyPack?:React.ComponentProps<typeof OnBehalfExamples>['copyPack'];onBehalfFixture?:React.ComponentProps<typeof OnBehalfExamples>['fixture'];onBehalfProblemCopy?:React.ComponentProps<typeof OnBehalfExamples>['problemCopy']})";assert s.count(old)==1;s=s.replace(old,new)
old='<FrozenReviewExamples copyPack={frozenCopyPack} fixture={frozenFixture}/>';new=old+'<OnBehalfExamples copyPack={onBehalfCopyPack} fixture={onBehalfFixture} problemCopy={onBehalfProblemCopy}/>';assert s.count(old)==1;s=s.replace(old,new)
target=OUT/'draft'/p.relative_to(FRONT);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(s,encoding='utf-8')
p=FRONT/'tests/harness/dialog/main.tsx';s=p.read_text();s="import {OnBehalfHarness} from './OnBehalfHarness';\n"+s;old=".render(new URLSearchParams(location.search).has('frozen')?";assert s.count(old)==1;s=s.replace(old,".render(new URLSearchParams(location.search).has('onbehalf')?<React.StrictMode><OnBehalfHarness/></React.StrictMode>:new URLSearchParams(location.search).has('frozen')?")
target=OUT/'draft'/p.relative_to(FRONT);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(s,encoding='utf-8')
rows=[{'path':p.relative_to(OUT/'draft').as_posix(),'beforeSha256':inputs.get(p.relative_to(OUT/'draft').as_posix()),'draftSha256':sha(p)} for p in sorted((OUT/'draft').rglob('*')) if p.is_file()]
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'base':'S2A-REQ-023','baseManifestSha256':sha(mp),'files':rows,'stage':'UNTESTED_DRAFT'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'draftFiles':len(rows),'liveFrontendChanged':False}))
