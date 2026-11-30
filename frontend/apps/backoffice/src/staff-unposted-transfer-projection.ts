import {compareUtcTimestamps, formatMoney} from '@lalapay/shared-utils';
import {normalizeTransferAmount, sameTransferScope, staffActor, staffTransferRows, transferAccess, transferAmount,
  transferParty, transferReference, transferTime, transferVersion,
  type Party, type PostedTransfer, type StaffTransferScope, type StaffTransferView} from './staff-transfers';

export type CaseStatus='DRAFT'|'APPROVAL_PENDING'|'APPROVED'|'REJECTED'|'WITHDRAWN'|'SUPERSEDED';
type Kind='PARENT_TO_CHILD'|'CORRECTION';
type Witness={scope:StaffTransferScope;reference:string};
export interface CaseEvent extends Witness {status:CaseStatus;at:string;actor:string;reason:string|null}
export interface Intent {
  kind:Kind;source:Party;destination:Party;gross:string;currency:string;original:string|null;
  maker:string;reason:string|null;evidenceReference:string|null;
}
interface Approval extends Witness {
  id:string;action:'TRANSFER_CORRECTION';state:'PENDING'|'APPROVED'|'REJECTED'|'EXPIRED';
  intent:Intent;checker:string|null;hierarchyVersion:number;policyVersion:number;
}
export interface UnpostedCase extends Witness {
  intent:Intent;status:CaseStatus;history:CaseEvent[];
  snapshot:(Witness & {hierarchyVersion:number;policyVersion:number})|null;
  approval:Approval|null;
  refusal:(Witness & {status:'DRAFT'|'APPROVED';at:string;code:keyof typeof refusalLabels;staffExplanation?:string})|null;
  outEntry:null;inEntry:null;completedAt:null;confirmedAt:null;capDay:null;capSettingsHistory:null;capWindowFrom:null;capWindowTo:null;
}
export interface StaffUnpostedRead {
  scope:StaffTransferScope;state:'CURRENT'|'STALE';observedAt:string;complete:boolean;rows:UnpostedCase[];
}

const transitions:Record<CaseStatus,CaseStatus[]>={
  DRAFT:['APPROVAL_PENDING','REJECTED','WITHDRAWN'],APPROVAL_PENDING:['APPROVED','REJECTED','WITHDRAWN','SUPERSEDED'],
  APPROVED:['REJECTED','WITHDRAWN','SUPERSEDED'],REJECTED:[],WITHDRAWN:[],SUPERSEDED:[],
};
const refusalLabels={
  INSUFFICIENT_AVAILABLE:'Insufficient AVAILABLE for the full correction',
  DRAFT_AVAILABLE:'Insufficient AVAILABLE for this transfer',
  STALE_PREVIEW:'The transfer preview must be refreshed',
  ALLOWANCE_EXCEEDED:'The outbound transfer exceeds the available allowance',
  OUTSTANDING_OBLIGATIONS:'The correction source has outstanding obligations',
  APPLICABLE_EMERGENCY_STOP:'An applicable emergency stop blocks execution',
};
const terminal=(state:CaseStatus)=>state==='REJECTED'||state==='WITHDRAWN'||state==='SUPERSEDED';
const uuid=(value:unknown)=>typeof value==='string' && /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(value);
// All display reasons originate in the local, pre-redacted staff source. Opaque evidence IDs grant no Files access.
const safeReason=(value:unknown):value is string=>typeof value==='string' && !!value.trim() && value.length<=500 && !/[\u0000-\u001f\u007f]/.test(value);
const sameParty=(a:Party,b:Party)=>transferParty(a)&&a.agent===b.agent&&a.account===b.account&&a.mask===b.mask;
function sameIntent(a:Intent,b:Intent) {
  return !!a && sameParty(a.source,b.source)&&sameParty(a.destination,b.destination)
    && (['kind','gross','currency','original','maker','reason','evidenceReference'] as const).every(k=>a[k]===b[k]);
}

