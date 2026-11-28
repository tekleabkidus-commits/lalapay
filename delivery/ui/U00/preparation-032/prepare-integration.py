from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;source=OUT.parent/'preparation-031/integrate-draft.py';text=source.read_text();changes=[]
replacements=[('S2A-REQ-030','S2A-REQ-031'),('prototype-20260909T120536Z','prototype-20260909T180229Z'),('52cefd97ac8697b6b6e2ee4ae04d38479884e2f39d5f65d381a4eb7edffce6b4','c30e8a1e886b2c0f50f39d3fc072b7a2679acd7932d96b2c7b6ca4584796c27c'),("stats['expected']==18","stats['expected']==35"),("sha(FRONT/'packages/design-system/src/primitives.tsx')","sha(OUT/'draft/packages/design-system/src/primitives.tsx')"),('/statement-display-031-prototype-','/destination-reveal-032-prototype-'),('len(drafts)==8','len(drafts)==9'),('tests/browser/statement-display.spec.ts','tests/browser/destination-reveal.spec.ts'),('4996','4995'),('changesBeyondEightFiles','changesBeyondNineFiles')]
for old,new in replacements:
 count=text.count(old);assert count>0,(old,count);text=text.replace(old,new);changes.append({'old':old,'new':new,'count':count})
(OUT/'integrate-draft.py').write_text(text,encoding='utf-8');(OUT/'INTEGRATOR-PREPARATION.json').write_text(json.dumps({'source':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'literalTransformations':changes},indent=2)+'\n',encoding='utf-8');print('Prepared exact integration guards')
