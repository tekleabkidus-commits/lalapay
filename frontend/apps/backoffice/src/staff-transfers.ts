import {compareUtcTimestamps, displayPostedLedgerRow, formatMoney, tryFormatTimestamp, type PostedLedgerRow} from '@lalapay/shared-utils';
import type {FinanceScope} from './staff-funding';

export interface StaffTransferScope extends FinanceScope {currency:string;minorUnits:number;from:string}
export interface Party {agent:string;account:string;mask:string}
type Witness={scope:StaffTransferScope;reference:string};
export type StaffLeg=Witness & {operation:string;entry:PostedLedgerRow};
export type TransferFacts=Witness & {parent:Party;child:Party;hierarchyVersion:number;policyVersion:number;riskRecipientAllowed:boolean};
export interface RecoveryReconciliation extends Witness {
  agent:string;account:string;creditId:string;creditSequence:string;creditAmount:string;creditBalance:string;
  recovered:string;closingBalance:string;entries:{id:string;sequence:string;amount:string;balanceAfter:string}[];
}
export interface StaffTransfer extends Witness {
  kind:'PARENT_TO_CHILD'|'CORRECTION';status:'POSTED';gross:string;at:string;original:string|null;
  facts:TransferFacts;debit:StaffLeg;credit:StaffLeg;
  actor:Witness & ({realm:'agent';agent:string}|{realm:'tenant';maker:string;checker:string});
  recovery:(Witness & {agent:string;account:string;amount:string;balanceAfter:string;postings:PostedLedgerRow[];reconciliation:RecoveryReconciliation})|null;
}
export interface StaffTransferView {
  realm:'tenant'|'agent'|'saas';current:boolean;scope:StaffTransferScope;grants:readonly string[];
  response:{scope:StaffTransferScope;complete:boolean;rows:StaffTransfer[]}|null;
}
const known=(v:unknown):v is string=>typeof v==='string' && !!v.trim();
const utc=(v:string)=>!!tryFormatTimestamp(v,'UTC');
const version=(v:number)=>Number.isSafeInteger(v) && v>0;
const ref=(v:string)=>typeof v==='string' && /^FT-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(v);
const actorId=(v:string)=>typeof v==='string' && /^STAFF-LOCAL-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(v);
const same=(scope:StaffTransferScope,other:StaffTransferScope)=>!!other && (['tenant','staff','session','revision','from','asOf','currency','minorUnits'] as const)
  .every(key=>scope[key]===other[key]);
const witnessed=(row:StaffTransfer,w:Witness)=>!!w && same(row.scope,w.scope) && w.reference===row.reference;
const party=(p:Party)=>!!p && known(p.agent) && known(p.account) && typeof p.mask==='string' && /^•••• [0-9]{4}$/.test(p.mask);
const bound=(value:string,scale:number)=>typeof value==='string' && /^\d{1,16}(?:\.\d{1,4})?$/.test(value)
  && (value.split('.')[1]?.length??0)===scale;
