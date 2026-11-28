from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;source=OUT.parent/'preparation-031/run-regression.py';text=source.read_text();changes=[]
for old,new in [('statement-display-031','destination-reveal-032'),('statement-display.spec.ts','destination-reveal.spec.ts'),('4996','4995'),('Actual-App supplied statement display probes','Actual-App supplied destination reveal probes'),('actual-App statement display probes','actual-App destination reveal probes')]:
 count=text.count(old);assert count>0,(old,count);text=text.replace(old,new);changes.append({'old':old,'new':new,'count':count})
(OUT/'run-regression.py').write_text(text,encoding='utf-8');(OUT/'RUNNER-PREPARATION.json').write_text(json.dumps({'source':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'literalTransformations':changes},indent=2)+'\n',encoding='utf-8');print(json.dumps(changes))
