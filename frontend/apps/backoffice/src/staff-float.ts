import {displayFloatAccount,formatMoney,type FloatAccountScope,type FloatAccountSnapshot} from '@lalapay/shared-utils';

export type Component = 'routing_exposure'|'hard_hold';
export type StaffFloatScope = FloatAccountScope & {staff:string;session:string};
export interface ComponentRow {
  scope:StaffFloatScope;
  component:Component;
  source:'DEPOSIT'|'MANUAL_DEPOSIT';
  /** Staff balance-detail response projection of the public DP/MD reference. */
  publicReference:string;
  status:string;
  amount:string;
}
export interface ComponentEvidence {
  scope:StaffFloatScope;
  component:Component;
  complete:boolean;
  rows:readonly ComponentRow[];
}
export interface StaffFloatView {
  realm:'tenant'|'agent'|'saas';
  grants:readonly string[];
  current:boolean;
  selected:StaffFloatScope;
  response:{
    scope:StaffFloatScope;
    agentReference:string;
    snapshot:FloatAccountSnapshot;
    routing_exposure:ComponentEvidence|null;
    hard_hold:ComponentEvidence|null;
  }|null;
}

const present=(value:unknown)=>typeof value==='string'&&value.trim().length>0;
const unpad=(value:string)=>value.replace(/^0+(?=\d)/,'');
function sameScope(left:StaffFloatScope,right:StaffFloatScope|undefined){
  const fields=['tenant','staff','session','agent','account','currency','minorUnits','revision','asOf'] as const;
  return !!right&&fields.every(field=>left[field]===right[field]);
}

function detail(selection:StaffFloatScope,account:FloatAccountSnapshot,component:Component,evidence:ComponentEvidence|null){
  if(evidence?.complete!==true || !sameScope(selection,evidence.scope) || evidence.component!==component || !Array.isArray(evidence.rows))return null;
  const total=unpad(account[component]),rows=evidence.rows;
  if((total==='0.00')!==(rows.length===0))return null;
  const references=new Set<string>();
  for(const row of rows){
    if(!row || !sameScope(selection,row.scope) || row.status!=='ACTIVE' || row.component!==component)return null;
    if(typeof row.amount!=='string' || !/^[0-9]{1,16}\.[0-9]{2}$/.test(row.amount))return null;
    const routed=row.source==='DEPOSIT',manual=component==='hard_hold'&&row.source==='MANUAL_DEPOSIT';
    if(!routed&&!manual)return null;
    const referencePattern=routed?/^DP-[A-Z0-9]+(?:-[A-Z0-9]+)*$/i:/^MD-[A-Z0-9]+(?:-[A-Z0-9]+)*$/i;
    if(typeof row.publicReference!=='string'||!referencePattern.test(row.publicReference)||references.has(row.publicReference))return null;
    // Complete component rows are strictly positive. Use exact-scale comparisons only.
    const item=unpad(row.amount);
    if(item==='0.00'||(rows.length===1&&item!==total))return null;
    if(rows.length>1&&(item.length>total.length||(item.length===total.length&&item>=total)))return null;
    references.add(row.publicReference);
  }
  return rows.map(({publicReference,source,amount})=>({publicReference,source,amount:formatMoney(unpad(amount),account.currency)}));
}

export function staffFloat(view:StaffFloatView|null|undefined){
  if(view?.realm!=='tenant'||view.current!==true||!Array.isArray(view.grants)||!view.grants.includes('agents.view_balance'))return null;
  const selection=view.selected,source=view.response;
  if(!selection||!present(selection.staff)||!present(selection.session)||!source||!sameScope(selection,source.scope))return null;
  if(selection.currency!=='ETB'||selection.minorUnits!==2||!present(source.agentReference))return null;
  const account=source.snapshot,balances=displayFloatAccount(selection,account);
  if(!balances)return null;
  const exposure=detail(selection,account,'routing_exposure',source.routing_exposure);
  const hold=detail(selection,account,'hard_hold',source.hard_hold);
  const reserved=new Set(exposure?.map(row=>row.publicReference));
  const conflicting=hold?.some(row=>reserved.has(row.publicReference));
  return {balances,agentReference:source.agentReference,asOf:account.asOf,revision:account.revision,
    routing_exposure:conflicting?null:exposure,hard_hold:conflicting?null:hold};
}
