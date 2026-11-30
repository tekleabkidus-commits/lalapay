import {useEffect,useRef,useState} from 'react';
import {AuthorityStore,ImmutableStatementCache,type StatementScope} from '@lalapay/api-client';
import {Button,ChoiceField,Notice,ResponsiveTable,Skeleton,StatusBadge} from '@lalapay/design-system';
import {compareUtcTimestamps,createTranslator,formatMoney,formatTimestamp,isCalendarDate} from '@lalapay/shared-utils';
import {statementCopy} from './statement-copy';
import {statementFixtures,type StatementDisplayFixture,type StatementPage,type StatementRow,type StatementTotals} from './statement-fixtures';
import './statement-styles.css';
type CopyPack=Partial<Record<keyof typeof statementCopy,string>>;
type Metadata=Pick<StatementDisplayFixture,'day'|'currency'|'timeZone'|'windowFrom'|'windowTo'>;
type SavedPage={page:StatementPage;metadata:Metadata};
type Context={store:AuthorityStore;cache:ImmutableStatementCache};
// V1 tenant withdrawals are denominated in ETB, with two fractional digits.
function isStatementAmount(amount:unknown):amount is string{
 return typeof amount==='string'&&/^[0-9]{1,16}\.[0-9]{2}$/.test(amount);
}
function unpadAmount(amount:string):string{
 return amount.replace(/^0+(?=\d)/,'');
}
function displayableValues(totals:StatementTotals,rows:readonly StatementRow[],currency:string):boolean{
 if(currency!=='ETB'||!totals||!Number.isSafeInteger(totals.rowCount)||totals.rowCount<0||!Array.isArray(rows)||rows.length>totals.rowCount)return false;
 const amounts=[totals.requested,totals.confirmed,totals.cancelled,totals.providerFinalized,totals.providerUnfinalized];
 for(const amount of amounts){
  if(!isStatementAmount(amount)||(totals.rowCount===0&&unpadAmount(amount)!=='0.00'))return false;
 }
 const confirmed=unpadAmount(totals.confirmed),finalized=unpadAmount(totals.providerFinalized),unfinalized=unpadAmount(totals.providerUnfinalized);
 if(confirmed==='0.00'&&(finalized!=='0.00'||unfinalized!=='0.00'))return false;
 // Either subset accounts for the whole confirmed amount exactly when the other is zero.
 if((finalized==='0.00')!==(unfinalized===confirmed))return false;
 if((unfinalized==='0.00')!==(finalized===confirmed))return false;
 for(const row of rows){
  if(!row||typeof row.reference!=='string'||!isStatementAmount(row.requested)||!isStatementAmount(row.confirmed))return false;
  if(row.outcome==='CONFIRMED'){
   if(row.providerFinality!=='FINALIZED'&&row.providerFinality!=='NONE')return false;
   if(unpadAmount(row.confirmed)!==unpadAmount(row.requested))return false;
  }else if(row.outcome!=='CANCELLED'||row.providerFinality!==null||unpadAmount(row.confirmed)!=='0.00')return false;
 }
 return true;
}
function displayablePeriod(metadata:Metadata):boolean{
 try{
  if(!isCalendarDate(metadata.day)||compareUtcTimestamps(metadata.windowFrom,metadata.windowTo)>=0)return false;
  formatTimestamp(metadata.windowFrom,metadata.timeZone);
  return true;
 }catch{return false;}
}
function matchesRevision(root:SavedPage,page:StatementPage,metadata:Metadata):boolean{
 const pinned=root.metadata;
 return pinned.timeZone===metadata.timeZone&&pinned.currency===metadata.currency
  &&compareUtcTimestamps(pinned.windowFrom,metadata.windowFrom)===0
  &&compareUtcTimestamps(pinned.windowTo,metadata.windowTo)===0
  &&compareUtcTimestamps(root.page.publishedAt,page.publishedAt)===0
  &&root.page.pageCount===page.pageCount&&root.page.supersedes===page.supersedes
  &&(Object.keys(root.page.totals) as (keyof StatementTotals)[]).every(key=>root.page.totals[key]===page.totals[key]);
}
// Narrow display admission for supplied examples, not a generated API validator or
// canonical/digest verification. Invalid or incomplete pages never create zero data.
function displayable(page:StatementPage,metadata:Metadata):boolean{
 try{
  if(!Number.isSafeInteger(page.revision)||page.revision<1||!Number.isSafeInteger(page.ordinal)||page.ordinal<1||!Number.isSafeInteger(page.pageCount)||page.pageCount<page.ordinal||!displayableValues(page.totals,page.rows,metadata.currency))return false;
  if(page.supersedes!==null&&(!Number.isSafeInteger(page.supersedes)||page.supersedes<1||page.supersedes>=page.revision))return false;
  if((page.cursor===null)!==(page.ordinal===1)||page.rows.length>page.totals.rowCount)return false;
  return compareUtcTimestamps(page.publishedAt,metadata.windowTo)>=0;
 }catch{return false;}
}

