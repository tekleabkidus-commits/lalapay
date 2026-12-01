import {useEffect,useId,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,ResponsiveTable} from '@lalapay/design-system';
import {createTranslator,formatTimestamp,ledgerTypeLabels} from '@lalapay/shared-utils';
import {canReadLedger,ledgerCapture,linkedReversal,readLedger,type LedgerCapture,type LedgerReading,type PostedStaffRow,type StaffLedgerView} from './staff-ledger';
import {staffLedgerExamples} from './staff-ledger-fixtures';
import './staff-posted-ledger.css';

export const staffLedgerCopy={...ledgerTypeLabels,
 heading:'Posted ledger',example:'Staff ledger example',current:'Recorded entries',updated:'Later account observation',emptyAccount:'Account with no posted entries',missing:'Missing history page',balanceOnly:'Balance access only',
 unavailable:'Posted ledger unavailable',pageUnavailable:'This ledger page is unavailable.',empty:'No posted entries in this account history.',
 observed:'Observed at',revision:'Account revision',caption:'Posted float entries',time:'Posted at',type:'Entry type',amount:'Signed amount',after:'Book balance after posting',
 counterparty:'Transaction or transfer reference',details:'Inspect',inspect:'Inspect {type}',previous:'Newer entries',next:'Older entries',page:'Page {page} of {count}',
 note:'Posting detail',system:'System',agent:'Agent',actor:'Recorded actor',reason:'Recorded reason',correlation:'Correlation ID',none:'Not supplied',privateUnavailable:'Staff posting details unavailable.',
 verifiedFunding:'Verified off-platform funding.',reviewedAdjustment:'Reviewed account correction.',approvedReversal:'Approved full correction of the original adjustment.',
 transferCorrection:'Posted recipient leg of a full transfer correction.',evidence:'Evidence reference',evidenceNote:'Supplied evidence metadata',
 adjustmentChecked:'Review recorded for the original adjustment.',reversalChecked:'Review recorded for the full compensating entry.',
 original:'Inspect original posting',compensating:'Inspect compensating posting',linkUnavailable:'Linked posting unavailable.',corrects:'Corrects transfer',close:'Close posting detail',
 basis:'The running book balance is recorded at posting. Available float also depends on active reservations and holds.'
} as const;
type Pack=Partial<Record<keyof typeof staffLedgerCopy,string>>;
type T=ReturnType<typeof createTranslator<typeof staffLedgerCopy>>;

