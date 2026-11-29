import {compareUtcTimestamps, displayFloatAccount, floatAccountExamples, floatFields, tryFormatTimestamp,
  type FloatAccountScope, type FloatAccountSnapshot} from '@lalapay/shared-utils';

type AgentLifecycle = 'ACTIVE'|'SUSPENDED'|'PENDING'|'BLOCKED'|'RISK_FROZEN';
type ReadState = 'CURRENT'|'STALE'|'UNAVAILABLE';
interface ReadTicket {lifecycle:AgentLifecycle; session:string; observedAt:string; state:ReadState}
export interface AgentFloatView extends FloatAccountScope, ReadTicket {
  realm:'agent'|'tenant'|'saas'; access:'bound'|'removed';
  response:(ReadTicket & {snapshot:FloatAccountSnapshot|null})|null;
}
function shown(snapshot:FloatAccountSnapshot, session:string,lifecycle:AgentLifecycle='ACTIVE'):AgentFloatView {
  const {tenant,agent,account,currency,minorUnits,revision,asOf}=snapshot;
  const ticket={session,lifecycle,state:'CURRENT' as const,observedAt:asOf};
  return {tenant,agent,account,currency,minorUnits,revision,asOf,...ticket,realm:'agent',access:'bound',
    response:{...ticket,snapshot}};
}
const current=shown(floatAccountExamples.current,'agent-float-session');
const saved={lifecycle:current.lifecycle,session:current.session,observedAt:'2026-09-18T09:10:00Z',state:'STALE'} as const;
export const agentFloatExamples = {
  current, replacement:shown(floatAccountExamples.replacement,current.session), zero:shown(floatAccountExamples.zero,'agent-zero-session'),
  missingHold:current,
  manual:shown({tenant:'tenant-demo',agent:'agent-demo-manual',account:'account-float-manual',currency:'ETB',minorUnits:2,
    revision:2,asOf:'2026-09-18T09:15:00Z',ledger_balance:'900.00',routing_exposure:'0.00',hard_hold:'225.00',available_float:'675.00'},'agent-manual-float-session'),
  stale:{...current,...saved,response:{...saved,snapshot:floatAccountExamples.current}},
  unavailable:{...current,state:'UNAVAILABLE',response:null},
  suspended:shown(floatAccountExamples.current,'permitted-suspended-session','SUSPENDED'),
  switched:{...current,session:'replacement-agent-session',tenant:'replacement-tenant',agent:'replacement-agent',account:'replacement-account'},
  revoked:{...current,access:'removed'},
} satisfies Record<string,AgentFloatView>;
export function canReadAgentFloat(view:AgentFloatView|null):view is AgentFloatView {
  return !!view && view.realm==='agent' && view.access==='bound' && ['ACTIVE','SUSPENDED'].includes(view.lifecycle)
    && [view.session,view.tenant,view.agent,view.account].every(v=>typeof v==='string' && !!v.trim());
}
export function agentFloatSnapshot(view:AgentFloatView|null) {
  if (!canReadAgentFloat(view)) return null;
  const response=view.response;
  if (!response || response.lifecycle!==view.lifecycle || response.session!==view.session || response.observedAt!==view.observedAt || response.state!==view.state
    || (view.state!=='CURRENT' && view.state!=='STALE') || !tryFormatTimestamp(view.observedAt,'UTC')
    || !tryFormatTimestamp(view.asOf,'UTC') || compareUtcTimestamps(view.asOf,view.observedAt)>0) return null;
  const amounts=displayFloatAccount(view,response.snapshot);
  return amounts ? {amounts,revision:view.revision,asOf:view.asOf,observedAt:view.observedAt,stale:view.state==='STALE'} : null;
}

export type AcceptedFloat=NonNullable<ReturnType<typeof agentFloatSnapshot>>;
export function continuesFloatAccount(previous:AcceptedFloat|null,next:AcceptedFloat):boolean {
  return !previous || (next.revision>=previous.revision && compareUtcTimestamps(next.asOf,previous.asOf)>=0
    && compareUtcTimestamps(next.observedAt,previous.observedAt)>=0
    && (next.revision!==previous.revision || floatFields.every(field=>next.amounts[field]===previous.amounts[field])));
}
