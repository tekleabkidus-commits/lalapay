import {it,expect} from 'vitest';
import {staffWithdrawalWindows} from '../apps/backoffice/src/staff-withdrawal-fixtures';
import {withdrawals,withdrawalSummary,assignmentHistory,claimRecorder,claimReference,redirectSnapshot,scoped} from '../apps/backoffice/src/staff-withdrawal-projection';
const view=staffWithdrawalWindows.current,[assigned,processing,,paid]=view.rows;
it('admits only a bound tenant staff read and unambiguous scoped rows',()=>{
  for(const delta of [{tenant:null},{staff:' '},{grants:['withdrawals.view_sensitive']},{realm:'saas'},{revision:' '},{observedAt:'2026-02-30T12:00Z'}])
    expect(scoped({...view,...delta} as typeof view)).toBe(false);
  const rows=withdrawals({...view,rows:[assigned,assigned,processing,{...processing,tenant:'foreign',maskedDestination:'PRIVATE'}]});
  expect(rows.map(v=>v.row.reference)).toEqual([processing.reference]);
});
it('renders exact fixed-scale amounts and rejects malformed fields or future times',()=>{
  for(const delta of [{agentRef:'agent-demo'},{version:3,redirects:0},{amount:0},{amount:'12.345'},{amount:'0002.00'},{amount:'10000000000000000.00'},{currency:['ETB']},{maskedDestination:'12345678'},{at:'2026-02-30T12:00Z'},{at:'2026-09-11T10:00Z'}])
    expect(withdrawalSummary({...processing,...delta} as typeof processing,view.observedAt)).toBeNull();
  expect(withdrawalSummary({...processing,amount:'9007199254740993.01'},view.observedAt)?.amount).toBe('9,007,199,254,740,993.01 ETB');
  expect(withdrawalSummary({...processing,at:'2026-09-10T08:59:00.000900Z'},'2026-09-10T09:00:00.000001Z')?.age).toBe(0);
});
it('binds chronological history, immutable redirect snapshots and payout claims to their record and assignment',()=>{
  expect(assignmentHistory(assigned)).toHaveLength(2);
  expect(processing.agent).toBe('agent-demo');expect(processing.agentRef).toBe('AG-LOCAL-32');
  expect(assignmentHistory({...processing,events:processing.events.map((e,i)=>i===0?{...e,agentRef:'AG-LOCAL-WRONG'}:e)})).toBeNull();const [one,two]=assigned.events;
  expect(assignmentHistory({...assigned,events:[one,{...two,reference:'WD-LOCAL-X'}]})).toBeNull();
  const back={...two,version:3,agent:one.agent};
  expect(assignmentHistory({...assigned,version:3,agent:one.agent,events:[one,two,back]})).toBeNull();
  const reason=assigned.reasonSnapshots![0];
  expect(redirectSnapshot(assigned,one)?.reasonVersion).toBe(2);
  expect(redirectSnapshot({...assigned,reasonSnapshots:[{...reason,tenant:'other'}]},one)).toBeNull();
  expect(redirectSnapshot({...assigned,reasonSnapshots:[reason,reason]},one)).toBeNull();
  expect(redirectSnapshot({...assigned,reasonSnapshots:[{...reason,code:'INVALID_ACCOUNT_NUMBER'}]},one)).toBeNull();
  expect(redirectSnapshot(assigned,two)).toBeNull();
  expect(assignmentHistory({...assigned,at:'invalid'})).toBeNull();
  expect(claimReference(paid)).toBe('TX-LOCAL-CLAIM-33');
  expect(claimReference({...paid,claim:{...paid.claim!,version:2}})).toBeNull();
  expect(claimReference({...paid,state:'PROCESSING'})).toBeNull();
});

it('attributes only a bound claim with consistent recorder evidence',()=>{
  const staff=staffWithdrawalWindows.staffRecorded.rows[0];
  const recorder=(row:typeof staff)=>claimRecorder(row,assignmentHistory(row));
  expect(recorder(paid)).toBe('agent');
  expect(recorder(staff)).toBe('staff');
  expect(recorder({...staff,claim:{...staff.claim!,resolvedByStaff:false}})).toBeNull();
  expect(recorder({...paid,claim:{...paid.claim!,resolvedByStaff:true}})).toBeNull();
  expect(recorder({...staff,claim:{...staff.claim!,tenant:'another-tenant'}})).toBeNull();
  expect(recorder({...staff,claim:{...staff.claim!,resolvedByStaff:undefined}})).toBeNull();
  expect(recorder({...staff,events:[]})).toBeNull();
});
