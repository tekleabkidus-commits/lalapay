import React, {useLayoutEffect, useRef, useState} from 'react';
import {Button, ChoiceField, Notice, ResponsiveTable, StatusBadge, VirtualizedTable} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {AssignmentFacts} from './AssignmentFacts';
import {assignedWorkCopy} from './assigned-work-copy';
import {assignedRows, boundWindow, statusKeys} from './assignment-projection';
import {assignedWorkExamples, type AssignedWorkFixture, type WorkKind} from './assignment-fixtures';
import {collectionCopy} from './collection-copy';
import './assigned-work.css';

type Translate = (key:keyof typeof assignedWorkCopy, values?:Record<string,string>)=>string;
export function AssignedWork({fixture, copyPack, collectionPack}: {
  fixture?:AssignedWorkFixture | null; copyPack?:Partial<typeof assignedWorkCopy>; collectionPack?:Partial<typeof collectionCopy>;
}) {
  const t=createTranslator(assignedWorkCopy,copyPack);
  const [example,setExample]=useState<keyof typeof assignedWorkExamples>('current');
  const active=fixture === undefined ? assignedWorkExamples[example] : fixture;
  const observed=boundWindow(active);
  const windowKey=active && observed ? JSON.stringify([active.owner!.tenantId,active.owner!.agentId]) : '';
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
  const [selected,setSelected]=useState<{rowKey:string; revision:string}|null>(null);
  const root=useRef<HTMLDivElement>(null), heading=useRef<HTMLHeadingElement>(null), returnRow=useRef<{key:string;revision:string;scrollTop:number;offset:number}|null>(null);
  const listHeading=useRef<HTMLHeadingElement>(null);
  const c=createTranslator(collectionCopy,collectionPack);
  const rows=assignedRows(fixture).filter(row=>row.kind===kind && (kind==='withdrawals' ||
    ((status==='all'||row.status===status) && (method==='all'||row.method===method))));
  const detail=fixture.fresh && selected?.revision===fixture.revision ? rows.find(row=>row.key===selected.rowKey && row.fresh) : undefined;
  const returnMember=rows.find(row=>row.key===returnRow.current?.key && row.fresh)?.key;
  useLayoutEffect(()=>{
    if (selected && !detail) {setSelected(null);return;}
    if (detail) {heading.current?.focus();return;}
    const target=returnRow.current;
    if (!target || !root.current) return;
    const fallback=listHeading.current;
    fallback?.focus({preventScroll:true});
    if (returnMember!==target.key || target.revision!==fixture.revision || !fixture.fresh) {returnRow.current=null;return;}
    const viewport=root.current.querySelector<HTMLElement>('.collection-viewport--scrolling');
    if (viewport) viewport.scrollTop=target.scrollTop;
    let frame=0, stableFrames=0;
    const deadline=performance.now()+5000;
    function restore() {
      if (document.activeElement!==fallback || performance.now()>=deadline) {returnRow.current=null;return;}
      const opener=[...root.current!.querySelectorAll<HTMLButtonElement>('button[data-work-reference]')]
        .find(button=>button.dataset.workKey===target!.key && !button.disabled && button.getClientRects().length);
      if (opener) {
        const virtualRow=opener.closest<HTMLElement>('[data-row-key]');
        if (viewport && virtualRow) {
          const drift=virtualRow.getBoundingClientRect().top-viewport.getBoundingClientRect().top-target!.offset;
          const before=viewport.scrollTop;
          if (Math.abs(drift)>2) viewport.scrollTop+=drift;
          stableFrames=Math.abs(viewport.scrollTop-before)<=2?stableFrames+1:0;
        }
        if (!viewport || stableFrames>=2) {
          opener.focus({preventScroll:true});returnRow.current=null;return;
        }
      }
      frame=requestAnimationFrame(restore);
    }
    restore();
    return ()=>cancelAnimationFrame(frame);
  },[selected,detail?.key,returnMember,fixture.fresh,fixture.revision]);
  const stamp=<p>{t('observed')} <time dateTime={fixture.observedAt}>{observed} UTC</time></p>;
  const details=detail && <div>
    <h3 ref={heading} tabIndex={-1}>{t(kind==='deposits'?'depositDetail':'withdrawalDetail')} · {detail.reference}</h3>
    <AssignmentFacts status={t(statusKeys[detail.status])} fields={[
      [t('reference'),detail.reference],[t('amount'),detail.amount],[t('paymentMethod'),t(detail.method)],
      [t(kind==='deposits'?'maskedPlayer':'maskedDestination'),detail.mask],
      [t(kind==='withdrawals'?'age':detail.status==='AWAITING_PAYMENT'?'expiry':'sla'),t('minutes',{count:String(detail.minutes)})],
    ]}/>
    {stamp}<p>{t('detailNote')}</p><Button onClick={()=>setSelected(null)}>{t('back')}</Button>
  </div>;
  const tableRows=rows.map(row=>({key:row.key,cells:[
    <><strong>{row.reference}</strong><div><StatusBadge label={t(statusKeys[row.status])}/></div></>,
    <><strong>{row.amount}</strong><div>{t(row.method)}</div></>,
    <>{t(kind==='withdrawals'?'age':row.status==='AWAITING_PAYMENT'?'expiry':'sla')} · {t('minutes',{count:String(row.minutes)})}</>,
    <>{!row.fresh && <span>{t('staleRecord')} </span>}<Button data-work-key={row.key} data-work-reference={row.reference} aria-label={t('open',{reference:row.reference})} disabled={!fixture.fresh || !row.fresh}
      onClick={event=>{
        if (!fixture.fresh || !row.fresh) return;
        const viewport=event.currentTarget.closest<HTMLElement>('.collection-viewport--scrolling');
        const virtualRow=event.currentTarget.closest<HTMLElement>('[data-row-key]');
        returnRow.current={key:row.key,revision:fixture.revision,scrollTop:viewport?.scrollTop??0,
          offset:viewport && virtualRow ? virtualRow.getBoundingClientRect().top-viewport.getBoundingClientRect().top : 0};
        setSelected({rowKey:row.key,revision:fixture.revision});
      }}>{t('openRow')}</Button></>,
  ]}));
  const columns=[t('assignment'),t('amountAndMethod'),t('timing'),t('details')];
  return <div ref={root} className="assigned-work-view">{details}
    <div className={detail?'assigned-work-background':undefined} inert={!!detail} aria-hidden={detail?true:undefined}>
    <h3 ref={listHeading} tabIndex={-1}>{t(kind==='deposits'?'assignedDeposits':'assignedWithdrawals')}</h3>
    <div className="grid">
      <ChoiceField label={t('workType')} value={kind} options={(['deposits','withdrawals'] as const).map(value=>({value,label:t(value)}))}
        onChange={value=>{if(value==='deposits'||value==='withdrawals')setKind(value);}}/>
      {kind==='deposits' && <>
        <ChoiceField label={t('depositStatus')} value={status} onChange={setStatus}
          options={[{value:'all',label:t('allStatuses')},...(['AWAITING_PAYMENT','PAYMENT_SUBMITTED'] as const).map(value=>({value,label:t(statusKeys[value])}))]}/>
        <ChoiceField label={t('paymentMethod')} value={method} onChange={setMethod}
          options={[{value:'all',label:t('allMethods')},{value:'bank',label:t('bank')},{value:'wallet',label:t('wallet')}]}/>
      </>}
    </div>
    {stamp}{!fixture.fresh && <Notice title={t('stale')} tone="warning">{t('staleHelp')}</Notice>}
    {tableRows.length===0 ? <p role="status">{t('noRows')}</p>
      : tableRows.length<=25 ? <ResponsiveTable caption={t(kind)} columns={columns} rows={tableRows}/>
      : <VirtualizedTable caption={t(kind)} columns={columns} retainedRowKey={returnRow.current?.key}
      rows={tableRows} totalRows={tableRows.length} windowKey={JSON.stringify([kind,status,method,fixture.revision])}
      state="ready" onRetry={()=>{}} text={{
        viewMode:c('viewMode'), scrolling:c('scrolling'), pages:c('pages'), previous:c('previous'), next:c('next'),
        jumpLabel:c('jumpLabel'), jumpHint:c('jumpHint'), jumpAction:c('jumpAction'), invalidJump:c('invalidJump'),
        invalidJumpTitle:c('invalidJumpTitle'), jumpFailure:c('jumpFailure'), loading:c('loading'), empty:t('noRows'),
        error:c('error'), stale:t('staleHelp'), retry:c('retry'),
        range:(first,last,total)=>c(total===null?'unknownRange':'range',{first:String(first),last:String(last),total:String(total)}),
      }}/>}
  </div></div>;
}
