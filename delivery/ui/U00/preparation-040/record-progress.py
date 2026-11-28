from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;BASE=ROOT/'supervision/requests/S2A/S2A-REQ-039'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='bf19839087b0c02c09b4de32b43992a851ac387c096ecb12c40fc38c16e45f6c' and not (OUT/'DRAFT-CONTINUITY.json').exists();rows=[];now=datetime.datetime.now(datetime.timezone.utc).isoformat()
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write('\n\n## SaaS metric field/action preparation040 — '+now+'\n\n'+(OUT/'PLAN.md').read_text(encoding='utf-8')+'\nNo040 overlay/source extraction authored or validated yet. Software036 and frozen039 source artifacts stay unchanged. Record scope: '+p.relative_to(ROOT).as_posix()+'.\n')
  rows.append({'path':p.relative_to(ROOT).as_posix(),'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(p)})
(OUT/'DRAFT-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'base':'S2A-REQ-039','records':rows,'planSha256':sha(OUT/'PLAN.md')},indent=2)+'\n',encoding='utf-8');print('040 initial source-only plan appended to all10 records; software036/source039 unchanged.')
