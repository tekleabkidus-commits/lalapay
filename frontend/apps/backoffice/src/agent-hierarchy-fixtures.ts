import {agentAdminContexts, type AgentAdminScope} from './agent-admin-scope';
import type {HierarchyParty, HierarchyRead, RelationshipPeriod} from './agent-hierarchy';

// Local staff read captures, independent of transfer, balance and transaction observations.
function period(scope: AgentAdminScope, reference: string, parent: HierarchyParty | null,
  version: number, effectiveFrom: string, effectiveTo: string | null): RelationshipPeriod {
  return {scope, subject: {tenant: scope.tenant, agent: scope.agent, reference}, parent,
    ancestors: parent ? [parent] : [], version, effectiveFrom, effectiveTo};
}

const currentScope = {...agentAdminContexts.current};
const zeroScope = {...agentAdminContexts.zero};
const north = {tenant: currentScope.tenant, agent: 'agent-transfers-parent', reference: 'AG-LOCAL-NORTH'};
const west = {tenant: currentScope.tenant, agent: 'agent-hierarchy-west', reference: 'AG-LOCAL-WEST'};
const changedAt = '2026-09-15T08:30:00Z';

export const hierarchyExamples = {
  current: {
    complete: true, scope: currentScope,
    current: period(currentScope, 'AG-LOCAL-FLOAT', north, 2, changedAt, null),
    history: [period(currentScope, 'AG-LOCAL-FLOAT', west, 1, '2026-09-01T09:00:00Z', changedAt)]
  },
  zero: {
    complete: true, scope: zeroScope,
    current: period(zeroScope, 'AG-LOCAL-FLOAT-ZERO', null, 1, '2026-09-18T09:00:00Z', null), history: []
  }
} satisfies Record<string, HierarchyRead>;
