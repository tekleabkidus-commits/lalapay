from pathlib import Path
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;BASE=ROOT/'supervision/requests/S2A/S2A-REQ-035';U0=OUT.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'DRAFT-CONTINUITY.json').exists()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='b9fd559fe1c9593b054ab5f11b2e9fd17cf2eed57c2ac7d2852ff3de0a60125a'
now=datetime.datetime.now(datetime.timezone.utc).isoformat();rows=[]
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write('\n\n## Debt label grouping preparation036 — '+now+'\n\n'+(OUT/'PLAN.md').read_text(encoding='utf-8')+'\nRecord scope: '+p.relative_to(ROOT).as_posix()+'. No036 product repair/test executed yet.\n')
  rows.append({'path':p.relative_to(ROOT).as_posix(),'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(p)})
(OUT/'DRAFT-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'base':'S2A-REQ-035','records':rows,'planSha256':sha(OUT/'PLAN.md')},indent=2)+'\n',encoding='utf-8')
print('Initial036 plan appended to all10 records; frontend035 unchanged.')
