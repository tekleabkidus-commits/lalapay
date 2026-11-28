from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'PRE-CANONICAL-CONTINUITY.json').exists();base=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());rows=[];now=datetime.datetime.now(datetime.timezone.utc).isoformat()
for r in base['records']:
 p=ROOT/r['path'];before=p.read_bytes();assert sha(p)==r['sha256']
 with p.open('a',encoding='utf-8') as f:f.write('\n\n## Actual036 repair progress — '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')+'\nCanonical036 has not yet started; B035 retains default ports. Four-file source-ready repair integrated, live dist remains035.\n')
 rows.append({'path':r['path'],'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(p)})
(OUT/'PRE-CANONICAL-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'records':rows},indent=2)+'\n',encoding='utf-8');print('Actual036 progress appended to all10 records; canonical pending.')
