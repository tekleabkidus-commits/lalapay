import {compareUtcTimestamps,displayPostedLedgerRow,sameLedgerAccount,validLedgerAccount,tryFormatTimestamp,type FloatAccountScope,type PostedLedgerRow} from '@lalapay/shared-utils';

export interface LedgerScope extends FloatAccountScope {staff:string;session:string;capture:string;agentReference:string}
export interface LedgerSlot {cursor:string;newest:string;oldest:string;opening:string;closing:string;from:string;to:string}
export type Reason='verifiedFunding'|'reviewedAdjustment'|'approvedReversal'|'transferCorrection';
export interface LedgerNote {
 scope:LedgerScope;entry:string;actor:string;reason:Reason|null;correlation:string;
 evidence:{scope:LedgerScope;entry:string;reference:string;summary:'adjustmentChecked'|'reversalChecked'}|null;
 reversal:{scope:LedgerScope;original:string;compensating:string}|null;
 transfer:{scope:LedgerScope;reference:string;corrects:string}|null;
}
export interface LedgerPage {scope:LedgerScope;cursor:string;rows:readonly PostedLedgerRow[];notes:readonly LedgerNote[]}
export interface LedgerCapture {scope:LedgerScope;agentReference:string;complete:boolean;entryCount:string;closingBalance:string;slots:readonly LedgerSlot[];pages:readonly LedgerPage[]}
export interface StaffLedgerView {realm:'tenant'|'saas'|'agent';current:boolean;grants:readonly string[];selected:LedgerScope;response:LedgerCapture|null}

const same=(a:LedgerScope,b:LedgerScope|undefined)=>!!b&&sameLedgerAccount(a,b)&&a.staff===b.staff&&a.session===b.session&&a.capture===b.capture&&a.agentReference===b.agentReference;
const text=(value:unknown):value is string=>typeof value==='string'&&!!value.trim();
const balance=(value:unknown):value is string=>typeof value==='string'&&/^[0-9]{1,16}\.[0-9]{2}$/.test(value);
const seq=(value:unknown):value is string=>typeof value==='string'&&/^[1-9]\d{0,18}$/.test(value);
const canonical=(value:string)=>value.replace(/^0+(?=\d)/,'');
const utc=(value:string)=>!!tryFormatTimestamp(value,'UTC');

export function canReadLedger(view:StaffLedgerView|null|undefined):view is StaffLedgerView{
 if(view?.realm!=='tenant'||view.current!==true||!Array.isArray(view.grants)||!view.grants.includes('agents.view_ledger'))return false;
 const selected=view.selected;
 if(!selected||!validLedgerAccount(selected)||![selected.staff,selected.session,selected.capture,selected.agentReference].every(text)
  ||selected.currency!=='ETB'||selected.minorUnits!==2)return false;
 return true;
}
export function ledgerCapture(view:StaffLedgerView|null|undefined){
 if(!canReadLedger(view))return null;
 const selected=view.selected,capture=view.response;
 if(!capture||!same(selected,capture.scope)||capture.complete!==true||capture.agentReference!==selected.agentReference||!Array.isArray(capture.slots)||!Array.isArray(capture.pages))return null;
 if(!balance(capture.closingBalance)||(capture.entryCount!=='0'&&!seq(capture.entryCount)))return null;
 const cursors=new Set<string>();
 for(const [index,slot] of capture.slots.entries()){
  if(!slot||!text(slot.cursor)||cursors.has(slot.cursor)||!seq(slot.newest)||!seq(slot.oldest)||BigInt(slot.oldest)>BigInt(slot.newest)
   ||!balance(slot.opening)||!balance(slot.closing)||!utc(slot.from)||!utc(slot.to)
   ||compareUtcTimestamps(slot.from,slot.to)>0||compareUtcTimestamps(slot.to,selected.asOf)>0)return null;
  const newer=capture.slots[index-1];
  if(newer&&(BigInt(newer.oldest)!==BigInt(slot.newest)+1n||canonical(newer.opening)!==canonical(slot.closing)))return null;
  cursors.add(slot.cursor);
 }
 const oldest=capture.slots.at(-1);
 if(oldest&&(oldest.oldest!=='1'||canonical(oldest.opening)!=='0.00'))return null;
 if(oldest&&(capture.slots[0].newest!==capture.entryCount||canonical(capture.slots[0].closing)!==canonical(capture.closingBalance)))return null;
 if(!oldest&&(capture.pages.length||capture.entryCount!=='0'||canonical(capture.closingBalance)!=='0.00'))return null;
 return capture;
}

