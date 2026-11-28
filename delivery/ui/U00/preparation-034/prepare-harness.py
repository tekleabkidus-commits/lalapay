from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source=ROOT/'frontend/tests/harness/dialog/main.tsx';text=source.read_text(encoding='utf-8');needle="createRoot(document.getElementById('root')!).render(";assert text.count(needle)==1
text="import {TabsHarness} from './TabsHarness';\n"+text.replace(needle,needle+"new URLSearchParams(location.search).has('tabs')?<React.StrictMode><TabsHarness/></React.StrictMode>:")
target=OUT/'draft/tests/harness/dialog/main.tsx';target.write_text(text,encoding='utf-8')
src=OUT.parent/'preparation-032/run-regression.py';runner=src.read_text(encoding='utf-8');changes=[]
for old,new in [('destination-reveal-032','dynamic-tabs-034'),('destination-reveal.spec.ts','dynamic-tabs.spec.ts'),('4995','4994'),('actual-App destination reveal','shared dynamic tabs'),('Actual-App supplied destination reveal probes','Shared caller-supplied dynamic-tab probes')]:
 count=runner.count(old);assert count>0,(old,count);runner=runner.replace(old,new);changes.append({'old':old,'new':new,'count':count})
(OUT/'run-regression.py').write_text(runner,encoding='utf-8')
(OUT/'PREPARATION.json').write_text(json.dumps({'harnessBase':source.relative_to(ROOT).as_posix(),'harnessBaseSha256':sha(source),'harnessDraftSha256':sha(target),'harnessChange':'One import and StrictMode tabs query branch; native Windows newline serialization.','runnerSource':src.relative_to(ROOT).as_posix(),'runnerSourceSha256':sha(src),'runnerSha256':sha(OUT/'run-regression.py'),'literalTransformations':changes},indent=2)+'\n',encoding='utf-8')
print('Prepared isolated tabs harness and corrected local-package runner; no live frontend changes')
