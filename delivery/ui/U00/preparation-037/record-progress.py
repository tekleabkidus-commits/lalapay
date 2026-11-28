from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;BASE=ROOT/'supervision/requests/S2A/S2A-REQ-036'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='b57088cf32db767a5380beb46f406500a4b2354f4d5e6fd8bfde6f4ebef914c6' and not (OUT/'DRAFT-CONTINUITY.json').exists();rows=[];now=datetime.datetime.now(datetime.timezone.utc).isoformat()
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write('\n\n## Debt-workbench journey preparation037 — '+now+'\n\n036 now frozen1292files/manifest b57088cf32db767a5380beb46f406500a4b2354f4d5e6fd8bfde6f4ebef914c6;140inputs4modified16artifacts13same035/156identities,all6PASS66unit245browser/no drift ended20:11:08.654265UTC. Original three grouping failures and three harnessfavicon failures/finalthreePASS retained. B035 finalseal pending at036capture; qualified provisional66/242 and reviewer aria-label/newline corrections carried, A exact11selectors+47LF-to-CRLF reconstruction PASS. B036 review pending; defaults released,4870untouched.\n\n'+(OUT/'PLAN.md').read_text(encoding='utf-8')+'\n037 is now initialized after036 capture; only planning/source discovery has occurred, no journey generation or validation yet. Current036 software stays unchanged. Record scope: '+p.relative_to(ROOT).as_posix()+'.\n')
  rows.append({'path':p.relative_to(ROOT).as_posix(),'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(p)})
(OUT/'DRAFT-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'base':'S2A-REQ-036','records':rows,'planSha256':sha(OUT/'PLAN.md')},indent=2)+'\n',encoding='utf-8');print('037 initial source-only plan appended to all10 records;036 software unchanged.')
