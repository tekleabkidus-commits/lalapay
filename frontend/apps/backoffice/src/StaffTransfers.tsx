import React,{useId,useLayoutEffect,useRef,useState} from 'react';
import {ChoiceField,Field,Notice} from '@lalapay/design-system';
import {compareUtcTimestamps,createTranslator} from '@lalapay/shared-utils';
import {staffTransferExamples} from './staff-transfer-fixtures';
import {staffTransferRows,transferAccess,type StaffTransferView,type PostedTransfer} from './staff-transfers';

export const staffTransferCopy={
  title:'Float transfers',example:'Transfer workbench example',current:'Current transfer history',earlier:'Earlier transfer history',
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
type Example=keyof typeof staffTransferExamples;
function At({value}:{value:string}) {return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/,' UTC')}</time>;}
export function StaffTransfers({view,copyPack}:{view?:StaffTransferView|null;copyPack?:Partial<typeof staffTransferCopy>}) {
  const [example,setExample]=useState<Example>('current');
  const source=view===undefined?staffTransferExamples[example]:view,t=createTranslator(staffTransferCopy,copyPack),id=useId();
  return <section id="staff-transfers" aria-labelledby={id} className="panel spaced-panel staff-funding staff-transfers">
    <h2 id={id}>{t('title')}</h2>
    {view===undefined && <ChoiceField label={t('example')} value={example} onChange={v=>setExample(v as Example)}
      options={(Object.keys(staffTransferExamples) as Example[]).map(value=>({value,label:t(value)}))}/>}
    {transferAccess(source)?<Observed key={JSON.stringify([view===undefined?example:null,source.scope.tenant,source.scope.session,source.scope.staff,source.scope.currency,
      source.scope.minorUnits,source.scope.from])} view={source} t={t}/>:<Notice title={t('noAccess')}/>}
  </section>;
}
function Observed({view,t}:{view:StaffTransferView;t:T}) {
  const candidate=staffTransferRows(view),previous=useRef<{rows:PostedTransfer[];scope:StaffTransferView['scope']}|null>(null);
  const prior=previous.current, indexed=new Map(candidate?.map(row=>[row.reference,JSON.stringify(row)]));
  const rows=candidate && (!prior || (view.scope.revision>=prior.scope.revision && compareUtcTimestamps(view.scope.asOf,prior.scope.asOf)>=0
    && (view.scope.revision!==prior.scope.revision || candidate.length===prior.rows.length)
    && prior.rows.every(row=>indexed.get(row.reference)===JSON.stringify(row))))?candidate:null;
  useLayoutEffect(()=>{if(rows)previous.current={scope:{...view.scope},rows};},[view,rows]);
  if (!rows) return <Notice title={t('unavailable')}/>;
  return <List key={JSON.stringify([view.scope.revision,view.scope.asOf])} view={view} rows={rows} t={t}/>;
}
function List({view,rows,t}:{view:StaffTransferView;rows:PostedTransfer[];t:T}) {
  const [kind,setKind]=useState(''),[subject,setSubject]=useState(''),[reference,setReference]=useState(''),[date,setDate]=useState('');
  const parties=new Map(rows.flatMap(r=>[[r.parentAgent,r.parent],[r.childAgent,r.child]] as [string,string][]));
  const participants=Array.from(parties), selected=participants.find((_,i)=>subject===String(i))?.[0];
  const filtered=rows.filter(r=>(!kind || r.kind===kind) && (!selected || r.parentAgent===selected || r.childAgent===selected)
    && (!date || r.at.slice(0,10)===date) && r.reference.includes(reference.trim().toUpperCase()));
  return <><p>{t('from')} <At value={view.scope.from}/> · {t('through')} <At value={view.scope.asOf}/></p><p>{t('internal')}</p>
    <div className="funding-filters"><ChoiceField label={t('kind')} value={kind} onChange={setKind} options={[
      {value:'',label:t('allKinds')},...(['PARENT_TO_CHILD','CORRECTION'] as const).map(value=>({value,label:t(value)}))]}/>
      <ChoiceField label={t('participant')} value={subject} onChange={setSubject} options={[{value:'',label:t('allParties')},...participants.map(([,label],i)=>({value:String(i),label}))]}/>
      <Field type="date" label={t('date')} value={date} onChange={e=>setDate(e.currentTarget.value)}/>
      <Field label={t('reference')} value={reference} onChange={e=>setReference(e.currentTarget.value)}/></div>
    {filtered.length?filtered.map(r=><details key={r.reference} className="staff-transfer-detail"><summary>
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
    </dl>}</details>):<p role="status">{t(rows.length?'noMatch':'noRows')}</p>}
  </>;
}
