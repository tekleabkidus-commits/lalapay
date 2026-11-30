import {floatAccountExamples,type FloatAccountSnapshot} from '@lalapay/shared-utils';
import type {Component,ComponentEvidence,StaffFloatScope,StaffFloatView} from './staff-float';

function sample(account:FloatAccountSnapshot,agentReference:string,reservations:readonly [string,string][],locks:readonly [string,string][]):StaffFloatView{
 const scope:StaffFloatScope={tenant:account.tenant,staff:'staff-float-demo',session:'staff-view-demo',agent:account.agent,account:account.account,currency:account.currency,minorUnits:account.minorUnits,revision:account.revision,asOf:account.asOf};
 const evidence=(component:Component,items:readonly [string,string][]):ComponentEvidence=>({
  scope,component,complete:true,rows:items.map(([publicReference,amount])=>({scope,component,source:'DEPOSIT',publicReference,status:'ACTIVE',amount}))
 });
 return {realm:'tenant',current:true,grants:['agents.view_balance'],selected:scope,response:{scope,agentReference,snapshot:account,routing_exposure:evidence('routing_exposure',reservations),hard_hold:evidence('hard_hold',locks)}};
}
const hold:[string,string]=['DP-FLOAT-CREDIT','700.50'];
const current=sample(floatAccountExamples.current,'AG-LOCAL-FLOAT',[['DP-FLOAT-ASSIGNED','1300.25'],['DP-FLOAT-SECOND','500.00']],[hold]);
const replacement=sample(floatAccountExamples.replacement,'AG-LOCAL-FLOAT',[['DP-FLOAT-ASSIGNED','1300.25']],[hold]);
export const staffFloatExamples={
 current,replacement,zero:sample(floatAccountExamples.zero,'AG-LOCAL-FLOAT-ZERO',[],[]),
 missing:{...current,response:{...current.response!,hard_hold:null}},
 restricted:{...current,grants:[]}
} satisfies Record<string,StaffFloatView>;
