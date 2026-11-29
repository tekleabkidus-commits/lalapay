import {compareUtcTimestamps, displayPostedLedgerRow, formatMoney, sameLedgerAccount, tryFormatTimestamp, validLedgerAccount,
  type FloatAccountScope, type PostedLedgerRow} from '@lalapay/shared-utils';
import {canReadAgentFloat, type AgentFloatView} from './agent-float';

export interface TransferTicket extends FloatAccountScope {
  realm:'agent'; session:string; lifecycle:AgentFloatView['lifecycle']; from:string; observedAt:string;
  state:'CURRENT'|'STALE'; creationEnabled:boolean;
}
interface OwnRecovery extends TransferTicket {
  reference:string; amount:string; balanceAfter:string;
}
export interface OwnTransfer extends TransferTicket {
  reference:string; status:'POSTED'; direction:'IN'|'OUT'; maskedParty:string; gross:string; postedAt:string;
  leg:PostedLedgerRow & TransferTicket & {operationReference:string};
  recovery:{kind:'sender'; evaluated:boolean}|{kind:'recipient'; detail:OwnRecovery|null};
}
export interface TransferPage extends TransferTicket {
  cursor:string|null; next:string|null; complete:boolean; rows:OwnTransfer[];
}
export interface AgentTransferRead extends TransferTicket { pages:TransferPage[] }

function sameTicket(ticket:TransferTicket, source:TransferTicket) {
  return sameLedgerAccount(ticket,source) && (['realm','session','lifecycle','from','observedAt','state','creationEnabled'] as const)
    .every(key=>ticket[key]===source[key]);
}

function amountUnits(value:unknown, scale:number) {
  if (typeof value!=='string' || !/^\d{1,16}(?:\.\d{1,4})?$/.test(value) || (value.split('.')[1]?.length??0)!==scale) return null;
  return BigInt(value.replace('.',''));
}

function readReceipt(ticket:TransferTicket, source:OwnTransfer) {
  if (!sameTicket(ticket,source) || source.status!=='POSTED' || typeof source.reference!=='string'
    || !/^FT-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(source.reference)
    || typeof source.maskedParty!=='string' || !/^•••• [0-9]{4}$/.test(source.maskedParty)
    || !tryFormatTimestamp(source.postedAt,'UTC') || compareUtcTimestamps(source.postedAt,ticket.from)<0
    || (source.direction!=='IN' && source.direction!=='OUT')) return null;
  const leg=displayPostedLedgerRow(ticket,source.leg);
  const outgoing=source.direction==='OUT';
  if (!leg || !sameTicket(ticket,source.leg) || leg.reference!==source.reference || leg.entryType!=='TRANSFER_'+source.direction
    || source.leg.operationReference!==source.reference+'-'+source.direction || leg.postedAt!==source.postedAt
    || amountUnits(source.gross,ticket.minorUnits)===null || source.leg.amount!==(outgoing?'-':'')+source.gross) return null;
  const recovery=source.recovery;
  let evaluated=false;
  let exact:{amount:string;balance:string}|null=null;
  if (outgoing) {
    if (recovery?.kind!=='sender' || typeof recovery.evaluated!=='boolean' || 'detail' in recovery) return null;
    evaluated=recovery.evaluated;
  } else {
    if (recovery?.kind!=='recipient') return null;
    if (recovery.detail!==null) {
      const detail=recovery.detail;
      if (!detail || !sameTicket(ticket,detail) || detail.reference!==source.reference) return null;
      const recovered=amountUnits(detail.amount,ticket.minorUnits), balance=amountUnits(detail.balanceAfter,ticket.minorUnits);
      const atCredit=amountUnits(source.leg.balanceAfter,ticket.minorUnits);
      if (recovered===null || recovered===0n || balance===null || atCredit===null || balance>=atCredit
        || recovered>atCredit || (recovered===atCredit)!==(balance===0n)) return null;
      exact={amount:formatMoney(detail.amount.replace(/^0+(?=\d)/,''),ticket.currency),balance:formatMoney(detail.balanceAfter.replace(/^0+(?=\d)/,''),ticket.currency)};
    }
  }
  return {reference:source.reference,direction:source.direction,party:source.maskedParty,gross:formatMoney(source.gross.replace(/^0+(?=\d)/,''),ticket.currency),
    postedAt:leg.postedAt,signed:leg.amount,balance:leg.balanceAfter,operationReference:source.leg.operationReference,
    legId:leg.id,sequence:leg.sequence,evaluated,exact};
}

