import {floatAccountExamples,postedLedgerExamples} from '@lalapay/shared-utils';
import type {LedgerCapture,LedgerNote,LedgerScope,LedgerSlot,Reason,StaffLedgerView} from './staff-ledger';

function example(revision:7|8,captureId:string):StaffLedgerView{
 const base=revision===7?floatAccountExamples.current:floatAccountExamples.replacement;
 const scope:LedgerScope={tenant:base.tenant,agent:base.agent,account:base.account,currency:'ETB',minorUnits:2,
  revision,asOf:base.asOf,staff:'staff-ledger-demo',session:'session-ledger-demo',capture:captureId,agentReference:'AG-LOCAL-FLOAT'};
 const records=postedLedgerExamples().map(row=>({...row,revision,asOf:scope.asOf}));
 const note=(entry:string,actor:string,reason:Reason|null,correlation:string):LedgerNote=>({scope,entry,actor,reason,correlation,evidence:null,reversal:null,transfer:null});
 const correction={scope,original:'local-post-16',compensating:'local-post-17'};
 const notes:LedgerNote[]=[
  {...note('local-post-17','STAFF-LOCAL-RISK-04','approvedReversal','a17a3d19-0001-4501-8001-000000000017'),reversal:correction,
   evidence:{scope,entry:'local-post-17',reference:'EV-LOCAL-REVERSAL',summary:'reversalChecked'}},
  {...note('local-post-16','STAFF-LOCAL-FINANCE-02','reviewedAdjustment','b16a3d19-0001-4501-8001-000000000016'),reversal:correction,
   evidence:{scope,entry:'local-post-16',reference:'EV-LOCAL-ADJUSTMENT',summary:'adjustmentChecked'}},
  {...note('local-post-15','STAFF-LOCAL-FINANCE-06','transferCorrection','c15a3d19-0001-4501-8001-000000000015'),
   transfer:{scope,reference:'FT-LOCAL-LEDGER-15',corrects:'FT-LOCAL-ORIGINAL-04'}},
  note('local-post-14','System',null,'d14a3d19-0001-4501-8001-000000000014'),
  note('local-post-13','System',null,'e13a3d19-0001-4501-8001-000000000013'),
  note('local-post-12','System',null,'f12a3d19-0001-4501-8001-000000000012'),
  note('local-post-11','STAFF-LOCAL-FINANCE-02','verifiedFunding','a11a3d19-0001-4501-8001-000000000011')
 ];
 const slots:LedgerSlot[]=[
  {cursor:'local-ledger-newest',newest:'7',oldest:'5',opening:'12400.75',closing:'12500.75',from:'2026-09-18T08:30:00Z',to:'2026-09-18T08:50:00Z'},
  {cursor:'local-ledger-middle',newest:'4',oldest:'2',opening:'10000.00',closing:'12400.75',from:'2026-09-18T08:00:00Z',to:'2026-09-18T08:20:00Z'},
  {cursor:'local-ledger-first',newest:'1',oldest:'1',opening:'0.00',closing:'10000.00',from:'2026-09-17T12:00:00Z',to:'2026-09-17T12:00:00Z'}
 ];
 const pages=slots.map((slot,index)=>({scope,cursor:slot.cursor,rows:records.slice(index*3,index*3+3),notes:notes.slice(index*3,index*3+3)}));
 const response:LedgerCapture={scope,agentReference:'AG-LOCAL-FLOAT',complete:true,entryCount:'7',closingBalance:'12500.75',slots,pages};
 return {realm:'tenant',current:true,grants:['agents.view_ledger'],selected:scope,response};
}
const current=example(7,'staff-ledger-window-seven'),partial=example(7,'staff-ledger-partial-seven'),response=partial.response!;
const emptyAccount=floatAccountExamples.zero;
const zero:LedgerScope={...current.selected,agent:emptyAccount.agent,account:emptyAccount.account,revision:emptyAccount.revision,asOf:emptyAccount.asOf,capture:'staff-ledger-empty-account',agentReference:'AG-LOCAL-FLOAT-ZERO'};
export const staffLedgerExamples={
 current,updated:example(8,'staff-ledger-window-eight'),
 emptyAccount:{...current,selected:zero,response:{scope:zero,agentReference:'AG-LOCAL-FLOAT-ZERO',complete:true,entryCount:'0',closingBalance:'0.00',slots:[],pages:[]}},
 missing:{...partial,response:{...response,pages:[response.pages[0],response.pages[2]]}},
 balanceOnly:{...current,grants:['agents.view_balance']}
} satisfies Record<string,StaffLedgerView>;
