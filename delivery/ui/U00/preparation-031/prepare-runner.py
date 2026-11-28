from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;source=OUT.parent/'preparation-030/run-regression.py';text=source.read_text();changes=[]
def replace(old,new):
 global text
 assert text.count(old)==1,(old,text.count(old));text=text.replace(old,new);changes.append({'old':old,'new':new})
replace('"""Run actual-App consent regressions against unchanged and fixed isolated sources."""','"""Run isolated actual-App statement display probes using local package junctions."""')
replace("mode=sys.argv[1];assert mode in ['baseline','fixed']","mode=sys.argv[1];assert mode=='prototype'")
replace("f'consent-repair-030-{mode}-{stamp}'","f'statement-display-031-{mode}-{stamp}'")
start="shutil.copyfile(OUT/'draft/tests/browser/shared-review-copy.spec.ts',work/'tests/browser/shared-review-copy.spec.ts')"
end="if mode=='fixed':shutil.copyfile(OUT/'draft/packages/design-system/src/primitives.tsx',work/'packages/design-system/src/primitives.tsx')"
old=text[text.index(start):text.index(end)+len(end)]
replace(old,"for p in (OUT/'draft').rglob('*'):\n if p.is_file():\n  target=work/p.relative_to(OUT/'draft');target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)")
replace("'port:4999'","'port:4996'")
replace("testMatch:'shared-review-copy.spec.ts'","testMatch:'statement-display.spec.ts'")
replace("url:'http://127.0.0.1:4999'","url:'http://127.0.0.1:4996'")
replace('Eight shared/actual-App current-copy consent regressions, dependency junction; no full suite/fresh install/build/real financial claim','Actual-App supplied statement display probes, asserted local package junctions; no full suite/fresh install/build/real financial/API claim')
(OUT/'run-regression.py').write_text(text,encoding='utf-8')
(OUT/'RUNNER-PREPARATION.json').write_text(json.dumps({'source':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'literalTransformations':changes},indent=2)+'\n',encoding='utf-8');print(len(changes))