export function StaffPostedLedger({view,copyPack}:{view?:StaffLedgerView|null;copyPack?:Pack}){
 const t=createTranslator(staffLedgerCopy,copyPack),heading=useId();
 const [example,choose]=useState<keyof typeof staffLedgerExamples>('current');
 const source=view===undefined?staffLedgerExamples[example]:view;
 const scope=canReadLedger(source)?source.selected:null,capture=ledgerCapture(source);
 const key=scope&&JSON.stringify([scope.tenant,scope.staff,scope.session,scope.agent,scope.account,scope.currency,scope.minorUnits,view===undefined?example:null]);
 return <section id="staff-posted-ledger" className="panel spaced-panel staff-agent-float staff-posted-ledger" aria-labelledby={heading}>
  <h2 id={heading}>{t('heading')}</h2>
  {view===undefined&&<ChoiceField label={t('example')} value={example} onChange={value=>choose(value as keyof typeof staffLedgerExamples)}
   options={(Object.keys(staffLedgerExamples) as (keyof typeof staffLedgerExamples)[]).map(value=>({value,label:t(value)}))}/>}
  {scope?<Account key={key} capture={capture} t={t}/>:<Notice title={t('unavailable')}/>}
 </section>;
}
function Account({capture,t}:{capture:LedgerCapture|null;t:T}){
 const [reading,setReading]=useState<LedgerReading|undefined>(()=>capture?readLedger(capture):undefined);
 if(capture&&reading?.input!==capture){setReading(readLedger(capture,reading));return null;}
 if(!capture||!reading?.admitted)return <Notice title={t('unavailable')}/>;
 return <LedgerPages key={JSON.stringify([capture.scope.capture,capture.scope.revision,capture.scope.asOf])} reading={reading} t={t}/>;
}
function LedgerPages({reading,t}:{reading:LedgerReading;t:T}){
 const [page,go]=useState(0),[selected,select]=useState<string|null>(null);
 const capture=reading.input,slot=capture.slots[page],rows=slot&&reading.pages.get(slot.cursor);
 const trigger=useRef<HTMLButtonElement|null>(null);
 const item=rows?.find(entry=>entry.row.id===selected);
 const all=[...reading.pages.values()].flat();
 function open(entry:PostedStaffRow){
  const index=capture.slots.findIndex(s=>reading.pages.get(s.cursor)?.some(candidate=>candidate.row.id===entry.row.id));
  if(index>=0){go(index);select(entry.row.id);}
 }
 const navigate=(index:number)=>{go(index);select(null);};
 return <>
  <h3>{capture.agentReference}</h3>
  <p>{t('observed')} <time dateTime={capture.scope.asOf}>{formatTimestamp(capture.scope.asOf,'UTC')} UTC</time> · {t('revision')} {capture.scope.revision}</p>
  <p>{t('basis')}</p>
  {!slot?<Notice title={t('empty')}/>:!rows?<Notice title={t('pageUnavailable')}/>:<ResponsiveTable caption={t('caption')}
   columns={[t('time'),t('type'),t('amount'),t('after'),t('counterparty'),t('details')]}
   rows={rows.map(({row})=>({key:row.id,cells:[<time dateTime={row.postedAt}>{formatTimestamp(row.postedAt,'UTC')} UTC</time>,t(row.entryType),row.amount,row.balanceAfter,row.reference??t('none'),
    <Button aria-label={t('inspect',{type:t(row.entryType)})} onClick={event=>{trigger.current=event.currentTarget;select(row.id);}}>{t('details')}</Button>]}))}/>}
  {item&&<Posting key={item.row.id} item={item} other={linkedReversal(item,all)} open={open} close={()=>{select(null);trigger.current?.focus();}} t={t}/>}
  {!!slot&&<div className="inline"><Button disabled={page===0} onClick={()=>navigate(page-1)}>{t('previous')}</Button>
   <p role="status">{t('page',{page:String(page+1),count:String(capture.slots.length)})}</p>
   <Button disabled={page+1>=capture.slots.length} onClick={()=>navigate(page+1)}>{t('next')}</Button></div>}
 </>;
}
function Posting({item,other,open,close,t}:{item:PostedStaffRow;other:PostedStaffRow|null;open:(row:PostedStaffRow)=>void;close:()=>void;t:T}){
 const id=useId(),heading=useRef<HTMLHeadingElement>(null),[showEvidence,setEvidence]=useState(false),note=item.note;
 useEffect(()=>{heading.current?.focus();},[]);
 return <section className="posting-detail" aria-label={t('note')}><h4 ref={heading} tabIndex={-1}>{t(item.row.entryType)}</h4>
  {note?<><dl className="reason-facts">
   <div><dt>{t('actor')}</dt><dd>{note.actor==='System'?t('system'):note.actor==='Agent'?t('agent'):note.actor}</dd></div>
   <div><dt>{t('reason')}</dt><dd>{note.reason?t(note.reason):t('none')}</dd></div>
   <div><dt>{t('correlation')}</dt><dd>{note.correlation}</dd></div>
   {note.evidence&&<div><dt>{t('evidence')}</dt><dd><a className="posting-evidence-link" href={'#'+id} onClick={()=>setEvidence(true)}>{note.evidence.reference}</a></dd></div>}
   {note.corrects&&<div><dt>{t('corrects')}</dt><dd>{note.corrects}</dd></div>}
  </dl>
  {note.evidence&&showEvidence&&<section id={id} aria-label={t('evidenceNote')}><h5>{t('evidenceNote')}</h5><p>{t(note.evidence.summary)}</p></section>}
  </>:<Notice title={t('privateUnavailable')}/>}
  <div className="inline">{note?.reversal&&(other?<Button onClick={()=>open(other)}>{t(item.row.entryType==='REVERSAL'?'original':'compensating')}</Button>:<p>{t('linkUnavailable')}</p>)}
   <Button onClick={close}>{t('close')}</Button></div>
 </section>;
}
