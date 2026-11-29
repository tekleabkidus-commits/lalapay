import {AssignmentFacts} from './AssignmentFacts';
import {useEffect,useId,useRef,useState} from 'react';
import {Button,ChoiceField,DangerousDialog,AmountField,Field,ErrorSummary,Notice} from '@lalapay/design-system';
import {mapProblem,type ProblemCopyPack} from '@lalapay/api-client';
import {createTranslator,formatMoney,tryFormatTimestamp} from '@lalapay/shared-utils';
import {depositCopy} from './deposit-copy';
import {depositFixtures,depositReviewActions,type DepositReviewFixture,type DepositReviewKind as Kind} from './deposit-fixtures';
export function DepositExamples({copyPack,fixture,problemCopy}:{copyPack?:Partial<Record<keyof typeof depositCopy,string>>;fixture?:DepositReviewFixture;problemCopy?:ProblemCopyPack}){
 const t=createTranslator(depositCopy,copyPack),[choice,setChoice]=useState<keyof typeof depositFixtures>('downward');const record:DepositReviewFixture=fixture??depositFixtures[choice];
 const [kind,setKind]=useState<Kind|null>(null),[amount,setAmount]=useState(record.confirmed),[note,setNote]=useState(''),[result,setResult]=useState<string|null>(null);const heading=useRef<HTMLHeadingElement>(null),amountId=useId();
 useEffect(()=>{setAmount(record.confirmed);setNote('');},[record.reference]);
 const actions=depositReviewActions[record.status],actionable=actions.length>0;
 useEffect(()=>{if(kind&&!actionable){setKind(null);queueMicrotask(()=>heading.current?.focus());}},[kind,actionable]);
 const money=(value:string)=>formatMoney(value,record.currency),validAmount=/^\d+(?:\.\d+)?$/.test(amount)&&!/^0+(?:\.0+)?$/.test(amount);
 const matches=validAmount&&amount===record.confirmed;
 const customConsequence=t(record.direction==='DOWNWARD'?'downwardConsequence':'upwardConsequence',{confirmed:money(record.confirmed),delta:money(record.delta),available:money(record.available)});
 const suppliedConsequence=kind==='pnf'?t('pnfConsequence'):kind==='exact'?t('exactConsequence',{amount:money(record.requested)}):customConsequence;
 const consequence=kind==='custom'&&!matches?t('pendingConsequence'):suppliedConsequence;
 const affirmation=t(kind==='pnf'?'verifiedPnf':kind==='exact'?'verifiedExact':'verifiedCustom');
 const problem=record.problem?mapProblem({code:record.problem.code,correlation_id:'fixture-support-reference'},[],problemCopy):null;
 const resetTime=tryFormatTimestamp(record.problem?.windowEndsAt,record.timeZone);
 const stateLabel=t(record.status==='AWAITING_PAYMENT'?'awaitingState':record.status==='EXPIRED'?'expiredState':record.status==='PAYMENT_NOT_FOUND'?'pnfState':'submitted');
 return <section id="deposit-dialog-examples" className="panel spaced-panel"><h2 ref={heading} tabIndex={-1}>{t('heading')}</h2><p>{t('intro')}</p>
  {!fixture&&<ChoiceField label={t('scenario')} value={choice} onChange={value=>setChoice(value as keyof typeof depositFixtures)} options={(Object.keys(depositFixtures) as (keyof typeof depositFixtures)[]).map(value=>({value,label:t(value)}))}/>}
  <AssignmentFacts status={stateLabel} fields={[[t('reference'),record.reference],[t('requested'),money(record.requested)],[t('player'),record.maskedPlayer],[t('method'),t(record.method==='wallet'?'mobileMoney':'bankTransfer')]]}/><p>{t('snapshot')}</p>
  {!record.fresh&&<Notice title={t('staleTitle')} tone="warning">{t('staleBody')}</Notice>}
  {actionable?<><p className="hint">{t('cashFacts')}</p><div className="inline">{actions.map(action=><Button key={action} disabled={!record.fresh} onClick={()=>setKind(action)}>{t(`${action}Action`)}</Button>)}</div></>:<Notice title={stateLabel}>{record.status==='AWAITING_PAYMENT'?t('awaitingBody'):<><p>{t('terminalBody')}</p><p>{t('lateGate')}</p></>}</Notice>}
  <p role="status" aria-label={t('resultLabel')}>{result?t('result',{reference:result}):''}</p>
  <DangerousDialog open={kind!==null&&actionable} reviewedContextId={JSON.stringify([record,kind,suppliedConsequence,t('pendingConsequence'),affirmation,t(record.method==='wallet'?'mobileMoney':'bankTransfer')])} editableContextId={JSON.stringify([amount,note,consequence])}
   title={t(kind==='pnf'?'pnfTitle':kind==='exact'?'exactTitle':'customTitle')} consequence={consequence} affirmation={affirmation} auditNotice={t('audit')} cancelLabel={t('cancel')} confirmLabel={t('confirm')} confirmDisabled={!record.fresh||(kind==='custom'&&(!matches||!!problem))}
   context={<><p><strong>{record.reference} · {money(record.requested)}</strong></p><p>{record.maskedPlayer} · {t(record.method==='wallet'?'mobileMoney':'bankTransfer')}</p>
    {kind==='custom'&&<>{!validAmount&&<ErrorSummary title={t('invalidTitle')} errors={[{id:amountId,text:t('invalidAmount')}]}/>}<AmountField id={amountId} label={t('amount')} hint={t('amountHint')} required value={amount} onChange={event=>setAmount(event.target.value)} error={!validAmount?t('invalidAmount'):problem?.title}/>
     {problem&&<Notice title={problem.title} tone="warning"><p>{problem.guidance}</p><p>{t('available')}: {money(record.available)}</p>{record.problem?.bound&&<p>{t('bound')}: {money(record.problem.bound)}</p>}{record.problem?.limitKey&&<p>{t('limit')}: {record.problem.limitKey}</p>}{(record.problem?.windowEndsAt||record.problem?.code==='CAP_EXCEEDED')&&<p>{resetTime?t('resets',{time:resetTime}):t('resetUnavailable')}</p>}<p>{t('rejectedReserve')}</p><p>{t('cashFacts')}</p>{record.problem?.code==='CAP_EXCEEDED'&&<p>{t('support')}</p>}<details><summary>{t('supportDetails')}</summary><p>{problem.supportCorrelationId}</p></details></Notice>}</>}
    {kind==='pnf'&&<Field label={t('note')} hint={t('noteHint')} value={note} onChange={event=>setNote(event.target.value)}/>}{!record.fresh&&<Notice title={t('staleTitle')} tone="warning">{t('staleBody')}</Notice>}
   </>}
   onClose={()=>setKind(null)} onConfirm={()=>{if(actionable&&record.fresh&&(kind!=='custom'||(matches&&!problem))){setResult(record.reference);setKind(null);}}}/>
 </section>;
}
