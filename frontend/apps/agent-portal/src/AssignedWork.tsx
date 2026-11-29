import React, {useLayoutEffect, useRef, useState} from 'react';
import {Button, ChoiceField, Notice, StatusBadge, VirtualizedTable} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {AssignmentFacts} from './AssignmentFacts';
import {assignedWorkCopy} from './assigned-work-copy';
import {assignedRows, boundWindow, statusKeys} from './assignment-projection';
import {assignedWorkExamples, type AssignedWorkFixture, type WorkKind} from './assignment-fixtures';
import {collectionCopy} from './collection-copy';

type Translate = (key:keyof typeof assignedWorkCopy, values?:Record<string,string>)=>string;
export function AssignedWork({fixture, copyPack, collectionPack}: {
  fixture?:AssignedWorkFixture | null; copyPack?:Partial<typeof assignedWorkCopy>; collectionPack?:Partial<typeof collectionCopy>;
}) {
  const t=createTranslator(assignedWorkCopy,copyPack);
  const [example,setExample]=useState<keyof typeof assignedWorkExamples>('current');
  const active=fixture === undefined ? assignedWorkExamples[example] : fixture;
  const observed=boundWindow(active);
  const windowKey=JSON.stringify([example,active?.scope,active?.owner?.tenantId,active?.owner?.agentId,active?.revision,active?.fresh]);
  return <section id="assigned-work" className="panel spaced-panel assigned-work" aria-label={t('heading')}>
    <h2>{t('heading')}</h2><p>{t('intro')}</p>
    {fixture === undefined && <ChoiceField label={t('example')} value={example}
      options={Object.keys(assignedWorkExamples).map(value=>({value,label:t(value as keyof typeof assignedWorkExamples)}))}
      onChange={value=>setExample(Object.hasOwn(assignedWorkExamples,value)?value as keyof typeof assignedWorkExamples:'unbound')}/>}
    {active && observed
      ? <WorkBrowser key={windowKey} fixture={active} observed={observed} t={t} collectionPack={collectionPack}/>
      : <Notice title={t('unavailable')}>{t('unavailableHelp')}</Notice>}
  </section>;
}

function WorkBrowser({fixture, observed, t, collectionPack}: {
  fixture:AssignedWorkFixture; observed:string; t:Translate; collectionPack?:Partial<typeof collectionCopy>;
}) {
  const [kind,setKind]=useState<WorkKind>('deposits');
  const [status,setStatus]=useState('all'), [method,setMethod]=useState('all');
  const [selected,setSelected]=useState<string|null>(null);
  const root=useRef<HTMLDivElement>(null), heading=useRef<HTMLHeadingElement>(null), returnKey=useRef<string|null>(null);
  const c=createTranslator(collectionCopy,collectionPack);
  const rows=assignedRows(fixture).filter(row=>row.kind===kind && (kind==='withdrawals' ||
    ((status==='all'||row.status===status) && (method==='all'||row.method===method))));
  const detail=fixture.fresh && selected!==null ? rows.find(row=>row.key===selected && row.fresh) : undefined;
  useLayoutEffect(()=>{
    if (selected && !detail) {setSelected(null);return;}
    if (detail) {heading.current?.focus();return;}
    if (returnKey.current) {
      const button=[...root.current!.querySelectorAll<HTMLButtonElement>('button[data-work-reference]')]
        .find(item=>item.dataset.workReference===returnKey.current && !item.disabled);
      if (button) button.focus(); else heading.current?.focus();
      returnKey.current=null;
    }
  },[selected,detail?.key]);
  const stamp=<p>{t('observed')} <time dateTime={fixture.observedAt}>{observed} UTC</time></p>;
  if (detail) return <div ref={root}>
    <h3 ref={heading} tabIndex={-1}>{t(kind==='deposits'?'depositDetail':'withdrawalDetail')} · {detail.reference}</h3>
    <AssignmentFacts status={t(statusKeys[detail.status])} fields={[
      [t('reference'),detail.reference],[t('amount'),detail.amount],[t('paymentMethod'),t(detail.method)],
      [t(kind==='deposits'?'maskedPlayer':'maskedDestination'),detail.mask],
      [t(kind==='withdrawals'?'age':detail.status==='AWAITING_PAYMENT'?'expiry':'sla'),t('minutes',{count:String(detail.minutes)})],
    ]}/>
    {stamp}<p>{t('detailNote')}</p><Button onClick={()=>setSelected(null)}>{t('back')}</Button>
  </div>;
  const tableRows=rows.map(row=>({key:row.key,cells:[
    <strong>{row.reference}</strong>, <StatusBadge label={t(statusKeys[row.status])}/>, row.amount, t(row.method),
    <>{t(kind==='withdrawals'?'age':row.status==='AWAITING_PAYMENT'?'expiry':'sla')} · {t('minutes',{count:String(row.minutes)})}</>,
    <>{!row.fresh && <span>{t('staleRecord')} </span>}<Button data-work-reference={row.reference} disabled={!fixture.fresh || !row.fresh}
      onClick={()=>{if (fixture.fresh && row.fresh) {returnKey.current=row.reference;setSelected(row.key);}}}>{t('open',{reference:row.reference})}</Button></>,
  ]}));
  return <div ref={root}>
    <h3 ref={heading} tabIndex={-1}>{t(kind==='deposits'?'assignedDeposits':'assignedWithdrawals')}</h3>
    <div className="grid">
      <ChoiceField label={t('workType')} value={kind} options={(['deposits','withdrawals'] as const).map(value=>({value,label:t(value)}))}
        onChange={value=>{if(value==='deposits'||value==='withdrawals')setKind(value);}}/>
      {kind==='deposits' && <>
        <ChoiceField label={t('depositStatus')} value={status} onChange={setStatus}
          options={[{value:'all',label:t('allStatuses')},...(['AWAITING_PAYMENT','PAYMENT_SUBMITTED'] as const).map(value=>({value,label:t(statusKeys[value])}))]}/>
        <ChoiceField label={t('paymentMethod')} value={method} onChange={setMethod}
          options={[{value:'all',label:t('allMethods')},{value:'bank',label:t('bank')}]}/>
      </>}
    </div>
    {stamp}{!fixture.fresh && <Notice title={t('stale')} tone="warning">{t('staleHelp')}</Notice>}
    <VirtualizedTable caption={t(kind)} columns={[t('reference'),t('status'),t('amount'),t('paymentMethod'),t('timing'),t('details')]}
      rows={tableRows} totalRows={tableRows.length} windowKey={JSON.stringify([kind,status,method,fixture.revision])}
      state="ready" onRetry={()=>{}} text={{
        viewMode:c('viewMode'), scrolling:c('scrolling'), pages:c('pages'), previous:c('previous'), next:c('next'),
        jumpLabel:c('jumpLabel'), jumpHint:c('jumpHint'), jumpAction:c('jumpAction'), invalidJump:c('invalidJump'),
        invalidJumpTitle:c('invalidJumpTitle'), jumpFailure:c('jumpFailure'), loading:c('loading'), empty:t('noRows'),
        error:c('error'), stale:t('staleHelp'), retry:c('retry'),
        range:(first,last,total)=>c(total===null?'unknownRange':'range',{first:String(first),last:String(last),total:String(total)}),
      }}/>
  </div>;
}
