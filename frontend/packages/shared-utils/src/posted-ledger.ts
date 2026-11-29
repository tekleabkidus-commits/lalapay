import {compareUtcTimestamps, formatMoney, tryFormatTimestamp} from './index';
import type {FloatAccountScope} from './float-account';

export const ledgerTypeLabels = {
  DEPOSIT_DEBIT:'Deposit debit', WITHDRAWAL_CREDIT:'Withdrawal credit', MANUAL_DEPOSIT_DEBIT:'Manual deposit debit',
  ADMIN_TOPUP:'Staff top-up', ADMIN_DEDUCTION:'Staff deduction', COMMISSION_CREDIT:'Commission credit',
  ADJUSTMENT_CREDIT:'Adjustment credit', ADJUSTMENT_DEBIT:'Adjustment debit', REVERSAL:'Reversal',
  WITHDRAWAL_EXCEPTION_CREDIT:'Withdrawal exception credit', TRANSFER_OUT:'Transfer out', TRANSFER_IN:'Transfer in',
};
export type LedgerEntryType = keyof typeof ledgerTypeLabels;
export interface PostedLedgerRow extends FloatAccountScope {
  id:string; sequence:string; postedAt:string; entryType:LedgerEntryType; amount:string; balanceAfter:string;
  reference:string|null; attribution:'System'|'Staff'|null;
}

// These public observations are independent of private staff inspection and other transaction examples.
export function postedLedgerExamples():PostedLedgerRow[] {
  const scope={tenant:'tenant-demo',agent:'agent-demo',account:'account-float-demo',currency:'ETB',minorUnits:2,
    revision:7,asOf:'2026-09-18T09:00:00Z'};
  const row=(id:string,sequence:string,postedAt:string,entryType:LedgerEntryType,amount:string,balanceAfter:string,
    reference:string|null,attribution:PostedLedgerRow['attribution']):PostedLedgerRow=>
    ({...scope,id,sequence,postedAt,entryType,amount,balanceAfter,reference,attribution});
  return [
    row('local-post-17','7','2026-09-18T08:50:00Z','REVERSAL','-75.00','12500.75',null,'Staff'),
    row('local-post-16','6','2026-09-18T08:40:00Z','ADJUSTMENT_CREDIT','75.00','12575.75',null,'Staff'),
    row('local-post-15','5','2026-09-18T08:30:00Z','TRANSFER_IN','100.00','12500.75','FT-LOCAL-LEDGER-15','Staff'),
    row('local-post-14','4','2026-09-18T08:20:00Z','MANUAL_DEPOSIT_DEBIT','-299.25','12400.75','MD-LOCAL-LEDGER-14','System'),
    row('local-post-13','3','2026-09-18T08:10:00Z','DEPOSIT_DEBIT','-500.00','12700.00','DP-LOCAL-LEDGER-13','System'),
    row('local-post-12','2','2026-09-18T08:00:00Z','WITHDRAWAL_CREDIT','3200.00','13200.00','WD-LOCAL-LEDGER-12','System'),
    row('local-post-11','1','2026-09-17T12:00:00Z','ADMIN_TOPUP','10000.00','10000.00',null,'Staff'),
  ];
}
const rules:Record<LedgerEntryType,[direction:'debit'|'credit'|'either',prefix:string|null,actor:'System'|'Staff'|'either'|'transfer']>={
  DEPOSIT_DEBIT:['debit','DP','System'], WITHDRAWAL_CREDIT:['credit','WD','System'], MANUAL_DEPOSIT_DEBIT:['debit','MD','System'],
  ADMIN_TOPUP:['credit',null,'Staff'], ADMIN_DEDUCTION:['debit',null,'Staff'], COMMISSION_CREDIT:['credit',null,'either'],
  ADJUSTMENT_CREDIT:['credit',null,'Staff'], ADJUSTMENT_DEBIT:['debit',null,'Staff'], REVERSAL:['either',null,'either'],
  WITHDRAWAL_EXCEPTION_CREDIT:['credit','WD','System'], TRANSFER_OUT:['debit','FT','transfer'], TRANSFER_IN:['credit','FT','transfer'],
};
export function sameLedgerAccount(scope:FloatAccountScope,row:FloatAccountScope):boolean {
  return !!scope && !!row && (['tenant','agent','account','currency','minorUnits','revision','asOf'] as const).every(key=>scope[key]===row[key]);
}
export function validLedgerAccount(scope:FloatAccountScope):boolean {
  return !!scope && [scope.tenant,scope.agent,scope.account].every(value=>typeof value==='string' && !!value.trim())
    && typeof scope.currency==='string' && /^[A-Z]{3}$/.test(scope.currency) && Number.isInteger(scope.minorUnits)
    && scope.minorUnits>=0 && scope.minorUnits<=4 && Number.isSafeInteger(scope.revision) && scope.revision>=0
    && !!tryFormatTimestamp(scope.asOf,'UTC');
}
export function displayPostedLedgerRow(scope:FloatAccountScope,row:PostedLedgerRow) {
  if (!validLedgerAccount(scope) || !sameLedgerAccount(scope,row) || typeof row.id!=='string' || !row.id.trim()
    || typeof row.sequence!=='string' || !/^[1-9]\d{0,18}$/.test(row.sequence) || BigInt(row.sequence)>9223372036854775807n
    || !tryFormatTimestamp(row.postedAt,'UTC') || compareUtcTimestamps(row.postedAt,scope.asOf)>0
    || typeof row.entryType!=='string' || !Object.hasOwn(rules,row.entryType)) return null;
  const [direction,prefix,actor]=rules[row.entryType];
  if (prefix===null ? row.reference!==null : typeof row.reference!=='string' || !row.reference.startsWith(prefix+'-') || !/^[A-Z]+-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(row.reference)) return null;
  if (actor==='transfer' ? row.attribution!==null && row.attribution!=='Staff' :
    actor==='either' ? row.attribution!=='System' && row.attribution!=='Staff' : row.attribution!==actor) return null;
  const validDecimal=(value:string)=>typeof value==='string' && /^-?\d{1,16}(?:\.\d{1,4})?$/.test(value)
    && (value.split('.')[1]?.length ?? 0)===scope.minorUnits;
  if (!validDecimal(row.amount) || !validDecimal(row.balanceAfter) || !/[1-9]/.test(row.amount) || row.balanceAfter.startsWith('-')) return null;
  const debit=row.amount.startsWith('-');
  const signedUnits=BigInt(row.amount.replace('.','')),afterUnits=BigInt(row.balanceAfter.replace('.',''));
  if (signedUnits>afterUnits || (row.sequence==='1' && signedUnits!==afterUnits)) return null;
  if ((direction==='debit' && !debit) || (direction==='credit' && debit)) return null;
  const display=(value:string)=>formatMoney(value.replace(/^(-?)0+(?=\d)/,'$1'),scope.currency);
  return {id:row.id,sequence:row.sequence,postedAt:row.postedAt,entryType:row.entryType,amount:(debit?'':'+')+display(row.amount),
    balanceAfter:display(row.balanceAfter),reference:row.reference,attribution:row.attribution};
}
