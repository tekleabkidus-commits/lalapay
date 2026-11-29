import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {AgentCapabilities} from '../apps/backoffice/src/AgentCapabilities';
import {agentAdminContexts, sameAgentAdminScope, type AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';
import {agentCapabilityExamples} from '../apps/backoffice/src/agent-capability-fixtures';
import {lifecycleReads} from '../apps/backoffice/src/agent-lifecycle-fixtures';
import {inspectAgentCapabilities, type AgentCapabilityRead} from '../apps/backoffice/src/agent-capabilities';

const [active, pending] = agentCapabilityExamples;
const {current, zero} = agentAdminContexts;
const inspect = (read: AgentCapabilityRead | null) => inspectAgentCapabilities(current, read);
const markup = (context: AgentAdminContext | null, read?: AgentCapabilityRead | null) =>
  renderToStaticMarkup(createElement(AgentCapabilities, {context, read}));

describe('staff inspection of agent capabilities', () => {
  it('renders independent assignment conditions, absent allowances and withheld reasons without execution controls', () => {
    const html = markup({...current, grants: ['agents.view']});
    expect(html).toContain('An emergency stop on this agent prevents new work.');
    expect(html).toContain('already be assigned to this agent');
    expect(html).toContain('The required agent allowance is absent.');
    expect(html).toContain('Reason unavailable');
    expect(html).not.toMatch(/<(?:button|input|form|a)\b/);
    expect(html).not.toContain(current.staff);
    const executionGrants = ['agents.activate', 'funding_requests.approve', 'manual_deposits.create', 'agent_float.transfer_to_child'];
    expect(markup({...current, grants: executionGrants})).not.toContain('Create a manual deposit');
    expect(markup({...current, grants: ['agents.view', ...executionGrants]})).toBe(html);
  });

  it('agrees with the agent-scoped emergency stop at the selected observation', () => {
    const stop = lifecycleReads.current.emergencyStop;
    expect(sameAgentAdminScope(active.scope, stop.scope)).toBe(true);
    expect(stop.active).toBe(true);
    const rows = inspect(active);
    for (const action of ['depositRouting', 'withdrawalAssignment', 'topupRequest', 'cashoutRequest']) {
      expect(rows?.find(row => row.action === action)).toEqual({action, assessment: 'restricted', reason: 'agentEmergencyStop'});
    }
    expect(rows?.find(row => row.action === 'manualDeposit')).toMatchObject({assessment: 'restricted', reason: 'allowanceAbsent'});
    expect(rows?.find(row => row.action === 'childTransfer')).toMatchObject({assessment: 'restricted', reason: null});
    for (const action of ['submittedDeposit', 'processingWithdrawal']) {
      expect(rows?.find(row => row.action === action)).toEqual({action, assessment: 'conditional', reason: 'assignedWork'});
    }
  });

  it('binds selection to an independent observation for the pending agent', () => {
    expect(markup(zero)).toContain('The agent is awaiting activation.');
    expect(markup(zero)).not.toContain('An emergency stop on this agent prevents new work.');
    expect(inspect(pending)).toBeNull();
    expect(inspect(null)).toBeNull();
    expect(markup(current, null)).toContain('Capability observation unavailable');
  });

  it.each([
    {tenant: 'another-tenant'}, {staff: 'other-staff'}, {session: 'replaced'}, {agent: 'other-agent'},
    {revision: current.revision + 1}, {asOf: zero.asOf}, {current: false}, {grants: []},
    {realm: 'saas' as const}, {realm: 'agent' as const}
  ])('removes decisions and reasons for changed authority or selection %j', change => {
    expect(inspectAgentCapabilities({...current, ...change}, active)).toBeNull();
    expect(markup({...current, ...change}, active)).not.toContain('Receive a new deposit assignment');
  });

  it('shows a missing, ambiguous, foreign or unknown fact as unavailable without losing witnessed rows', () => {
    const [first, second, third, fourth, ...others] = active.facts;
    const rows = inspect({scope: current, facts: [second, second, {...third, scope: zero},
      {...fourth, assessment: 'allow'} as never, ...others]});
    for (const action of [first.action, second.action, third.action, fourth.action]) {
      expect(rows?.find(row => row.action === action)).toEqual({action, assessment: 'unavailable', reason: null});
    }
    expect(rows?.find(row => row.action === 'manualDeposit')?.reason).toBe('allowanceAbsent');
  });

  it('withholds an absent, foreign, unrecognized or mismatched reason without changing the observed decision', () => {
    const first = active.facts[0];
    const reason = first.reason!;
    for (const hidden of [null, {...reason, scope: zero}, {...reason, action: 'childTransfer' as const},
      {...reason, code: 'routingChecks' as const}, {...reason, code: 'internal evidence'} as never]) {
      const read = {scope: current, facts: [{...first, reason: hidden}]};
      expect(inspect(read)?.[0]).toEqual({action: first.action, assessment: 'restricted', reason: null});
      expect(markup(current, read)).not.toContain('internal evidence');
    }
  });

  it('can inspect separate new-work and existing-work observations during suspension', () => {
    const scope = {...current, revision: current.revision + 1};
    const read: AgentCapabilityRead = {scope, facts: [
      {scope, action: 'depositRouting', assessment: 'restricted', reason: {scope, action: 'depositRouting', code: 'newWorkSuspended'}},
      {scope, action: 'submittedDeposit', assessment: 'conditional', reason: {scope, action: 'submittedDeposit', code: 'assignedWork'}}
    ]};
    const html = markup(scope, read);
    expect(html).toContain('Suspension prevents new assignments.');
    expect(html).toContain('already be assigned to this agent');
    expect(html).toContain('No observation');
    expect(markup(current, read)).not.toContain('Suspension prevents new assignments.');
  });
});
