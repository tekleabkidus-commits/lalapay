import React, {useLayoutEffect, useRef} from 'react';
import {ChoiceField, StatusBadge} from '@lalapay/design-system';
import {compareUtcTimestamps, createTranslator, floatFields} from '@lalapay/shared-utils';
import {agentFloatExamples, agentFloatSnapshot, canReadAgentFloat, type AgentFloatView} from './agent-float';
import './float-overview.css';

export const floatCopy = {
  title:'Digital float', example:'Float account example', current:'Current account', replacement:'Refreshed account',
  zero:'Verified zero account', stale:'Saved account observation', unavailable:'Account observation unavailable', switched:'Account session changed',
  suspended:'Permitted suspended session', revoked:'Account access removed', deniedText:'Float account access unavailable.',
  missingText:'A verified float account observation is unavailable.', suspensionText:'Your agent account is suspended. This view is read-only.',
  ledger_balance:'Balance', routing_exposure:'Reserved for assigned deposits', hard_hold:'Locked pending confirmation', available_float:'Available now',
  revision:'Account revision {version}', verified:'Last verified', staleLabel:'Stale', observed:'Observed',
};
type Pack = Partial<Record<keyof typeof floatCopy,string>>;
type Example = keyof typeof agentFloatExamples;
function Time({value}:{value:string}) {
  return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/, ' UTC')}</time>;
}
export function FloatOverview({view,copyPack={},example,setExample}:{view?:AgentFloatView|null;copyPack?:Pack;example:Example;setExample:(example:Example)=>void}) {
  const t=createTranslator(floatCopy,copyPack);
  const selected=view===undefined?agentFloatExamples[example]:view;
  const authorized=canReadAgentFloat(selected);
  return <section id="float-overview" className="panel float-overview" aria-labelledby="float-overview-title">
    <h2 id="float-overview-title">{t('title')}</h2>
    {view===undefined && <ChoiceField label={t('example')} value={example}
      options={(Object.keys(agentFloatExamples) as Example[]).map(key=>({value:key,label:t(key)}))} onChange={v=>setExample(v as Example)}/>}
    <div aria-live="polite">
      {authorized ? <AccountValues key={JSON.stringify([view===undefined?example:null,selected.tenant,selected.agent,selected.account,
        selected.currency,selected.minorUnits,selected.session])} view={selected} t={t}/> : <p>{t('deniedText')}</p>}
    </div>
  </section>;
}

// Track the last accepted observation only within this mounted session/account. A late read cannot roll the display back.
function AccountValues({view,t}:{view:AgentFloatView;t:ReturnType<typeof createTranslator<typeof floatCopy>>}) {
  const candidate=agentFloatSnapshot(view);
  const accepted=useRef<ReturnType<typeof agentFloatSnapshot>>(null), previous=accepted.current;
  const result=candidate && (!previous || (candidate.revision>=previous.revision
    && compareUtcTimestamps(candidate.asOf,previous.asOf)>=0 && compareUtcTimestamps(candidate.observedAt,previous.observedAt)>=0
    && (candidate.revision!==previous.revision || floatFields.every(field=>candidate.amounts[field]===previous.amounts[field]))))
    ? candidate : null;
  useLayoutEffect(()=>{ if (result) accepted.current=result; });
  return <>
    {view.lifecycle==='SUSPENDED' && <p>{t('suspensionText')}</p>}
    {result ? <>
      {result.stale && <StatusBadge label={t('staleLabel')} tone="warning"/>}
      <dl className="float-amounts">
        <div className="float-headline"><dt>{t('available_float')}</dt><dd>{result.amounts.available_float}</dd></div>
        {(['ledger_balance','routing_exposure','hard_hold'] as const).map(field=><div key={field}><dt>{t(field)}</dt><dd>{result.amounts[field]}</dd></div>)}
      </dl>
      <p className="hint">{t('revision',{version:String(result.revision)})} · {t('verified')} <Time value={result.asOf}/>
        {result.stale && <> · {t('observed')} <Time value={result.observedAt}/></>}</p>
    </> : <p>{t('missingText')}</p>}
  </>;
}
