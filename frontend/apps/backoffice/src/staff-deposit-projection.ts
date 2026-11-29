import {compareUtcTimestamps, formatMoney, tryFormatTimestamp} from '@lalapay/shared-utils';

export type DepositState = 'AWAITING_PAYMENT' | 'PAYMENT_SUBMITTED' | 'CONFIRMED' | 'EXPIRED' | 'PAYMENT_NOT_FOUND';
export interface Receipt {
  tenant:string;
  reference:string;
  at:string;
  amount:string;
  currency:string;
  customization:'NONE'|'DOWNWARD'|'UPWARD';
  requested?:string;
}
export interface StaffDeposit {
  tenant:string;
  reference:string;
  state:DepositState;
  requested:string;
  currency:string;
  method:'bank'|'wallet';
  agentRef:string;
  maskedPlayer:string;
  assignedAt:string;
  submittedAt?:string;
  deadline?:string;
  receipt?:Receipt;
  closure?:{
    tenant:string;
    reference:string;
    state:'EXPIRED'|'PAYMENT_NOT_FOUND';
    at:string;
    paymentDeadline?:string;
  };
}
export interface DepositWindow {
  realm:'tenant'|'saas';
  tenant:string|null;
  staff:string|null;
  revision:string;
  observedAt:string;
  fresh:boolean;
  grants:readonly string[];
  rows:readonly StaffDeposit[];
}

export const utc = (value:string|undefined) => tryFormatTimestamp(value,'UTC');
const text = (value:unknown) => typeof value === 'string' && value.trim().length > 0;
const matches = (pattern:RegExp,value:unknown) => typeof value === 'string' && pattern.test(value);
export const validDepositAmount = (value:unknown) => matches(/^(?:0|[1-9][0-9]{0,15})\.[0-9]{2}$/,value) && value !== '0.00';

export function canReadDeposits(view:DepositWindow|null|undefined):view is DepositWindow {
  return !!view && view.realm === 'tenant' && text(view.tenant) && text(view.staff) && text(view.revision)
    && typeof view.fresh === 'boolean' && !!utc(view.observedAt) && Array.isArray(view.grants)
    && view.grants.includes('deposits.view') && Array.isArray(view.rows);
}
function occursBetween(at:string|undefined, start:string, end:string):at is string {
  return at!==undefined && !!utc(at) && compareUtcTimestamps(at,start)>=0 && compareUtcTimestamps(at,end)<=0;
}
/** Compare only validated V1 ETB decimals. The direction itself must come from the receipt. */
export function validReceiptAmounts(receipt:Receipt, requested:string) {
  if (!validDepositAmount(requested)) return false;
  if (receipt.requested!==undefined && receipt.requested!==requested) return false;
  if (receipt.customization==='NONE') return receipt.amount===requested;
  if (receipt.requested!==requested || !validDepositAmount(receipt.amount)) return false;
  const originalMinor=BigInt(requested.replace('.',''));
  const confirmedMinor=BigInt(receipt.amount.replace('.',''));
  return (receipt.customization==='DOWNWARD' && confirmedMinor<originalMinor)
    || (receipt.customization==='UPWARD' && confirmedMinor>originalMinor);
}

function validObservation(row:StaffDeposit, view:DepositWindow) {
  if (!matches(/^DP-LOCAL-[A-Z0-9-]+$/,row.reference) || !matches(/^AG-LOCAL-[A-Z0-9-]+$/,row.agentRef)
    || !matches(/^•••• [0-9]{4}$/,row.maskedPlayer) || !['bank','wallet'].includes(row.method)
    || row.currency!=='ETB' || !validDepositAmount(row.requested) || !utc(row.assignedAt)
    || compareUtcTimestamps(row.assignedAt,view.observedAt)>0) return false;

  if (row.state==='EXPIRED' || row.state==='PAYMENT_NOT_FOUND') {
    const event=row.closure;
    if (!event || event.tenant!==row.tenant || event.reference!==row.reference || event.state!==row.state
      || row.receipt!==undefined || row.deadline!==undefined || !occursBetween(event.at,row.assignedAt,view.observedAt)) return false;
    if (row.state==='EXPIRED') return view.grants.includes('deposits.view_expired') && row.submittedAt===undefined
      && occursBetween(event.paymentDeadline,row.assignedAt,event.at);
    return view.grants.includes('deposits.view_payment_not_found') && event.paymentDeadline===undefined
      && occursBetween(row.submittedAt,row.assignedAt,event.at);
  }
  if (row.closure!==undefined) return false;
  if (row.state==='CONFIRMED') {
    const receipt=row.receipt;
    return view.grants.includes('deposits.view_confirmed') && row.deadline===undefined
      && occursBetween(row.submittedAt,row.assignedAt,view.observedAt)
      && !!receipt && receipt.tenant===row.tenant && receipt.reference===row.reference
      && occursBetween(receipt.at,row.submittedAt,view.observedAt)
      && receipt.currency===row.currency && (receipt.customization==='NONE' || view.grants.includes('customized_deposits.view'))
      && validReceiptAmounts(receipt,row.requested);
  }
  if (!view.grants.includes('deposits.view_pending') || row.receipt!==undefined || row.deadline===undefined || !utc(row.deadline)) return false;
  if (row.state==='AWAITING_PAYMENT') return row.submittedAt===undefined && compareUtcTimestamps(row.deadline,row.assignedAt)>=0;
  return row.state==='PAYMENT_SUBMITTED' && occursBetween(row.submittedAt,row.assignedAt,view.observedAt)
    && compareUtcTimestamps(row.deadline,row.submittedAt)>=0;
}

export function depositRows(view:DepositWindow) {
  if (!canReadDeposits(view)) return [];
  const owned=view.rows.filter(row=>row?.tenant===view.tenant);
  const counts=new Map<string,number>();
  for (const row of owned) counts.set(row.reference,(counts.get(row.reference)??0)+1);
  return owned.filter(row=>counts.get(row.reference)===1 && validObservation(row,view)).map(row=>({
    row, detailsAvailable:view.fresh && view.grants.includes('deposits.view_details')
      && (!row.receipt || row.receipt.customization==='NONE' || view.grants.includes('customized_deposits.view_details')),
    requested:formatMoney(row.requested,row.currency),
    confirmed:row.receipt ? formatMoney(row.receipt.amount,row.receipt.currency) : null,
  }));
}
