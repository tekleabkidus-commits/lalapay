import React,{useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,ResponsiveTable,StatusBadge} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {depositWindows} from './staff-deposit-fixtures';
import {canReadDeposits,depositRows,utc,type DepositWindow} from './staff-deposit-projection';

const copy={
  title:'Deposits',description:'Review pending and closed deposits for the sample tenant.',
  example:'Deposit worklist example',current:'Current sample',stale:'Last known sample',empty:'Empty worklist',
  closed:'Expired and payment-not-found history',expiredOnly:'Expired deposits only',closedListOnly:'Closed deposits with list access only',
  closedStale:'Last known closed deposits',EXPIRED:'Expired',PAYMENT_NOT_FOUND:'Payment not found',noCredit:'Closed without a confirmed credit',
  expiredHelp:'The payment window ended before a submission was accepted.',missingHelp:'A payment-not-found decision was recorded after submission.',
  windowEnded:'Payment window ended',history:'Completed deposit history',timeline:'Recorded history',historyListOnly:'History with limited detail access',historyOrdinary:'History without customized deposit access',
  historyStale:'Last known history',customDetailsRestricted:'Customized deposit detail access is required for adjusted receipts.',
  adjustment:'Confirmation type',allTypes:'All confirmation types',NONE:'Exact',DOWNWARD:'Downward adjustment',UPWARD:'Upward adjustment',
  listOnly:'List access only',denied:'Access removed',unavailable:'Deposit worklist unavailable',
  needAccess:'Tenant staff deposit access is required.',list:'Tenant deposit worklist',filter:'Deposit status',
  all:'All available statuses',AWAITING_PAYMENT:'Awaiting payment',PAYMENT_SUBMITTED:'Payment submitted',CONFIRMED:'Confirmed',
  emptySelection:'No deposits in this selection.',reference:'Deposit',requested:'Requested amount',confirmed:'Confirmed amount',
  notConfirmed:'Confirmation outstanding',method:'Payment method',bank:'Bank transfer',wallet:'Mobile money',agent:'Assigned agent',
  maskedPlayer:'Masked player',details:'Details',inspect:'Inspect',inspectRef:'Inspect {ref}',observed:'Observed at',
  assigned:'Assigned',submitted:'Payment submitted',final:'Confirmation recorded',
  timing:'Timer',noTimer:'No active timer',paymentDeadline:'Payment window ends',submissionDeadline:'Submission SLA deadline',back:'Back to deposit worklist',
  staleHelp:'These amounts and statuses are from the last observation.',detailsRestricted:'Deposit detail access is required.',
};
type Translate=ReturnType<typeof createTranslator<typeof copy>>;
type Scenario=keyof typeof depositWindows;
const states=['all','AWAITING_PAYMENT','PAYMENT_SUBMITTED','CONFIRMED','EXPIRED','PAYMENT_NOT_FOUND'] as const;
function Timestamp({at}:{at:string}) {
  return <time dateTime={at}>{utc(at)} UTC</time>;
}

export function StaffDeposits({view,copyPack,listOnly=false}:{view?:DepositWindow|null;listOnly?:boolean;copyPack?:Partial<typeof copy>}) {
  const [scenario,setScenario]=useState<Scenario>('current');
  const current=view===undefined ? depositWindows[scenario] : view;
  const t=createTranslator(copy,copyPack);
  return <section id="staff-deposits" aria-label={t('title')} className="panel spaced-panel reason-catalog">
    <h2>{t('title')}</h2><p>{t('description')}</p>
    {view===undefined && <ChoiceField label={t('example')} value={scenario}
      options={(Object.keys(depositWindows) as Scenario[]).map(key=>({value:key,label:t(key)}))}
      onChange={key=>setScenario(Object.hasOwn(depositWindows,key)? key as Scenario : 'denied')}/>}
    {canReadDeposits(current)
      ? <Worklist view={current} t={t} listOnly={listOnly} key={JSON.stringify([current.tenant,current.staff,current.revision])}/>
      : <Notice title={t('unavailable')}>{t('needAccess')}</Notice>}
  </section>;
}

