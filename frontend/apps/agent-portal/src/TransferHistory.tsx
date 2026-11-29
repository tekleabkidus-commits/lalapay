import React,{useLayoutEffect,useRef,useState} from 'react';
import {Button,StatusBadge} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {canReadAgentFloat,type AgentFloatView} from './agent-float';
import {continuesTransfers,ownTransfers,type AgentTransferRead,type TransferHistory as History} from './transfer-history';

export const transferCopy={
  title:'Float transfer history',denied:'Transfer history access unavailable.',missing:'A verified transfer history is unavailable.',
  missingPage:'This transfer history page is unavailable.',
  empty:'No posted transfers in this period.',off:'New transfers are disabled. Your posted receipts remain available.',
  from:'From',verified:'Verified through',stale:'Stale',observed:'Observed',outgoing:'Outgoing',incoming:'Incoming',
  counterparty:'Counterparty',gross:'Gross transfer amount',posted:'Posted at',leg:'Your ledger entry',operation:'Posting reference',
  balance:'Your balance after the transfer entry',evaluated:'Recipient recovery was evaluated.',recovered:'Recovered from your account',
  resulting:'Your balance after recovery',older:'Older transfers',newer:'Newer transfers',
};
type Copy=ReturnType<typeof createTranslator<typeof transferCopy>>;
function At({value}:{value:string}) {
  return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/,' UTC')}</time>;
}
export function TransferHistory({view,read,copyPack}:{view:AgentFloatView|null;read:AgentTransferRead|null;copyPack?:Partial<typeof transferCopy>}) {
  const t=createTranslator(transferCopy,copyPack);
  return <section className="panel funding-history" id="transfer-history" aria-labelledby="transfer-history-title">
    <h2 id="transfer-history-title">{t('title')}</h2>
    {canReadAgentFloat(view)?<AccountTransfers key={JSON.stringify([view.realm,view.session,view.lifecycle,view.tenant,view.agent,
      view.account,view.currency,view.minorUnits])} view={view} read={read} t={t}/>:<p role="status">{t('denied')}</p>}
  </section>;
}
function AccountTransfers({view,read,t}:{view:AgentFloatView;read:AgentTransferRead|null;t:Copy}) {
  const previous=useRef<History|null>(null);
  const retained=useRef(new Map<string,string>());
  const candidate=ownTransfers(view,read,retained.current);
  const verified=candidate && continuesTransfers(previous.current,candidate)?candidate:null;
  useLayoutEffect(()=>{if (verified) {
    previous.current=verified;
    for (const [key,value] of verified.bindings) retained.current.set(key,value);
  }},[verified]);
  if (!verified) return <p role="status">{t('missing')}</p>;
  return <HistoryPages key={JSON.stringify([verified.revision,verified.asOf,verified.observedAt])} history={verified} t={t}/>;
}
function HistoryPages({history,t}:{history:History;t:Copy}) {
  const [index,setIndex]=useState(0);
  const lastIndex=history.pages.length-1+(history.olderUnavailable?1:0);
  const current=Math.min(index,lastIndex), page=history.pages[current];
  return <>
    <p className="hint">{history.stale && <StatusBadge tone="warning" label={t('stale')}/>} {t('from')} <At value={history.from}/>
      {' · '}{t('verified')} <At value={history.asOf}/>{history.stale && <> · {t('observed')} <At value={history.observedAt}/></>}</p>
    {!history.creationEnabled && <p>{t('off')}</p>}
    <div aria-live="polite">{!page?<p>{t('missingPage')}</p>:page.length?page.map(row=><article key={row.reference}>
      <h3>{t(row.direction==='OUT'?'outgoing':'incoming')} · {row.reference}</h3>
      <dl className="funding-summary">
        <div><dt>{t('counterparty')}</dt><dd>{row.party}</dd></div>
        <div><dt>{t('posted')}</dt><dd><At value={row.postedAt}/></dd></div>
        <div><dt>{t('gross')}</dt><dd>{row.gross}</dd></div>
        <div><dt>{t('leg')}</dt><dd>{row.signed}</dd></div>
        <div><dt>{t('operation')}</dt><dd>{row.operationReference}</dd></div>
        <div><dt>{t('balance')}</dt><dd>{row.balance}</dd></div>
        {row.exact && <><div><dt>{t('recovered')}</dt><dd>{row.exact.amount}</dd></div>
          <div><dt>{t('resulting')}</dt><dd>{row.exact.balance}</dd></div></>}
      </dl>
      {row.evaluated && <p>{t('evaluated')}</p>}
    </article>):<p>{t('empty')}</p>}</div>
    {lastIndex>0 && <div className="ledger-pages">
      <Button disabled={current===0} onClick={()=>setIndex(current-1)}>{t('newer')}</Button>
      <Button disabled={current>=lastIndex} onClick={()=>setIndex(current+1)}>{t('older')}</Button>
    </div>}
  </>;
}
