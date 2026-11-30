import React,{useLayoutEffect,useRef} from 'react';
import {ResponsiveTable,StatusBadge} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {agentFloatSnapshot,canReadAgentFloat,continuesFloatAccount,type AcceptedFloat,type AgentFloatView} from './agent-float';
import {componentKinds,ownFloatComponents,type AgentComponents,type FloatComponent} from './float-components';

export const componentCopy={
  title:'Float component details',routing_exposure:'Reserved deposits',hard_hold:'Pending confirmation holds',exposureTable:'Active routing exposures',
  holdTable:'Active holds by source',reference:'Source reference',source:'Source',amount:'Amount',routed:'Routed deposit',manual:'Manual deposit',
  emptyExposures:'No active routing exposures.',emptyHolds:'No active holds.',missing:'Verified details are unavailable.',
  denied:'Float account access unavailable.',stale:'Stale',verified:'Account revision {version} · Last verified',observed:'Observed',
};
type Pack=Partial<Record<keyof typeof componentCopy,string>>;
type Details=NonNullable<ReturnType<typeof ownFloatComponents>>;
type History={account:AcceptedFloat;groups:Partial<Record<FloatComponent,string>>};
function stamp(rows:NonNullable<Details[FloatComponent]>) {
  return JSON.stringify(rows.map(row=>JSON.stringify([row.reference,row.source,row.amount])).sort());
}
function Instant({value}:{value:string}) {return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/,' UTC')}</time>;}
export function FloatComponentDetails({view,read,copyPack}:{view:AgentFloatView|null;read:AgentComponents|null;copyPack?:Pack}) {
  const t=createTranslator(componentCopy,copyPack);
  return <section id="float-components" className="panel float-components" aria-labelledby="float-components-title">
    <h2 id="float-components-title">{t('title')}</h2>
    {canReadAgentFloat(view)?<DetailsForAccount key={JSON.stringify([view.tenant,view.agent,view.account,view.currency,view.minorUnits,view.session,view.lifecycle])}
      view={view} read={read} t={t}/>:<p>{t('denied')}</p>}
  </section>;
}
function DetailsForAccount({view,read,t}:{view:AgentFloatView;read:AgentComponents|null;t:ReturnType<typeof createTranslator<typeof componentCopy>>}) {
  const history=useRef<History|null>(null),previous=history.current,candidate=agentFloatSnapshot(view);
  const account=candidate && continuesFloatAccount(previous?.account??null,candidate)?candidate:null;
  const groups=account?ownFloatComponents(view,read):null;
  const known=account && previous?.account.revision===account.revision?{...previous.groups}:{};
  for (const kind of componentKinds) {
    const rows=groups?.[kind];
    if (groups && rows) {
      const current=stamp(rows);
      if (known[kind]!==undefined && known[kind]!==current) groups[kind]=null;
      else known[kind]=current;
    }
  }
  useLayoutEffect(()=>{if (account) history.current={account,groups:known};});
  if (!account || !groups) return <p role="status">{t('missing')}</p>;
  return <>
    <p className="hint">{account.stale && <StatusBadge label={t('stale')} tone="warning"/>} {t('verified',{version:String(account.revision)})} <Instant value={account.asOf}/>
      {account.stale && <> · {t('observed')} <Instant value={account.observedAt}/></>}</p>
    {componentKinds.map(kind=>{
      const rows=groups[kind],exposure=kind==='routing_exposure';
      return <details key={kind} className="float-component">
        <summary>{t(kind)}</summary>
        {rows===null?<p role="status">{t('missing')}</p>:rows.length===0?<p>{t(exposure?'emptyExposures':'emptyHolds')}</p>:
          <ResponsiveTable caption={t(exposure?'exposureTable':'holdTable')} columns={[t('reference'),t('source'),t('amount')]}
            rows={rows.map(row=>({key:row.reference,cells:[row.reference,t(row.source==='DEPOSIT'?'routed':'manual'),row.amount]}))}/>}
      </details>;
    })}
  </>;
}