export function ownTransfers(view:AgentFloatView|null, read:AgentTransferRead|null, retained:ReadonlyMap<string,string>=new Map()) {
  if (!canReadAgentFloat(view) || !read || !validLedgerAccount(read) || read.realm!=='agent'
    || (['session','lifecycle','tenant','agent','account','currency','minorUnits'] as const).some(key=>read[key]!==view[key])
    || !['CURRENT','STALE'].includes(read.state) || typeof read.creationEnabled!=='boolean'
    || !tryFormatTimestamp(read.from,'UTC') || !tryFormatTimestamp(read.observedAt,'UTC')
    || compareUtcTimestamps(read.from,read.asOf)>0 || compareUtcTimestamps(read.asOf,read.observedAt)>0
    || !Array.isArray(read.pages) || !read.pages.length) return null;
  const refs=new Set<string>(), ids=new Set<string>(), cursors=new Set<string|null>();
  let previousSequence:bigint|null=null;
  const pages=[], bindings=new Map<string,string>();
  let cursor:string|null=null;
  // Validate each loaded cursor independently. A failed older page must leave its verified predecessor readable.
  do {
    const matches:TransferPage[]=read.pages.filter(page=>page && page.cursor===cursor);
    if (matches.length!==1) break;
    const page=matches[0];
    cursors.add(cursor);
    if (!sameTicket(read,page) || page.complete!==true || !Array.isArray(page.rows)
      || (!page.rows.length && (cursor!==null || page.next!==null))
      || (page.next!==null && (typeof page.next!=='string' || !page.next.trim() || cursors.has(page.next)))) break;
    const rows=[], pageBindings=new Map<string,string>();
    for (const source of page.rows) {
      const row=readReceipt(read,source);
      if (!row || refs.has(row.reference) || ids.has(row.legId) || (previousSequence!==null && previousSequence<=BigInt(row.sequence))) break;
      refs.add(row.reference); ids.add(row.legId); previousSequence=BigInt(row.sequence);
      pageBindings.set(row.reference,JSON.stringify(row));
      rows.push(row);
    }
    if (rows.length!==page.rows.length) break;
    // A terminal cursor certifies this whole pinned window, including receipts seen before a temporarily missing page.
    if (page.next===null && [...retained.keys()].some(key=>key.startsWith('FT-') && !refs.has(key))) break;
    pageBindings.set(JSON.stringify([read.revision,cursor]),JSON.stringify([page.next,rows.map(row=>row.reference)]));
    if ([...pageBindings].some(([key,value])=>retained.has(key) && retained.get(key)!==value)) break;
    for (const [key,value] of pageBindings) bindings.set(key,value);
    pages.push(rows);
    cursor=page.next;
  } while (cursor!==null);
  return pages.length?{pages,bindings,olderUnavailable:cursor!==null,revision:read.revision,from:read.from,asOf:read.asOf,observedAt:read.observedAt,
    stale:read.state==='STALE',creationEnabled:read.creationEnabled}:null;
}

export type TransferHistory=NonNullable<ReturnType<typeof ownTransfers>>;
export function continuesTransfers(previous:TransferHistory|null, next:TransferHistory) {
  if (!previous) return true;
  if (next.revision<previous.revision || compareUtcTimestamps(next.asOf,previous.asOf)<0
    || compareUtcTimestamps(next.observedAt,previous.observedAt)<0 || next.from!==previous.from) return false;
  const rows=next.pages.flat();
  const byReference=new Map(rows.map(row=>[row.reference,JSON.stringify(row)]));
  const prior=previous.pages.flat();
  return (next.revision!==previous.revision || (previous.creationEnabled===next.creationEnabled
    && (previous.olderUnavailable || next.olderUnavailable || prior.length===rows.length)))
    && prior.every(row=>byReference.has(row.reference)?byReference.get(row.reference)===JSON.stringify(row):next.olderUnavailable);
}
