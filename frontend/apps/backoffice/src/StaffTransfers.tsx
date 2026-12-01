import React,{useId,useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Field,Notice,StatusBadge} from '@lalapay/design-system';
import {compareUtcTimestamps,createTranslator} from '@lalapay/shared-utils';
import {staffTransferExamples} from './staff-transfer-fixtures';
import {staffTransferRows,transferAccess,type StaffTransferView,type PostedTransfer} from './staff-transfers';

import {sameWorkbenchParty,staffUnpostedRows,type StaffUnpostedRead,type UnpostedTransfer} from './staff-unposted-transfer-projection';
import {staffUnpostedExample} from './staff-unposted-transfer-fixtures';
import {agreesWithCase,continuesUnposted,type UnpostedHistory} from './staff-transfer-observations';

export const staffTransferCopy={
  status:'Transfer status',allStatuses:'All statuses',DRAFT:'Draft',APPROVAL_PENDING:'Awaiting approval',APPROVED:'Approved',
  REJECTED:'Rejected',WITHDRAWN:'Withdrawn',SUPERSEDED:'Superseded',POSTED:'Posted',
  PENDING:'Pending',EXPIRED:'Expired',
  stale:'Saved transfer history',noUnposted:'Unposted history unavailable',saved:'Saved observation',observed:'Observed',
  noFilteredCases:'No transfer cases match these filters.',emptyCases:'No transfer cases in this period.',
  missingUnposted:'A verified unposted transfer history is unavailable.',missingPosted:'A verified posted transfer history is unavailable.',
  lifecycle:'Case history',requested:'Requested transfer amount',noMovement:'No funds were held or moved by this transfer.',
  approval:'Approval reference',approvalState:'Approval status',reason:'Recorded reason',evidence:'Evidence reference',refusal:'Execution refusal',
  older:'Older transfer cases',newer:'Newer transfer cases',page:'Page {current} of {total}',title:'Float transfers',example:'Transfer workbench example',current:'Current transfer history',earlier:'Earlier transfer history',
  empty:'Verified empty history',missing:'Transfer source unavailable',denied:'Transfer permission removed',switched:'Tenant session changed',
  unavailable:'A verified transfer history is unavailable.',noAccess:'Transfer history access unavailable.',noRows:'No posted transfers in this period.',
  noMatch:'No posted transfers match these filters.',from:'From',through:'Verified through',reference:'Transfer reference',
  date:'Posting date (UTC)',participant:'Parent or child',allParties:'All participants',kind:'Transfer kind',allKinds:'All kinds',
  PARENT_TO_CHILD:'Parent to child',CORRECTION:'Full correction',posted:'Posted',parent:'Parent',child:'Direct child',gross:'Gross transfer amount',
  debit:'Source ledger entry',credit:'Recipient ledger entry',book:'Balance after posting',actor:'Recorded actor',checker:'Independent checker',
  hierarchy:'Relationship version',policy:'Transfer policy version',risk:'Risk-frozen recipient permitted by policy',yes:'Yes',no:'No',
  recovery:'Recipient recovery',after:'Recipient balance after recovery',none:'No linked recovery recorded.',original:'Corrects transfer',
  originalMissing:'The original posted transfer is unavailable in this observation.',correctedBy:'Corrected by',internal:'Internal float movement is excluded from tenant top-ups and revenue.',
};
type T=ReturnType<typeof createTranslator<typeof staffTransferCopy>>;
const examples={...staffTransferExamples,stale:staffTransferExamples.current,noUnposted:staffTransferExamples.current};
type Example=keyof typeof examples;
const statuses=['POSTED','DRAFT','APPROVAL_PENDING','APPROVED','REJECTED','WITHDRAWN','SUPERSEDED'] as const;
function At({value}:{value:string}) {return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/,' UTC')}</time>;}
export function StaffTransfers({view,unpostedRead,copyPack}:{view?:StaffTransferView|null;unpostedRead?:StaffUnpostedRead|null;copyPack?:Partial<typeof staffTransferCopy>}) {
  const [example,setExample]=useState<Example>('current');
  const source=view===undefined?examples[example]:view,t=createTranslator(staffTransferCopy,copyPack),id=useId();
  const read=unpostedRead===undefined && view===undefined && example!=='noUnposted' && transferAccess(source)?
    staffUnpostedExample(source,example==='stale'?'STALE':'CURRENT'):unpostedRead??null;
  return <section id="staff-transfers" aria-labelledby={id} className="panel spaced-panel staff-funding staff-transfers">
    <h2 id={id}>{t('title')}</h2>
    {view===undefined && <ChoiceField label={t('example')} value={example} onChange={v=>setExample(v as Example)}
      options={(Object.keys(examples) as Example[]).map(value=>({value,label:t(value)}))}/>}
    {transferAccess(source)?<Observed key={JSON.stringify([view===undefined?example:null,source.scope.tenant,source.scope.session,source.scope.staff,source.scope.currency,
      source.scope.minorUnits,source.scope.from])} view={source} read={read} t={t}/>:<Notice title={t('noAccess')}/>}
  </section>;
}
function Observed({view,read,t}:{view:StaffTransferView;read:StaffUnpostedRead|null;t:T}) {
  const candidate=staffTransferRows(view),previous=useRef<{rows:PostedTransfer[];scope:StaffTransferView['scope']}|null>(null);
  const prior=previous.current, indexed=new Map(candidate?.map(row=>[row.reference,JSON.stringify(row)]));
  const admitted=candidate && (!prior || (view.scope.revision>=prior.scope.revision && compareUtcTimestamps(view.scope.asOf,prior.scope.asOf)>=0
    && (view.scope.revision!==prior.scope.revision || candidate.length===prior.rows.length)
    && prior.rows.every(row=>indexed.get(row.reference)===JSON.stringify(row))))?candidate:null;
  const lastUnposted=useRef<UnpostedHistory|null>(null);
  const remembered=lastUnposted.current,byReference=new Map(remembered?.rows.map(row=>[row.reference,row]));
  const rows=admitted?.filter(receipt=>{
    const priorCase=byReference.get(receipt.reference);
    return !priorCase || (view.scope.revision>remembered!.scope.revision && agreesWithCase(priorCase,receipt));
  })??null;
  const disputed=!!admitted && rows?.length!==admitted.length;
  useLayoutEffect(()=>{if(rows && !disputed)previous.current={scope:{...view.scope},rows};},[view,rows,disputed]);
  const cases=staffUnpostedRows(view,read);
  const next=rows && !disputed && read && cases?{scope:{...view.scope},observedAt:read.observedAt,rows:cases}:null;
  const unposted=next && continuesUnposted(lastUnposted.current,next,rows??[])?next:null;
  useLayoutEffect(()=>{if(unposted) lastUnposted.current=unposted;},[unposted]);
  if (!rows && !unposted) return <Notice title={t('unavailable')}/>;
  return <List view={view} posted={rows} disputed={disputed}
    unposted={unposted} stale={read?.state==='STALE'} t={t}/>;
}
type Choice={record:PostedTransfer|UnpostedTransfer;side:'parent'|'child'};
function List({view,posted,disputed,unposted,stale,t}:{view:StaffTransferView;posted:PostedTransfer[]|null;disputed:boolean;unposted:UnpostedHistory|null;stale:boolean;t:T}) {
  const [kind,setKind]=useState(''),[subject,setSubject]=useState<Choice|null>(null),[reference,setReference]=useState(''),[date,setDate]=useState('');
  const [status,setStatus]=useState('POSTED'),[index,setIndex]=useState(0);
  const pageHeading=useRef<HTMLParagraphElement>(null),focusPage=useRef(false);
  const go=(n:number)=>{focusPage.current=true;setIndex(n);};
  useLayoutEffect(()=>{if(focusPage.current){pageHeading.current?.focus();focusPage.current=false;}},[index]);
  const rows=posted??[];
  const all=[...rows,...(unposted?.rows??[])].sort((a,b)=>compareUtcTimestamps(b.at,a.at)||a.reference.localeCompare(b.reference));
  const relevant=all.filter(r=>!status || r.status===status);
  const participants:Choice[]=[];
  for (const record of all) for (const side of ['parent','child'] as const) {
    if (!participants.some(choice=>sameWorkbenchParty(record,side,choice.record,choice.side))) participants.push({record,side});
  }
  const option=subject?participants.findIndex(choice=>sameWorkbenchParty(choice.record,choice.side,subject.record,subject.side)):-1;
  const selected=participants[option];
  useLayoutEffect(()=>{if(subject && !selected)setSubject(null);},[selected,subject]);
  const filtered=relevant.filter(r=>(!kind || r.kind===kind) && (!selected ||
    sameWorkbenchParty(r,'parent',selected.record,selected.side) || sameWorkbenchParty(r,'child',selected.record,selected.side))
    && (!date || r.at.slice(0,10)===date) && r.reference.includes(reference.trim().toUpperCase()));
  const pages=Math.max(1,Math.ceil(filtered.length/3)), current=Math.min(index,pages-1);
  const change=(setter:(v:string)=>void)=>(value:string)=>{setter(value);setIndex(0);};
  const lacksPosted=(!posted || disputed) && (!status || status==='POSTED'),lacksUnposted=!unposted && status!=='POSTED';
  return <><p>{t('from')} <At value={view.scope.from}/> · {t('through')} <At value={view.scope.asOf}/></p><p>{t('internal')}</p>
    <div className="funding-filters"><ChoiceField label={t('status')} value={status} onChange={change(setStatus)}
      options={[{value:'',label:t('allStatuses')},...statuses.map(value=>({value,label:t(value)}))]}/>
      <ChoiceField label={t('kind')} value={kind} onChange={change(setKind)} options={[
      {value:'',label:t('allKinds')},...(['PARENT_TO_CHILD','CORRECTION'] as const).map(value=>({value,label:t(value)}))]}/>
      <ChoiceField label={t('participant')} value={option<0?'':String(option)} onChange={v=>{setSubject(v===''?null:participants[Number(v)]??null);setIndex(0);}}
        options={[{value:'',label:t('allParties')},...participants.map(({record,side},i)=>{
          const mask=record[side],ambiguous=participants.some((other,j)=>i!==j && other.record[other.side]===mask);
          return {value:String(i),label:ambiguous?[mask,t(side),record.reference].join(' · '):mask};
        })]}/>
      <Field type="date" label={t('date')} value={date} onChange={e=>change(setDate)(e.currentTarget.value)}/>
      <Field label={t('reference')} value={reference} onChange={e=>change(setReference)(e.currentTarget.value)}/></div>
    {lacksUnposted && <Notice title={t('missingUnposted')}/>}
    {lacksPosted && <Notice title={t('missingPosted')}/>}
    {status!=='POSTED' && stale && unposted && <p><StatusBadge tone="warning" label={t('saved')}/> {t('observed')} <At value={unposted.observedAt}/></p>}
    {pages>1 && <p ref={pageHeading} role="status" tabIndex={-1}>{t('page',{current:String(current+1),total:String(pages)})}</p>}
    {filtered.length?filtered.slice(current*3,current*3+3).map(r=>r.status!=='POSTED'?<UnpostedDetails key={r.reference} row={r} t={t}/>:<details key={r.reference} className="staff-transfer-detail"><summary>
      <strong>{r.reference}</strong> · {t(r.kind)} · {r.gross} · {t('posted')} · <At value={r.at}/>
      </summary>{r.original && !rows.some(o=>o.reference===r.original)?<p>{t('originalMissing')}</p>:<dl className="reason-facts">
      <div><dt>{t('parent')}</dt><dd>{r.parent}</dd></div><div><dt>{t('child')}</dt><dd>{r.child}</dd></div>
      <div><dt>{t('gross')}</dt><dd>{r.gross}</dd></div><div><dt>{t('actor')}</dt><dd>{r.actor}</dd></div>
      {r.checker && <div><dt>{t('checker')}</dt><dd>{r.checker}</dd></div>}
      <div><dt>{t('hierarchy')}</dt><dd>{r.hierarchyVersion}</dd></div><div><dt>{t('policy')}</dt><dd>{r.policyVersion}</dd></div>
      <div><dt>{t('risk')}</dt><dd>{t(r.riskRecipientAllowed?'yes':'no')}</dd></div>
      {(['debit','credit'] as const).map(key=><div key={key}><dt>{t(key)}</dt><dd>{(r.kind==='CORRECTION')===(key==='debit')?r.child:r.parent} · {r[key].operation} · {r[key].amount}</dd>
        <dt>{t('book')}</dt><dd>{r[key].balance}</dd></div>)}
      <div><dt>{t('recovery')}</dt><dd>{r.recovery?.amount??t('none')}</dd></div>
      {r.recovery && <div><dt>{t('after')}</dt><dd>{r.recovery.balance}</dd></div>}
      {r.original && <div><dt>{t('original')}</dt><dd>{r.original}</dd></div>}
      {rows.filter(c=>c.original===r.reference).map(c=><div key={c.reference}><dt>{t('correctedBy')}</dt><dd>{c.reference}</dd></div>)}
    </dl>}</details>):!lacksPosted && !lacksUnposted && <p role="status">{t(status==='POSTED'?(rows.length?'noMatch':'noRows'):(all.length?'noFilteredCases':'emptyCases'))}</p>}
    {pages>1 && <div className="inline"><Button disabled={current===0} onClick={()=>go(current-1)}>{t('newer')}</Button>
      <Button disabled={current===pages-1} onClick={()=>go(current+1)}>{t('older')}</Button></div>}
  </>;
}

