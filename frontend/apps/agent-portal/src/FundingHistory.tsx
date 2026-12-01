import React,{useLayoutEffect,useRef,useState} from 'react';
import {ChoiceField,StatusBadge} from '@lalapay/design-system';
import {decodeFundingObservation,type FundingObservationInput} from '@lalapay/api-client';
import {createTranslator,formatMoney,fundingStatuses} from '@lalapay/shared-utils';
import {agentFloatExamples,canReadAgentFloat,type AgentFloatView} from './agent-float';
import {continuesFundingHistory,exampleFundingRead,fundingPostingBindings,ownFundingHistory,type AgentFundingRead,type FundingExample} from './funding-history';

export const fundingHistoryCopy={...fundingStatuses,title:'Funding request history',example:'Funding history example',
  current:'Current requests',earlier:'Earlier observation',stale:'Saved request history',off:'New requests disabled',missing:'History unavailable',
  denied:'Funding request history access unavailable.',unavailable:'A verified funding request history is unavailable.',
  empty:'No funding requests in this verified history.',select:'Funding request',TOPUP:'Top-up',CASHOUT:'Cash-out',asOf:'Verified',
  observed:'Observed',staleLabel:'Stale',disabled:'New top-ups and cash-outs are disabled. Existing requests remain visible.',
  amount:'Requested amount',status:'Request status',direction:'Direction',timeline:'Request timeline',first:'First approval recorded',
  closure:'Ledger posting',posted:'Posted',operation:'Posting reference',
  ADMIN_TOPUP:'Staff top-up',ADMIN_DEDUCTION:'Staff deduction',reason:'Reason for rejection',reuse:'You may resubmit with the same proof.',
  recorded:'Approval recorded',posting:'Float posting recorded',noPosting:'No float posting is recorded for this request.',updated:'Last updated',
  blocked:'This proof cannot be used again.'};
type Pack=Partial<Record<keyof typeof fundingHistoryCopy,string>>;
type T=ReturnType<typeof createTranslator<typeof fundingHistoryCopy>>;
function At({value}:{value:string}) {return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/,' UTC')}</time>;}
export function FundingHistory({view,read,account,copyPack,currentRequest}:{view:AgentFloatView|null;read?:AgentFundingRead|null;
  account?:keyof typeof agentFloatExamples;copyPack?:Pack;currentRequest?:FundingObservationInput}) {
  const t=createTranslator(fundingHistoryCopy,copyPack),[example,setExample]=useState<FundingExample>('current');
  if (currentRequest !== undefined) {
    const row=decodeFundingObservation(currentRequest,'agent');
    return <section id="funding-history" className="panel funding-history" aria-labelledby="funding-history-title">
      <h2 id="funding-history-title">{t('title')}</h2>
      {row ? <><h3>{row.reference}</h3><StatusBadge label={t(row.status==='APPROVED'?'recorded':row.status)}/>
        <dl className="funding-summary">
          <div><dt>{t('direction')}</dt><dd>{t(row.kind)}</dd></div>
          <div><dt>{t('amount')}</dt><dd>{formatMoney(row.amount,row.currency)}</dd></div>
          <div><dt>{t('updated')}</dt><dd><At value={row.updatedAt}/></dd></div>
        </dl><p>{t(row.posted?'posting':'noPosting')}</p>
        {row.resubmittable!==null && <p>{t(row.resubmittable?'reuse':'blocked')}</p>}</>
        : <p role="status">{t('unavailable')}</p>}
    </section>;
  }
  const demo=read===undefined && account!==undefined;
  const source=demo?exampleFundingRead(account,example):read??null;
  return <section id="funding-history" className="panel funding-history" aria-labelledby="funding-history-title">
    <h2 id="funding-history-title">{t('title')}</h2>
    {canReadAgentFloat(view)?<>
      {demo && <ChoiceField label={t('example')} value={example} options={(['current','earlier','stale','off','missing'] as const).map(value=>({value,label:t(value)}))}
        onChange={v=>setExample(v as FundingExample)}/>}
      <OwnHistory key={JSON.stringify([demo?example:null,view.session,view.lifecycle,view.tenant,view.agent,view.account,view.currency,view.minorUnits])}
        view={view} read={source} t={t}/>
    </>:<p>{t('denied')}</p>}
  </section>;
}
function OwnHistory({view,read,t}:{view:AgentFloatView;read:AgentFundingRead|null;t:T}) {
  const candidate=ownFundingHistory(view,read),last=useRef<ReturnType<typeof ownFundingHistory>>(null);
  const links=useRef(new Map<string,string>()),bindings=candidate && read?fundingPostingBindings(read):null;
  const data=candidate && bindings && (!last.current || (continuesFundingHistory(last.current,candidate)
    && [...links.current].every(([ref,value])=>bindings.get(ref)===value)))?candidate:null;
  useLayoutEffect(()=>{if (data && bindings) {last.current=data;links.current=bindings;}},[data,bindings]);
  const [selected,setSelected]=useState('');
  if (!data) return <p role="status">{t('unavailable')}</p>;
  const row=data.rows.find(item=>item.reference===selected)??data.rows[0];
  return <>
    <p className="hint">{data.stale && <StatusBadge tone="warning" label={t('staleLabel')}/>} {t('asOf')} <At value={data.asOf}/>
      {data.stale && <> · {t('observed')} <At value={data.observedAt}/></>}</p>
    {data.creationDisabled && <p>{t('disabled')}</p>}
    {row?<>
      <ChoiceField label={t('select')} value={row.reference} onChange={setSelected}
        options={data.rows.map(item=>({value:item.reference,label:[t(item.kind),item.amount,t(item.status),item.reference].join(' · ')}))}/>
      <div aria-live="polite">
        <h3>{row.reference}</h3>
        <dl className="funding-summary"><div><dt>{t('direction')}</dt><dd>{t(row.kind)}</dd></div>
          <div><dt>{t('amount')}</dt><dd>{row.amount}</dd></div><div><dt>{t('status')}</dt><dd>{t(row.status)}</dd></div></dl>
        <h4>{t('timeline')}</h4>
        <ol>{row.timeline.map((event,i)=><li key={i}>{t(event.status==='APPROVED'?'first':event.status)} · <At value={event.at}/></li>)}</ol>
        {row.rejection && <><h4>{t('reason')}</h4><p>{row.rejection.reason}</p><p>{t(row.rejection.resubmittable?'reuse':'blocked')}</p></>}
        {row.execution && <><h4>{t('closure')}</h4><p>{t(row.execution.entryType)} · {row.execution.amount}</p>
          <p>{t('posted')} <At value={row.execution.executedAt}/></p><p>{t('operation')} <strong>{row.execution.operationReference}</strong></p></>}
      </div>
    </>:<p>{t('empty')}</p>}
  </>;
}