type VisibleRow=NonNullable<ReturnType<typeof displayPostedLedgerRow>>;
function staffNote(scope:LedgerScope,row:PostedLedgerRow,note:LedgerNote|undefined){
 if(!note||!same(scope,note.scope)||note.entry!==row.id)return null;
 const staff=row.attribution==='Staff';
 if(!text(note.actor)||(staff?!/^STAFF-LOCAL-[A-Z0-9-]+$/.test(note.actor):note.actor!==(row.attribution==='System'?'System':'Agent')))return null;
 const reasonType={verifiedFunding:'ADMIN_TOPUP',reviewedAdjustment:'ADJUSTMENT_CREDIT',approvedReversal:'REVERSAL',transferCorrection:'TRANSFER_IN'};
 if(note.reason!==null&&(!Object.hasOwn(reasonType,note.reason)||reasonType[note.reason]!==row.entryType))return null;
 if(typeof note.correlation!=='string'||!/^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(note.correlation))return null;
 const e=note.evidence,link=note.reversal,transfer=note.transfer;
 const evidence=e&&same(scope,e.scope)&&e.entry===row.id&&typeof e.reference==='string'&&/^EV-LOCAL-[A-Z0-9-]+$/.test(e.reference)
  &&((e.summary==='adjustmentChecked'&&row.entryType==='ADJUSTMENT_CREDIT')||(e.summary==='reversalChecked'&&row.entryType==='REVERSAL'))?{reference:e.reference,summary:e.summary}:null;
 const reversal=link&&same(scope,link.scope)&&link.original!==link.compensating&&[link.original,link.compensating].includes(row.id)
  &&text(link.original)&&text(link.compensating)?{original:link.original,compensating:link.compensating}:null;
 const corrects=transfer&&same(scope,transfer.scope)&&['TRANSFER_IN','TRANSFER_OUT'].includes(row.entryType)
  &&transfer.reference===row.reference&&transfer.corrects!==transfer.reference&&typeof transfer.corrects==='string'&&/^FT-[A-Z0-9-]+$/.test(transfer.corrects)?transfer.corrects:null;
 return {actor:note.actor,reason:note.reason,correlation:note.correlation,evidence,reversal,corrects};
}
export interface PostedStaffRow {row:VisibleRow;note:ReturnType<typeof staffNote>;signed:string}
export function loadLedgerPage(capture:LedgerCapture,slot:LedgerSlot):PostedStaffRow[]|null{
 const pages=capture.pages.filter(candidate=>candidate?.cursor===slot.cursor);
 if(pages.length!==1)return null;
 const page=pages[0],scope=capture.scope;
 if(!same(scope,page.scope)||!Array.isArray(page.rows)||!Array.isArray(page.notes)||!page.rows.length
  ||BigInt(page.rows.length)!==BigInt(slot.newest)-BigInt(slot.oldest)+1n)return null;
 const seen=new Set<string>(),result:PostedStaffRow[]=[];
 let seenFrom=false,seenTo=false;
 for(const [index,record] of page.rows.entries()){
  const row=record&&displayPostedLedgerRow(scope,record);
  if(!row||seen.has(row.id)||!seq(record.sequence)||BigInt(record.sequence)!==BigInt(slot.newest)-BigInt(index)
   ||compareUtcTimestamps(row.postedAt,slot.from)<0||compareUtcTimestamps(row.postedAt,slot.to)>0)return null;
  if(index===0&&canonical(record.balanceAfter)!==canonical(slot.closing))return null;
  seenFrom ||= compareUtcTimestamps(row.postedAt,slot.from)===0;
  seenTo ||= compareUtcTimestamps(row.postedAt,slot.to)===0;
  const before=page.rows[index+1]?.balanceAfter??slot.opening;
  if(!balance(before))return null;
  const prior=BigInt(before.replace('.','')),after=BigInt(record.balanceAfter.replace('.',''));
  const debit=record.amount.startsWith('-'),magnitude=BigInt(record.amount.replace('-','').replace('.',''));
  if(debit?after>=prior:after<=prior)return null;
  const larger=debit?prior:after,smaller=debit?after:prior;
  if(magnitude>larger||(magnitude===larger)!==(smaller===0n))return null;
  const notes=page.notes.filter(note=>note?.entry===row.id);
  result.push({row,note:notes.length===1?staffNote(scope,record,notes[0]):null,signed:record.amount});
  seen.add(row.id);
 }
 return seenFrom&&seenTo?result:null;
}
export function linkedReversal(selected:PostedStaffRow,rows:readonly PostedStaffRow[]){
 const pair=selected.note?.reversal;
 if(!pair)return null;
 const original=rows.find(item=>item.row.id===pair.original),undo=rows.find(item=>item.row.id===pair.compensating);
 const matches=(link:typeof pair|null|undefined)=>link?.original===pair.original&&link.compensating===pair.compensating;
 if(!original||!undo||!matches(original.note?.reversal)||!matches(undo.note?.reversal)
  ||undo.row.entryType!=='REVERSAL'||['REVERSAL','TRANSFER_IN','TRANSFER_OUT'].includes(original.row.entryType)
  ||BigInt(original.row.sequence)>=BigInt(undo.row.sequence))return null;
 const negative=(amount:string)=>amount.startsWith('-');
 if(negative(original.signed)===negative(undo.signed)||canonical(original.signed.replace(/^-/,''))!==canonical(undo.signed.replace(/^-/,'')))return null;
 return selected.row.id===pair.original?undo:original;
}

