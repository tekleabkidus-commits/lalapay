import {compareUtcTimestamps,displayFundingRequest,displayPostedLedgerRow,tryFormatTimestamp,type FundingRequestRow} from '@lalapay/shared-utils';
import {ledgerCapture,readLedger,type StaffLedgerView} from './staff-ledger';

export interface FinanceScope {tenant:string;staff:string;session:string;revision:number;asOf:string}
export interface FundingAgent {agent:string;account:string;alias:string}
export type ProofState='AVAILABLE'|'SCAN_PENDING'|'QUARANTINED'|'PERMITTED_WITHOUT_PROOF';
export interface FundingReview {
 scope:FinanceScope;reference:string;agent:string;account:string;status:FundingRequestRow['status'];at:string;proof:ProofState;
 reviewer:string|null;firstApprover:string|null;executingApprover:string|null;
}
export interface FinanceRow {scope:FinanceScope;request:FundingRequestRow;reviewSlaAt:string;review:FundingReview|null}
export interface StaffFundingView {
 realm:'tenant'|'agent'|'saas';current:boolean;scope:FinanceScope;grants:readonly string[];agents:readonly FundingAgent[];
 response:{scope:FinanceScope;complete:boolean;rows:readonly FinanceRow[]}|null;
 ledger:StaffLedgerView|null;entryFeatures:'on'|'off';
}
const known=(v:unknown):v is string=>typeof v==='string'&&!!v.trim();
const utc=(time:string)=>!!tryFormatTimestamp(time,'UTC');
const same=(a:FinanceScope,b:FinanceScope|undefined)=>!!b&&a.tenant===b.tenant&&a.staff===b.staff&&a.session===b.session&&a.revision===b.revision&&a.asOf===b.asOf;
const open=(status:FundingRequestRow['status'])=>['SUBMITTED','UNDER_REVIEW','APPROVED'].includes(status);
/** Both inputs are admitted UTC observations. Preserve even submillisecond SLA boundaries. */
export function fundingMinutesRemaining(deadline:string,observedAt:string){
 const wholeSeconds=(time:string)=>Date.parse(time.replace(/\.\d+/,''));
 const seconds=(wholeSeconds(deadline)-wholeSeconds(observedAt))/1000;
 const fraction=(time:string)=>(time.match(/\.(\d+)/)?.[1]??'').replace(/0+$/,'');
 const wholeMinutes=Math.floor(seconds/60);
 return Math.max(0,wholeMinutes+Number(seconds%60!==0||fraction(deadline)>fraction(observedAt)));
}
export function staffFundingAccess(view:StaffFundingView|null|undefined):view is StaffFundingView{
 const scope=view?.scope;
 return view?.realm==='tenant'&&view.current===true&&Array.isArray(view.grants)&&view.grants.includes('funding_requests.view')&&!!scope
  &&[scope.tenant,scope.staff,scope.session].every(known)&&Number.isSafeInteger(scope.revision)&&scope.revision>=0&&utc(scope.asOf);
}

