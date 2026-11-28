"""Bind the four declared local fixture states to an explicit frozen action map."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
prior=OUT/'20260909T051543Z';inputs=json.loads((prior/'INPUT-MANIFEST.json').read_text());assert all(sha(FRONT/p)==h for p,h in inputs.items())
assert json.loads((prior/'RESULTS.json').read_text())['status']=='PASS_SCOPED'
paths=['apps/agent-portal/src/deposit-fixtures.ts','apps/agent-portal/src/DepositExamples.tsx'];rows=[]
for rel in paths:
 live=FRONT/rel;draft=OUT/'draft'/rel;assert sha(live)==sha(draft);text=live.read_text(encoding='utf-8');before=sha(live)
 if rel.endswith('deposit-fixtures.ts'):
  text+="\n/** Only the four declared local states are covered; server CAS/authority remains an integration gate. */\nexport type DepositReviewKind='exact'|'custom'|'pnf';\nexport const depositReviewActions:Readonly<Record<DepositReviewFixture['status'],readonly DepositReviewKind[]>>=Object.freeze({\n PAYMENT_SUBMITTED:Object.freeze(['exact','custom','pnf'] as const),\n AWAITING_PAYMENT:Object.freeze([]),EXPIRED:Object.freeze([]),PAYMENT_NOT_FOUND:Object.freeze([])\n});\n"
 else:
  changes=[("import {depositFixtures,type DepositReviewFixture}","import {depositFixtures,depositReviewActions,type DepositReviewFixture,type DepositReviewKind as Kind}"),("type Kind='exact'|'custom'|'pnf';\n",''),("const actionable=record.status==='PAYMENT_SUBMITTED';","const actions=depositReviewActions[record.status],actionable=actions.length>0;"),("<Button disabled={!record.fresh} onClick={()=>setKind('exact')}>{t('exactAction')}</Button><Button disabled={!record.fresh} onClick={()=>setKind('custom')}>{t('customAction')}</Button><Button disabled={!record.fresh} onClick={()=>setKind('pnf')}>{t('pnfAction')}</Button>","{actions.map(action=><Button key={action} disabled={!record.fresh} onClick={()=>setKind(action)}>{t(`${action}Action`)}</Button>)}")]
  for old,new in changes:assert text.count(old)==1,old;text=text.replace(old,new)
 for p in [live,draft]:p.write_text(text,encoding='utf-8')
 rows.append({'path':rel,'beforeSha256':before,'afterSha256':sha(live)})
(OUT/'FINAL-ACTION-MAP.json').write_text(json.dumps({'basis':'SRC071-U0034 requires availability from a constants map; final source inspection made the four declared local-state mappings explicit. Same three submitted actions and empty other-state sets, no new authority or behavior.','priorRun':'20260909T051543Z','priorResult':'97browser/30units/checks passed; retained as pre-map evidence','changes':rows,'remainingGate':'Only declared provisional fixture states, not complete generated domain map or authenticated enforcement','status':'FINAL_FULL_RUN_REQUIRED'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'changedFiles':len(rows)}))