interface Fact {id:string;publicFacts:string;actorFacts:string|null;evidence:string|null;reversal:string|null;corrects:string|null}
export interface LedgerReading {
 input:LedgerCapture;
 accepted:LedgerCapture;
 facts:Map<string,Fact>;
 ids:Map<string,string>;
 pages:Map<string,PostedStaffRow[]>;
 manifest:string;
 admitted:boolean;
}
const noNotes=(rows:readonly PostedStaffRow[])=>rows.map(item=>({...item,note:null}));

/** An authorized account view may retain posted facts. Private annotations are re-admitted on every response. */
export function readLedger(capture:LedgerCapture,previous?:LedgerReading):LedgerReading{
 const owner=['tenant','agent','account','currency','minorUnits','staff','session'] as const;
 const priorScope=previous?.accepted.scope;
 if(priorScope&&!owner.every(key=>priorScope[key]===capture.scope[key]))previous=undefined;
 const head=previous?.accepted;
 const sameCapture=head&&same(capture.scope,head.scope);
 const manifest=JSON.stringify([capture.agentReference,capture.entryCount,capture.closingBalance,capture.slots.map(s=>
  [s.cursor,s.newest,s.oldest,s.opening,s.closing,s.from,s.to])]);
 const facts=new Map(previous?.facts),ids=new Map(previous?.ids);
 const pages=new Map<string,PostedStaffRow[]>();
 if(previous&&head){
  if(capture.scope.revision<head.scope.revision||compareUtcTimestamps(capture.scope.asOf,head.scope.asOf)<0
   ||BigInt(capture.entryCount)<BigInt(head.entryCount)||(capture.scope.revision===head.scope.revision&&(!sameCapture||manifest!==previous.manifest)))
   return {...previous,input:capture,admitted:false};
  if(sameCapture)for(const [cursor,rows] of previous.pages)pages.set(cursor,noNotes(rows));
 }
 const candidates=capture.slots.map(slot=>({slot,rows:loadLedgerPage(capture,slot)}));
 const counts=new Map<string,number>();
 for(const {rows} of candidates)for(const {row} of rows??[])counts.set(row.id,(counts.get(row.id)??0)+1);
 for(const {slot,rows} of candidates){
  if(!rows)continue;
  const pending=new Map<string,Fact>();
  for(const {row,note} of rows){
   const publicFacts=JSON.stringify([row.id,row.entryType,row.postedAt,row.amount,row.balanceAfter,row.reference,row.attribution]);
   const actorFacts=note?JSON.stringify([note.actor,note.reason,note.correlation]):null;
   const known=facts.get(row.sequence),sequence=ids.get(row.id);
   const evidence=note?.evidence?JSON.stringify(note.evidence):null;
   const reversal=note?.reversal?JSON.stringify(note.reversal):null;
   const corrects=note?.corrects??null;
   const changesRecorded=(before:string|null,after:string|null)=>before!==null&&after!==null&&before!==after;
   if(counts.get(row.id)!==1||(sequence!==undefined&&sequence!==row.sequence)
    ||(known&&(known.publicFacts!==publicFacts||changesRecorded(known.actorFacts,actorFacts)||changesRecorded(known.evidence,evidence)
      ||changesRecorded(known.reversal,reversal)||changesRecorded(known.corrects,corrects))))break;
   pending.set(row.sequence,{id:row.id,publicFacts,actorFacts:actorFacts??known?.actorFacts??null,
    evidence:evidence??known?.evidence??null,reversal:reversal??known?.reversal??null,corrects:corrects??known?.corrects??null});
  }
  if(pending.size!==rows.length)continue;
  for(const [sequence,fact] of pending){facts.set(sequence,fact);ids.set(fact.id,sequence);}
  pages.set(slot.cursor,rows);
 }
 return {input:capture,accepted:capture,facts,ids,pages,manifest,admitted:true};
}
