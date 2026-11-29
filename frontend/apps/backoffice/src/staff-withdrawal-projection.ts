import {compareUtcTimestamps,formatMoney,protectedDefinition,tryFormatTimestamp} from '@lalapay/shared-utils';

export const staffStates=['AGENT_ASSIGNED','PROCESSING','PAYOUT_CLAIMED','FROZEN_FOR_REVIEW'] as const;
export type StaffState=typeof staffStates[number];
type Binding={tenant:string;reference:string};
export interface AssignmentEvent extends Binding {state:StaffState;version:number;agent:string;agentRef:string;at:string}
export interface ClaimObservation extends Binding {version:number;payoutReference:string;resolvedByStaff?:boolean}
export interface ReasonSnapshot extends Binding {assignmentVersion:number;reasonVersion:number;code:string;label:string;category:string;action:'REDIRECT';impact:'NONE'|'NEGATIVE';agentConfirmedUnpaid?:boolean}
export interface StaffWithdrawal extends Binding {
  state:StaffState;amount:string;currency:string;method:'bank'|'wallet';agent:string;agentRef:string;version:number;redirects:number;
  maskedDestination:string;at:string;events:readonly AssignmentEvent[];claim?:ClaimObservation;reasonSnapshots?:readonly ReasonSnapshot[];
}
export interface StaffWindow {tenant:string|null;staff:string|null;realm:'tenant'|'saas';grants:readonly string[];revision:string;observedAt:string;fresh:boolean;rows:readonly StaffWithdrawal[]}
const text=(s:unknown):s is string=>typeof s==='string'&&!!s.trim();
const version=(n:unknown):n is number=>Number.isSafeInteger(n)&&Number(n)>0;
const known=(value:unknown):value is StaffState=>staffStates.includes(value as StaffState);
const matches=(pattern:RegExp,s:unknown)=>typeof s==='string'&&pattern.test(s);
const agentRef=(value:unknown)=>matches(/^AG-LOCAL-[A-Z0-9-]+$/,value);
export const stamp=(at:string)=>tryFormatTimestamp(at,'UTC');
export function scoped(view:StaffWindow|null|undefined):view is StaffWindow {
  return !!view&&view.realm==='tenant'&&text(view.tenant)&&text(view.staff)&&text(view.revision)&&
    Array.isArray(view.grants)&&view.grants.includes('withdrawals.view')&&Array.isArray(view.rows)&&typeof view.fresh==='boolean'&&!!stamp(view.observedAt);
}
export function withdrawalSummary(row:StaffWithdrawal,observedAt:string) {
  if(!row||!matches(/^WD-LOCAL-[A-Z0-9-]+$/,row.reference)||!known(row.state)||!version(row.version)||
    !Number.isSafeInteger(row.redirects)||row.redirects<0||row.version-1!==row.redirects||!text(row.agent)||!agentRef(row.agentRef)||!['bank','wallet'].includes(row.method)||
    row.currency!=='ETB'||!matches(/^(?:0|[1-9][0-9]{0,15})\.[0-9]{2}$/,row.amount)||row.amount==='0.00'||
    !matches(/^•••• [0-9]{4}$/,row.maskedDestination)||!stamp(row.at)||!stamp(observedAt)||compareUtcTimestamps(row.at,observedAt)>0)return null;
  let age=Math.floor((Date.parse(observedAt)-Date.parse(row.at))/60000);
  // Date.parse truncates sub-millisecond precision. Compare the exact final minute boundary.
  if(age>0){
    const fraction=row.at.match(/\.\d+/)?.[0]??'';
    const second=Date.parse(row.at.replace(/\.\d+/,''))+age*60000;
    const boundary=new Date(second).toISOString().slice(0,19)+fraction+'Z';
    if(compareUtcTimestamps(boundary,observedAt)>0)age--;
  }
  return {row,amount:formatMoney(row.amount,row.currency),age};
}
export function withdrawals(view:StaffWindow) {
  if(!scoped(view))return [];
  const owned=view.rows.filter(row=>row?.tenant===view.tenant);
  const seen=new Set<string>(),duplicates=new Set<string>();
  for(const row of owned){if(seen.has(row.reference))duplicates.add(row.reference);seen.add(row.reference);}
  return owned.flatMap(row=>{const item=!duplicates.has(row.reference)&&withdrawalSummary(row,view.observedAt);return item?[item]:[];});
}
/** A partial assignment timeline is shown only as an ordered, scoped observation ending in the displayed assignment state. */
export function assignmentHistory(row:StaffWithdrawal) {
  if(!row||!stamp(row.at)||!Array.isArray(row.events)||!row.events.length)return null;
  let previous:AssignmentEvent|undefined;
  const spent=new Set<string>(),displayOwners=new Map<string,string>();
  for(const event of row.events) {
    if(!event||event.tenant!==row.tenant||event.reference!==row.reference||!text(event.agent)||!agentRef(event.agentRef)||!known(event.state)||
      !stamp(event.at)||!version(event.version)||event.version>row.version||compareUtcTimestamps(event.at,row.at)>0)return null;
    if(displayOwners.has(event.agentRef)&&displayOwners.get(event.agentRef)!==event.agent)return null;
    displayOwners.set(event.agentRef,event.agent);
    if(previous){
      const same=previous.version===event.version;
      if(compareUtcTimestamps(previous.at,event.at)>0 || event.version<previous.version ||
        (same && (previous.agent!==event.agent || previous.agentRef!==event.agentRef || !(previous.state==='AGENT_ASSIGNED'&&event.state==='PROCESSING' ||
          previous.state==='PROCESSING'&&['FROZEN_FOR_REVIEW','PAYOUT_CLAIMED'].includes(event.state) || previous.state==='FROZEN_FOR_REVIEW'&&event.state==='PAYOUT_CLAIMED'))) ||
        (!same && (event.version!==previous.version+1 || event.state!=='AGENT_ASSIGNED'||previous.agent===event.agent || spent.has(event.agent) ||
          !['AGENT_ASSIGNED','PROCESSING','FROZEN_FOR_REVIEW'].includes(previous.state))))return null;
    }
    spent.add(event.agent);previous=event;
  }
  return previous?.state===row.state&&previous.version===row.version&&previous.agent===row.agent&&previous.agentRef===row.agentRef&&compareUtcTimestamps(previous.at,row.at)===0 ? row.events : null;
}
export function claimReference(row:StaffWithdrawal) {
  const claim=row.claim;
  return row.state==='PAYOUT_CLAIMED'&&claim?.tenant===row.tenant&&claim.reference===row.reference&&claim.version===row.version&&
    matches(/^TX-LOCAL-[A-Z0-9-]+$/,claim.payoutReference)?claim.payoutReference:null;
}

