from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;BASE=ROOT/'supervision/requests/S2A/S2A-REQ-043'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='3e85afd08acf8ec6ff9265bd3c090fe7b7e9e41d6c816d8344c16daf1c0d2b07' and not (OUT/'DRAFT-CONTINUITY.json').exists();rows=[];now=datetime.datetime.now(datetime.timezone.utc).isoformat()
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write('\n\n## Remaining checkout method and deposit source preparation044 — '+now+'\n\n'+(OUT/'PLAN.md').read_text(encoding='utf-8')+'\nNo044 overlay/source extraction authored or validated yet. Software041 and frozen041 artifacts stay unchanged. Record scope: '+p.relative_to(ROOT).as_posix()+'.\n')
  rows.append({'path':p.relative_to(ROOT).as_posix(),'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(p)})
(OUT/'DRAFT-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'base':'S2A-REQ-043','records':rows,'planSha256':sha(OUT/'PLAN.md')},indent=2)+'\n',encoding='utf-8');print('044 initial source-only plan appended to all10 records; software041/source043 unchanged.')