function projectCase(scope:StaffTransferScope,row:UnpostedCase,posted:Map<string,PostedTransfer>) {
  if (!row || !sameTransferScope(scope,row.scope) || !transferReference(row.reference) || posted.has(row.reference)
    || !Object.hasOwn(transitions,row.status) || !Array.isArray(row.history) || !row.history.length
    || !(['outEntry','inEntry','confirmedAt','completedAt','capDay','capSettingsHistory','capWindowFrom','capWindowTo'] as const).every(k=>row[k]===null)) return null;
  const i=row.intent;
  if (!i || !transferParty(i.source)||!transferParty(i.destination)||i.source.agent===i.destination.agent||i.source.account===i.destination.account
    || i.currency!==scope.currency || !transferAmount(i.gross,scope.minorUnits) || !/[1-9]/.test(i.gross)) return null;
  const correction=i.kind==='CORRECTION';
  const gross=formatMoney(normalizeTransferAmount(i.gross),scope.currency);
  const original=i.original && posted.get(i.original);
  const witnessed=(w:Witness)=>!!w && sameTransferScope(scope,w.scope) && w.reference===row.reference;
  const snapshot=row.snapshot;
  if (snapshot!==null && (!witnessed(snapshot)||!transferVersion(snapshot.hierarchyVersion)||!transferVersion(snapshot.policyVersion))) return null;
  if (correction) {
    if (!original || original.kind!=='PARENT_TO_CHILD' || original.gross!==gross || i.source.agent!==original.childAgent
      || i.destination.agent!==original.parentAgent || i.source.account!==original.credit.account || i.destination.account!==original.debit.account
      || i.source.mask!==original.child || i.destination.mask!==original.parent || snapshot?.hierarchyVersion!==original.hierarchyVersion
      || !staffActor(i.maker) || !safeReason(i.reason) || !uuid(i.evidenceReference)) return null;
  } else if (i.kind!=='PARENT_TO_CHILD' || i.original!==null || i.maker!==i.source.agent
    || (i.reason!==null && !safeReason(i.reason)) || i.evidenceReference!==null || row.approval!==null) return null;
  const parent=correction?i.destination:i.source, child=correction?i.source:i.destination;
  const history:{status:CaseStatus;at:string;actor:string;reason:string|null}[]=[];
  let prior:CaseEvent|undefined,checker:string|null=null,submitted=false;
  for (const event of row.history) {
    if (!witnessed(event) || !Object.hasOwn(transitions,event.status) || !transferTime(event.at) || compareUtcTimestamps(event.at,scope.asOf)>0
      || (prior ? !transitions[prior.status].includes(event.status)||compareUtcTimestamps(event.at,prior.at)<0 : event.status!=='DRAFT')
      || (terminal(event.status)?!safeReason(event.reason):event.reason!==null)) return null;
    if (event.status==='DRAFT'||event.status==='APPROVAL_PENDING') {
      if (event.actor!==i.maker || (event.status==='APPROVAL_PENDING' && !correction)) return null;
      submitted ||= event.status==='APPROVAL_PENDING';
    } else if (event.status==='APPROVED') {
      if (!correction || !staffActor(event.actor) || event.actor===i.maker) return null;
      checker=event.actor;
    } else if (!staffActor(event.actor) && (correction || event.actor!==i.maker)) return null;
    history.push({status:event.status,at:event.at,actor:event.actor===i.maker?(correction?'Correction maker':parent.mask):event.status==='APPROVED'?'Independent checker':'Tenant staff',reason:event.reason});
    prior=event;
  }
  if (!prior || prior.status!==row.status
    || (original && compareUtcTimestamps(original.at,history[0].at)>0)) return null;
  const a=row.approval;
  if (submitted) {
    if (!a || !witnessed(a)||a.action!=='TRANSFER_CORRECTION'||!uuid(a.id)||!sameIntent(a.intent,i)||a.checker!==checker
      || !snapshot || a.hierarchyVersion!==snapshot.hierarchyVersion || a.policyVersion!==snapshot.policyVersion) return null;
    if (terminal(row.status)) {
      if (a.state!=='REJECTED' && !(a.state==='EXPIRED' && checker===null)) return null;
    } else if (a.state!==(checker?'APPROVED':'PENDING')) return null;
  } else if (a!==null) return null;
  const r=row.refusal;
  if (r!==null && (!witnessed(r)||r.status!==row.status||!Object.hasOwn(refusalLabels,r.code)
    || (r.staffExplanation!==undefined && !safeReason(r.staffExplanation))
    || !(r.status==='DRAFT' && !correction && ['DRAFT_AVAILABLE','STALE_PREVIEW','ALLOWANCE_EXCEEDED','APPLICABLE_EMERGENCY_STOP'].includes(r.code)
      || r.status==='APPROVED' && correction && ['INSUFFICIENT_AVAILABLE','OUTSTANDING_OBLIGATIONS','APPLICABLE_EMERGENCY_STOP'].includes(r.code))
    || !transferTime(r.at)||compareUtcTimestamps(r.at,prior.at)<0||compareUtcTimestamps(r.at,scope.asOf)>0)) return null;
  const at=r?.at??prior.at;
  if (compareUtcTimestamps(at,scope.from)<0) return null;
  const display={reference:row.reference,at,kind:i.kind,status:row.status,gross,original:i.original,parent:parent.mask,child:child.mask,
    hierarchyVersion:snapshot?.hierarchyVersion??null,policyVersion:snapshot?.policyVersion??null,actor:correction?'Correction maker':parent.mask,checker:checker?'Independent checker':null,
    reason:i.reason,evidenceReference:i.evidenceReference,approvalReference:a?.id??null,approvalState:a?.state??null,
    refusal:r?(r.staffExplanation??refusalLabels[r.code]):null,history};
  identities.set(display,{tenant:scope.tenant,parent:{...parent},child:{...child},maker:i.maker,checker,eventActors:row.history.map(e=>e.actor)});
  return display;
}
export type UnpostedTransfer=NonNullable<ReturnType<typeof projectCase>>;