function UnpostedDetails({row:r,t}:{row:UnpostedTransfer;t:T}) {
  return <details className="staff-transfer-detail"><summary><strong>{r.reference}</strong> · {t(r.kind)} · {r.gross} · {t(r.status)} · <At value={r.at}/></summary>
    <p>{t('noMovement')}</p><dl className="reason-facts">
      <div><dt>{t('parent')}</dt><dd>{r.parent}</dd></div><div><dt>{t('child')}</dt><dd>{r.child}</dd></div>
      <div><dt>{t('requested')}</dt><dd>{r.gross}</dd></div><div><dt>{t('actor')}</dt><dd>{r.actor}</dd></div>
      {r.original && <div><dt>{t('original')}</dt><dd>{r.original}</dd></div>}
      {r.hierarchyVersion!==null && <div><dt>{t('hierarchy')}</dt><dd>{r.hierarchyVersion}</dd></div>}
      {r.policyVersion!==null && <div><dt>{t('policy')}</dt><dd>{r.policyVersion}</dd></div>}
      {r.approvalReference && <div><dt>{t('approval')}</dt><dd>{r.approvalReference}</dd></div>}
      {r.approvalState && <div><dt>{t('approvalState')}</dt><dd>{t(r.approvalState)}</dd></div>}
      {r.checker && <div><dt>{t('checker')}</dt><dd>{r.checker}</dd></div>}
      {r.evidenceReference && <div><dt>{t('evidence')}</dt><dd>{r.evidenceReference}</dd></div>}
      {r.reason && <div><dt>{t('reason')}</dt><dd>{r.reason}</dd></div>}
      {r.refusal && <div><dt>{t('refusal')}</dt><dd>{r.refusal}</dd></div>}
    </dl><h3>{t('lifecycle')}</h3><ol>{r.history.map((event,i)=><li key={i}>{t(event.status)} · <At value={event.at}/> · {event.actor}
      {event.reason && <> · {event.reason}</>}</li>)}</ol>
  </details>;
}
