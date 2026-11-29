import {formatMoney,sameLedgerAccount,type FloatAccountScope} from '@lalapay/shared-utils';
import {agentFloatExamples,agentFloatSnapshot,type AgentFloatView} from './agent-float';

export type FloatComponent='routing_exposure'|'hard_hold';
export const componentKinds=['routing_exposure','hard_hold'] as const;
type Source='DEPOSIT'|'MANUAL_DEPOSIT';
type Ticket=FloatAccountScope & Pick<AgentFloatView,'realm'|'session'|'lifecycle'|'state'|'observedAt'>;
interface ComponentRow {scope:Ticket;component:FloatComponent;source:Source;reference:string;status:string;amount:string}
interface Evidence {scope:Ticket;component:FloatComponent;total:string;complete:boolean;rows:ComponentRow[]}
export type AgentComponents={scope:Ticket} & Record<FloatComponent,Evidence|null>;
type SampleRow=[Source,string,string];
type SampleGroup={total:string;rows:SampleRow[]};

function sample(view:AgentFloatView,exposures:SampleGroup,holds:SampleGroup|null):AgentComponents {
  const {tenant,agent,account,currency,minorUnits,revision,asOf,realm,session,lifecycle,state,observedAt}=view;
  const scope={tenant,agent,account,currency,minorUnits,revision,asOf,realm,session,lifecycle,state,observedAt};
  const group=(component:FloatComponent,items:SampleGroup):Evidence=>({scope,component,total:items.total,complete:true,
    rows:items.rows.map(([source,reference,amount])=>({scope,component,source,reference,status:'ACTIVE',amount}))});
  return {scope,routing_exposure:group('routing_exposure',exposures),hard_hold:holds?group('hard_hold',holds):null};
}
// Own-agent observations; the separate tenant-staff projection has its own permission and scope.
const assigned:SampleRow=['DEPOSIT','DP-FLOAT-ASSIGNED','1300.25'], second:SampleRow=['DEPOSIT','DP-FLOAT-SECOND','500.00'];
const original:SampleGroup={total:'1800.25',rows:[assigned,second]},refreshed:SampleGroup={total:'1300.25',rows:[assigned]};
const routedHold:SampleGroup={total:'700.50',rows:[['DEPOSIT','DP-FLOAT-CREDIT','700.50']]},empty:SampleGroup={total:'0.00',rows:[]};
export const agentComponentExamples:Partial<Record<keyof typeof agentFloatExamples,AgentComponents>>={
  current:sample(agentFloatExamples.current,original,routedHold),
  replacement:sample(agentFloatExamples.replacement,refreshed,routedHold),
  zero:sample(agentFloatExamples.zero,empty,empty), missingHold:sample(agentFloatExamples.missingHold,original,null),
  suspended:sample(agentFloatExamples.suspended,original,routedHold), stale:sample(agentFloatExamples.stale,original,routedHold),
  manual:sample(agentFloatExamples.manual,empty,{total:'225.00',rows:[['MANUAL_DEPOSIT','MD-01M2SWF8J0000000000000000A','225.00']]}),
};
const unpad=(value:string)=>value.replace(/^0+(?=\d)/,'');
function sameTicket(view:Ticket,scope:Ticket) {
  return sameLedgerAccount(view,scope) && (['realm','session','lifecycle','state','observedAt'] as const).every(key=>view[key]===scope[key]);
}
function publicReference(source:Source,reference:string) {
  if (typeof reference!=='string') return false;
  // These three earlier demo references are retained so both authorized roles can inspect the same examples.
  if (source==='DEPOSIT' && ['DP-FLOAT-ASSIGNED','DP-FLOAT-SECOND','DP-FLOAT-CREDIT'].includes(reference)) return true;
  return (source==='DEPOSIT'?/^DP-[0-7][0-9A-HJKMNP-TV-Z]{25}$/:/^MD-[0-7][0-9A-HJKMNP-TV-Z]{25}$/).test(reference);
}
function componentRows(view:AgentFloatView,kind:FloatComponent,evidence:Evidence|null) {
  const total=view.response!.snapshot![kind];
  if (!evidence || !sameTicket(view,evidence.scope) || kind!==evidence.component || evidence.complete!==true
    || typeof evidence.total!=='string' || !/^\d{1,16}(?:\.\d{1,4})?$/.test(evidence.total)
    || unpad(evidence.total)!==unpad(total) || !Array.isArray(evidence.rows)) return null;
  const totalUnits=BigInt(total.replace('.',''));
  if ((evidence.rows.length===0)!==(totalUnits===0n)) return null;
  const references=new Set<string>(),rows=[];
  for (const row of evidence.rows) {
    if (!row || !sameTicket(view,row.scope) || row.component!==kind || row.status!=='ACTIVE'
      || !(row.source==='DEPOSIT' || (kind==='hard_hold' && row.source==='MANUAL_DEPOSIT'))
      || !publicReference(row.source,row.reference) || references.has(row.reference)
      || typeof row.amount!=='string' || !/^\d{1,16}(?:\.\d{1,4})?$/.test(row.amount)
      || (row.amount.split('.')[1]?.length??0)!==view.minorUnits) return null;
    const units=BigInt(row.amount.replace('.',''));
    if (units<=0n || (evidence.rows.length===1?units!==totalUnits:units>=totalUnits)) return null;
    references.add(row.reference);
    rows.push({reference:row.reference,source:row.source,amount:formatMoney(unpad(row.amount),view.currency)});
  }
  return rows;
}
export function ownFloatComponents(view:AgentFloatView|null,source:AgentComponents|null) {
  if (!view || !agentFloatSnapshot(view) || !source || !sameTicket(view,source.scope)) return null;
  const exposure=componentRows(view,'routing_exposure',source.routing_exposure),hold=componentRows(view,'hard_hold',source.hard_hold);
  const assignedRefs=new Set(exposure?.map(row=>row.reference));
  const conflict=hold?.some(row=>assignedRefs.has(row.reference));
  return {routing_exposure:conflict?null:exposure,hard_hold:conflict?null:hold};
}
