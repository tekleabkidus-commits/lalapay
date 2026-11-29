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

it('matches a supplied adjustment to the original request at full posted-money precision',()=>{
  const history=depositWindows.history;
  const [,lower,higher]=history.rows;
  const observe=(row:StaffDeposit)=>depositRows({...history,rows:[row]});
  expect(observe(lower)[0].confirmed).toBe('500.00 ETB');
  expect(observe(higher)[0].confirmed).toBe('1,500.00 ETB');
  const large='9999999999999999.98';
  const amended={...higher,requested:large,receipt:{...higher.receipt!,requested:large,amount:'9999999999999999.99'}};
  expect(observe(amended)[0].confirmed).toBe('9,999,999,999,999,999.99 ETB');
  expect(observe({...amended,receipt:{...amended.receipt,customization:'DOWNWARD'}})).toEqual([]);
  for(const invalid of [
    {...higher.receipt,customization:'DOWNWARD'}, {...higher.receipt,customization:'NONE'},
    {...higher.receipt,customization:'UNKNOWN'}, {...higher.receipt,amount:'1000.00'}, {...higher.receipt,requested:undefined},
    {...higher.receipt,requested:'999.99'}, {...higher.receipt,amount:'0.00'}, {...higher.receipt,amount:'1500.000'},
    {...higher.receipt,amount:1500}, {...higher.receipt,amount:'10000000000000000.00'},
    {...higher.receipt,reference:lower.reference}, {...higher.receipt,tenant:'other'},{...higher.receipt,currency:'USD'},
  ]) expect(observe({...higher,receipt:invalid} as StaffDeposit)).toEqual([]);
  expect(observe({...higher,requested:'999.99'})).toEqual([]);
  expect(observe({...lower,state:'PAYMENT_SUBMITTED'})).toEqual([]);
});

it('checks both deposit and customized read grants for list and detail',()=>{
  const history=depositWindows.history;
  const custom=(grants:readonly string[])=>depositRows({...history,grants}).filter(item=>item.row.receipt?.customization!=='NONE');
  for(const missing of ['deposits.view','deposits.view_confirmed','customized_deposits.view'])
    expect(custom(history.grants.filter(g=>g!==missing))).toEqual([]);
  for(const missing of ['deposits.view_details','customized_deposits.view_details']){
    const rows=custom(history.grants.filter(g=>g!==missing));
    expect(rows).toHaveLength(2);expect(rows.every(r=>!r.detailsAvailable)).toBe(true);
  }
  expect(custom(history.grants).every(r=>r.detailsAvailable)).toBe(true);
  expect(depositRows(depositWindows.historyStale).every(r=>!r.detailsAvailable)).toBe(true);
  expect(depositRows(depositWindows.historyOrdinary).map(r=>r.row.reference)).toEqual([exact.reference]);
});

it('requires a bound recorded closure and its state-specific history and grant',()=>{
  const closed=depositWindows.closed,[expired,notFound]=closed.rows;
  const result=(row:StaffDeposit)=>depositRows({...closed,rows:[row]});
  expect(result(expired)[0].confirmed).toBeNull();
  expect(result(notFound)[0].confirmed).toBeNull();
  expect(depositRows(depositWindows.expiredOnly).map(r=>r.row.reference)).toEqual([expired.reference]);
  expect(depositRows({...closed,grants:['deposits.view','deposits.view_payment_not_found']}).map(r=>r.row.reference)).toEqual([notFound.reference]);
  expect(depositRows(depositWindows.closedListOnly).every(r=>!r.detailsAvailable)).toBe(true);
  for(const row of [expired,notFound]){
    for(const change of [{closure:undefined},{closure:{...row.closure,tenant:'another'}},
      {closure:{...row.closure,reference:'DP-LOCAL-FOREIGN'}},{closure:{...row.closure,at:'2026-09-10T10:15:00.000001Z'}},
      {deadline:closed.observedAt},{receipt:exact.receipt}]) expect(result({...row,...change} as StaffDeposit)).toEqual([]);
  }
  for(const row of [
    {...expired,submittedAt:expired.assignedAt},
    {...expired,closure:{...expired.closure!,state:'PAYMENT_NOT_FOUND'}},
    {...expired,closure:{...expired.closure!,paymentDeadline:undefined}},
    {...expired,closure:{...expired.closure!,paymentDeadline:'2026-09-10T10:15:00.00001Z'}},
    {...notFound,submittedAt:undefined},{...notFound,submittedAt:'2026-09-10T10:06:00.00001Z'},
    {...notFound,closure:{...notFound.closure!,paymentDeadline:closed.observedAt}},
    {...exact,closure:expired.closure},{...down,closure:notFound.closure},
  ]) expect(result(row as StaffDeposit)).toEqual([]);
});