// Keep comparison witnesses separate from the display projection. No raw identity or evidence payload is rendered.
interface PrivateParties {tenant:string;parent:Party;child:Party;maker:string;checker:string|null;eventActors:string[]}
const identities=new WeakMap<object,PrivateParties>();

export function sameWorkbenchParty(a:UnpostedTransfer|PostedTransfer,sideA:'parent'|'child',b:UnpostedTransfer|PostedTransfer,sideB:'parent'|'child'):boolean {
  function partyFor(row:UnpostedTransfer|PostedTransfer,side:'parent'|'child') {
    if (row.status!=='POSTED') return identities.get(row)?.[side];
    const leg=(row.kind==='PARENT_TO_CHILD')===(side==='parent')?row.debit:row.credit;
    return {agent:leg.agent,account:leg.account};
  }
  const first=partyFor(a,sideA),second=partyFor(b,sideB);
  return !!first && !!second && first.agent===second.agent && first.account===second.account;
}

export function unpostedPartiesMatch(previous:UnpostedTransfer,next:UnpostedTransfer|PostedTransfer):boolean {
  const earlier=identities.get(previous);
  if (!earlier || !sameWorkbenchParty(previous,'parent',next,'parent') || !sameWorkbenchParty(previous,'child',next,'child')) return false;
  if (next.status==='POSTED') return next.actor===(previous.kind==='CORRECTION'?earlier.maker:previous.parent)
    && (!earlier.checker || next.checker===earlier.checker);
  const later=identities.get(next);
  return !!later && earlier.tenant===later.tenant && earlier.maker===later.maker && (!earlier.checker || earlier.checker===later.checker)
    && earlier.eventActors.every((actor,index)=>actor===later.eventActors[index]);
}

export function staffUnpostedRows(view:StaffTransferView|null|undefined,read:StaffUnpostedRead|null|undefined):UnpostedTransfer[]|null {
  if (!transferAccess(view) || view.scope.currency!=='ETB' || view.scope.minorUnits!==2 || !read || read.complete!==true || !sameTransferScope(view.scope,read.scope) || !Array.isArray(read.rows)
    || !transferTime(read.observedAt) || (read.state==='CURRENT'?compareUtcTimestamps(read.observedAt,read.scope.asOf)!==0
      :read.state!=='STALE'||compareUtcTimestamps(read.observedAt,read.scope.asOf)<=0)) return null;
  const verified=staffTransferRows(view);
  if (!verified) return null;
  const posted=new Map(verified.map(row=>[row.reference,row]));
  const open=new Set(verified.flatMap(row=>row.original?[row.original]:[])), refs=new Set<string>(), approvals=new Set<string>();
  const result:UnpostedTransfer[]=[];
  for (const input of read.rows) {
    const row=projectCase(view.scope,input,posted);
    if (!row || refs.has(row.reference) || (row.approvalReference && approvals.has(row.approvalReference))) return null;
    refs.add(row.reference);
    if (row.approvalReference) approvals.add(row.approvalReference);
    if (row.original && !terminal(row.status)) {
      if (open.has(row.original)) return null;
      open.add(row.original);
    }
    result.push(row);
  }
  return result.sort((a,b)=>compareUtcTimestamps(b.at,a.at)||a.reference.localeCompare(b.reference));
}
