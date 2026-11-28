from pathlib import Path
import json,hashlib,zipfile
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'HARNESS-ICON-REPAIR.json').exists();records=[]
for p in (OUT/'prototype-20260909T195504Z/test-results').rglob('trace.zip'):
 with zipfile.ZipFile(p) as z:
  for name in z.namelist():
   if name.endswith('.trace'):
    for line in z.read(name).decode().splitlines():
     r=json.loads(line)
     if r.get('type')=='console' and r.get('messageType')=='error':records.append({'trace':p.relative_to(OUT).as_posix(),'traceSha256':sha(p),'entry':name,'record':r})
assert len(records)==3 and all(r['record']['location']['url']=='http://127.0.0.1:4992/favicon.ico' and '404' in r['record']['text'] for r in records)
src=FRONT/'tests/harness/dialog/index.html';before=src.read_bytes();old=b'<title>';new=b'<link rel="icon" href="data:,"><title>';assert before.count(old)==1
dest=OUT/'draft'/src.relative_to(FRONT);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(before.replace(old,new))
(OUT/'HARNESS-ICON-REPAIR.json').write_text(json.dumps({'diagnostic':records,'path':src.relative_to(ROOT).as_posix(),'beforeSha256':sha(src),'afterSha256':sha(dest),'literalOld':old.decode(),'literalNew':new.decode(),'scope':'Test-only harness declares empty data favicon; no browser-error filtering/routing, production entry or CSP changes. The new tests remain byte-identical; original app semantic/layout/copy checks passed before console assertion failed, final writes assertion/observation attachment were unreached.'},indent=2)+'\n',encoding='utf-8')
print('Three exact favicon404 trace records verified; test harness favicon fixed without suppressing errors.')