export function StatementExamples({fixture,copyPack}:{fixture?:StatementDisplayFixture;copyPack?:CopyPack}){
 const t=createTranslator(statementCopy,copyPack),[choice,setChoice]=useState<keyof typeof statementFixtures>('final');const record=fixture??statementFixtures[choice];
 const ownerKey=JSON.stringify([record.identity.tenant,record.identity.subject,record.identity.sessionInstance,record.lineage,record.day,record.reportKind,record.scope,fixture?null:choice]),previous=useRef(ownerKey),heading=useRef<HTMLHeadingElement>(null);
 useEffect(()=>{if(previous.current!==ownerKey){previous.current=ownerKey;heading.current?.focus();}},[ownerKey]);
 return <section id="statement-display-examples" className="panel spaced-panel"><h2 ref={heading} tabIndex={-1}>{t('heading')}</h2><p>{t('intro')}</p>
  {!fixture&&<ChoiceField label={t('scenario')} value={choice} onChange={value=>setChoice(value as keyof typeof statementFixtures)} options={(Object.keys(statementFixtures) as (keyof typeof statementFixtures)[]).map(value=>({value,label:t(value)}))}/>}
  {record.scope==='removed'?<Notice title={t('removedTitle')}>{t('removedBody')}</Notice>:<ScopedStatement key={ownerKey} record={record} copyPack={copyPack}/>}
 </section>;
}

function ScopedStatement({record,copyPack}:{record:StatementDisplayFixture;copyPack?:CopyPack}){
 const t=createTranslator(statementCopy,copyPack),[context,setContext]=useState<Context|null>(null);
 // Setup creates a fresh owned context on each StrictMode setup; cleanup never leaves
 // a disposed singleton for the following setup. There is no network or external store.
 useEffect(()=>{const store=new AuthorityStore('backoffice',50);store.switchAuthority(record.identity);const cache=new ImmutableStatementCache(store);setContext({store,cache});return()=>{cache.dispose();store.clearAuthority();};},[]);
 return context?<StatementBody context={context} record={record} copyPack={copyPack}/>:<Skeleton label={t('loading')}/>;
}