function staffReview(row:FinanceRow){
 const record=row.request,note=row.review,last=record.timeline.at(-1)!;
 if(!note||!same(row.scope,note.scope)||note.reference!==record.reference||note.agent!==record.agent||note.account!==record.account||
  note.status!==record.status||!utc(note.at)||compareUtcTimestamps(note.at,last.at)!==0||!['AVAILABLE','SCAN_PENDING','QUARANTINED','PERMITTED_WITHOUT_PROOF'].includes(note.proof))return null;
 const wasReviewed=record.timeline.some(event=>event.status==='UNDER_REVIEW'),hasDual=record.timeline.at(-2)?.status==='APPROVED';
 const reviewable=note.proof==='AVAILABLE'||note.proof==='PERMITTED_WITHOUT_PROOF';
 if(note.proof==='QUARANTINED'&&(record.status!=='REJECTED'||record.rejection?.resubmittable!==false))return null;
 if(!reviewable&&(record.status==='UNDER_REVIEW'||record.status==='APPROVED'||record.status==='EXECUTED'))return null;
 const actor=(value:string|null)=>typeof value==='string'&&/^STAFF-LOCAL-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(value);
 if(wasReviewed?!actor(note.reviewer):note.reviewer!==null)return null;
 const firstNeeded=record.status==='APPROVED'||(record.status==='EXECUTED'&&hasDual);
 if(firstNeeded?!actor(note.firstApprover):note.firstApprover!==null)return null;
 if(record.status==='EXECUTED'?!actor(note.executingApprover):note.executingApprover!==null)return null;
 if(note.executingApprover&&note.executingApprover===note.firstApprover)return null;
 if(record.kind==='CASHOUT'&&((record.status==='EXECUTED'&&!hasDual)
  ||(note.reviewer!==null&&(note.reviewer===note.firstApprover||note.reviewer===note.executingApprover))))return null;
 return {proof:note.proof,reviewer:note.reviewer,firstApprover:note.firstApprover,executingApprover:note.executingApprover};
}
type PublicFunding=NonNullable<ReturnType<typeof displayFundingRequest>>;
export interface QueueItem {record:PublicFunding;agent:string;account:string;alias:string;deadline:string;postingKey:string|null;review:ReturnType<typeof staffReview>}
export function fundingQueue(view:StaffFundingView|null|undefined):QueueItem[]|null{
 if(!staffFundingAccess(view)||view.response?.complete!==true||!same(view.scope,view.response.scope)
  ||!Array.isArray(view.agents)||!Array.isArray(view.response.rows))return null;
 const agents=new Map<string,FundingAgent>(),aliases=new Set<string>(),accounts=new Set<string>();
 for(const subject of view.agents){
  if(!subject||![subject.agent,subject.account,subject.alias].every(known)||!/^AG-LOCAL-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(subject.alias)||agents.has(subject.agent)||accounts.has(subject.account)||aliases.has(subject.alias))return null;
  agents.set(subject.agent,subject);accounts.add(subject.account);aliases.add(subject.alias);
 }
 const references=new Set<string>(),entries=new Set<string>(),openKinds=new Set<string>(),queue:QueueItem[]=[];
 for(const row of view.response.rows){
  if(!row||!same(view.scope,row.scope)||!row.request)return null;
  const request=row.request,subject=agents.get(request.agent);
  if(!subject||subject.account!==request.account)return null;
  const displayed=displayFundingRequest({tenant:view.scope.tenant,agent:subject.agent,account:subject.account,currency:'ETB',minorUnits:2,asOf:view.scope.asOf},request);
  if(!displayed||references.has(displayed.reference)||!utc(row.reviewSlaAt)||compareUtcTimestamps(row.reviewSlaAt,displayed.timeline[0].at)<0)return null;
  references.add(displayed.reference);
  if(request.execution){if(entries.has(request.execution.entryId))return null;entries.add(request.execution.entryId);}
  if(open(displayed.status)){
   const key=JSON.stringify([subject.agent,displayed.kind]);if(openKinds.has(key))return null;openKinds.add(key);
  }
  const posted=request.execution?.postedEntry;
  const postingKey=posted?JSON.stringify([posted.tenant,posted.agent,posted.account,posted.id,posted.sequence,posted.entryType,posted.postedAt,
   posted.amount.replace(/^(-?)0+(?=\d)/,'$1'),posted.balanceAfter.replace(/^0+(?=\d)/,''),posted.attribution]):null;
  queue.push({record:displayed,alias:subject.alias,agent:subject.agent,account:subject.account,deadline:row.reviewSlaAt,postingKey,review:staffReview(row)});
 }
 return queue.sort((a,b)=>compareUtcTimestamps(a.deadline,b.deadline)||a.record.reference.localeCompare(b.record.reference));
}

