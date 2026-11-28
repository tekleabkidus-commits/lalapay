from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
def digest(p): return sha256(p.read_bytes()).hexdigest()
def save(p,d): p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

report=ROOT/'supervision/reviews/S2B/review-044/S2B-U0-044.md'
review_manifest=ROOT/'supervision/reviews/S2B/review-044/MANIFEST.json'
review_result=ROOT/'supervision/reviews/S2B/review-044/independent-commands/RESULT.json'
post_work=ROOT/'supervision/reviews/S2B/review-044/independent-commands/POST-WORK-IDENTITIES.json'
assert digest(report)=='1a5edaf8a0a73973b3deb4cf3f49403f19b469e03ab0d6775dc3b5b9d96f2e0c'
assert digest(review_manifest)=='7757df497d8d9347232249367dbce1e21e3c7ed6cf21711b11b842c025bef00e'
assert digest(review_result)=='84b2cd58b8dde47f595ac1ef44037105cd095364a5b298c26f1c851922215851'
post=json.loads(post_work.read_text(encoding='utf-8'));assert post['status']=='PASS_SCOPED' and post['checked']==164 and post['changed']==[]
now=datetime.now(timezone.utc).isoformat()
disposition={'recordedAt':now,'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':digest(report),'manifestPath':review_manifest.relative_to(ROOT).as_posix(),'manifestSha256':digest(review_manifest),'reviewResultPath':review_result.relative_to(ROOT).as_posix(),'reviewResultSha256':digest(review_result),'postWorkPath':post_work.relative_to(ROOT).as_posix(),'postWorkSha256':digest(post_work),'status':'PASS_SCOPED','finding':'No confirmed product finding.','scope':'Independent review of immutable S2A-REQ-044: archivePath capture, 148 frontend inputs/16 artifacts, copied-cache npm checks, local package resolution, typecheck, boundaries,79 units, four builds, artifact checks and17 affected browser cases at390/800/1280. Post-run actual worktree identity check 164/164 unchanged.','assessment':'Revised named-screen index and172 downstream owner rows independently checked; exactly ten inherited task joins remain unresolved. frontend/10 §§3–4 local announcement/error obligations verified in submitted package.','limits':'No real Auth/Files/backend/provider/financial/AT/device/locale/deployed proof; no U0 or substage acceptance. Both stale independence probes remain planned P2 repair. Initial reviewer identity helper scope weakness was corrected read-only and disclosed by B.','next':'Lead records this scoped disposition. S2B reviews P2 after confirmed repairs. Viewer4870 remains untouched.'}
save(OUT/'B044-DISPOSITION.json',disposition)
marker='## B044 independent disposition'
common=f'''\n\n## B044 independent disposition — {now}\n\nS2B report `{disposition['reportSha256']}` is fully read and independently carried here. **PASS_SCOPED — no confirmed product finding.** B captured and hash-checked all 1,226 request entries by `archivePath`, then independently ran copied-cache dependency setup, local package resolution, typecheck, boundaries, 79 units, four builds, artifacts and 17 affected browser tests across 390/800/1280. Post-run actual worktree identity check passed all 164 submitted source/artifact identities unchanged. B also verified the revised ten named-screen index and 172 downstream owner rows; exactly ten inherited joins remain unresolved. The local frontend/10 §§3–4 announcement/error duties are wired and checked at DOM/keyboard level; actual AT quality remains open. Initial reviewer identity-helper scope weakness was corrected read-only and disclosed, with no product finding. No real backend/Auth/Files/provider/financial/AT/device/locale/deployed proof; U0 and all substages remain OPEN. Both stale independence probes remain planned P2 repair.\n'''
files=[]
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [OUT.parent/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert marker.encode() not in before
  entry={'path':p.relative_to(ROOT).as_posix(),'beforeBytes':len(before),'beforeSha256':digest(p)}
  with p.open('a',encoding='utf-8',newline='') as f:f.write(common+'Child-specific carry: B044 is scoped independent review only; no stage acceptance or new gate.\n')
  entry.update(afterBytes=p.stat().st_size,afterSha256=digest(p));files.append(entry);assert p.read_bytes().startswith(before)
record={'recordedAt':now,'review':'B044','files':files,'allTenAppends':len(files)==10,'continuity':'REQ044 capture already sealed; this post-review continuity addendum does not mutate the immutable REQ044 snapshot.'}
save(OUT/'POST-REVIEW-044.json',record)
print(json.dumps({'reportSha256':disposition['reportSha256'],'appendedRecords':len(files),'status':disposition['status']}))
