import {frozenFixtures} from './frozen-fixtures';
import type {AssignmentEvent,StaffWithdrawal,StaffWindow,StaffState} from './staff-withdrawal-projection';
const tenant='tenant-demo',frozen=frozenFixtures.proposal;
const time=(value:string)=>'2026-09-10T'+value+':00Z';
type Step=readonly [state:StaffState,agent:string,version:number,at:string];
function fixture(reference:string,amount:string,method:'bank'|'wallet',maskedDestination:string,redirects:number,steps:readonly Step[]):StaffWithdrawal {
  const events:AssignmentEvent[]=steps.map(([state,agent,version,at])=>({tenant,reference,state,version,agent,at:time(at)}));
  const current=events[events.length-1];
  return {...current,amount,currency:'ETB',method,maskedDestination,redirects,events};
}
const reassigned=fixture('WD-LOCAL-ASSIGNED-31','875.00','wallet','•••• 3171',1,[['AGENT_ASSIGNED','AG-LOCAL-30',1,'08:32'],['AGENT_ASSIGNED','AG-LOCAL-31',2,'08:53']]);
const assigned:StaffWithdrawal={...reassigned,reasonSnapshots:[{tenant,reference:reassigned.reference,assignmentVersion:1,code:'AGENT_UNABLE_TO_PROCESS',reasonVersion:2,label:'Agent could not process this assignment',category:'AGENT',action:'REDIRECT',impact:'NEGATIVE'}]};
const processing=fixture('WD-LOCAL-PROCESSING','2500.00','bank','•••• 1234',0,[
  ['AGENT_ASSIGNED','agent-demo',1,'08:54'],['PROCESSING','agent-demo',1,'08:56']]);
const review=fixture(frozen.reference,frozen.amount,'bank','•••• 2020',0,[
  ['AGENT_ASSIGNED',frozen.agentReference,1,'06:45'],['PROCESSING',frozen.agentReference,1,'06:50'],['FROZEN_FOR_REVIEW',frozen.agentReference,1,'07:00']]);
const claimed=fixture('WD-LOCAL-CLAIMED-33','590.50','wallet','•••• 3303',0,[
  ['AGENT_ASSIGNED','AG-LOCAL-33',1,'08:16'],['PROCESSING','AG-LOCAL-33',1,'08:21'],['PAYOUT_CLAIMED','AG-LOCAL-33',1,'08:38']]);
const current:StaffWindow={tenant,staff:'staff-local-31',realm:'tenant',grants:['withdrawals.view'],revision:'withdrawals-1',fresh:true,
  observedAt:time('09:00'),rows:[assigned,processing,review,{...claimed,claim:{tenant,reference:claimed.reference,version:1,payoutReference:'TX-LOCAL-CLAIM-33'}}]};
export const staffWithdrawalWindows={current,stale:{...current,fresh:false},empty:{...current,rows:[]},denied:{...current,grants:[]}};
