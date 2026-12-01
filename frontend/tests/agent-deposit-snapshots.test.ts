import {expect,it} from 'vitest';
import {assignedWorkExamples} from '../apps/agent-portal/src/assignment-fixtures';
import {assignedRows} from '../apps/agent-portal/src/assignment-projection';
import {depositWindows} from '../apps/backoffice/src/staff-deposit-fixtures';
import {depositPreviews} from '../apps/iframe-checkout/src/deposit-preview';

it('joins two earlier assignments to later recorded outcomes without treating absence as an outcome',()=>{
  const before=assignedWorkExamples.firstWindow,after=assignedWorkExamples.laterWindow;
  const [expired,notFound]=depositWindows.closed.rows;
  const active=assignedRows(before),remaining=assignedRows(after);
  expect(before.owner).toEqual(after.owner);
  expect(before.revision).not.toBe(after.revision);
  for(const [staff,initial,player] of [
    [expired,'AWAITING_PAYMENT',depositPreviews.paymentWindowExpired],
    [notFound,'PAYMENT_SUBMITTED',depositPreviews.paymentNotFound],
  ] as const){
    const assignment=before.rows.find(row=>row.record.reference===staff.reference);
    if(assignment?.kind!=='deposits')throw new Error('Missing agent deposit');
    expect(assignment.tenantId).toBe(staff.tenant);
    expect(assignment.agentId).toBe(before.owner?.agentId);
    expect(assignment.method).toBe(staff.method);
    expect(assignment.record.status).toBe(initial);
    expect(assignment.record.requested).toBe(staff.requested);
    expect(assignment.record.maskedPlayer).toBe(staff.maskedPlayer);
    expect(active.some(row=>row.reference===staff.reference)).toBe(true);
    expect(player.publicReference).toBe(staff.reference);
    expect(player.observedAt).toBe(staff.closure?.at);
    expect(Date.parse(before.observedAt)).toBeLessThan(Date.parse(player.observedAt));
    expect(Date.parse(after.observedAt)).toBeGreaterThanOrEqual(Date.parse(player.observedAt));
    expect(remaining.some(row=>row.reference===staff.reference)).toBe(false);
  }
  expect(active.find(row=>row.reference===expired.reference)?.minutes)
    .toBe((Date.parse(expired.closure!.paymentDeadline!)-Date.parse(before.observedAt))/60000);
  expect(remaining.map(row=>[row.reference,row.status,row.minutes])).toEqual([['DP-LOCAL-OPEN-53','PAYMENT_SUBMITTED',0]]);
  expect(active.some(row=>row.reference===remaining[0].reference)).toBe(true);
});
