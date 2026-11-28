from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,csv,re
R=Path(__file__).resolve().parent;P=R.parents[3]
sha=lambda b:hashlib.sha256(b).hexdigest()
w=P/'work/FOUNDATION-DB-PROOF-WORKSHEET.md';i=P/'work/foundation-db-proof/SOURCE-IDENTITIES.json'
assert sha(w.read_bytes())=='07d51e6b2aa7ba308c1f760f21bbd1ba5ce7a26fad194f05f4225d39d18c84d7'
assert sha(i.read_bytes())=='e33d85334390759da578ba5c41da3c810a6263f83a965fd845752f6725e10656'
inputs=json.loads(i.read_text());catalog={r['path']:r for r in csv.DictReader((P/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
rows=[];joins=0
for row in inputs['selected_inputs']:
 p=P/row['path'];b=p.read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
 if row['path'].startswith('implementation-playbook-1.0.1/'):
  c=catalog[row['path'].split('/',1)[1]];assert c['sha256']==sha(b) and int(c['bytes'])==len(b);joins+=1
 target=R/'observed'/row['path'];target.parent.mkdir(parents=True,exist_ok=True);assert not target.exists();target.write_bytes(b);rows.append(row)
assert len(rows)==23 and joins==17
links=re.findall(r'\]\(([^)]+)\)',w.read_text(encoding='utf-8'))
assert len(links)==16 and all((w.parent/x.split('#')[0]).resolve().is_file() for x in links)
for p,name in ((w,'WORKSHEET-AS-REVIEWED.md'),(i,'SOURCE-IDENTITIES-AS-REVIEWED.json')):
 target=R/name;assert not target.exists();target.write_bytes(p.read_bytes())
record={'at_utc':datetime.now(timezone.utc).isoformat(),'selected_inputs':rows,'approved_inventory_joins':joins,'worksheet_links_verified':len(links),'scope':'Source/design review only; author historical live-application claims not reasserted; no database or application execution.'}
out=R/'input-record.json';assert not out.exists();out.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
seal=R/'REVIEW-SHA256.json';assert not seal.exists();entries=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(R.rglob('*')) if p.is_file()];seal.write_text(json.dumps({'files':entries},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS_SOURCE_VERIFICATION','inputs':23,'inventory_joins':17,'links':16,'sealed_entries':len(entries),'report_sha256':sha((R/'review.md').read_bytes()),'input_sha256':sha(out.read_bytes()),'seal_sha256':sha(seal.read_bytes())}))
