import {useId,useState} from 'react';
import {ChoiceField,Notice,ResponsiveTable} from '@lalapay/design-system';
import {createTranslator,floatFields,formatTimestamp} from '@lalapay/shared-utils';
import {staffFloatExamples} from './staff-float-fixtures';
import {staffFloat,type StaffFloatView} from './staff-float';
import './staff-agent-float.css';

export const staffFloatCopy={
 heading:'Agent float',example:'Staff float example',current:'Current account observation',replacement:'Updated account observation',
 zero:'Account with no active reservations',missing:'Missing hold evidence',restricted:'Balance access removed',
 unavailable:'Float unavailable',observed:'Observed at',revision:'Account revision',
 ledger_balance:'Balance',routing_exposure:'Reserved for assigned deposits',hard_hold:'Locked pending confirmation',available_float:'Available now',
 exposures:'Inspect active reservations',holds:'Inspect active holds',
 exposureTable:'Assigned deposits reserving float',holdTable:'Deposits with float locked pending confirmation',
 reference:'Deposit reference',source:'Deposit source',amount:'Amount',routed:'Routed deposit',manual:'Manual deposit',
 emptyExposure:'No active routing exposures.',emptyHold:'No active float holds.',detailUnavailable:'Component evidence unavailable.'
} as const;
type CopyPack=Partial<Record<keyof typeof staffFloatCopy,string>>;
type Example=keyof typeof staffFloatExamples;

export function StaffAgentFloat({view,copyPack}:{view?:StaffFloatView|null;copyPack?:CopyPack}){
 const t=createTranslator(staffFloatCopy,copyPack),title=useId();
 const [example,setExample]=useState<Example>('current');
 const selected=view===undefined?staffFloatExamples[example]:view;
 const display=staffFloat(selected);
 return <section id="staff-agent-float" aria-labelledby={title} className="panel spaced-panel staff-agent-float">
  <h2 id={title}>{t('heading')}</h2>
  {view===undefined&&<ChoiceField label={t('example')} value={example} onChange={choice=>setExample(choice as Example)}
   options={(Object.keys(staffFloatExamples) as Example[]).map(value=>({value,label:t(value)}))}/>}
  {display&&selected?<div key={JSON.stringify([selected.selected.tenant,selected.selected.staff,selected.selected.session,selected.selected.agent,selected.selected.account,display.revision,display.asOf,example])}>
   <h3>{display.agentReference}</h3>
   <p>{t('observed')} <time dateTime={display.asOf}>{formatTimestamp(display.asOf,'UTC')} UTC</time> · {t('revision')} {display.revision}</p>
   <dl className="staff-float-balances">{floatFields.map(field=><div key={field}><dt>{t(field)}</dt><dd>{display.balances[field]}</dd></div>)}</dl>
   {(['routing_exposure','hard_hold'] as const).map(component=>{
    const exposure=component==='routing_exposure',items=display[component];
    return <details key={component} className="float-inspection"><summary>{t(exposure?'exposures':'holds')}</summary>
     {items===null?<p role="status">{t('detailUnavailable')}</p>:items.length===0?<p>{t(exposure?'emptyExposure':'emptyHold')}</p>:
      <ResponsiveTable caption={t(exposure?'exposureTable':'holdTable')} columns={[t('reference'),t('source'),t('amount')]}
       rows={items.map(row=>({key:row.publicReference,cells:[row.publicReference,t(row.source==='DEPOSIT'?'routed':'manual'),row.amount]}))}/>}
    </details>;
   })}
  </div>:<Notice title={t('unavailable')}/>}
 </section>;
}
