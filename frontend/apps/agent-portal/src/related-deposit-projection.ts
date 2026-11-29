import {compareUtcTimestamps,formatMoney,tryFormatTimestamp} from '@lalapay/shared-utils';

type Scope={session:string;tenant:string;agent:string;provider:string;revision:string};
interface Identity extends Scope {fresh:boolean;player:string;maskedId:string;maskedName:string;observedAt:string}
export interface RelatedCandidate extends Scope {
  player:string;source:'routed';reference:string;status:'EXPIRED'|'PAYMENT_NOT_FOUND';closedAt:string;
  requested:string;currency:string;method:'bank'|'wallet';
}
export interface RelatedWindow extends Scope {
  realm:'agent';lifecycle:string;featureEnabled:boolean;grants:readonly string[];limitsEnabled:boolean;lookupAvailable:boolean;
  entryPermitted:boolean;fresh:boolean;observedAt:string;requestedPlayer:string;lookup:Identity|null;linkRequired:boolean;rows:readonly RelatedCandidate[];
}
const text=(s:unknown)=>typeof s==='string'&&s.trim().length>0;
const matches=(pattern:RegExp,s:unknown)=>typeof s==='string'&&pattern.test(s);
const stamp=(s:string)=>tryFormatTimestamp(s,'UTC');
const sameScope=(value:Scope,view:Scope)=>value.session===view.session&&value.tenant===view.tenant&&value.agent===view.agent&&value.provider===view.provider&&value.revision===view.revision;

export function allowsRelated(view:RelatedWindow|null|undefined):view is RelatedWindow {
  return !!view && view.realm==='agent' && text(view.session) && text(view.tenant) && text(view.agent) && text(view.provider) && text(view.revision)
    && view.lifecycle==='ACTIVE' && view.featureEnabled===true && view.limitsEnabled===true && view.entryPermitted===true && view.lookupAvailable===true
    && Array.isArray(view.grants) && view.grants.includes('manual_deposits.create');
}
export function suppliedPlayer(view:RelatedWindow) {
  const identity=view.lookup;
  if (!allowsRelated(view)||view.fresh!==true||!identity||identity.fresh!==true||!sameScope(identity,view)||!text(view.requestedPlayer)
    || identity.player!==view.requestedPlayer||!Array.isArray(view.rows)||typeof view.linkRequired!=='boolean'
    || !stamp(identity.observedAt)||!stamp(view.observedAt)||compareUtcTimestamps(identity.observedAt,view.observedAt)>0
    || !matches(/^•••• [0-9]{4}$/,identity.maskedId)||!matches(/^[A-Z]••• [A-Z]•••$/,identity.maskedName)) return null;
  return identity;
}
/** Only compare the bound identity, never its display mask, when matching the routed assignment. */
export function relatedCandidates(view:RelatedWindow,confirmedPlayer:string|null) {
  const player=suppliedPlayer(view);
  if(!player||confirmedPlayer!==player.player)return [];
  const scoped=view.rows.filter(row=>row&&row.tenant===view.tenant&&row.provider===view.provider&&row.revision===view.revision&&row.session===view.session);
  const seen=new Set<string>(),duplicates=new Set<string>();
  for(const row of scoped){if(seen.has(row.reference))duplicates.add(row.reference);seen.add(row.reference);}
  return scoped.flatMap(row=>{
    if (row.agent!==view.agent||row.player!==player.player||duplicates.has(row.reference)||row.source!=='routed'||!['EXPIRED','PAYMENT_NOT_FOUND'].includes(row.status)
      || !matches(/^DP-LOCAL-[A-Z0-9-]+$/,row.reference)||!stamp(row.closedAt)||compareUtcTimestamps(row.closedAt,view.observedAt)>0
      || row.currency!=='ETB'||!matches(/^(?:0|[1-9][0-9]{0,15})\.[0-9]{2}$/,row.requested)||row.requested==='0.00'
      || !['bank','wallet'].includes(row.method)) return [];
    return [{reference:row.reference,status:row.status,closedAt:row.closedAt,requested:formatMoney(row.requested,row.currency),method:row.method}];
  });
}
