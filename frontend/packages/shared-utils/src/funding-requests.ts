import {compareUtcTimestamps,formatMoney,tryFormatTimestamp} from './index';
import {displayPostedLedgerRow,postedLedgerExamples,type PostedLedgerRow} from './posted-ledger';

export interface FundingScope {tenant:string;agent:string;account:string;currency:string;minorUnits:number;asOf:string}
export type FundingStatus='SUBMITTED'|'UNDER_REVIEW'|'APPROVED'|'EXECUTED'|'REJECTED'|'WITHDRAWN';
export interface FundingEvent {status:FundingStatus;at:string}
export interface FundingRequestRow extends FundingScope {
  reference:string;kind:'TOPUP'|'CASHOUT';amount:string;status:FundingStatus;timeline:FundingEvent[];
  execution:{entryId:string;requestReference:string;operationReference:string;executedAt:string;postedEntry:PostedLedgerRow}|null;
  rejection:{reason:string;resubmittable:boolean}|null;
}
export const fundingStatuses:Record<FundingStatus,string>={SUBMITTED:'Submitted',UNDER_REVIEW:'Under review',APPROVED:'Approved — awaiting second approval',
  EXECUTED:'Executed',REJECTED:'Rejected',WITHDRAWN:'Withdrawn'};
const transitions:Record<FundingStatus,FundingStatus[]>={
  SUBMITTED:['UNDER_REVIEW','APPROVED','REJECTED','WITHDRAWN'],UNDER_REVIEW:['APPROVED','EXECUTED','REJECTED','WITHDRAWN'],
  APPROVED:['UNDER_REVIEW','EXECUTED','REJECTED','WITHDRAWN'],EXECUTED:[],REJECTED:[],WITHDRAWN:[],
};
export function validFundingScope(scope:FundingScope) {
  return !!scope && [scope.tenant,scope.agent,scope.account].every(v=>typeof v==='string' && !!v.trim())
    && typeof scope.currency==='string' && /^[A-Z]{3}$/.test(scope.currency) && Number.isInteger(scope.minorUnits)
    && scope.minorUnits>=0 && scope.minorUnits<=4 && !!tryFormatTimestamp(scope.asOf,'UTC');
}
export function sameFundingScope(a:FundingScope,b:FundingScope) {
  return !!a && !!b && (['tenant','agent','account','currency','minorUnits','asOf'] as const).every(k=>a[k]===b[k]);
}
export function displayFundingRequest(scope:FundingScope,row:FundingRequestRow) {
  if (!validFundingScope(scope) || !sameFundingScope(scope,row) || typeof row.reference!=='string'
    || !/^FR-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(row.reference) || (row.kind!=='TOPUP' && row.kind!=='CASHOUT')
    || typeof row.amount!=='string' || !/^\d{1,16}(?:\.\d{1,4})?$/.test(row.amount) || !/[1-9]/.test(row.amount)
    || (row.amount.split('.')[1]?.length??0)!==scope.minorUnits || !Array.isArray(row.timeline) || row.timeline[0]?.status!=='SUBMITTED'
    || row.timeline.at(-1)?.status!==row.status) return null;
  const timeline:FundingEvent[]=[];
  for (const event of row.timeline) {
    const previous=timeline.at(-1);
    if (!event || !Object.hasOwn(transitions,event.status) || !tryFormatTimestamp(event.at,'UTC') || compareUtcTimestamps(event.at,scope.asOf)>0
      || (previous && (!transitions[previous.status].includes(event.status) || compareUtcTimestamps(previous.at,event.at)>0))) return null;
    timeline.push({status:event.status,at:event.at});
  }
  let rejection=null;
  if (row.status==='REJECTED') {
    if (!row.rejection || typeof row.rejection.reason!=='string' || !row.rejection.reason.trim() || typeof row.rejection.resubmittable!=='boolean') return null;
    rejection={reason:row.rejection.reason,resubmittable:row.rejection.resubmittable};
  } else if (row.rejection!==null) return null;
  const amount=formatMoney(row.amount.replace(/^0+(?=\d)/,''),scope.currency);
  let execution:{entryType:'ADMIN_TOPUP'|'ADMIN_DEDUCTION';amount:string;operationReference:string;executedAt:string}|null=null;
  if (row.status==='EXECUTED') {
    // This profile uses the documented interim cash-out dual threshold. Expiry returns the request to review.
    if (row.kind==='CASHOUT' && timeline.at(-2)?.status!=='APPROVED') return null;
    const receipt=row.execution,entry=receipt?.postedEntry;
    if (!receipt || !entry || receipt.entryId!==entry.id || receipt.requestReference!==row.reference
      || receipt.operationReference!=='FFR-'+row.reference || !tryFormatTimestamp(receipt.executedAt,'UTC')
      || !tryFormatTimestamp(entry.postedAt,'UTC') || compareUtcTimestamps(receipt.executedAt,timeline.at(-1)!.at)!==0
      || compareUtcTimestamps(entry.postedAt,receipt.executedAt)!==0
      || entry.tenant!==scope.tenant || entry.agent!==scope.agent || entry.account!==scope.account || entry.currency!==scope.currency
      || entry.minorUnits!==scope.minorUnits || !tryFormatTimestamp(entry.asOf,'UTC') || compareUtcTimestamps(entry.asOf,scope.asOf)>0) return null;
    const posting=displayPostedLedgerRow(entry,entry);
    const entryType=row.kind==='TOPUP'?'ADMIN_TOPUP':'ADMIN_DEDUCTION';
    if (!posting || posting.entryType!==entryType || posting.amount!==(row.kind==='TOPUP'?'+':'−')+amount) return null;
    execution={entryType,amount:posting.amount,operationReference:receipt.operationReference,executedAt:receipt.executedAt};
  } else if (row.execution!==null) return null;
  return {reference:row.reference,kind:row.kind,amount,status:row.status,timeline,execution,rejection};
}
export function fundingRequestExamples(cut:'current'|'earlier'='current'):FundingRequestRow[] {
  const owner={tenant:'tenant-demo',agent:'agent-demo',account:'account-float-demo',currency:'ETB',minorUnits:2};
  const scope={...owner,asOf:cut==='current'?'2026-09-19T10:00:00Z':'2026-09-19T08:05:00Z'};
  const time=(day:number,clock:string)=>'2026-09-'+day+'T'+clock+':00Z';
  const row=(reference:string,kind:FundingRequestRow['kind'],amount:string,day:number,events:[FundingStatus,string][],
    rejection:FundingRequestRow['rejection']=null,execution:FundingRequestRow['execution']=null):FundingRequestRow=>{
    const timeline=events.map(([status,clock])=>({status,at:time(day,clock)}));
    return {...scope,reference,kind,amount,status:timeline.at(-1)!.status,timeline,rejection,execution};
  };
  const topup=postedLedgerExamples().find(entry=>entry.id==='local-post-11')!;
  const cashout:PostedLedgerRow={...owner,id:'local-funding-post-08',sequence:'8',revision:9,asOf:time(18,'12:30'),
    postedAt:time(18,'12:30'),entryType:'ADMIN_DEDUCTION',amount:'-350.00',balanceAfter:'12150.75',reference:null,attribution:'Staff'};
  return [
    row('FR-01M2WAVT000000000000000006','TOPUP','800.00',19,cut==='earlier'?[['SUBMITTED','08:00']]:[['SUBMITTED','08:00'],['UNDER_REVIEW','08:10']]),
    row('FR-01M2W7DYC00000000000000005','CASHOUT','600.00',19,[['SUBMITTED','07:00'],['UNDER_REVIEW','07:10'],['APPROVED','07:20']]),
    row('FR-01M2TKY0000000000000000007','TOPUP','275.00',18,[['SUBMITTED','16:00'],['UNDER_REVIEW','16:10'],['REJECTED','16:20']],
      {reason:'The proof does not match this request.',resubmittable:false}),
    row('FR-01M2TGG4C00000000000000004','CASHOUT','200.00',18,[['SUBMITTED','15:00'],['WITHDRAWN','15:10']]),
    row('FR-01M2TD28R00000000000000003','TOPUP','450.00',18,[['SUBMITTED','14:00'],['UNDER_REVIEW','14:10'],['REJECTED','14:20']],
      {reason:'The transfer is not yet visible.',resubmittable:true}),
    row('FR-01M2T66HG00000000000000002','CASHOUT','350.00',18,[['SUBMITTED','12:00'],['UNDER_REVIEW','12:10'],['APPROVED','12:20'],['EXECUTED','12:30']],null,
      {entryId:'local-funding-post-08',requestReference:'FR-01M2T66HG00000000000000002',operationReference:'FFR-FR-01M2T66HG00000000000000002',
        executedAt:time(18,'12:30'),postedEntry:cashout}),
    row('FR-01M2QJ2WP00000000000000001','TOPUP','10000.00',17,[['SUBMITTED','11:30'],['UNDER_REVIEW','11:40'],['EXECUTED','12:00']],null,
      {entryId:'local-post-11',requestReference:'FR-01M2QJ2WP00000000000000001',operationReference:'FFR-FR-01M2QJ2WP00000000000000001',
        executedAt:time(17,'12:00'),postedEntry:topup}),
  ];
}
