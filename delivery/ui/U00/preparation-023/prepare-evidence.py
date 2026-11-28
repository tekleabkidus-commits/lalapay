from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;OLD=OUT.parent/'preparation-021'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for name in ['SOURCE-CONTRACT.json','SOURCE-READS.json']:
 source=OLD/name;target=OUT/name;assert not target.exists();shutil.copyfile(source,target)
(OUT/'SOURCE-BASIS.json').write_text(json.dumps({'from':'S2A-REQ-021','sourceRelease':'2.1.0','planningRelease':'1.0.1','files':[{'path':(OUT/n).relative_to(ROOT).as_posix(),'sha256':sha(OUT/n)} for n in ['SOURCE-CONTRACT.json','SOURCE-READS.json']],'scope':'Same three bounded metadata aspects and four source/context units;023repairs build-title literal fidelity, no new semantic facts or whole-unit acceptance.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'sourceBasisFiles':2}))
