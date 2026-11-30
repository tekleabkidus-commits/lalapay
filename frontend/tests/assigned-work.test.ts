import {describe, expect, it} from 'vitest';
import {assignedWorkExamples, type AssignedWorkFixture, type WorkRow} from '../apps/agent-portal/src/assignment-fixtures';
import {assignedRows, boundWindow} from '../apps/agent-portal/src/assignment-projection';
const current = assignedWorkExamples.current;
const deposit=current.rows[0], withdrawal=current.rows[3];
const changes=(row:WorkRow, patch:object)=>({...row,...patch}) as WorkRow;

describe('assigned work admission',()=>{
  it('admits each supplied record for the matching direction and retains their source values',()=>{
    const rows=assignedRows(current);
    expect(rows.map(r=>[r.reference,r.amount,r.status,r.minutes])).toEqual([
      ['DP-LOCAL-DOWN','1,000.00 ETB','PAYMENT_SUBMITTED',3],['DP-LOCAL-AWAITING','1,000.00 ETB','AWAITING_PAYMENT',8],
      ['DP-LOCAL-WALLET','350.00 ETB','AWAITING_PAYMENT',5],
      ['WD-LOCAL-ASSIGNED','2,500.00 ETB','AGENT_ASSIGNED',2],['WD-LOCAL-PROCESSING','2,500.00 ETB','PROCESSING',6],
    ]);
    expect(assignedRows({...current,rows:[changes(deposit,{record:{...deposit.record,requested:'9007199254740993.01'}})]})[0].amount).toEqual('9,007,199,254,740,993.01 ETB');
  });
  it('excludes foreign, terminal, malformed, ambiguous and removed rows',()=>{
    const rows=[changes(deposit,{agentId:'other'}),changes(deposit,{tenantId:'other'}),changes(deposit,{resourceId:'other'}),changes(deposit,{method:'wallet'}),
      changes(deposit,{record:{...deposit.record,status:'EXPIRED'}}),changes(deposit,{record:{...deposit.record,currency:['ETB']}}),
      changes(deposit,{record:{...deposit.record,requested:'125.001'}}),changes(deposit,{record:{...deposit.record,maskedPlayer:'Private player'}}),
      changes(withdrawal,{record:{...withdrawal.record,scope:'removed'}}),changes(withdrawal,{assignmentVersion:'2'}),
      changes(withdrawal,{record:{...withdrawal.record,maskedDestination:'Unmasked'}}),changes(withdrawal,{minutesAtObservation:-1})];
    expect(assignedRows({...current,rows})).toEqual([]);
    expect(assignedRows({...current,rows:[withdrawal,changes(withdrawal,{record:{...withdrawal.record,scope:'removed'}})]})).toEqual([]);
    expect(assignedRows({...current,rows:[deposit,changes(deposit,{tenantId:'other'})]})).toHaveLength(1);
    expect(assignedRows({...current,rows:[deposit,deposit,withdrawal]}).map(r=>r.reference)).toEqual(['WD-LOCAL-ASSIGNED']);
  });
  it('requires a current binding and a valid UTC observation, and admits no unknown rows',()=>{
    for(const fixture of [assignedWorkExamples.unbound,assignedWorkExamples.removed,{...current,observedAt:'2100-02-29T10:00:00Z'},
      {...current,owner:{...current.owner!,agentId:''}},{...current,fresh:undefined} as unknown as AssignedWorkFixture]){
      expect(boundWindow(fixture)).toBeNull();expect(assignedRows(fixture)).toEqual([]);
    }
    expect(boundWindow(null)).toBeNull();
    expect(assignedRows(assignedWorkExamples.empty)).toEqual([]);
  });
});
