import {frozenFixtures} from './frozen-fixtures';
import type {AssignmentEvent,StaffWithdrawal,StaffWindow,StaffState} from './staff-withdrawal-projection';
const tenant='tenant-demo',frozen=frozenFixtures.proposal;
const time=(value:string)=>'2026-09-10T'+value+':00Z';
type Step=readonly [state:StaffState,agent:string,agentRef:string,version:number,at:string];
function fixture(reference:string,amount:string,method:'bank'|'wallet',maskedDestination:string,redirects:number,steps:readonly Step[]):StaffWithdrawal {
  const events:AssignmentEvent[]=steps.map(([state,agent,agentRef,version,at])=>({tenant,reference,state,version,agent,agentRef,at:time(at)}));
  const current=events[events.length-1];
  return {...current,amount,currency:'ETB',method,maskedDestination,redirects,events};
}
const reassigned=fixture('WD-LOCAL-ASSIGNED-31','875.00','wallet','•••• 3171',1,[['AGENT_ASSIGNED','staff-observation-agent-30','AG-LOCAL-30',1,'08:32'],['AGENT_ASSIGNED','staff-observation-agent-31','AG-LOCAL-31',2,'08:53']]);
const assigned:StaffWithdrawal={...reassigned,reasonSnapshots:[{tenant,reference:reassigned.reference,assignmentVersion:1,code:'AGENT_UNABLE_TO_PROCESS',reasonVersion:2,label:'Agent could not process this assignment',category:'AGENT',action:'REDIRECT',impact:'NEGATIVE'}]};
const processing=fixture('WD-LOCAL-PROCESSING','2500.00','bank','•••• 1234',0,[
  ['AGENT_ASSIGNED','agent-demo','AG-LOCAL-32',1,'08:54'],['PROCESSING','agent-demo','AG-LOCAL-32',1,'08:56']]);
const review=fixture(frozen.reference,frozen.amount,'bank','•••• 2020',0,[
  ['AGENT_ASSIGNED','staff-observation-agent-20',frozen.agentReference,1,'06:45'],['PROCESSING','staff-observation-agent-20',frozen.agentReference,1,'06:50'],['FROZEN_FOR_REVIEW','staff-observation-agent-20',frozen.agentReference,1,'07:00']]);
const claimed=fixture('WD-LOCAL-CLAIMED-33','590.50','wallet','•••• 3303',0,[
  ['AGENT_ASSIGNED','staff-observation-agent-33','AG-LOCAL-33',1,'08:16'],['PROCESSING','staff-observation-agent-33','AG-LOCAL-33',1,'08:21'],['PAYOUT_CLAIMED','staff-observation-agent-33','AG-LOCAL-33',1,'08:38']]);
const current:StaffWindow={tenant,staff:'staff-local-31',realm:'tenant',grants:['withdrawals.view'],revision:'withdrawals-1',fresh:true,
  observedAt:time('09:00'),rows:[assigned,processing,review,{...claimed,claim:{tenant,reference:claimed.reference,version:1,payoutReference:'TX-LOCAL-CLAIM-33',resolvedByStaff:false}}]};
const staffClaim=fixture('WD-LOCAL-STAFF-CLAIM-34','842.00','bank','•••• 3434',0,[
  ['AGENT_ASSIGNED','staff-observation-agent-34','AG-LOCAL-34',1,'07:10'],
  ['PROCESSING','staff-observation-agent-34','AG-LOCAL-34',1,'07:13'],
  ['FROZEN_FOR_REVIEW','staff-observation-agent-34','AG-LOCAL-34',1,'07:28'],
  ['PAYOUT_CLAIMED','staff-observation-agent-34','AG-LOCAL-34',1,'08:55']]);
const staffRecorded:StaffWindow={...current,revision:'withdrawals-staff-claim-1',rows:[{...staffClaim,
  claim:{tenant,reference:staffClaim.reference,version:1,payoutReference:'TX-LOCAL-STAFF-34',resolvedByStaff:true}}]};
export const staffWithdrawalWindows={current,staffRecorded,stale:{...current,fresh:false},empty:{...current,rows:[]},denied:{...current,grants:[]}};