const normalized=(amount:string)=>amount.replace(/^(-?)0+(?=\d)/,'$1');
export function transferAccess(view:StaffTransferView|null|undefined):view is StaffTransferView {
  const s=view?.scope;
  return view?.realm==='tenant' && view.current===true && Array.isArray(view.grants) && view.grants.includes('float_transfers.view')
    && !!s && [s.tenant,s.staff,s.session].every(known) && version(s.revision) && utc(s.asOf) && utc(s.from)
    && compareUtcTimestamps(s.from,s.asOf)<=0 && /^[A-Z]{3}$/.test(s.currency) && Number.isInteger(s.minorUnits) && s.minorUnits>=0 && s.minorUnits<=4;
}
function legFor(row:StaffTransfer,w:StaffLeg,owner:Party,direction:'IN'|'OUT') {
  if (!witnessed(row,w) || !w.entry || w.operation!==row.reference+'-'+direction) return null;
  const expected={tenant:row.scope.tenant,agent:owner.agent,account:owner.account,currency:row.scope.currency,minorUnits:row.scope.minorUnits,
    revision:w.entry.revision,asOf:w.entry.asOf};
  const signed=displayPostedLedgerRow(expected,w.entry);
  if (!signed || compareUtcTimestamps(w.entry.asOf,row.scope.asOf)>0 || signed.reference!==row.reference
    || signed.entryType!=='TRANSFER_'+direction || signed.postedAt!==row.at || normalized(w.entry.amount)!==(direction==='OUT'?'-':'')+normalized(row.gross)
    || signed.attribution!==(row.kind==='CORRECTION'?'Staff':null)) return null;
  return {id:signed.id,sequence:signed.sequence,agent:owner.agent,account:owner.account,amount:signed.amount,balance:signed.balanceAfter,operation:w.operation};
}
function project(scope:StaffTransferScope,row:StaffTransfer) {
  if (!row || !same(scope,row.scope) || !ref(row.reference) || row.status!=='POSTED' || !utc(row.at)
    || compareUtcTimestamps(row.at,scope.from)<0 || compareUtcTimestamps(row.at,scope.asOf)>0
    || !bound(row.gross,scope.minorUnits) || !/[1-9]/.test(row.gross)) return null;
  const f=row.facts, actor=row.actor, correction=row.kind==='CORRECTION';
  if (!witnessed(row,f) || !party(f.parent) || !party(f.child) || f.parent.agent===f.child.agent || f.parent.account===f.child.account
    || !version(f.hierarchyVersion) || !version(f.policyVersion) || typeof f.riskRecipientAllowed!=='boolean' || !witnessed(row,actor)) return null;
  if (correction) {
    if (!row.original || !ref(row.original) || row.original===row.reference || actor.realm!=='tenant'
      || !actorId(actor.maker) || !actorId(actor.checker) || actor.maker===actor.checker) return null;
  } else if (row.kind!=='PARENT_TO_CHILD' || row.original!==null || actor.realm!=='agent' || actor.agent!==f.parent.agent) return null;
  const source=correction?f.child:f.parent, recipient=correction?f.parent:f.child;
  const debit=legFor(row,row.debit,source,'OUT'),credit=legFor(row,row.credit,recipient,'IN');
  if (!debit || !credit || debit.id===credit.id) return null;
  let recovery:{amount:string;balance:string}|null=null;
  const recoveryEntries:{id:string;sequence:string;account:string;amount:string;balance:string}[]=[];
  if (row.recovery!==null) {
    const r=row.recovery;
    if (!witnessed(row,r) || r.agent!==recipient.agent || r.account!==recipient.account || (!correction && !f.riskRecipientAllowed)
      || !bound(r.amount,scope.minorUnits) || !/[1-9]/.test(r.amount) || !bound(r.balanceAfter,scope.minorUnits)) return null;
    const book=BigInt(row.credit.entry.balanceAfter.replace('.','')),recovered=BigInt(r.amount.replace('.','')),after=BigInt(r.balanceAfter.replace('.',''));
    if (recovered>book || after>=book || (recovered===book)!==(after===0n)) return null;
    if (!Array.isArray(r.postings) || !r.postings.length) return null;
    const proof=r.reconciliation;
    const equal=(left:unknown,right:string)=>typeof left==='string' && normalized(left)===normalized(right);
    if (!witnessed(row,proof) || proof.account!==r.account || proof.agent!==r.agent
      || proof.creditId!==credit.id || proof.creditSequence!==credit.sequence || !equal(proof.creditAmount,row.credit.entry.amount)
      || !equal(proof.creditBalance,row.credit.entry.balanceAfter) || !equal(proof.recovered,r.amount) || !equal(proof.closingBalance,r.balanceAfter)
      || !Array.isArray(proof.entries) || proof.entries.length!==r.postings.length) return null;
    let previous=BigInt(credit.sequence),previousBalance=book;
    for (const entry of r.postings) {
      const signed=displayPostedLedgerRow(row.credit.entry,entry);
      if (!signed || signed.entryType!=='REVERSAL' || signed.postedAt!==row.at || !entry.amount.startsWith('-')
        || BigInt(signed.sequence)<=previous || BigInt(entry.amount.slice(1).replace('.',''))>recovered) return null;
      const posting=proof.entries[recoveryEntries.length],amount=BigInt(entry.amount.slice(1).replace('.','')),balance=BigInt(entry.balanceAfter.replace('.',''));
      if (!posting || posting.id!==signed.id || posting.sequence!==signed.sequence || !equal(posting.amount,entry.amount)
        || !equal(posting.balanceAfter,entry.balanceAfter) || balance>=previousBalance || amount>previousBalance
        || (amount===previousBalance)!==(balance===0n) || (r.postings.length>1 && amount>=recovered)) return null;
      previous=BigInt(signed.sequence);
      previousBalance=balance;
      recoveryEntries.push({id:signed.id,sequence:signed.sequence,account:r.account,amount:signed.amount,balance:signed.balanceAfter});
    }
    if (normalized(r.postings.at(-1)!.balanceAfter)!==normalized(r.balanceAfter)
      || (r.postings.length===1 && normalized(r.postings[0].amount)!=='-'+normalized(r.amount))) return null;
    recovery={amount:formatMoney(normalized(r.amount),scope.currency),balance:formatMoney(normalized(r.balanceAfter),scope.currency)};
  }
  return {reference:row.reference,at:row.at,kind:row.kind,status:row.status,gross:formatMoney(normalized(row.gross),scope.currency),original:row.original,
    parent:f.parent.mask,child:f.child.mask,parentAgent:f.parent.agent,childAgent:f.child.agent,hierarchyVersion:f.hierarchyVersion,
    policyVersion:f.policyVersion,riskRecipientAllowed:f.riskRecipientAllowed,debit,credit,recovery,recoveryEntries,
    actor:actor.realm==='agent'?f.parent.mask:actor.maker,checker:actor.realm==='tenant'?actor.checker:null};
}
export type PostedTransfer=NonNullable<ReturnType<typeof project>>;
export function staffTransferRows(view:StaffTransferView|null|undefined):PostedTransfer[]|null {
  if (!transferAccess(view) || view.response?.complete!==true || !same(view.scope,view.response.scope) || !Array.isArray(view.response.rows)) return null;
  const rows=new Map<string,PostedTransfer>(),entries=new Set<string>(),sequences=new Set<string>();
  for (const input of view.response.rows) {
    const row=project(view.scope,input);
    if (!row || rows.has(row.reference)) return null;
    for (const leg of [row.debit,row.credit,...row.recoveryEntries]) {
      const sequence=JSON.stringify([leg.account,leg.sequence]);
      if (entries.has(leg.id) || sequences.has(sequence)) return null;
      entries.add(leg.id);sequences.add(sequence);
    }
    rows.set(row.reference,row);
  }
  const corrected=new Set<string>();
  for (const row of rows.values()) if (row.original) {
    const original=rows.get(row.original);
    if (corrected.has(row.original)) return null;
    corrected.add(row.original);
    // The original can precede this bounded read. Keep the list item while its detail awaits the original.
    if (!original) continue;
    if (original.kind!=='PARENT_TO_CHILD' || original.gross!==row.gross
      || original.parentAgent!==row.parentAgent || original.childAgent!==row.childAgent || original.hierarchyVersion!==row.hierarchyVersion
      || original.debit.account!==row.credit.account || original.credit.account!==row.debit.account
      || BigInt(row.credit.sequence)<=BigInt(original.debit.sequence)
      || BigInt(row.debit.sequence)<=BigInt(original.recoveryEntries.at(-1)?.sequence??original.credit.sequence)
      || compareUtcTimestamps(original.at,row.at)>0) return null;
  }
  return [...rows.values()].sort((a,b)=>compareUtcTimestamps(b.at,a.at)||a.reference.localeCompare(b.reference));
}

export {same as sameTransferScope, ref as transferReference, actorId as staffActor, party as transferParty,
  version as transferVersion, bound as transferAmount, normalized as normalizeTransferAmount, utc as transferTime};
