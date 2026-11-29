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
  // Earlier own receipts carried no transfer-kind or counterparty binding.
  kind?:'PARENT_TO_CHILD'|'CORRECTION'; counterpartyBinding?:string;
  reference:string; status:'POSTED'; direction:'IN'|'OUT'; maskedParty:string; gross:string; postedAt:string;
  leg:PostedLedgerRow & TransferTicket & {operationReference:string};
  recovery:{kind:'sender'; evaluated:boolean}|{kind:'recipient'; detail:OwnRecovery|null};
}
export interface TransferPage extends TransferTicket {
  cursor:string|null; next:string|null; complete:boolean; rows:OwnTransfer[];
}
export interface OwnCorrectionLink extends TransferTicket {
  original:string; correction:string; originalEntry:string; correctionEntry:string; counterpartyBinding:string;
}
export interface AgentTransferRead extends TransferTicket { pages:TransferPage[]; correctionLinks?:OwnCorrectionLink[] }
interface LinkedReceipt {target:string;page:number;type:'original'|'correction'}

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
    || amountUnits(source.gross,ticket.minorUnits)===null || source.leg.amount.replace(/^(-?)0+(?=\d)/,'$1')!==(outgoing?'-':'')+source.gross.replace(/^0+(?=\d)/,'')
    || (source.kind!==undefined && (source.kind==='CORRECTION'?leg.attribution!=='Staff':source.kind!=='PARENT_TO_CHILD' || leg.attribution!==null))) return null;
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
  return {reference:source.reference,kind:source.kind??null,direction:source.direction,party:source.maskedParty,gross:formatMoney(source.gross.replace(/^0+(?=\d)/,''),ticket.currency),
    postedAt:leg.postedAt,signed:leg.amount,balance:leg.balanceAfter,operationReference:source.leg.operationReference,
    legId:leg.id,sequence:leg.sequence,evaluated,exact};
}

function receiptFacts(row:NonNullable<ReturnType<typeof readReceipt>>) {
  const {kind,...facts}=row;
  return JSON.stringify(facts);
}

type LoadedReceipt={source:OwnTransfer;page:number};
function resolveCorrectionLinks(read:AgentTransferRead,loaded:Map<string,LoadedReceipt>,retained:ReadonlyMap<string,string>,bindings:Map<string,string>) {
  const links=new Map<string,LinkedReceipt>();
  const candidates=Array.isArray(read.correctionLinks)?read.correctionLinks.filter(w=>sameTicket(read,w)):[];
  const counts=new Map<string,number>();
  for (const w of candidates) {
    for (const ref of [w.original,w.correction]) counts.set(ref,(counts.get(ref)??0)+1);
  }
  for (const w of candidates) {
    const original=loaded.get(w.original),correction=loaded.get(w.correction);
    if (!original || !correction || counts.get(w.original)!==1 || counts.get(w.correction)!==1) continue;
    const a=original.source,b=correction.source;
    if (a.kind!=='PARENT_TO_CHILD' || b.kind!=='CORRECTION' || a.direction===b.direction
      || w.originalEntry!==a.leg.id || w.correctionEntry!==b.leg.id
      || typeof w.counterpartyBinding!=='string' || !w.counterpartyBinding.trim()
      || a.counterpartyBinding!==w.counterpartyBinding || b.counterpartyBinding!==w.counterpartyBinding
      || amountUnits(a.gross,read.minorUnits)!==amountUnits(b.gross,read.minorUnits)
      || compareUtcTimestamps(a.postedAt,b.postedAt)>0 || BigInt(a.leg.sequence)>=BigInt(b.leg.sequence)) continue;
    const keyA='link:'+a.reference,keyB='link:'+b.reference;
    if ((retained.has(keyA) && retained.get(keyA)!==b.reference) || (retained.has(keyB) && retained.get(keyB)!==a.reference)) continue;
    bindings.set(keyA,b.reference);bindings.set(keyB,a.reference);
    links.set(a.reference,{target:b.reference,page:correction.page,type:'correction'});
    links.set(b.reference,{target:a.reference,page:original.page,type:'original'});
  }
  return links;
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
  const loaded=new Map<string,LoadedReceipt>();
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
      pageBindings.set(row.reference,receiptFacts(row));
      if (row.kind) pageBindings.set('kind:'+row.reference,row.kind);
      else if (retained.has('kind:'+row.reference)) break;
      if (source.counterpartyBinding!==undefined) {
        if (typeof source.counterpartyBinding!=='string' || !source.counterpartyBinding.trim()) break;
        pageBindings.set('party:'+row.reference,source.counterpartyBinding);
      } else if (retained.has('party:'+row.reference)) break;
      rows.push(row);
    }
    if (rows.length!==page.rows.length) break;
    // A terminal cursor certifies this whole pinned window, including receipts seen before a temporarily missing page.
    if (page.next===null && [...retained.keys()].some(key=>key.startsWith('FT-') && !refs.has(key))) break;
    pageBindings.set(JSON.stringify([read.revision,cursor]),JSON.stringify([page.next,rows.map(row=>row.reference)]));
    if ([...pageBindings].some(([key,value])=>retained.has(key) && retained.get(key)!==value)) break;
    for (const [key,value] of pageBindings) bindings.set(key,value);
    for (const source of page.rows) loaded.set(source.reference,{source,page:pages.length});
    pages.push(rows);
    cursor=page.next;
  } while (cursor!==null);
  const links=resolveCorrectionLinks(read,loaded,retained,bindings);
  return pages.length?{pages,bindings,links,olderUnavailable:cursor!==null,revision:read.revision,from:read.from,asOf:read.asOf,observedAt:read.observedAt,
    stale:read.state==='STALE',creationEnabled:read.creationEnabled}:null;
}

export type TransferHistory=NonNullable<ReturnType<typeof ownTransfers>>;
export function continuesTransfers(previous:TransferHistory|null, next:TransferHistory) {
  if (!previous) return true;
  if (next.revision<previous.revision || compareUtcTimestamps(next.asOf,previous.asOf)<0
    || compareUtcTimestamps(next.observedAt,previous.observedAt)<0 || next.from!==previous.from) return false;
  const rows=next.pages.flat();
  const byReference=new Map(rows.map(row=>[row.reference,row]));
  const prior=previous.pages.flat();
  return (next.revision!==previous.revision || (previous.creationEnabled===next.creationEnabled
    && (previous.olderUnavailable || next.olderUnavailable || prior.length===rows.length)))
    && prior.every(row=>{
      const replacement=byReference.get(row.reference);
      return replacement?(row.kind===null || row.kind===replacement.kind) && receiptFacts(row)===receiptFacts(replacement):next.olderUnavailable;
    });
}
