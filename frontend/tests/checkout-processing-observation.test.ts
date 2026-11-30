import {expect, it} from 'vitest';
import {assignedWorkExamples} from '../apps/agent-portal/src/assignment-fixtures';
import {staffWithdrawalWindows} from '../apps/backoffice/src/staff-withdrawal-fixtures';
import {withdrawalPreviews} from '../apps/iframe-checkout/src/WithdrawalStatus';

it('reconciles the public processing example to the observed assignment and status clocks', () => {
  const reference = 'WD-LOCAL-PROCESSING';
  const staff = staffWithdrawalWindows.current;
  const agent = assignedWorkExamples.current;
  const row = staff.rows.find(record => record.reference === reference);
  const assignment = agent.rows.find(record => record.record.reference === reference);
  if (!row || !assignment || assignment.kind !== 'withdrawals') throw new Error('Processing assignment missing');

  expect(row.tenant).toBe(assignment.tenantId);
  expect(row.agent).toBe(assignment.agentId);
  expect(String(row.version)).toBe(assignment.assignmentVersion);
  expect(row.state).toBe('PROCESSING');
  expect(assignment.record.status).toBe(row.state);
  expect(agent.observedAt).toBe(staff.observedAt);
  const assigned = row.events.find(event => event.version === row.version && event.state === 'AGENT_ASSIGNED');
  if (!assigned) throw new Error('Assignment timestamp missing');
  const minutesSince = (at:string) => (Date.parse(staff.observedAt) - Date.parse(at)) / 60_000;
  expect(assignment.minutesAtObservation).toBe(minutesSince(assigned.at));
  expect(withdrawalPreviews.withdrawalProcessing).toEqual({
    status: 'processing',
    observedAt: staff.observedAt,
    elapsedMinutes: minutesSince(row.at),
  });
});