function Worklist({view,t,listOnly}:{view:DepositWindow;t:Translate;listOnly:boolean}) {
  const [filter,setFilter]=useState('all');
  const [adjustment,setAdjustment]=useState('allTypes');
  const [selected,setSelected]=useState<string|null>(null);
  const root=useRef<HTMLDivElement>(null),heading=useRef<HTMLHeadingElement>(null),opener=useRef<string|null>(null);
  const showAdjustments=view.grants.includes('customized_deposits.view');
  const rows=depositRows(view).filter(({row})=>(filter==='all'||row.state===filter)
    && (!showAdjustments||adjustment==='allTypes'||row.receipt?.customization===adjustment));
  const canOpen=!listOnly&&view.fresh&&view.grants.includes('deposits.view_details');
  const detail=canOpen?rows.find(({row,detailsAvailable})=>detailsAvailable&&row.reference===selected):undefined;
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
        <div><dt>{t('confirmed')}</dt><dd>{confirmed??t(row.closure?'noCredit':'notConfirmed')}</dd></div>
        {row.receipt&&<div><dt>{t('adjustment')}</dt><dd>{t(row.receipt.customization)}</dd></div>}
        <div><dt>{t('method')}</dt><dd>{t(row.method)}</dd></div>
        <div><dt>{t('agent')}</dt><dd>{row.agentRef}</dd></div>
        <div><dt>{t('maskedPlayer')}</dt><dd>{row.maskedPlayer}</dd></div>
        {row.deadline&&<div><dt>{t(row.state==='AWAITING_PAYMENT'?'paymentDeadline':'submissionDeadline')}</dt>
          <dd><Timestamp at={row.deadline}/></dd></div>}
      </dl>
      {row.closure&&<p>{t(row.state==='EXPIRED'?'expiredHelp':'missingHelp')}</p>}
      <h4>{t('timeline')}</h4><ol>
        <li>{t('assigned')} · <Timestamp at={row.assignedAt}/></li>
        {row.submittedAt&&<li>{t('submitted')} · <Timestamp at={row.submittedAt}/></li>}
        {row.closure?.paymentDeadline&&<li>{t('windowEnded')} · <Timestamp at={row.closure.paymentDeadline}/></li>}
        {row.closure&&<li>{t(row.closure.state)} · <Timestamp at={row.closure.at}/></li>}
        {row.receipt&&<li>{t('final')} · <Timestamp at={row.receipt.at}/></li>}
      </ol>
      <Button onClick={()=>setSelected(null)}>{t('back')}</Button>
    </div>;
  }
  return <div ref={root}><h3 tabIndex={-1} ref={heading}>{t('list')}</h3>{observation}
    <ChoiceField label={t('filter')} value={filter} onChange={setFilter} options={states.map(key=>({value:key,label:t(key)}))}/>
    {showAdjustments&&<ChoiceField label={t('adjustment')} value={adjustment} onChange={setAdjustment}
      options={(['allTypes','NONE','DOWNWARD','UPWARD'] as const).map(key=>({value:key,label:t(key)}))}/>}
    {canOpen&&rows.some(item=>!item.detailsAvailable)&&<p>{t('customDetailsRestricted')}</p>}
    {!view.fresh&&<p>{t('staleHelp')}</p>}
    {!listOnly&&view.fresh&&!canOpen&&<p>{t('detailsRestricted')}</p>}
    {rows.length===0 ? <p>{t('emptySelection')}</p> :
      <ResponsiveTable caption={t('list')} columns={[t('reference'),t('requested'),t('confirmed'),t('agent'),t('timing'),...(listOnly?[]:[t('details')])]}
        rows={rows.map(({row,requested,confirmed,detailsAvailable})=>({key:row.reference,cells:[
          <><strong>{row.reference}</strong><div><StatusBadge label={t(row.state)}/></div></>,
          <>{requested}<div>{t(row.method)}</div></>,<>{confirmed??t(row.closure?'noCredit':'notConfirmed')}{row.receipt&&<div>{t(row.receipt.customization)}</div>}</>,
          <>{row.agentRef}<div>{row.maskedPlayer}</div></>,
          row.deadline ? <>{t(row.state==='AWAITING_PAYMENT'?'paymentDeadline':'submissionDeadline')}<div><Timestamp at={row.deadline}/></div></> : t('noTimer'),
          ...(listOnly?[]:[<Button data-deposit={row.reference} disabled={!detailsAvailable} aria-label={t('inspectRef',{ref:row.reference})}
            onClick={()=>{opener.current=row.reference;setSelected(row.reference);}}>{t('inspect')}</Button>])
        ]}))}/>}
  </div>;
}