/** Staff records a verified-paid exit on behalf of the agent. A partial window can lack attribution. */
export function claimRecorder(row:StaffWithdrawal,history:ReturnType<typeof assignmentHistory>):'staff'|'agent'|null {
  if(!claimReference(row)||!history)return null;
  const resolvedByStaff=row.claim?.resolvedByStaff;
  if(typeof resolvedByStaff!=='boolean')return null;
  const previous=history.at(-2);
  if(previous && (previous.state==='FROZEN_FOR_REVIEW')!==resolvedByStaff)return null;
  return resolvedByStaff?'staff':'agent';
}

export function redirectSnapshot(row:StaffWithdrawal,prior:AssignmentEvent):ReasonSnapshot|null {
  if(!row||!prior||!Array.isArray(row.reasonSnapshots)||prior.reference!==row.reference||prior.tenant!==row.tenant)return null;
  const history=assignmentHistory(row);
  if(!history?.some((e,i)=>e.version===prior.version&&e.state===prior.state&&e.at===prior.at&&e.agent===prior.agent&&e.agentRef===prior.agentRef&&
    history[i+1]?.version===prior.version+1))return null;
  const hits=row.reasonSnapshots.filter(s=>s?.tenant===row.tenant&&s.reference===row.reference&&s.assignmentVersion===prior.version);
  if(hits.length!==1)return null;
  const s=hits[0],fixed=protectedDefinition(s.code);
  if(fixed&&(fixed.action!==s.action||fixed.category!==s.category||s.impact!=='NONE'))return null;
  if(prior.state==='PROCESSING'&&(s.agentConfirmedUnpaid!==true||fixed?.actor==='systemOrStaffExit'))return null;
  if(prior.state==='FROZEN_FOR_REVIEW'&&s.code!=='AGENT_UNAVAILABLE_SYSTEM')return null;
  return version(s.reasonVersion)&&matches(/^[A-Z][A-Z0-9_]*$/,s.code)&&text(s.label)&&text(s.category)&&
    s.action==='REDIRECT'&&['NONE','NEGATIVE'].includes(s.impact)?s:null;
}
