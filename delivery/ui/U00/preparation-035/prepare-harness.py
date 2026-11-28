from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;changes=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=ROOT/'frontend/apps/agent-portal/src/App.tsx';text=p.read_text(encoding='utf-8')
replacements=[('requestLocalReveal}:{copyPack?','requestLocalReveal,proofFixture,proofCopyPack}:{copyPack?'),('requestLocalReveal?:RequestLocalReveal})','requestLocalReveal?:RequestLocalReveal;proofFixture?:ProofFixture;proofCopyPack?:Partial<Record<keyof typeof proofCopy,string>>})'),('<RevealExample fixture=','<ProofExample fixture={proofFixture} copyPack={proofCopyPack}/><RevealExample fixture=')]
text="import {ProofExample} from './ProofExample';\nimport {proofCopy} from './proof-copy';\nimport type {ProofFixture} from './proof-fixtures';\n"+text
for old,new in replacements:
 count=text.count(old);assert count==1,(old,count);text=text.replace(old,new);changes.append({'path':p.relative_to(ROOT).as_posix(),'old':old,'new':new,'count':count})
target=OUT/'draft/apps/agent-portal/src/App.tsx';target.write_text(text,encoding='utf-8');app={'base':p.relative_to(ROOT).as_posix(),'beforeSha256':sha(p),'afterSha256':sha(target)}
p=ROOT/'frontend/tests/harness/dialog/main.tsx';text=p.read_text(encoding='utf-8');needle="createRoot(document.getElementById('root')!).render(";assert text.count(needle)==1;text="import {ProofHarness} from './ProofHarness';\n"+text.replace(needle,needle+"new URLSearchParams(location.search).has('proof')?<React.StrictMode><ProofHarness/></React.StrictMode>:");target=OUT/'draft/tests/harness/dialog/main.tsx';target.write_text(text,encoding='utf-8');harness={'base':p.relative_to(ROOT).as_posix(),'beforeSha256':sha(p),'afterSha256':sha(target)}
src=OUT.parent/'preparation-034/run-regression.py';runner=src.read_text(encoding='utf-8');transforms=[]
for old,new in [('dynamic-tabs-034','funding-proof-035'),('dynamic-tabs.spec.ts','funding-proof.spec.ts'),('4994','4993'),('shared dynamic tabs','funding attachment presentation'),('Shared caller-supplied dynamic-tab probes','Actual-App synthetic funding attachment probes')]:
 count=runner.count(old);assert count>0,(old,count);runner=runner.replace(old,new);transforms.append({'old':old,'new':new,'count':count})
(OUT/'run-regression.py').write_text(runner,encoding='utf-8')
(OUT/'PREPARATION.json').write_text(json.dumps({'existingFiles':[app,harness],'appLiteralTransformations':changes,'harnessChange':'One import and StrictMode proof query branch; native Windows newlines','runnerSource':src.relative_to(ROOT).as_posix(),'runnerSourceSha256':sha(src),'runnerSha256':sha(OUT/'run-regression.py'),'runnerLiteralTransformations':transforms},indent=2)+'\n',encoding='utf-8');print('Prepared actual-App proof harness and isolated4993 runner; no live frontend edits')
