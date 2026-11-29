import {expect,it} from 'vitest';
import {assignedWorkExamples} from '../apps/agent-portal/src/assignment-fixtures';
import {depositWindows} from '../apps/backoffice/src/staff-deposit-fixtures';
import {canReadDeposits,depositRows,type StaffDeposit} from '../apps/backoffice/src/staff-deposit-projection';

const view=depositWindows.current;
const [down,wallet,exact]=view.rows;
const visible=(row:StaffDeposit)=>depositRows({...view,rows:[row]});

it('scopes state families and discards ambiguous or foreign references',()=>{
  for(const patch of [{realm:'saas'}, {tenant:null}, {staff:' '}, {revision:''}, {observedAt:'bad'}, {grants:['deposits.view_details']}])
    expect(canReadDeposits({...view,...patch} as typeof view)).toBe(false);
  expect(depositRows({...view,grants:['deposits.view','deposits.view_confirmed']}).map(r=>r.row.reference)).toEqual([exact.reference]);
  expect(depositRows({...view,grants:['deposits.view','deposits.view_pending']}).map(r=>r.row.reference)).toEqual([down.reference,wallet.reference]);
  expect(depositRows({...view,rows:[down,down,{...wallet,tenant:'other'},wallet]}).map(r=>r.row.reference)).toEqual([wallet.reference]);
});

it('reconciles two synthetic assignments and keeps draft confirmations off the staff record',()=>{
  const agent=assignedWorkExamples.current;
  expect(agent.observedAt).toBe(view.observedAt);
  for(const row of [down,wallet]){
    const assignment=agent.rows.find(r=>r.record.reference===row.reference);
    if(assignment?.kind!=='deposits')throw new Error('Agent assignment missing');
    expect(row.tenant).toBe(assignment.tenantId);
    expect(row.method).toBe(assignment.method);
    expect(row.requested).toBe(assignment.record.requested);
    expect(row.state).toBe(assignment.record.status);
    expect(row.maskedPlayer).toBe(assignment.record.maskedPlayer);
    expect((Date.parse(row.deadline!)-Date.parse(view.observedAt))/60000).toBe(assignment.minutesAtObservation);
    expect(visible(row)[0].confirmed).toBeNull();
  }
});

it('requires exact, record-bound terminal observations and valid scoped history',()=>{
  const receipt=exact.receipt!;
  expect(visible(exact)[0].confirmed).toBe('225.50 ETB');
  for (const patch of [{tenant:'other'},{reference:down.reference},{amount:'225.00'},{currency:'USD'},
    {customization:'UPWARD'},{at:'2026-09-10T08:04Z'},{at:'2026-09-10T09:00:00.00001Z'}])
    expect(visible({...exact,receipt:{...receipt,...patch}} as StaffDeposit)).toEqual([]);
  for(const sample of [{...exact,receipt:undefined},{...down,receipt}, {...wallet,submittedAt:view.observedAt},
    {...wallet,maskedPlayer:'1234567890'}, {...down,method:'cash'}, {...down,state:'MANUAL'},
    {...down,requested:'1000.001'}, {...down,currency:'USD'}, {...down,deadline:'not a time'},
    {...down,submittedAt:'2026-09-10T08:40Z'}, {...exact,deadline:view.observedAt}])
    expect(visible(sample as StaffDeposit)).toEqual([]);
  expect(visible({...down,requested:'9007199254740993.01'})[0].requested).toBe('9,007,199,254,740,993.01 ETB');
});