function StatementBody({context,record,copyPack}:{context:Context;record:StatementDisplayFixture;copyPack?:CopyPack}){
 const t=createTranslator(statementCopy,copyPack),[selected,setSelected]=useState<number|null>(null),[cursor,setCursor]=useState<string|null>(null),[revisions,setRevisions]=useState<readonly number[]>([]),[,setEpoch]=useState(0);
 const periodValid=displayablePeriod(record);
 const scope:StatementScope={tenant:record.identity.tenant,lineage:record.lineage,day:record.day,reportKind:record.reportKind};
 useEffect(()=>{
  const ticket=context.store.beginRead(),metadata:Metadata={day:record.day,currency:record.currency,timeZone:record.timeZone,windowFrom:record.windowFrom,windowTo:record.windowTo};
  const roots:number[]=[];
  const pages=record.publication==='FINAL'&&periodValid?record.pages.filter(page=>displayable(page,metadata)):[];
  // A continuation can arrive before its root in the same response.
  for(const page of [...pages.filter(page=>page.cursor===null),...pages.filter(page=>page.cursor!==null)]){
   if(page.cursor!==null){
    const root=context.cache.getArtifact({...scope,revision:page.revision,cursor:null}) as SavedPage|undefined;
    if(!root||!matchesRevision(root,page,metadata))continue;
   }
   context.cache.acceptArtifact(ticket,{...scope,revision:page.revision,cursor:page.cursor},{page,metadata});
   if(page.cursor===null&&context.cache.getArtifact({...scope,revision:page.revision,cursor:null}))roots.push(page.revision);
   if(selected!==null){context.cache.getArtifact({...scope,revision:selected,cursor:null});context.cache.getArtifact({...scope,revision:selected,cursor});}
  }
  if(record.notice)context.cache.acceptNotice(ticket,scope,{noticeReference:record.notice.reference,revision:record.notice.revision,correctionNotice:record.notice.reasonKey});
  setRevisions(previous=>Array.from(new Set([...previous,...roots])).filter(revision=>context.cache.getArtifact({...scope,revision,cursor:null})).sort((a,b)=>a-b));
  setSelected(previous=>previous??(record.initialRevision!==null&&context.cache.getArtifact({...scope,revision:record.initialRevision,cursor:null})?record.initialRevision:null));
  if(!record.reachable)context.store.markApiUnreachable(ticket);
  setEpoch(value=>value+1);
 },[context,record]);
 const root=selected===null?undefined:context.cache.getArtifact({...scope,revision:selected,cursor:null}) as SavedPage|undefined;
 const saved=selected===null?undefined:context.cache.getArtifact({...scope,revision:selected,cursor}) as SavedPage|undefined;
 const notice=context.cache.getNotice(scope),metadata=root?.metadata??record,final=!!root;
 const candidate=record.preview,preview=!final&&periodValid&&['OPEN','CLOSING'].includes(record.publication)&&candidate&&Number.isSafeInteger(candidate.ordinal)&&candidate.ordinal>=1&&Number.isSafeInteger(candidate.pageCount)&&candidate.pageCount>=candidate.ordinal&&displayableValues(candidate.totals,candidate.rows,record.currency)?candidate:null;
 const totals=final?root.page.totals:preview?.totals,rows=final?saved?.page.rows:preview?.rows;
 const money=(value:string)=>formatMoney(unpadAmount(value),metadata.currency);
 const publication=final?'FINAL':record.publication==='FINAL'?'UNAVAILABLE':record.publication;
 const selectRevision=(revision:number)=>{if(context.cache.getArtifact({...scope,revision,cursor:null})){setSelected(revision);setCursor(null);}};
 const renderTotals=(values:StatementTotals)=><dl className="statement-totals"><dt>{t('rows')}</dt><dd>{values.rowCount}</dd><dt>{t('requested')}</dt><dd>{money(values.requested)}</dd><dt>{t('confirmed')}</dt><dd>{money(values.confirmed)}</dd><dt>{t('cancelled')}</dt><dd>{money(values.cancelled)}</dd><dt>{t('finalized')}</dt><dd>{money(values.providerFinalized)}</dd><dt>{t('unfinalized')}</dt><dd>{money(values.providerUnfinalized)}</dd></dl>;
 const renderRows=(values:readonly StatementRow[])=><ResponsiveTable caption={t(final?'table':'previewTable')} columns={[t('reference'),t('requestedColumn'),t('confirmedColumn'),t('status'),t('provider')]} rows={values.map(row=>({key:row.reference,cells:[row.reference,money(row.requested),money(row.confirmed),<StatusBadge label={t(row.outcome==='CONFIRMED'?'confirmedState':'cancelledState')}/>,t(row.providerFinality===null?'providerNotApplicable':row.providerFinality==='FINALIZED'?'providerFinalized':'providerUnfinalized')]}))}/>;
 return <div>
  <StatusBadge label={t(publication==='OPEN'?'openState':publication==='CLOSING'?'closingState':publication==='FINAL'?'finalState':'unavailableState')} tone={publication==='FINAL'?'positive':publication==='CLOSING'?'warning':'neutral'}/>
  {!record.fresh&&<Notice title={t('staleTitle')} tone="warning">{t('staleBody')}</Notice>}{!record.reachable&&<Notice title={t('offlineTitle')} tone="warning">{t('offlineBody')}</Notice>}
  {record.publication==='UNAVAILABLE'&&<Notice title={t('unavailableState')}>{t('unavailableBody')}</Notice>}
  {!final&&publication==='OPEN'&&<p>{t('openBody')}</p>}{!final&&publication==='CLOSING'&&<Notice title={t('closingState')}><p>{t('closingBody')}</p><Button disabled>{t('supportCase')}</Button><p className="hint">{t('supportGate')}</p></Notice>}
  {(final||periodValid)&&<dl><dt>{t('date')}</dt><dd>{metadata.day}</dd><dt>{t('zone')}</dt><dd>{metadata.timeZone}</dd><dt>{t('window')}</dt><dd>{metadata.windowFrom} → {metadata.windowTo}</dd><dt>{t('basis')}</dt><dd>{t('basisText')}</dd>
   {root&&<><dt>{t('revision')}</dt><dd>{root.page.revision}</dd><dt>{t('published')}</dt><dd><time dateTime={root.page.publishedAt}>{formatTimestamp(root.page.publishedAt,metadata.timeZone)}</time></dd>{root.page.supersedes!==null&&<><dt>{t('supersedes',{revision:String(root.page.supersedes)})}</dt><dd>{t('correctionReason')}</dd></>}</>}
  </dl>}
  {record.correctionPending&&final&&<Notice title={t('pendingTitle')}>{t('pendingBody')}</Notice>}
  {notice&&root&&<Notice title={t('correctionTitle')}><p>{t('correctionBody',{newer:String(notice.revision)})}</p><p>{t('reason')}: {t(notice.correctionNotice==='correctionReason'?'correctionReason':'reasonUnavailable')}</p><div className="inline" aria-label={t('retained')}>{revisions.map(revision=><Button key={revision} aria-pressed={revision===selected} onClick={()=>selectRevision(revision)}>{t('viewRevision',{revision:String(revision)})}</Button>)}</div></Notice>}
  {preview&&<Notice title={t('provisional')}>{t('previewPage',{page:String(preview.ordinal),pages:String(preview.pageCount)})}</Notice>}
  {totals?renderTotals(totals):<Notice title={t('emptyValue')}>{t('noPreview')}</Notice>}
  {final&&!saved?<Notice title={t('pageUnavailable')} tone="warning">{t('pageUnavailableBody')}</Notice>:rows&&totals?.rowCount===0&&final?<Notice title={t('noActivity')}>{t('zeroBody')}</Notice>:rows?renderRows(rows):null}
  {final&&<div className="inline"><Button disabled={cursor===null} onClick={()=>setCursor(saved?.page.previous??null)}>{t('previous')}</Button><p role="status">{saved?t('page',{page:String(saved.page.ordinal),pages:String(saved.page.pageCount)}):t('selection',{revision:String(selected)})}</p><Button disabled={!saved?.page.next} onClick={()=>{if(saved?.page.next)setCursor(saved.page.next);}}>{t('next')}</Button></div>}
  <div className="inline"><Button disabled>{t('download')}</Button><Button disabled>{t('refresh')}</Button></div><p className="hint">{t('downloadGate')}</p><p className="hint">{t('refreshGate')}</p>
 </div>;
}
