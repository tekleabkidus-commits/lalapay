import React,{useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,ResponsiveTable,StatusBadge} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {depositWindows} from './staff-deposit-fixtures';
import {canReadDeposits,depositRows,utc,type DepositWindow} from './staff-deposit-projection';

const copy={
  title:'Deposits',description:'Review pending deposits and exact confirmations for the sample tenant.',
  example:'Deposit worklist example',current:'Current sample',stale:'Last known sample',empty:'Empty worklist',
  listOnly:'List access only',denied:'Access removed',unavailable:'Deposit worklist unavailable',
  needAccess:'Tenant staff deposit access is required.',list:'Tenant deposit worklist',filter:'Deposit status',
  all:'All available statuses',AWAITING_PAYMENT:'Awaiting payment',PAYMENT_SUBMITTED:'Payment submitted',CONFIRMED:'Confirmed',
  emptySelection:'No deposits in this selection.',reference:'Deposit',requested:'Requested amount',confirmed:'Confirmed amount',
  notConfirmed:'Confirmation outstanding',method:'Payment method',bank:'Bank transfer',wallet:'Mobile money',agent:'Assigned agent',
  maskedPlayer:'Masked player',details:'Details',inspect:'Inspect',inspectRef:'Inspect {ref}',observed:'Observed at',
  history:'Recorded history',assigned:'Assigned',submitted:'Payment submitted',final:'Confirmation recorded',
  timing:'Timer',noTimer:'No active timer',paymentDeadline:'Payment window ends',submissionDeadline:'Submission SLA deadline',back:'Back to deposit worklist',
  staleHelp:'These amounts and statuses are from the last observation.',detailsRestricted:'Deposit detail access is required.',
};
type Translate=ReturnType<typeof createTranslator<typeof copy>>;
type Scenario=keyof typeof depositWindows;
const states=['all','AWAITING_PAYMENT','PAYMENT_SUBMITTED','CONFIRMED'] as const;
function Timestamp({at}:{at:string}) {
  return <time dateTime={at}>{utc(at)} UTC</time>;
}

export function StaffDeposits({view,copyPack}:{view?:DepositWindow|null;copyPack?:Partial<typeof copy>}) {
  const [scenario,setScenario]=useState<Scenario>('current');
  const current=view===undefined ? depositWindows[scenario] : view;
  const t=createTranslator(copy,copyPack);
  return <section id="staff-deposits" aria-label={t('title')} className="panel spaced-panel reason-catalog">
    <h2>{t('title')}</h2><p>{t('description')}</p>
    {view===undefined && <ChoiceField label={t('example')} value={scenario}
      options={(Object.keys(depositWindows) as Scenario[]).map(key=>({value:key,label:t(key)}))}
      onChange={key=>setScenario(Object.hasOwn(depositWindows,key)? key as Scenario : 'denied')}/>}
    {canReadDeposits(current)
      ? <Worklist view={current} t={t} key={JSON.stringify([current.tenant,current.staff,current.revision])}/>
      : <Notice title={t('unavailable')}>{t('needAccess')}</Notice>}
  </section>;
}

function Worklist({view,t}:{view:DepositWindow;t:Translate}) {
  const [filter,setFilter]=useState('all');
  const [selected,setSelected]=useState<string|null>(null);
  const root=useRef<HTMLDivElement>(null),heading=useRef<HTMLHeadingElement>(null),opener=useRef<string|null>(null);
  const rows=depositRows(view).filter(({row})=>filter==='all'||row.state===filter);
  const canOpen=view.fresh&&view.grants.includes('deposits.view_details');
  const detail=canOpen ? rows.find(({row})=>row.reference===selected) : undefined;
  useLayoutEffect(()=>{
    if(selected&&!detail){setSelected(null);return;}
    if(detail){heading.current?.focus();return;}
    if(opener.current){
      const button=Array.from(root.current?.querySelectorAll<HTMLButtonElement>('button[data-deposit]')??[])
        .find(item=>!item.disabled&&item.dataset.deposit===opener.current);
      (button??heading.current)?.focus();
      opener.current=null;
    }
  },[selected,detail?.row.reference]);

  const observation=<p>{t('observed')} <Timestamp at={view.observedAt}/></p>;
  if(detail){
    const {row,requested,confirmed}=detail;
    return <div><h3 ref={heading} tabIndex={-1}>{row.reference}</h3>
      <StatusBadge label={t(row.state)}/>{observation}
      <dl className="reason-facts">
        <div><dt>{t('requested')}</dt><dd>{requested}</dd></div>
        <div><dt>{t('confirmed')}</dt><dd>{confirmed??t('notConfirmed')}</dd></div>
        <div><dt>{t('method')}</dt><dd>{t(row.method)}</dd></div>
        <div><dt>{t('agent')}</dt><dd>{row.agentRef}</dd></div>
        <div><dt>{t('maskedPlayer')}</dt><dd>{row.maskedPlayer}</dd></div>
        {row.deadline&&<div><dt>{t(row.state==='AWAITING_PAYMENT'?'paymentDeadline':'submissionDeadline')}</dt>
          <dd><Timestamp at={row.deadline}/></dd></div>}
      </dl>
      <h4>{t('history')}</h4><ol>
        <li>{t('assigned')} · <Timestamp at={row.assignedAt}/></li>
        {row.submittedAt&&<li>{t('submitted')} · <Timestamp at={row.submittedAt}/></li>}
        {row.receipt&&<li>{t('final')} · <Timestamp at={row.receipt.at}/></li>}
      </ol>
      <Button onClick={()=>setSelected(null)}>{t('back')}</Button>
    </div>;
  }
  return <div ref={root}><h3 tabIndex={-1} ref={heading}>{t('list')}</h3>{observation}
    <ChoiceField label={t('filter')} value={filter} onChange={setFilter} options={states.map(key=>({value:key,label:t(key)}))}/>
    {!view.fresh&&<p>{t('staleHelp')}</p>}
    {view.fresh&&!canOpen&&<p>{t('detailsRestricted')}</p>}
    {rows.length===0 ? <p>{t('emptySelection')}</p> :
      <ResponsiveTable caption={t('list')} columns={[t('reference'),t('requested'),t('confirmed'),t('agent'),t('timing'),t('details')]}
        rows={rows.map(({row,requested,confirmed})=>({key:row.reference,cells:[
          <><strong>{row.reference}</strong><div><StatusBadge label={t(row.state)}/></div></>,
          <>{requested}<div>{t(row.method)}</div></>,confirmed??t('notConfirmed'),
          <>{row.agentRef}<div>{row.maskedPlayer}</div></>,
          row.deadline ? <>{t(row.state==='AWAITING_PAYMENT'?'paymentDeadline':'submissionDeadline')}<div><Timestamp at={row.deadline}/></div></> : t('noTimer'),
          <Button data-deposit={row.reference} disabled={!canOpen} aria-label={t('inspectRef',{ref:row.reference})}
            onClick={()=>{opener.current=row.reference;setSelected(row.reference);}}>{t('inspect')}</Button>
        ]}))}/>}
  </div>;
}
