from pathlib import Path
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent;BASE=ROOT/'supervision/requests/S2A/S2A-REQ-033'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'SNAPSHOT-MANIFEST.json')=='d30ce5ad973a3ad4327f7c7361ce4a8e674dc26433f5563a626b5abed1bb6ba9';assert not (OUT/'DRAFT-CONTINUITY.json').exists()
now=datetime.datetime.now(datetime.timezone.utc).isoformat();rows=[]
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()
  with p.open('a',encoding='utf-8') as f:f.write(f'\n\n## Dynamic tab preparation034 — {now}\n\nREQ033 source-only role packet frozen407files manifestd30ce5ad973a3ad4327f7c7361ce4a8e674dc26433f5563a626b5abed1bb6ba9, sent directly to B and lead.12actors/12representatives/512rawcells/184contexts; no exhaustive role coverage or semantic facts. B033pending. B031/B032 and lead scoped local acceptances, all historical failures and real integration gates remain as recorded.\n\n034 begins a bounded shared Tabs repair after code inspection: removed active item or initial empty-to-populated items can leave every tab tabindex-1/no active panel. No runtime reproduction or patch yet; next isolated unchanged baseline, source-linked fix and focused keyboard/recovery/localization/layout tests. Caller owns permitted items and authority; no financial/backend/auth grant. Upload readiness/source review remains separate future work, not implemented here. PLAN records guessed-file and truncated-read qualifications. Software132inputs16artifacts/148identities still032; no current resource reservation,4870untouched. AllU0children, actual Auth/Files/provider/financial/AT/device/locale/runtime remainOPEN/NOT_GRANTED. Recordscope {p.relative_to(ROOT).as_posix()}.\n')
  rows.append({'path':p.relative_to(ROOT).as_posix(),'beforeBytes':len(before),'beforeSha256':hashlib.sha256(before).hexdigest(),'sha256':sha(p)})
(OUT/'DRAFT-CONTINUITY.json').write_text(json.dumps({'createdAt':now,'base':'S2A-REQ-033','records':rows,'planSha256':sha(OUT/'PLAN.md')},indent=2)+'\n',encoding='utf-8');print('034 initial preparation appended to all10 records')
