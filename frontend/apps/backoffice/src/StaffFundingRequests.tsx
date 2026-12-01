import {useId,useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,StatusBadge} from '@lalapay/design-system';
import {decodeFundingObservation,type FundingObservationInput} from '@lalapay/api-client';
import {compareUtcTimestamps,createTranslator,formatMoney,formatTimestamp,fundingStatuses} from '@lalapay/shared-utils';
import {fundingMinutesRemaining,fundingPosting,fundingQueue,observeFunding,staffFundingAccess,type QueueHistory,type QueueItem,type StaffFundingView} from './staff-funding';
import {staffFundingExamples} from './staff-funding-fixtures';
import './staff-funding.css';

export const staffFundingCopy={...fundingStatuses,
 heading:'Funding requests',example:'Staff funding example',current:'Finance queue',withLedger:'Finance queue with ledger access',earlier:'Earlier finance observation',
 featuresOff:'New requests disabled',missingDetail:'Missing finance review details',empty:'Checked empty queue',denied:'Funding history access removed',
 unavailable:'Funding history unavailable',noMatch:'No funding requests in this selection.',noRequests:'No funding requests in the checked history.',
 status:'Request status',kind:'Funding kind',agent:'Agent',all:'All',open:'Open requests',TOPUP:'Top-up',CASHOUT:'Cash-out',
 asOf:'Observed at',deadline:'Review deadline',dueNow:'Due now',overdue:'Past review deadline',remaining:'{minutes} min remaining at observation',
 off:'New submissions are disabled. Recorded requests remain in this history.',queue:'Funding requests by review deadline',
 inspect:'Inspect {reference}',back:'Back to funding requests',requested:'Requested amount',timeline:'Request timeline',proof:'Proof state',
 AVAILABLE:'Scanned proof available',SCAN_PENDING:'Upload complete, scan pending',QUARANTINED:'Proof quarantined',PERMITTED_WITHOUT_PROOF:'No proof required for this request',
 review:'Finance review',reviewUnavailable:'Finance review details unavailable.',reviewer:'Claimed by',first:'First approver',executor:'Executing approver',
 rejection:'Rejection reason',mayReuse:'The same proof may be used again.',mayNotReuse:'This proof cannot be used again.',
 pendingDual:'Awaiting a distinct second approval.',noPosting:'No posted float change is recorded for this request.',
 execution:'Recorded execution',operation:'Funding operation reference',executedAt:'Posted at',ADMIN_TOPUP:'Posted top-up',ADMIN_DEDUCTION:'Posted deduction',
 postedRecord:'Posted ledger details',missingPosting:'The linked posting is unavailable in the authorized ledger observation.',balanceAfter:'Book balance after posting',
 approvalState:'Linked approval',approvalNone:'No linked approval',approvalPending:'Second approval pending',approvalGranted:'Second approval recorded',
 approvalRejected:'Approval rejected',approvalExpired:'Approval expired',approvalExecuted:'Approval executed',expiredProof:'Proof expired',
 recorded:'Approval recorded',posting:'Float posting recorded',
 postedActor:'Recorded ledger actor',correlation:'Ledger correlation ID'
} as const;
type Pack=Partial<Record<keyof typeof staffFundingCopy,string>>;
type T=ReturnType<typeof createTranslator<typeof staffFundingCopy>>;
type Example=keyof typeof staffFundingExamples;
function Time({at}:{at:string}){return <time dateTime={at}>{formatTimestamp(at,'UTC')} UTC</time>;}
function Deadline({row,at,t}:{row:QueueItem;at:string;t:T}){
 const pending=['SUBMITTED','UNDER_REVIEW','APPROVED'].includes(row.record.status);
 const order=compareUtcTimestamps(row.deadline,at),minutes=fundingMinutesRemaining(row.deadline,at);
 return <><Time at={row.deadline}/>{pending&&<span className="funding-sla"> · {order<0?t('overdue'):order===0?t('dueNow'):t('remaining',{minutes:String(minutes)})}</span>}</>;
}
export function StaffFundingRequests({view,copyPack,currentRequest}:{view?:StaffFundingView|null;copyPack?:Pack;currentRequest?:FundingObservationInput}){
 const t=createTranslator(staffFundingCopy,copyPack),heading=useId(),[example,setExample]=useState<Example>('current');
 if (currentRequest !== undefined) {
  const row=decodeFundingObservation(currentRequest,'tenant');
  const proofLabels={ABSENT:'PERMITTED_WITHOUT_PROOF',UPLOADED:'SCAN_PENDING',AVAILABLE:'AVAILABLE',QUARANTINED:'QUARANTINED',EXPIRED:'expiredProof'} as const;
  const approvalLabels={NONE:'approvalNone',PENDING:'approvalPending',APPROVED:'approvalGranted',REJECTED:'approvalRejected',EXPIRED:'approvalExpired',EXECUTED:'approvalExecuted'} as const;
  return <section id="staff-funding-requests" aria-labelledby={heading} className="panel spaced-panel staff-funding">
   <h2 id={heading}>{t('heading')}</h2>
   {row?.review ? <><h3>{row.reference}</h3><StatusBadge label={t(row.status==='APPROVED'?'recorded':row.status)}/>
    <dl className="reason-facts">
     <div><dt>{t('kind')}</dt><dd>{t(row.kind)}</dd></div><div><dt>{t('requested')}</dt><dd>{formatMoney(row.amount,row.currency)}</dd></div>
     <div><dt>{t('deadline')}</dt><dd><Time at={row.review.reviewSlaAt}/></dd></div>
     <div><dt>{t('proof')}</dt><dd>{t(proofLabels[row.review.proof])}</dd></div>
     <div><dt>{t('approvalState')}</dt><dd>{t(approvalLabels[row.review.approval])}</dd></div>
    </dl><p>{t(row.posted?'posting':'noPosting')}</p></> : <Notice title={t('unavailable')}/>}
  </section>;
 }
 const source=view===undefined?staffFundingExamples[example]:view;
 const key=staffFundingAccess(source)&&Array.isArray(source.agents)?JSON.stringify([source.scope.tenant,source.scope.staff,source.scope.session,
  source.agents.map(a=>a&&[a.agent,a.account,a.alias]),view===undefined?example:null]):null;
 return <section id="staff-funding-requests" aria-labelledby={heading} className="panel spaced-panel staff-funding">
  <h2 id={heading}>{t('heading')}</h2>
  {view===undefined&&<ChoiceField label={t('example')} value={example} onChange={v=>setExample(v as Example)}
   options={(Object.keys(staffFundingExamples) as Example[]).map(value=>({value,label:t(value)}))}/>}
  {key&&source?<Observed key={key} view={source} t={t}/>:<Notice title={t('unavailable')}/>}
 </section>;
}
function Observed({view,t}:{view:StaffFundingView;t:T}){
 const rows=fundingQueue(view);
 const [state,remember]=useState<{input:StaffFundingView;history?:QueueHistory}>(()=>({input:view,history:rows?observeFunding(view.scope,rows):undefined}));
 if(state.input!==view){remember({input:view,history:rows?observeFunding(view.scope,rows,state.history):state.history});return null;}
 if(!rows||!state.history?.admitted)return <Notice title={t('unavailable')}/>;
 const admitted=rows.map(row=>state.history!.withheldReview.has(row.record.reference)?{...row,review:null}:row);
 return <Worklist key={JSON.stringify([view.scope.revision,view.scope.asOf])} view={view} rows={admitted} t={t}/>;
}
function Worklist({view,rows,t}:{view:StaffFundingView;rows:QueueItem[];t:T}){
 const [status,setStatus]=useState('open'),[kind,setKind]=useState('all'),[agent,setAgent]=useState('all'),[reference,select]=useState<string|null>(null);
 const list=useRef<HTMLOListElement>(null),heading=useRef<HTMLHeadingElement>(null),last=useRef<string|null>(null);
 const item=rows.find(row=>row.record.reference===reference);
 useLayoutEffect(()=>{
  if(reference)heading.current?.focus();
  else if(last.current){list.current?.querySelector<HTMLButtonElement>('[data-funding-ref="'+last.current+'"]')?.focus();last.current=null;}
 },[reference]);
 const filtered=rows.filter(row=>(kind==='all'||kind===row.record.kind)&&(agent==='all'||agent===row.alias)&&
  (status==='all'||(status==='open'?['SUBMITTED','UNDER_REVIEW','APPROVED'].includes(row.record.status):status===row.record.status)));
 if(item)return <><h3 ref={heading} tabIndex={-1}>{item.record.reference}</h3><FundingDetail view={view} item={item} t={t}/>
  <Button onClick={()=>{last.current=reference;select(null);}}>{t('back')}</Button></>;
 return <><p>{t('asOf')} <Time at={view.scope.asOf}/></p>
  {view.entryFeatures==='off'&&<p>{t('off')}</p>}
  <div className="funding-filters">
   <ChoiceField label={t('status')} value={status} onChange={setStatus} options={(['open','all',...Object.keys(fundingStatuses)] as (keyof typeof staffFundingCopy)[]).map(value=>({value,label:t(value)}))}/>
   <ChoiceField label={t('kind')} value={kind} onChange={setKind} options={(['all','TOPUP','CASHOUT'] as const).map(value=>({value,label:t(value)}))}/>
   <ChoiceField label={t('agent')} value={agent} onChange={setAgent} options={[{value:'all',label:t('all')},...view.agents.map(subject=>({value:subject.alias,label:subject.alias}))]}/>
  </div>
  {filtered.length?<ol ref={list} className="funding-queue" aria-label={t('queue')}>{filtered.map(row=><li key={row.record.reference}>
   <div><Button data-funding-ref={row.record.reference} aria-label={t('inspect',{reference:row.record.reference})} onClick={()=>select(row.record.reference)}>{row.record.reference}</Button>
   <p>{row.alias} · {t(row.record.kind)} · <strong>{row.record.amount}</strong></p></div>
   <div><StatusBadge label={t(row.record.status)}/><p>{t('deadline')} <Deadline row={row} at={view.scope.asOf} t={t}/></p></div>
  </li>)}</ol>:<p role="status">{t(rows.length?'noMatch':'noRequests')}</p>}
 </>;
}
function FundingDetail({view,item,t}:{view:StaffFundingView;item:QueueItem;t:T}){
 const {record:r,review}=item,posting=r.execution&&review?fundingPosting(view,r.reference):null;
 return <><StatusBadge label={t(r.status)}/>
  <dl className="reason-facts"><div><dt>{t('agent')}</dt><dd>{item.alias}</dd></div><div><dt>{t('kind')}</dt><dd>{t(r.kind)}</dd></div>
   <div><dt>{t('requested')}</dt><dd>{r.amount}</dd></div><div><dt>{t('deadline')}</dt><dd><Deadline row={item} at={view.scope.asOf} t={t}/></dd></div></dl>
  <h4>{t('timeline')}</h4><ol aria-label={t('timeline')}>{r.timeline.map((e,i)=><li key={i}>{t(e.status)} · <Time at={e.at}/></li>)}</ol>
  <h4>{t('review')}</h4>{review?<dl className="reason-facts"><div><dt>{t('proof')}</dt><dd>{t(review.proof)}</dd></div>
   {review.reviewer&&<div><dt>{t('reviewer')}</dt><dd>{review.reviewer}</dd></div>}{review.firstApprover&&<div><dt>{t('first')}</dt><dd>{review.firstApprover}</dd></div>}
   {review.executingApprover&&<div><dt>{t('executor')}</dt><dd>{review.executingApprover}</dd></div>}</dl>:<p>{t('reviewUnavailable')}</p>}
  {r.rejection&&<><h4>{t('rejection')}</h4><p>{r.rejection.reason}</p><p>{t(r.rejection.resubmittable?'mayReuse':'mayNotReuse')}</p></>}
  {r.status==='APPROVED'&&<p>{t('pendingDual')}</p>}
  {r.execution?<><h4>{t('execution')}</h4><dl className="reason-facts"><div><dt>{t(r.execution.entryType)}</dt><dd>{r.execution.amount}</dd></div>
   <div><dt>{t('executedAt')}</dt><dd><Time at={r.execution.executedAt}/></dd></div><div><dt>{t('operation')}</dt><dd>{r.execution.operationReference}</dd></div></dl>
   {view.grants.includes('agents.view_ledger')&&<><h4>{t('postedRecord')}</h4>{posting?<dl className="reason-facts">
    <div><dt>{t('balanceAfter')}</dt><dd>{posting.balanceAfter}</dd></div><div><dt>{t('postedActor')}</dt><dd>{posting.actor}</dd></div>
    <div><dt>{t('correlation')}</dt><dd>{posting.correlation}</dd></div></dl>:<p>{t('missingPosting')}</p>}</>}
  </>:<p>{t('noPosting')}</p>}
 </>;
}