/** The funding grant alone does not expose the earlier ledger's staff detail or running balance. */
export function fundingPosting(view:StaffFundingView,reference:string){
 if(!staffFundingAccess(view)||!view.grants.includes('agents.view_ledger'))return null;
 const item=fundingQueue(view)?.find(entry=>entry.record.reference===reference);
 const request=view.response?.rows.find(row=>row.request.reference===reference)?.request;
 const receipt=request?.execution,posted=receipt?.postedEntry,book=ledgerCapture(view.ledger);
 if(!item?.record.execution||!receipt||!posted||!book||book.scope.tenant!==view.scope.tenant||book.scope.staff!==view.scope.staff
  ||book.scope.session!==view.scope.session||book.scope.agent!==item.agent||book.scope.account!==item.account||book.scope.currency!=='ETB'
  ||book.scope.minorUnits!==2||compareUtcTimestamps(book.scope.asOf,view.scope.asOf)>0||compareUtcTimestamps(book.scope.asOf,receipt.executedAt)<0)return null;
 const attached=displayPostedLedgerRow(book.scope,posted);
 if(!attached)return null;
 const reading=readLedger(book);
 const match=[...reading.pages.values()].flat().find(entry=>entry.row.id===receipt.entryId);
 if(!match?.note||!item.review?.executingApprover||match.note.actor!==item.review.executingApprover||match.row.sequence!==attached.sequence
  ||match.row.balanceAfter!==attached.balanceAfter||match.row.attribution!==attached.attribution||match.row.reference!==attached.reference||match.row.entryType!==item.record.execution.entryType
  ||match.row.amount!==item.record.execution.amount||compareUtcTimestamps(match.row.postedAt,receipt.executedAt)!==0)return null;
 return {postedAt:match.row.postedAt,amount:match.row.amount,balanceAfter:match.row.balanceAfter,actor:match.note.actor,correlation:match.note.correlation};
}

interface RecordedRequest {sealed:string;public:PublicFunding;postingKey:string|null;review:QueueItem['review']}
export interface QueueHistory {head:FinanceScope;facts:Map<string,RecordedRequest>;withheldReview:Set<string>;admitted:boolean}
export function observeFunding(scope:FinanceScope,rows:readonly QueueItem[],previous?:QueueHistory):QueueHistory{
 if(previous&&(previous.head.tenant!==scope.tenant||previous.head.staff!==scope.staff||previous.head.session!==scope.session))previous=undefined;
 const facts=new Map(previous?.facts),sameRevision=previous?.head.revision===scope.revision;
 if(previous&&(scope.revision<previous.head.revision||compareUtcTimestamps(scope.asOf,previous.head.asOf)<0
  ||(sameRevision&&(scope.asOf!==previous.head.asOf||rows.length!==facts.size))))return {...previous,admitted:false};
 const seen=new Set<string>(),withheldReview=new Set<string>();
 for(const item of rows){
  const r=item.record,old=facts.get(r.reference),sealed=JSON.stringify([item.agent,item.account,r.kind,r.amount,item.deadline]);
  if(previous&&old){
   const prefix=old.public.timeline.every((event,i)=>r.timeline[i]?.status===event.status&&r.timeline[i]?.at===event.at);
   const frozen=sameRevision||!open(old.public.status);
   if(old.sealed!==sealed||!prefix||(old.postingKey!==null&&item.postingKey!==old.postingKey)
    ||(frozen&&JSON.stringify(old.public)!==JSON.stringify(r)))
    return {...previous,admitted:false};
   if(old.review&&item.review&&((frozen&&JSON.stringify(old.review)!==JSON.stringify(item.review))
    ||(old.review.reviewer!==null&&old.review.reviewer!==item.review.reviewer)))withheldReview.add(r.reference);
  }
  seen.add(r.reference);
  facts.set(r.reference,{sealed,public:r,postingKey:item.postingKey,review:withheldReview.has(r.reference)?old!.review:item.review??(old?.public.status===r.status?old.review:null)});
 }
 if(previous&&[...previous.facts.keys()].some(ref=>!seen.has(ref)))return {...previous,admitted:false};
 return {head:scope,facts,withheldReview,admitted:true};
}
