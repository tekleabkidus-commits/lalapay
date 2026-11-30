import React, {useLayoutEffect, useRef, useState} from 'react';
import {Button, Field, ResponsiveTable, StatusBadge} from '@lalapay/design-system';
import {compareUtcTimestamps, createTranslator, ledgerTypeLabels} from '@lalapay/shared-utils';
import {canReadAgentFloat, type AgentFloatView} from './agent-float';
import {admittedLedger, ownLedgerPage, type AgentLedgerRead} from './agent-ledger';

export const ledgerCopy={
  ...ledgerTypeLabels, title:'Posted ledger', date:'Posting date (UTC)', all:'All posting dates',
  empty:'No posted entries in this selection.', missing:'A verified ledger page is unavailable.',
  denied:'Ledger access unavailable.', asOf:'Account revision {revision} · Verified', seen:'Observed',stale:'Stale',
  table:'Posted entries, newest posting sequence first', time:'Posted at (UTC)', type:'Entry type', amount:'Signed amount',
  balance:'Balance after posting', reference:'Counterpart reference', attribution:'Attribution',system:'System',staff:'Staff',
  previous:'Newer ledger page', next:'Older ledger page',
};
export type LedgerCopyPack=Partial<Record<keyof typeof ledgerCopy,string>>;
type Translator=ReturnType<typeof createTranslator<typeof ledgerCopy>>;
function Instant({value}:{value:string}) {return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/,' UTC')}</time>;}
export function PostedLedger({view,read,copyPack}:{view:AgentFloatView|null;read:AgentLedgerRead|null;copyPack?:LedgerCopyPack}) {
  const t=createTranslator(ledgerCopy,copyPack);
  return <section id="posted-ledger" className="panel posted-ledger" aria-labelledby="posted-ledger-title">
    <h2 id="posted-ledger-title">{t('title')}</h2>
    {canReadAgentFloat(view)?<AccountHistory key={JSON.stringify([view.session,view.lifecycle,view.tenant,view.agent,view.account,view.currency,view.minorUnits])}
      view={view} read={read} t={t}/>:<p>{t('denied')}</p>}
  </section>;
}
function AccountHistory({view,read,t}:{view:AgentFloatView;read:AgentLedgerRead|null;t:Translator}) {
  // Only previously displayed public entries are retained within this admitted account session.
  const history=useRef(new Map<string,string>());
  const previous=useRef<Pick<AgentLedgerRead,'revision'|'asOf'|'observedAt'|'lastSequence'>|null>(null);
  const accepted=admittedLedger(view,read) && (!previous.current || (read.revision>=previous.current.revision
    && compareUtcTimestamps(read.asOf,previous.current.asOf)>=0 && compareUtcTimestamps(read.observedAt,previous.current.observedAt)>=0
    && (read.revision===previous.current.revision ? read.lastSequence===previous.current.lastSequence :
      BigInt(read.lastSequence)>=BigInt(previous.current.lastSequence))));
  useLayoutEffect(()=>{if (accepted) {
    const {revision,asOf,observedAt,lastSequence}=read; previous.current={revision,asOf,observedAt,lastSequence};
  }},[accepted,read]);
  if (!accepted) return <p role="status">{t('missing')}</p>;
  return <LedgerPages key={JSON.stringify([read.revision,read.asOf,read.observedAt,read.state])} view={view} read={read} history={history.current} t={t}/>;
}
function LedgerPages({view,read,t,history}:{view:AgentFloatView;read:AgentLedgerRead;t:Translator;history:Map<string,string>}) {
  const [date,setDate]=useState(''),[path,setPath]=useState<(string|null)[]>([null]);
  const candidate=ownLedgerPage(view,read,date||null,path);
  const stamps:[string,string][]=[];
  for (const segment of candidate?.trail ?? []) {
    for (const row of segment.rows) {
      const stamp=JSON.stringify(row);
      stamps.push(['id:'+row.id,stamp],['sequence:'+row.sequence,stamp]);
    }
    const pageKey=JSON.stringify([read.revision,read.asOf,date,segment.cursor]);
    stamps.push(['page:'+pageKey,JSON.stringify([segment.nextCursor,segment.rows.map(row=>row.sequence)])]);
  }
  const page=stamps.every(([key,stamp])=>!history.has(key) || history.get(key)===stamp)?candidate:null;
  useLayoutEffect(()=>{if (page) for (const [key,stamp] of stamps) history.set(key,stamp);},[page,stamps,history]);
  const selectDate=(newDate:string)=>{setDate(newDate);setPath([null]);};
  return <>
    <div className="ledger-dates"><Field label={t('date')} type="date" value={date} onChange={e=>selectDate(e.currentTarget.value)}/>
      <Button disabled={!date} onClick={()=>selectDate('')}>{t('all')}</Button></div>
    <div aria-live="polite">
      {page?<>
        <p className="hint">{read.state==='STALE' && <StatusBadge tone="warning" label={t('stale')}/>} {t('asOf',{revision:String(read.revision)})} <Instant value={read.asOf}/>
          {read.state==='STALE' && <> · {t('seen')} <Instant value={read.observedAt}/></>}</p>
        {page.rows.length?<ResponsiveTable caption={t('table')} columns={(['time','type','amount','balance','reference','attribution'] as const).map(key=>t(key))}
          rows={page.rows.map(row=>({key:row.id,cells:[<Instant value={row.postedAt}/>,t(row.entryType),row.amount,row.balanceAfter,row.reference??'—',
            row.attribution?t(row.attribution==='System'?'system':'staff'):'—']}))}/>:<p>{t('empty')}</p>}
      </>:<p>{t('missing')}</p>}
    </div>
    <div className="ledger-pages"><Button disabled={path.length===1} onClick={()=>setPath(path.slice(0,-1))}>{t('previous')}</Button>
      <Button disabled={!page?.nextCursor} onClick={()=>{if (page?.nextCursor) setPath([...path,page.nextCursor]);}}>{t('next')}</Button></div>
  </>;
}
